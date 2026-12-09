"""Contratos de entrada e saída da API."""

import re
from datetime import datetime, timezone
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator


class SolicitacaoEntrega(BaseModel):
    comerciante_id: int = Field(gt=0)
    latitude_origem: float = Field(ge=-90, le=90)
    longitude_origem: float = Field(ge=-180, le=180)
    latitude_destino: float = Field(ge=-90, le=90)
    longitude_destino: float = Field(ge=-180, le=180)
    data_agendada: datetime

    @field_validator("data_agendada")
    @classmethod
    def validar_data_futura(cls, value: datetime) -> datetime:
        comparavel = value
        if comparavel.tzinfo is None:
            comparavel = comparavel.replace(tzinfo=timezone.utc)
        if comparavel < datetime.now(timezone.utc):
            raise ValueError("A data agendada não pode estar no passado.")
        return value


class EntregaCriada(BaseModel):
    id: int
    codigo_rastreio: str
    status: str
    janela_horas: int
    custo: Decimal

    model_config = ConfigDict(from_attributes=True)


class RastreamentoPublico(BaseModel):
    codigo_rastreio: str
    status: Literal["PENDENTE", "EM_TRANSITO", "ENTREGUE", "CANCELADA"]
    janela_horas: int


class LinhaPainel(BaseModel):
    codigo_rastreio: str
    entregador: str | None
    status: str
    criada_em: datetime


class ResumoPainel(BaseModel):
    concluidas: int
    canceladas: int
    entregas_por_entregador: list[LinhaPainel]


class Credenciais(BaseModel):
    access_token: str = Field(min_length=1)
    token_type: Literal["bearer"] = "bearer"


class CodigoCorreios(BaseModel):
    codigo: str = Field(pattern=r"^[A-Z]{2}\d{9}BR$")

    @field_validator("codigo")
    @classmethod
    def normalizar_codigo(cls, value: str) -> str:
        return value.upper()


def codigo_correios_valido(value: str) -> bool:
    """Valida a forma S10 brasileira usada no protótipo de confirmação."""
    return re.fullmatch(r"[A-Z]{2}\d{9}BR", value.upper()) is not None
