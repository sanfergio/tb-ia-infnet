"""Configuração do banco de dados e ciclo de vida das sessões."""

import os
from collections.abc import Generator

from sqlalchemy import Sequence, create_engine, text
from sqlalchemy.engine import Engine
from sqlalchemy.orm import Session, sessionmaker

from src.models import Base


DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "sqlite:///./rota_certa.db",
)

engine_options = {"pool_pre_ping": True}
if DATABASE_URL.startswith("sqlite"):
    engine_options["connect_args"] = {"check_same_thread": False}

engine: Engine = create_engine(DATABASE_URL, **engine_options)
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
    expire_on_commit=False,
)


def init_db() -> None:
    """Cria o esquema do assessment e a sequência de rastreamento do Postgres."""
    Base.metadata.create_all(bind=engine)
    if engine.dialect.name == "postgresql":
        Sequence("codigo_rastreio_seq").create(bind=engine, checkfirst=True)
    elif engine.dialect.name == "sqlite":
        with engine.begin() as connection:
            connection.execute(
                text(
                    "INSERT OR IGNORE INTO sequencias_local (nome, valor) "
                    "VALUES (:nome, :valor)"
                ),
                {"nome": "codigo_rastreio", "valor": 0},
            )


def get_db() -> Generator[Session, None, None]:
    """Fornece uma sessão por requisição e garante seu fechamento."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
