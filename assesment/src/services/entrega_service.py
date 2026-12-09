"""Casos de uso de criação, estimativa e atribuição de entregas."""

import math
from datetime import datetime, timezone

from sqlalchemy import text
from sqlalchemy.orm import Session

from src.models import Comerciante, Entrega, Entregador
from src.schemas import SolicitacaoEntrega
from src.services.custo_service import calcular_custo
from src.utils.geo import haversine_km


class EntregadoresIndisponiveisError(Exception):
    """Não existe entregador livre para atender uma nova solicitação."""


class ComercianteNaoEncontradoError(Exception):
    """O comerciante não existe no cadastro."""


class DataAgendadaInvalidaError(ValueError):
    """A data solicitada já passou."""


def gerar_codigo_rastreio(db: Session) -> str:
    """Usa nextval no Postgres e um UPDATE atômico no SQLite local."""
    if db.bind is None:
        raise RuntimeError("Não foi possível identificar o banco de dados.")
    if db.bind.dialect.name == "postgresql":
        numero = db.execute(
            text("SELECT nextval('codigo_rastreio_seq')")
        ).scalar_one()
    elif db.bind.dialect.name == "sqlite":
        numero = db.execute(
            text(
                "UPDATE sequencias_local SET valor = valor + 1 "
                "WHERE nome = :nome RETURNING valor"
            ),
            {"nome": "codigo_rastreio"},
        ).scalar_one_or_none()
        if numero is None:
            raise RuntimeError("A sequência local não foi inicializada.")
    else:
        raise RuntimeError(
            "A geração de rastreio requer PostgreSQL ou SQLite local."
        )
    if numero > 999_999_999:
        raise RuntimeError("A sequência de rastreamento foi esgotada.")
    letras = "RC"
    digitos = f"{numero:09d}"
    return f"{letras}{digitos}BR"


def calcular_janela(
    db: Session,
    plano_premium: bool,
    distancia_km: float,
) -> int:
    """Estima horas de entrega e rejeita a solicitação sem capacidade."""
    disponiveis = (
        db.query(Entregador.id)
        .filter(Entregador.disponivel.is_(True))
        .count()
    )
    if disponiveis == 0:
        raise EntregadoresIndisponiveisError(
            "Não há entregadores disponíveis."
        )
    if distancia_km < 0:
        raise ValueError("A distância não pode ser negativa.")

    horas_base = max(1, math.ceil(distancia_km / 20))
    return max(1, horas_base - (1 if plano_premium else 0))


def atribuir_entregador(
    db: Session,
    latitude: float,
    longitude: float,
) -> Entregador:
    """Reserva o entregador disponível mais próximo da origem."""
    candidatos = (
        db.query(Entregador)
        .filter(Entregador.disponivel.is_(True))
        .with_for_update(skip_locked=True)
        .all()
    )
    if not candidatos:
        raise EntregadoresIndisponiveisError(
            "Não há entregadores disponíveis."
        )

    escolhido = min(
        candidatos,
        key=lambda entregador: haversine_km(
            latitude,
            longitude,
            float(entregador.latitude),
            float(entregador.longitude),
        ),
    )
    escolhido.disponivel = False
    return escolhido


def criar_entrega(db: Session, dados: SolicitacaoEntrega) -> Entrega:
    """Valida e persiste uma entrega associada ao comerciante autenticado."""
    data_agendada = dados.data_agendada
    comparavel = data_agendada
    if comparavel.tzinfo is None:
        comparavel = comparavel.replace(tzinfo=timezone.utc)
    if comparavel < datetime.now(timezone.utc):
        raise DataAgendadaInvalidaError(
            "A data agendada não pode estar no passado."
        )

    comerciante = db.get(Comerciante, dados.comerciante_id)
    if comerciante is None:
        raise ComercianteNaoEncontradoError("Comerciante não encontrado.")

    distancia = haversine_km(
        dados.latitude_origem,
        dados.longitude_origem,
        dados.latitude_destino,
        dados.longitude_destino,
    )
    janela = calcular_janela(
        db,
        plano_premium=comerciante.plano.premium,
        distancia_km=distancia,
    )
    entregador = atribuir_entregador(
        db,
        dados.latitude_origem,
        dados.longitude_origem,
    )
    custo = calcular_custo(db, distancia, comerciante.plano.nome)

    entrega = Entrega(
        codigo_rastreio=gerar_codigo_rastreio(db),
        comerciante_id=comerciante.id,
        entregador_id=entregador.id,
        latitude_origem=dados.latitude_origem,
        longitude_origem=dados.longitude_origem,
        latitude_destino=dados.latitude_destino,
        longitude_destino=dados.longitude_destino,
        data_agendada=data_agendada,
        status="PENDENTE",
        janela_horas=janela,
        custo=custo,
    )
    db.add(entrega)
    db.flush()
    return entrega
