# CI/CD, DevSecOps e métricas

## Pipeline automatizado

O workflow executa em pull requests e pushes que alteram o assessment. A
sequência é: configurar Python 3.12; instalar dependências de desenvolvimento;
rodar Flake8 sobre backend, IA e testes; executar pytest; auditar dependências
de produção com `pip-audit`; e construir a imagem Docker do backend. Qualquer
etapa com erro bloqueia o job. A análise estática de estilo não substitui
revisão de segurança e a auditoria de pacotes não detecta falhas de lógica.

A construção da imagem valida o Dockerfile e a instalação de dependências,
mas não equivale a teste de integração com PostgreSQL, Ollama ou navegador.
Uma evolução da pipeline deve compilar o frontend, validar o Compose,
executar testes de integração contra Postgres efêmero, analisar imagens e
segredos e publicar somente após aprovação. O deploy não é executado
automaticamente por este workflow de assessment.

## DevSecOps

Dependências são listadas em arquivos separados para API e serviço de IA.
`pip-audit` verifica avisos conhecidos nos pacotes Python; correções devem ser
revisadas e fixadas por versão. Segredos de produção são injetados pelo
ambiente seguro do pipeline e não devem ser armazenados no repositório. As
imagens devem ser atualizadas regularmente e executadas sem privilégios
desnecessários.

## Métricas operacionais e de qualidade

1. **Taxa de falha/recusa do RAG:** perguntas respondíveis recusadas e
   perguntas fora de escopo aceitas, avaliadas em conjunto de testes
   versionado. A métrica separa cobertura de segurança de forma a evitar
   otimizar apenas a taxa de respostas.
2. **Taxa de vazamento de PII na classificação:** casos de teste em que
   telefone, e-mail ou endereço de entrada aparecem no prompt enviado ou na
   resposta. A meta de produção deve ser zero nos testes definidos, com
   limitações da detecção documentadas.
3. **Taxa de falha do fluxo de entrega:** criações rejeitadas por falta de
   capacidade, falhas técnicas e rollback, segmentadas por região e período.
   Essa métrica ajuda a detectar problemas operacionais sem tratar pedidos
   rejeitados como entregas concluídas.

Também acompanhar duração do pipeline, tempo de recuperação de vulnerabilidade
e erros de produção. As métricas devem evitar conteúdo pessoal, ter definição
reprodutível e orientar ação, não apenas gerar um painel.
