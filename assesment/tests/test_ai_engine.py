import json
from pathlib import Path

from ai_engine.autonomous_agent import gerar_relatorio_semanal
from ai_engine.local_llm_pipeline import classificar_relato
from ai_engine.rag_system import responder_pergunta


class MockResponse:
    def __init__(self, content):
        self.content = content

    def raise_for_status(self):
        return None

    def json(self):
        return {"response": self.content}


def test_llm_recebe_relato_redigido_e_retorna_campos_controlados():
    chamadas = []

    def post(url, *, json, timeout):
        chamadas.append((url, json, timeout))
        return MockResponse(
            '{"categoria":"ATRASO",'
            '"entrega_afetada":"AB123456789BR",'
            '"urgencia":"ALTA"}'
        )

    resultado = classificar_relato(
        "A entrega AB123456789BR atrasou. Ligue (11) 99999-1234, "
        "Rua das Flores 123, São Paulo.",
        post=post,
        base_url="http://ollama:11434/",
    )

    assert resultado == {
        "categoria": "ATRASO",
        "entrega_afetada": "AB123456789BR",
        "urgencia": "ALTA",
    }
    url, payload, timeout = chamadas[0]
    assert url == "http://ollama:11434/api/generate"
    assert payload["model"] == "qwen3:4b"
    assert timeout == 60
    assert "99999-1234" not in payload["prompt"]
    assert "Rua das Flores" not in payload["prompt"]
    assert "AB123456789BR" in payload["prompt"]


def test_llm_nao_devolve_texto_livre_com_dados_pessoais():
    def post(*args, **kwargs):
        return MockResponse(
            json.dumps(
                {
                    "categoria": "inventada",
                    "entrega_afetada": "Rua Particular, 123",
                    "urgencia": "imediata",
                }
            )
        )

    resultado = classificar_relato("Relato sem identificador", post=post)
    assert resultado == {
        "categoria": "OUTRO",
        "entrega_afetada": "não identificada",
        "urgencia": "BAIXA",
    }


def test_rag_responde_com_trecho_e_recusa_fora_do_escopo(tmp_path: Path):
    (tmp_path / "politica.txt").write_text(
        "A tarifa mínima é cobrada quando o valor por distância for inferior.",
        encoding="utf-8",
    )
    (tmp_path / "ignorado.md").write_text(
        "Texto que não faz parte da base .txt.",
        encoding="utf-8",
    )

    resposta = responder_pergunta("Como funciona a tarifa mínima?", tmp_path)
    assert resposta["respondida"] is True
    assert resposta["resposta"] == (
        "A tarifa mínima é cobrada quando o valor por distância for inferior."
    )
    assert resposta["fontes"] == ["politica.txt"]

    fora_escopo = responder_pergunta(
        "Qual é a previsão do tempo amanhã?", tmp_path
    )
    assert fora_escopo["respondida"] is False
    assert fora_escopo["fontes"] == []

    pergunta_mista = responder_pergunta(
        "Como está o clima para a entrega?", tmp_path
    )
    assert pergunta_mista["respondida"] is False


def test_agente_rejeita_status_e_regiao_nao_reconhecidos():
    relatorio = gerar_relatorio_semanal(
        [
            {"endereco": "Rua A, Rio de Janeiro", "status": "ENTREGUE"},
            {"endereco": "Rua B, Rio de Janeiro", "status": "EXTRAVIADA"},
            {"endereco": "Rua C, Cidade desconhecida", "status": "CANCELADA"},
        ],
        {"Rio de Janeiro", "São Paulo"},
    )
    assert relatorio["por_regiao"]["Rio de Janeiro"] == {"ENTREGUE": 1}
    assert relatorio["por_regiao"]["São Paulo"] == {}
    assert relatorio["registros_rejeitados"] == 2
    assert (
        gerar_relatorio_semanal(
            [
                {
                    "endereco": "Rua Rio de Janeiro, Cidade desconhecida",
                    "status": "ENTREGUE",
                }
            ],
            {"Rio de Janeiro"},
        )["registros_rejeitados"]
        == 1
    )
