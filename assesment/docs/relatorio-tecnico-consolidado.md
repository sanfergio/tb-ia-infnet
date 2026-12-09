# Relatório técnico consolidado — Rota Certa Tecnologia

## 1. Objetivo e abordagem

Este assessment apresenta uma base executável para uma plataforma de entregas
da empresa fictícia Rota Certa Tecnologia. O trabalho segue uma abordagem
spec-first: requisitos e critérios de aceite são escritos antes da
implementação e a IA é tratada como ferramenta de apoio, não como autoridade
sobre regras de negócio. A implementação usa Python, FastAPI, SQLAlchemy,
PostgreSQL, React com Tailwind, Docker e componentes demonstrativos de
automação com Ollama e RAG.

A entrega inclui API, protótipos de interface, scripts de IA, documentação,
testes e pipeline de CI. As decisões descritas refletem o escopo do assessment;
não afirmam que houve implantação comercial ou integração com uma conta Neon,
Lovable, Ollama hospedado ou provedor externo.

## 2. Regras de negócio e backend

O fluxo `POST /entregas` exige bearer token, comerciante cadastrado,
coordenadas válidas e data presente ou futura. Uma data passada resulta em
HTTP 400. O serviço calcula a distância por Haversine, verifica capacidade,
estima a janela, reserva o entregador mais próximo e calcula o custo segundo
as tarifas cadastradas. Sem entregadores disponíveis a API rejeita o pedido;
não cria uma previsão sem capacidade real.

O identificador de rastreamento usa uma sequência PostgreSQL consultada com
`nextval`, em vez de contador ou lock em memória, que não seria compartilhado
entre processos. A seleção de entregador usa lock de linha no PostgreSQL para
reduzir o risco de dupla reserva. O custo é consultado com `sqlalchemy.text`
e parâmetro nomeado. O serviço aplica a tarifa mínima e lança uma exceção para
plano inexistente. Uma `NamedTuple` imutável torna explícitos os campos da
tarifa.

A rota pública de rastreamento devolve somente código, status e estimativa.
Os endpoints operacionais exigem autenticação. O tratamento HTTP não inclui
stack trace nem valores do payload nas respostas. O token compartilhado do
assessment é somente demonstração e deve ser substituído por autenticação
completa, autorização por papel e rotação de credenciais em produção.

## 3. Interface e arquitetura de dados

O frontend inclui confirmação de entrega com código S10, foto e observação,
um painel administrativo responsivo em tons roxos e uma página de rastreamento
público. A validação do cliente melhora a experiência, mas o servidor deve
validar novamente qualquer arquivo e estado quando o fluxo de confirmação
for integrado. No protótipo, o callback de confirmação é simulado; não há
endpoint de upload implementado.

O Compose usa PostgreSQL local com relações e chaves estrangeiras. Neon é uma
opção de PostgreSQL gerenciado para uma implantação futura, mas nenhum
projeto externo é criado por esta entrega. Limitações de modelos de dados
observadas em protótipos low-code são atribuídas ao schema e ao processo de
migração adotados, não a uma impossibilidade inerente do Neon. O `create_all`
atende ao bootstrap do assessment; em produção, o schema deve evoluir por
migrações versionadas.

## 4. IA, privacidade e automação

O pipeline local sanitiza padrões comuns de endereço, telefone e e-mail antes
de uma requisição HTTP real ao Ollama, usando `qwen3:4b` por padrão. O JSON
retornado é reduzido a categorias, urgências e código S10 validado. Testes
simulam `requests.post`, portanto não exigem chave de API nem modelo baixado.
Execução local diminui transferência a terceiros, mas não garante privacidade
absoluta; logs, arquivos, host e padrões de sanitização ainda precisam ser
protegidos.

O RAG inicial é extrativo: indexa sentenças de arquivos `.txt`, busca por
palavras-chave e responde somente com trechos encontrados. Sem evidência
relevante, recusa. Isso reduz geração sem suporte, mas tem limitações com
sinônimos, flexões e ambiguidades. O agente semanal é determinístico: conta
somente estados permitidos e regiões da lista aprovada, rejeitando entradas
desconhecidas. Nenhum componente de IA autoriza reembolso, pagamento ou
transição de estado.

## 5. Segurança e revisão humana

Os riscos tratados incluem SQL Injection, enumeração/IDOR, vazamento de PII,
mensagens internas expostas, dupla reserva, status inventados e vieses
geográficos. Há consultas parametrizadas, schemas de saída reduzidos,
autenticação bearer demonstrativa, validação de entrada, minimização de PII e
conjunto fechado de estados. Rate limiting, identidade de produção,
varredura de imagem, gestão de segredo e trilha de auditoria permanecem
controles necessários na borda de produção.

Revisão humana aprofundada é obrigatória para valores, tarifa, reembolso,
autorização, dados pessoais e decisão com impacto sobre entregadores. Agentes
autônomos podem preparar relatórios limitados e verificáveis, mas não recebem
credenciais de produção nem aprovação para ações irreversíveis. Métricas
regionais devem ser interpretadas com atenção a diferenças de volume e
cobertura.

## 6. Execução e verificação

Na pasta `assesment/`, instalar `requirements-dev.txt` e executar `pytest` e
`flake8 src ai_engine tests`. O Compose sobe o backend, frontend, PostgreSQL,
AI Engine e Ollama; o modelo local precisa ser baixado separadamente no
volume do Ollama. A CI executa lint, testes, `pip-audit` e build da imagem
backend. O SQLite em memória cobre regras portáveis; a semântica de locks e
sequências precisa também de teste de integração com PostgreSQL antes de
produção.

## 7. Trade-offs e conclusão

LLMs aceleram tarefas repetitivas e ajudam a explorar requisitos, mas podem
omitir regras, inventar dependências ou produzir código inseguro. Low-code
acelera prototipagem visual, porém não substitui schema, autorização e
transações revisáveis. A execução local troca latência e capacidade de
hardware por menor dependência de chamadas remotas. O RAG por palavras-chave
é simples e auditável, mas menos flexível que recuperação semântica.

A decisão final é manter regras críticas em serviços determinísticos e
testados, usar IA apenas em tarefas delimitadas, minimizar dados pessoais e
exigir revisão humana proporcional ao risco. A base entregue é um ponto de
partida demonstrável; autenticação de produção, rate limiting, migrações,
integração real de confirmação de foto e testes de concorrência em PostgreSQL
são requisitos explícitos antes de uma implantação comercial.
