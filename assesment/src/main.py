"""Aplicação HTTP FastAPI da Rota Certa."""

import hmac
import logging
import os
from collections import Counter
from contextlib import asynccontextmanager
from datetime import timezone
from typing import AsyncIterator

from fastapi import Depends, FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session, joinedload

from src.database import get_db, init_db
from src.models import Entrega
from src.schemas import (
    EntregaCriada,
    LinhaPainel,
    ResumoPainel,
    RastreamentoPublico,
    SolicitacaoEntrega,
)
from src.services.custo_service import PlanoNaoEncontradoError
from src.services.entrega_service import (
    ComercianteNaoEncontradoError,
    DataAgendadaInvalidaError,
    EntregadoresIndisponiveisError,
    criar_entrega,
)


logger = logging.getLogger("rota_certa")
API_ACCESS_TOKEN = os.getenv("API_ACCESS_TOKEN", "local-assessment-token")
bearer_scheme = HTTPBearer(auto_error=False)


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncIterator[None]:
    init_db()
    yield


app = FastAPI(
    title="Rota Certa API",
    version="1.0.0",
    description="API de entregas com rastreamento público minimizado.",
    lifespan=lifespan,
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=os.getenv(
        "FRONTEND_ORIGINS",
        "http://localhost:3000,http://localhost:5173",
    ).split(","),
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Authorization", "Content-Type"],
)


def autenticar(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme),
) -> None:
    """Protege operações internas com um bearer token constante no servidor."""
    if (
        credentials is None
        or credentials.scheme.lower() != "bearer"
        or not hmac.compare_digest(credentials.credentials, API_ACCESS_TOKEN)
    ):
        raise HTTPException(
            status_code=401,
            detail="Autenticação necessária.",
            headers={"WWW-Authenticate": "Bearer"},
        )


@app.exception_handler(RequestValidationError)
async def tratar_validacao(
    request: Request,
    exc: RequestValidationError,
) -> JSONResponse:
    """Retorna mensagens seguras sem ecoar valores enviados pelo cliente."""
    erros = exc.errors()
    data_no_passado = any(
        erro.get("type") == "value_error"
        and erro.get("loc", ())[-1:] == ("data_agendada",)
        for erro in erros
    )
    status_code = 400 if data_no_passado else 422
    detail = (
        "A data agendada não pode estar no passado."
        if data_no_passado
        else "Dados de entrada inválidos."
    )
    return JSONResponse(status_code=status_code, content={"detail": detail})


@app.exception_handler(Exception)
async def tratar_erro_interno(request: Request, exc: Exception) -> JSONResponse:
    """Registra detalhes somente no servidor e oculta-os da resposta HTTP."""
    logger.exception("Falha interna ao processar requisição")
    return JSONResponse(
        status_code=500,
        content={"detail": "Não foi possível concluir a solicitação."},
    )


@app.post(
    "/entregas",
    response_model=EntregaCriada,
    status_code=201,
    dependencies=[Depends(autenticar)],
)
def post_entregas(
    dados: SolicitacaoEntrega,
    db: Session = Depends(get_db),
) -> EntregaCriada:
    try:
        entrega = criar_entrega(db, dados)
        db.commit()
        db.refresh(entrega)
        return EntregaCriada.model_validate(entrega)
    except DataAgendadaInvalidaError as exc:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except ComercianteNaoEncontradoError as exc:
        db.rollback()
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except EntregadoresIndisponiveisError as exc:
        db.rollback()
        raise HTTPException(status_code=409, detail=str(exc)) from exc
    except PlanoNaoEncontradoError as exc:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Não foi possível calcular a tarifa.",
        ) from exc
    except Exception:
        db.rollback()
        logger.exception("Falha ao criar entrega")
        raise HTTPException(
            status_code=500,
            detail="Não foi possível criar a entrega.",
        ) from None


@app.get(
    "/public/rastreamento/{codigo}",
    response_model=RastreamentoPublico,
)
def rastrear_entrega(
    codigo: str,
    db: Session = Depends(get_db),
) -> RastreamentoPublico:
    """Expõe apenas código, estado e estimativa; nunca endereço ou telefone."""
    entrega = (
        db.query(Entrega)
        .filter(Entrega.codigo_rastreio == codigo.upper())
        .first()
    )
    if entrega is None:
        raise HTTPException(
            status_code=404,
            detail="Entrega não encontrada. Confira o código informado.",
        )
    return RastreamentoPublico(
        codigo_rastreio=entrega.codigo_rastreio,
        status=entrega.status,
        janela_horas=entrega.janela_horas,
    )


@app.get(
    "/admin/resumo",
    response_model=ResumoPainel,
    dependencies=[Depends(autenticar)],
)
def resumo_admin(db: Session = Depends(get_db)) -> ResumoPainel:
    """Fornece totais e linhas operacionais somente a usuários autenticados."""
    entregas = (
        db.query(Entrega)
        .options(joinedload(Entrega.entregador))
        .order_by(Entrega.criada_em.desc())
        .limit(200)
        .all()
    )
    contagem = Counter(entrega.status for entrega in entregas)
    linhas = [
        LinhaPainel(
            codigo_rastreio=entrega.codigo_rastreio,
            entregador=(
                entrega.entregador.nome if entrega.entregador else None
            ),
            status=entrega.status,
            criada_em=(
                entrega.criada_em.replace(tzinfo=timezone.utc)
                if entrega.criada_em.tzinfo is None
                else entrega.criada_em
            ),
        )
        for entrega in entregas
    ]
    return ResumoPainel(
        concluidas=contagem["ENTREGUE"],
        canceladas=contagem["CANCELADA"],
        entregas_por_entregador=linhas,
    )
