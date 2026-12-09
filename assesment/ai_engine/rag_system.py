"""RAG extrativo por palavras-chave, restrito a documentos locais .txt."""

import re
from dataclasses import dataclass
from pathlib import Path


STOP_WORDS = {
    "a", "ao", "aos", "as", "com", "como", "da", "das", "de", "do", "dos",
    "e", "em", "essa", "esse", "esta", "este", "eu", "foi", "me", "na", "nas",
    "no", "nos", "o", "os", "ou", "para", "por", "qual", "que", "se", "sem",
    "ser", "um", "uma", "voce", "meu", "minha", "seu", "sua",
}
ALIASES = {
    "cancelada": "cancelamento",
    "canceladas": "cancelamento",
    "cancelar": "cancelamento",
    "cancelamentos": "cancelamento",
    "dinheiro": "repasse",
    "pagamento": "repasse",
    "pagamentos": "repasse",
    "receber": "repasse",
    "recebo": "repasse",
    "taxa": "tarifa",
    "taxas": "tarifa",
}


@dataclass(frozen=True)
class Trecho:
    arquivo: str
    texto: str


def _termos(texto: str) -> set[str]:
    termos = set()
    for palavra in re.findall(r"[A-Za-zÀ-ÿ0-9]+", texto):
        termo = palavra.casefold()
        if len(termo) <= 2 or termo in STOP_WORDS:
            continue
        termo = ALIASES.get(termo, termo)
        if termo.endswith("s") and len(termo) > 4:
            termo = termo[:-1]
        termos.add(ALIASES.get(termo, termo))
    return termos


def carregar_documentos(pasta: str | Path) -> list[Trecho]:
    """Carrega sentenças de arquivos .txt; ignora os demais formatos."""
    caminho = Path(pasta)
    if not caminho.is_dir():
        raise FileNotFoundError(f"Diretório de conhecimento não encontrado: {caminho}")

    trechos: list[Trecho] = []
    for arquivo in sorted(caminho.glob("*.txt")):
        conteudo = arquivo.read_text(encoding="utf-8")
        for sentenca in re.split(r"(?<=[.!?])\s+|\n+", conteudo):
            limpa = sentenca.strip()
            if limpa:
                trechos.append(Trecho(arquivo=arquivo.name, texto=limpa))
    return trechos


def responder_pergunta(pergunta: str, pasta: str | Path) -> dict[str, object]:
    """Retorna apenas sentenças encontradas ou recusa sem inventar conteúdo."""
    termos_pergunta = _termos(pergunta)
    if not termos_pergunta:
        return {
            "respondida": False,
            "resposta": "Não encontrei essa informação nos documentos disponíveis.",
            "fontes": [],
        }

    trechos = carregar_documentos(pasta)
    termos_por_arquivo: dict[str, set[str]] = {}
    for trecho in trechos:
        termos_por_arquivo.setdefault(trecho.arquivo, set()).update(
            _termos(trecho.texto)
        )
    limite = min(2, len(termos_pergunta))
    arquivos_relevantes = {
        arquivo
        for arquivo, termos_documento in termos_por_arquivo.items()
        if len(termos_pergunta & termos_documento) >= limite
    }

    pontuados: list[tuple[int, Trecho]] = []
    for trecho in trechos:
        if trecho.arquivo not in arquivos_relevantes:
            continue
        pontuacao = len(termos_pergunta & _termos(trecho.texto))
        if pontuacao:
            pontuados.append((pontuacao, trecho))
    pontuados.sort(key=lambda item: (-item[0], item[1].arquivo, item[1].texto))

    if not pontuados:
        return {
            "respondida": False,
            "resposta": "Não encontrei essa informação nos documentos disponíveis.",
            "fontes": [],
        }

    selecionados = [trecho for _, trecho in pontuados[:3]]
    return {
        "respondida": True,
        "resposta": " ".join(trecho.texto for trecho in selecionados),
        "fontes": sorted({trecho.arquivo for trecho in selecionados}),
    }
