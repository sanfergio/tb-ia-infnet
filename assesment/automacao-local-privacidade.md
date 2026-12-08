# Exercício 10 — Automação local com LLMs

## Pipeline com Ollama

O pipeline recebe um texto bruto e utiliza um modelo local para retornar um JSON contendo:

- Categoria.
- Entrega.
- Urgência.

O modelo utilizado foi `qwen3:4b`, executado por meio do Ollama.

## Trade-offs: execução local vs. nuvem

| Critério | Execução local | Execução em nuvem |
|---|---|---|
| Custo | Sem custo por chamada ao provedor, considerando a infraestrutura local já disponível. | Pode envolver cobrança pelo uso do serviço. |
| Latência | Pode ser maior durante o carregamento inicial do modelo. | Depende do serviço e da conexão, podendo oferecer resposta mais rápida. |
| Privacidade | Os dados podem permanecer no ambiente local. | Os dados são enviados ao serviço remoto e exigem avaliação das condições de tratamento. |
| Qualidade | Depende da capacidade do modelo local. | Pode oferecer modelos de maior capacidade. |

## Limitações de privacidade

A execução local não torna a solução automaticamente 100% segura.

O texto bruto não deve ser registrado em logs sem necessidade. Além disso, o armazenamento do JSON gerado precisa ser protegido quando houver dados pessoais ou informações sensíveis.
