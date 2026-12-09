# Assessment — Rota Certa Tecnologia

Projeto demonstrativo spec-first com API FastAPI, PostgreSQL, protótipos React
com Tailwind e serviços de automação local.

## Pré-requisitos

- Python 3.12+
- Docker com Docker Compose
- Node.js 22+ para compilar o frontend localmente
- Ollama e espaço para o modelo `qwen3:4b` se for testar classificação local

## Executar testes e lint

No PowerShell, na pasta `assesment`:

```powershell
python -m pip install -r requirements-dev.txt
python -m pytest
python -m flake8 src ai_engine tests
```

Os testes usam SQLite em memória e simulação HTTP do Ollama. Não exigem API
key nem acesso externo a modelo. Os testes de concorrência da sequência e
locks devem ser complementados com uma instância PostgreSQL.

## Subir os serviços

```powershell
docker compose -f infra/docker-compose.yml up --build
```

- Frontend: `http://localhost:3000`
- API e OpenAPI: `http://localhost:8000/docs`
- AI Engine: `http://localhost:8100/docs`

Para classificar texto, o serviço Ollama precisa do modelo. Em outro terminal:

```powershell
docker compose -f infra/docker-compose.yml exec ollama ollama pull qwen3:4b
```

O backend cria as tabelas e a sequência ao iniciar. Para criar dados de
demonstração, cadastre planos, comerciantes e entregadores no PostgreSQL antes
de enviar `POST /entregas`. O token local padrão é
`local-assessment-token`; altere `API_ACCESS_TOKEN` e `POSTGRES_PASSWORD` antes
de qualquer exposição fora da máquina de desenvolvimento. Não use esses
valores em produção.

## Estrutura

- `src/`: contratos HTTP, modelos, banco e serviços de domínio.
- `ai_engine/`: classificação Ollama, RAG extrativo, agente de relatório e API
  interna.
- `frontend/`: protótipos React responsivos.
- `infra/`: imagens Docker e Compose.
- `docs/`: especificações, auditorias e relatório consolidado.
- `tests/`: testes de regras de negócio, privacidade, RAG e agente.

O frontend de confirmação usa callback demonstrativo e não faz upload real da
foto. O rastreamento público é funcional contra a API e expõe apenas status e
estimativa. Consulte [o relatório técnico](docs/relatorio-tecnico-consolidado.md)
para limites e decisões de produção.
