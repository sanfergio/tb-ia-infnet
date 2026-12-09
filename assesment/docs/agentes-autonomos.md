# Agentes autônomos e pontos de intervenção humana

## Tarefa delegada

O agente demonstrativo lê registros estruturados e gera uma contagem semanal
por região. A implementação não chama um serviço externo nem executa
alterações no banco. Cada região deve aparecer explicitamente no endereço e
pertencer à lista permitida fornecida; cada estado deve pertencer ao conjunto
oficial. Linhas inválidas são rejeitadas e contadas, sem expor o endereço no
relatório.

Essa abordagem corrige três riscos comuns de agentes: falhar em dados vazios,
extrair um fragmento de região como “Janeiro” em vez de “Rio de Janeiro” e
inventar um estado plausível que não existe no domínio. O agente só resume
evidência validada. A entrada JSON precisa ser obtida de fonte autorizada e
validada antes de uso operacional.

## Intervenção humana

Uma pessoa responsável deve confirmar o período e a origem do conjunto,
revisar regiões desconhecidas, investigar registros rejeitados e aprovar a
distribuição do relatório. O agente não pode editar status, completar
informação ausente, notificar clientes ou movimentar entregas. Caso o
relatório influencie distribuição de recursos entre regiões, a equipe deve
avaliar se as contagens refletem diferenças de volume e cobertura da frota.

## Critério de delegação

Delegar tarefas mecânicas, delimitadas, reversíveis e verificáveis, com
entradas/saídas tipadas e conjunto fechado de estados. Exigir revisão humana
aprofundada em finanças, dados pessoais, autorização, decisões de impacto,
mudança de estado e ações irreversíveis. Agentes com autonomia para editar e
executar comandos não recebem credenciais de produção; a revisão do diff e a
aprovação de implantação são sempre feitas por uma pessoa autorizada.
