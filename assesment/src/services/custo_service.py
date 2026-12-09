"""Regras de cálculo de tarifas."""

import math
from decimal import Decimal, ROUND_HALF_UP
from typing import NamedTuple

from sqlalchemy import text
from sqlalchemy.orm import Session


class PlanoNaoEncontradoError(Exception):
    """O plano solicitado não existe no cadastro."""


class PlanoInvalidoError(ValueError):
    """O nome do plano ou a distância fornecida é inválida."""


class Tarifa(NamedTuple):
    tarifa_km: Decimal
    tarifa_minima: Decimal


def calcular_custo(
    db: Session,
    distancia_km: float,
    plano_nome: str,
) -> float:
    """Calcula o custo parametrizando a consulta e respeitando a tarifa mínima."""
    if not isinstance(plano_nome, str) or not plano_nome.strip():
        raise PlanoInvalidoError("O plano deve ser informado.")
    if not math.isfinite(distancia_km) or distancia_km < 0:
        raise PlanoInvalidoError("A distância deve ser finita e não negativa.")

    consulta = text(
        "SELECT tarifa_km, tarifa_minima "
        "FROM planos WHERE nome = :nome"
    )
    linha = db.execute(
        consulta,
        {"nome": plano_nome.strip()},
    ).mappings().first()
    if linha is None:
        raise PlanoNaoEncontradoError("Plano não encontrado.")

    tarifa = Tarifa(
        tarifa_km=Decimal(str(linha["tarifa_km"])),
        tarifa_minima=Decimal(str(linha["tarifa_minima"])),
    )
    if tarifa.tarifa_km < 0 or tarifa.tarifa_minima < 0:
        raise PlanoInvalidoError("As tarifas cadastradas não podem ser negativas.")
    valor_distancia = Decimal(str(distancia_km)) * tarifa.tarifa_km
    valor_final = max(valor_distancia, tarifa.tarifa_minima)
    return valor_final.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
