# Exercício 14 — Arquitetura GenAI unificada

## Tendência de engenharia

A Rota Certa adotou uma abordagem de engenharia *AI-native* orientada a especificações. A IA é utilizada para apoiar a geração de código, enquanto as regras de negócio continuam sendo utilizadas como referência para validar os resultados.

## Arquitetura proposta

O fluxo arquitetural é organizado em três camadas:

```text
API Gateway (autenticação e rate limiting)
        ↓
AI Engine (Ollama, Aider e RAG)
        ↓
Data Layer (Neon e Vector DB)
```

- **API Gateway:** concentra autenticação e controle de frequência das requisições (*rate limiting*).
- **AI Engine:** reúne os componentes de IA, incluindo Ollama, Aider e o assistente RAG.
- **Data Layer:** mantém os dados de aplicação no Neon e os dados vetoriais no Vector Database.

## Deploy com Docker

O deploy deve incluir *health checks* para verificar a disponibilidade dos serviços.

A moderação de conteúdo deve bloquear dados sensíveis (PII) e linguagem tóxica no canal público.
