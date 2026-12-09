"""Geração determinística de relatório semanal com dados validados."""

import json
import re
from collections import Counter
from pathlib import Path
from typing import Any


STATUS_VALIDOS = {"ENTREGUE", "CANCELADA", "EM_TRANSITO", "PENDENTE"}


def extrair_regiao(endereco: str, regioes_validas: set[str]) -> str | None:
    """Extrai uma região válida somente de um segmento local do endereço."""
    segmentos = re.split(r",|\s-\s", endereco)
    candidatos = sorted(regioes_validas, key=len, reverse=True)
    for segmento in reversed(segmentos):
        localidade = segmento.strip()
        for regiao in candidatos:
            if localidade.casefold() == regiao.casefold():
                return regiao
    return None


def gerar_relatorio_semanal(
    registros: list[dict[str, Any]],
    regioes_validas: set[str],
) -> dict[str, Any]:
    """Agrupa apenas registros com região e status reconhecidos."""
    totais: dict[str, Counter[str]] = {
        regiao: Counter() for regiao in sorted(regioes_validas)
    }
    rejeitados = 0
    for registro in registros:
        if not isinstance(registro, dict):
            rejeitados += 1
            continue
        endereco = str(registro.get("endereco", ""))
        status = str(registro.get("status", "")).upper()
        regiao = extrair_regiao(endereco, regioes_validas)
        if regiao is None or status not in STATUS_VALIDOS:
            rejeitados += 1
            continue
        totais[regiao][status] += 1

    return {
        "periodo": "semanal",
        "por_regiao": {
            regiao: dict(sorted(contagens.items()))
            for regiao, contagens in totais.items()
        },
        "registros_rejeitados": rejeitados,
    }


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(
        description="Gera um resumo semanal de falhas por região."
    )
    parser.add_argument("arquivo", type=Path, help="Arquivo JSON de registros.")
    parser.add_argument(
        "--regioes",
        nargs="+",
        required=True,
        help="Lista explícita de regiões válidas.",
    )
    args = parser.parse_args()
    registros = json.loads(args.arquivo.read_text(encoding="utf-8"))
    if not isinstance(registros, list):
        raise ValueError("O arquivo deve conter uma lista JSON de registros.")
    relatorio = gerar_relatorio_semanal(registros, set(args.regioes))
    print(json.dumps(relatorio, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
