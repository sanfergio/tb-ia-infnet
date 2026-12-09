"""API interna para os componentes de IA executados em container separado."""

import os
from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from ai_engine.autonomous_agent import gerar_relatorio_semanal
from ai_engine.local_llm_pipeline import classificar_relato
from ai_engine.rag_system import responder_pergunta


app = FastAPI(title="Rota Certa AI Engine", version="1.0.0")
KNOWLEDGE_BASE = Path(
    os.getenv("KNOWLEDGE_BASE", "ai_engine/knowledge_base")
)


class TextoEntrada(BaseModel):
    texto: str = Field(min_length=1, max_length=10_000)


class PerguntaEntrada(BaseModel):
    pergunta: str = Field(min_length=1, max_length=1_000)


class RelatorioEntrada(BaseModel):
    registros: list[dict[str, Any]]
    regioes_validas: set[str] = Field(min_length=1)


@app.post("/classificar")
def classificar(dados: TextoEntrada) -> dict[str, str]:
    try:
        return classificar_relato(dados.texto)
    except (RuntimeError, ValueError) as exc:
        raise HTTPException(
            status_code=503,
            detail="Serviço de classificação indisponível.",
        ) from exc


@app.post("/duvidas")
def responder(dados: PerguntaEntrada) -> dict[str, object]:
    try:
        return responder_pergunta(dados.pergunta, KNOWLEDGE_BASE)
    except OSError as exc:
        raise HTTPException(
            status_code=503,
            detail="Base de conhecimento indisponível.",
        ) from exc


@app.post("/relatorios/semanais")
def relatorio(dados: RelatorioEntrada) -> dict[str, Any]:
    return gerar_relatorio_semanal(dados.registros, dados.regioes_validas)
