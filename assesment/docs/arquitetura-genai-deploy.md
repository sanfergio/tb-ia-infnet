# Arquitetura GenAI unificada e implantação

## Componentes e fluxo

```text
Navegador React
    | HTTP público ou bearer autenticado
    v
FastAPI (contratos, autenticação, regras de domínio)
    | SQL parametrizado
    v
PostgreSQL (entregas, planos, frota e sequência)

FastAPI interno / AI Engine (classificação, RAG extrativo, relatório)
    | chamada HTTP local após remoção de PII
    v
Ollama + qwen3:4b
```

O gateway de produção deve aplicar TLS, autenticação, autorização por papel,
rate limiting, limites de payload e logging com minimização antes de entregar
tráfego ao backend. O AI Engine é um serviço separado no Compose; sua API não
deve ser publicada diretamente na internet. A aplicação de IA acessa Ollama
na rede privada do Compose. O RAG lê documentos `.txt` versionados e não
consulta conteúdo externo.

## Moderação e dados

Antes do modelo, remover telefone, e-mail e trechos de endereço reconhecidos
por padrões; não registrar o texto bruto. A classificação aceita um conjunto
fechado de categorias e urgências e retorna somente código de rastreamento
validado quando existente. Isso é uma camada de minimização, não uma garantia
de que toda PII será reconhecida. Para dados que exijam proteção mais forte,
usar detecção adicional, consentimento e avaliação de privacidade.

Respostas geradas devem ser verificadas contra schemas e políticas. O RAG
extrativo só retorna evidência documental; se evoluir para geração livre,
deve exigir referências e recusar quando a recuperação for insuficiente. Não
permitir que texto de usuário altere instruções de sistema ou execute ações.

## Deploy e operação

`infra/docker-compose.yml` executa PostgreSQL, backend, frontend, AI Engine e
Ollama em serviços separados. O modelo `qwen3:4b` precisa ser baixado uma vez
no volume de Ollama com `docker compose -f infra/docker-compose.yml exec
ollama ollama pull qwen3:4b`. O primeiro download é significativo e a primeira
inferência pode levar mais tempo. Em produção, usar imagens verificadas,
segredos do orquestrador, rede privada, limites de CPU/memória, backups,
atualizações e migrações controladas.

O exemplo não cria um API Gateway nem um Vector Database: ambos permanecem
responsabilidades da arquitetura de produção caso sejam necessários. A base
RAG atual é local e baseada em texto e palavras-chave, adequada ao escopo
demonstrativo.
