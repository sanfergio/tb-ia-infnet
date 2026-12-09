from datetime import datetime, timedelta, timezone
from decimal import Decimal

import pytest
from src.main import API_ACCESS_TOKEN
from src.models import (
    Comerciante,
    Entrega,
    Entregador,
    Plano,
    SequenciaLocal,
)
from src.services.custo_service import (
    PlanoNaoEncontradoError,
    calcular_custo,
)
from src.services.entrega_service import (
    EntregadoresIndisponiveisError,
    atribuir_entregador,
    calcular_janela,
    gerar_codigo_rastreio,
)


def test_data_passada_retorna_400_sem_ecoar_payload(client):
    dados = {
        "comerciante_id": 1,
        "latitude_origem": -23.55,
        "longitude_origem": -46.63,
        "latitude_destino": -23.56,
        "longitude_destino": -46.64,
        "data_agendada": (datetime.now(timezone.utc) - timedelta(days=1)).isoformat(),
    }
    resposta = client.post(
        "/entregas",
        json=dados,
        headers={"Authorization": f"Bearer {API_ACCESS_TOKEN}"},
    )
    assert resposta.status_code == 400
    assert resposta.json() == {
        "detail": "A data agendada não pode estar no passado."
    }


def test_rotas_operacionais_exigem_bearer(client):
    resposta = client.get("/admin/resumo")
    assert resposta.status_code == 401
    assert "WWW-Authenticate" in resposta.headers


def test_rastreamento_publico_nao_expoe_coordenadas_ou_pessoas(
    client,
    db_session,
):
    plano = Plano(
        nome="Basico",
        premium=False,
        tarifa_km=Decimal("2.00"),
        tarifa_minima=Decimal("8.00"),
    )
    comerciante = Comerciante(nome="Comerciante privado", plano=plano)
    entregador = Entregador(
        nome="Pessoa entregadora",
        latitude=-23.55,
        longitude=-46.63,
        disponivel=False,
    )
    entrega = Entrega(
        codigo_rastreio="AB123456789BR",
        comerciante=comerciante,
        entregador=entregador,
        latitude_origem=-23.55,
        longitude_origem=-46.63,
        latitude_destino=-23.56,
        longitude_destino=-46.64,
        data_agendada=datetime.now(timezone.utc),
        status="EM_TRANSITO",
        janela_horas=2,
        custo=Decimal("8.00"),
    )
    db_session.add(entrega)
    db_session.commit()

    resposta = client.get("/public/rastreamento/AB123456789BR")
    assert resposta.status_code == 200
    assert set(resposta.json()) == {
        "codigo_rastreio",
        "status",
        "janela_horas",
    }
    assert "latitude" not in resposta.text
    assert "Comerciante privado" not in resposta.text
    assert "Pessoa entregadora" not in resposta.text


def test_calcular_custo_aplica_tarifa_minima_com_parametro_sql(db_session):
    db_session.add(
        Plano(
            nome="Basico",
            premium=False,
            tarifa_km=Decimal("2.50"),
            tarifa_minima=Decimal("10.00"),
        )
    )
    db_session.commit()

    assert calcular_custo(db_session, 1, "Basico") == 10.0
    assert calcular_custo(db_session, 8, "Basico") == 20.0


def test_calcular_custo_rejeita_plano_inexistente(db_session):
    with pytest.raises(PlanoNaoEncontradoError):
        calcular_custo(db_session, 2, "Basico' OR '1'='1")


def test_calcular_custo_consulta_com_bind_parameter(db_session, monkeypatch):
    chamadas = []
    executar = db_session.execute

    def registrar(consulta, parametros=None, *args, **kwargs):
        chamadas.append((str(consulta), parametros))
        return executar(consulta, parametros or {}, *args, **kwargs)

    monkeypatch.setattr(db_session, "execute", registrar)
    with pytest.raises(PlanoNaoEncontradoError):
        calcular_custo(db_session, 1, "inexistente")
    sql, parametros = chamadas[0]
    assert ":nome" in sql
    assert parametros == {"nome": "inexistente"}


def test_calcular_janela_aplica_prioridade_e_exige_capacidade(db_session):
    entregador = Entregador(
        nome="Disponível",
        latitude=-23.55,
        longitude=-46.63,
        disponivel=True,
    )
    db_session.add(entregador)
    db_session.commit()

    assert calcular_janela(db_session, False, 45) == 3
    assert calcular_janela(db_session, True, 45) == 2
    entregador.disponivel = False
    db_session.commit()
    with pytest.raises(EntregadoresIndisponiveisError):
        calcular_janela(db_session, False, 2)


def test_atribuir_entregador_escolhe_o_mais_proximo(db_session):
    distante = Entregador(
        nome="Distante",
        latitude=-22.90,
        longitude=-47.06,
        disponivel=True,
    )
    proximo = Entregador(
        nome="Próximo",
        latitude=-23.551,
        longitude=-46.631,
        disponivel=True,
    )
    db_session.add_all([distante, proximo])
    db_session.commit()

    escolhido = atribuir_entregador(db_session, -23.55, -46.63)
    assert escolhido.id == proximo.id
    assert escolhido.disponivel is False


def test_rastreio_usa_nextval_sem_interpolacao():
    class Dialect:
        name = "postgresql"

    class Bind:
        dialect = Dialect()

    class Result:
        def scalar_one(self):
            return 42

    class FakeSession:
        bind = Bind()

        def execute(self, query):
            assert str(query) == "SELECT nextval('codigo_rastreio_seq')"
            return Result()

    codigo = gerar_codigo_rastreio(FakeSession())
    assert codigo == "RC000000042BR"


def test_rastreio_sqlite_incrementa_contador_atomico(db_session):
    db_session.add(SequenciaLocal(nome="codigo_rastreio", valor=0))
    db_session.commit()

    primeiro = gerar_codigo_rastreio(db_session)
    segundo = gerar_codigo_rastreio(db_session)
    assert primeiro == "RC000000001BR"
    assert segundo == "RC000000002BR"


def test_post_entregas_persiste_codigo_custo_e_reserva(
    client,
    db_session,
):
    plano = Plano(
        nome="Premium",
        premium=True,
        tarifa_km=Decimal("3.00"),
        tarifa_minima=Decimal("12.00"),
    )
    comerciante = Comerciante(nome="Loja de teste", plano=plano)
    entregador = Entregador(
        nome="Entregador de teste",
        latitude=-23.55,
        longitude=-46.63,
        disponivel=True,
    )
    db_session.add_all(
        [
            comerciante,
            entregador,
            SequenciaLocal(nome="codigo_rastreio", valor=0),
        ]
    )
    db_session.commit()
    dados = {
        "comerciante_id": comerciante.id,
        "latitude_origem": -23.55,
        "longitude_origem": -46.63,
        "latitude_destino": -23.56,
        "longitude_destino": -46.64,
        "data_agendada": (
            datetime.now(timezone.utc) + timedelta(days=1)
        ).isoformat(),
    }

    resposta = client.post(
        "/entregas",
        json=dados,
        headers={"Authorization": f"Bearer {API_ACCESS_TOKEN}"},
    )

    assert resposta.status_code == 201
    corpo = resposta.json()
    assert corpo["codigo_rastreio"] == "RC000000001BR"
    assert corpo["status"] == "PENDENTE"
    assert corpo["janela_horas"] == 1
    assert Decimal(corpo["custo"]) == Decimal("12.00")
    assert db_session.get(Entregador, entregador.id).disponivel is False
