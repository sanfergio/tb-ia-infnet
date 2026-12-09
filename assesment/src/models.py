"""Entidades persistidas da plataforma Rota Certa."""

from datetime import datetime, timezone
from decimal import Decimal

from sqlalchemy import Boolean, DateTime, ForeignKey, Integer, Numeric, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    """Base declarativa compartilhada pelas entidades."""


class SequenciaLocal(Base):
    """Contador atômico usado somente no SQLite de desenvolvimento."""

    __tablename__ = "sequencias_local"

    nome: Mapped[str] = mapped_column(String(50), primary_key=True)
    valor: Mapped[int] = mapped_column(Integer, nullable=False, default=0)


class Plano(Base):
    __tablename__ = "planos"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nome: Mapped[str] = mapped_column(String(40), unique=True, nullable=False)
    premium: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    tarifa_km: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=False)
    tarifa_minima: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=False)

    comerciantes: Mapped[list["Comerciante"]] = relationship(
        back_populates="plano"
    )


class Comerciante(Base):
    __tablename__ = "comerciantes"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nome: Mapped[str] = mapped_column(String(120), nullable=False)
    plano_id: Mapped[int] = mapped_column(
        ForeignKey("planos.id"),
        nullable=False,
    )

    plano: Mapped[Plano] = relationship(back_populates="comerciantes")
    entregas: Mapped[list["Entrega"]] = relationship(
        back_populates="comerciante"
    )


class Entregador(Base):
    __tablename__ = "entregadores"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nome: Mapped[str] = mapped_column(String(120), nullable=False)
    latitude: Mapped[float] = mapped_column(Numeric(9, 6), nullable=False)
    longitude: Mapped[float] = mapped_column(Numeric(9, 6), nullable=False)
    disponivel: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False,
    )

    entregas: Mapped[list["Entrega"]] = relationship(
        back_populates="entregador"
    )


class Entrega(Base):
    __tablename__ = "entregas"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    codigo_rastreio: Mapped[str] = mapped_column(
        String(13),
        unique=True,
        nullable=False,
        index=True,
    )
    comerciante_id: Mapped[int] = mapped_column(
        ForeignKey("comerciantes.id"),
        nullable=False,
    )
    entregador_id: Mapped[int | None] = mapped_column(
        ForeignKey("entregadores.id"),
        nullable=True,
    )
    latitude_origem: Mapped[float] = mapped_column(Numeric(9, 6), nullable=False)
    longitude_origem: Mapped[float] = mapped_column(
        Numeric(9, 6),
        nullable=False,
    )
    latitude_destino: Mapped[float] = mapped_column(
        Numeric(9, 6),
        nullable=False,
    )
    longitude_destino: Mapped[float] = mapped_column(
        Numeric(9, 6),
        nullable=False,
    )
    data_agendada: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    status: Mapped[str] = mapped_column(
        String(20),
        default="PENDENTE",
        nullable=False,
    )
    janela_horas: Mapped[int] = mapped_column(Integer, nullable=False)
    custo: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=False)
    criada_em: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    comerciante: Mapped[Comerciante] = relationship(
        back_populates="entregas"
    )
    entregador: Mapped[Entregador | None] = relationship(
        back_populates="entregas"
    )
