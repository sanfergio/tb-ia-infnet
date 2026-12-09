# Segurança, ética e revisão humana

## Superfícies de risco

A auditoria considera a API autenticada, o rastreamento público, o painel
administrativo, os dados pessoais processados pelo LLM, a base RAG e a
dependência de banco. Os principais controles implementados são consultas SQL
parametrizadas, autenticação bearer para rotas internas, schema de saída
pública com campos mínimos, validação de estados e respostas genéricas para
falhas internas. O pipeline local redige padrões comuns de PII antes de
chamar Ollama.

Esses controles não equivalem a uma auditoria de produção. O bearer token de
demonstração é estático e compartilhado; não existe rate limiting embutido,
gestão de identidade de usuários, rotação de chaves, trilha de auditoria
imutável ou varredura de imagem de container nesta versão. A implantação deve
adicionar esses controles no gateway e na plataforma operacional. O segredo
de demonstração nunca deve ser usado em produção.

## Riscos éticos

Uma regra de atribuição baseada apenas em proximidade pode favorecer regiões
com maior densidade de entregadores e aumentar tempo de espera em áreas
distantes. Métricas precisam ser segmentadas por região, sem usar
características protegidas como proxy para qualidade de serviço. A regra
premium também deve ser avaliada para que não retire capacidade de pedidos
urgentes ou gere promessas incompatíveis com a operação.

Modelos podem classificar relatos de forma incorreta, refletir vieses de
linguagem ou tratar expressões regionais como maior urgência. Uma classificação
de IA não decide compensação, sanção a entregador ou cancelamento. Usuários
afetados devem ter canal de contestação e uma pessoa treinada deve revisar
decisões com consequência material.

## Política de revisão

| Categoria | Revisão | Controles mínimos |
|---|---|---|
| Valores, tarifas e reembolsos | Dupla e aprofundada | Casos-limite, reconciliação e aprovação humana. |
| PII e acesso | Segurança/privacidade | Minimização, autorização, retenção e teste de vazamento. |
| Decisões automatizadas | Produto e operações | Explicabilidade, monitoramento de viés e contestação. |
| UI e conteúdo informativo | Revisão funcional/acessibilidade | Estados de erro, teclado, leitores de tela e clareza. |

O responsável aprova o diff, os testes e o rollout. Segredos, dados de
produção e conteúdo de clientes não devem ser incluídos em prompts públicos,
logs de CI ou exemplos de teste.
