"""Classificação local de relatos com minimização de dados pessoais."""

import json
import os
import re
from typing import Any

import requests


MODEL_NAME = "qwen3:4b"
OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
TRACKING_PATTERN = re.compile(r"\b[A-Z]{2}\d{9}BR\b", re.IGNORECASE)
PHONE_PATTERN = re.compile(
    r"(?<!\w)(?:\+?55\s*)?(?:\(?\d{2}\)?\s*)?9?\d{4}[-.\s]?\d{4}(?!\w)"
)
EMAIL_PATTERN = re.compile(r"\b[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}\b")
ADDRESS_PATTERN = re.compile(
    r"\b(?:rua|avenida|av\.|travessa|estrada|rodovia)\b"
    r"[^\n.;]{0,120}",
    re.IGNORECASE,
)
ALLOWED_CATEGORIES = {"ATRASO", "AVARIA", "CANCELAMENTO", "OUTRO"}
ALLOWED_URGENCIES = {"BAIXA", "MEDIA", "ALTA"}


def remover_dados_sensiveis(texto: str) -> str:
    """Redige telefone, e-mail e trechos de endereço antes da chamada local."""
    sanitizado = ADDRESS_PATTERN.sub("[ENDERECO REMOVIDO]", texto)
    sanitizado = PHONE_PATTERN.sub("[TELEFONE REMOVIDO]", sanitizado)
    sanitizado = EMAIL_PATTERN.sub("[EMAIL REMOVIDO]", sanitizado)
    return sanitizado


def _resultado_seguro(conteudo: str) -> dict[str, str]:
    try:
        dados: Any = json.loads(conteudo)
    except json.JSONDecodeError as exc:
        raise ValueError("O modelo retornou JSON inválido.") from exc

    if not isinstance(dados, dict):
        raise ValueError("O modelo retornou uma estrutura inválida.")
    categoria = str(dados.get("categoria", "OUTRO")).upper()
    urgencia = str(dados.get("urgencia", "BAIXA")).upper()
    codigo = str(dados.get("entrega_afetada", "não identificada")).upper()
    if categoria not in ALLOWED_CATEGORIES:
        categoria = "OUTRO"
    if urgencia not in ALLOWED_URGENCIES:
        urgencia = "BAIXA"
    if TRACKING_PATTERN.fullmatch(codigo) is None:
        codigo = "não identificada"

    return {
        "categoria": categoria,
        "entrega_afetada": codigo,
        "urgencia": urgencia,
    }


def classificar_relato(
    texto: str,
    *,
    post: Any = requests.post,
    base_url: str = OLLAMA_URL,
) -> dict[str, str]:
    """Redige PII e pede ao Ollama um JSON restrito a campos não sensíveis."""
    texto_seguro = remover_dados_sensiveis(texto)
    prompt = (
        "Classifique o relato de entrega a seguir. Retorne somente um JSON "
        "com as chaves categoria, entrega_afetada e urgencia. "
        "categoria: ATRASO, AVARIA, CANCELAMENTO ou OUTRO. "
        "urgencia: BAIXA, MEDIA ou ALTA. Inclua entrega_afetada somente se "
        "houver código S10 de rastreamento. Nunca retorne nome, telefone, "
        "e-mail ou endereço. Relato sanitizado:\n"
        f"{texto_seguro}"
    )
    try:
        response = post(
            f"{base_url.rstrip('/')}/api/generate",
            json={
                "model": MODEL_NAME,
                "prompt": prompt,
                "stream": False,
                "format": "json",
            },
            timeout=60,
        )
        response.raise_for_status()
    except requests.RequestException as exc:
        raise RuntimeError("Não foi possível consultar o modelo local.") from exc

    payload = response.json()
    if not isinstance(payload, dict) or not isinstance(
        payload.get("response"), str
    ):
        raise ValueError("Resposta do modelo local em formato inválido.")
    return _resultado_seguro(payload["response"])


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description="Classifica localmente um relato de entrega."
    )
    parser.add_argument("texto", help="Relato bruto, processado sem logs.")
    argumento = parser.parse_args()
    print(json.dumps(classificar_relato(argumento.texto), ensure_ascii=False))
