# Pair programming e estratégia de testes

## Quatro rodadas de desenvolvimento

**Rodada 1 — Contratos e entidades.** A dupla definiu os modelos de
comerciante, plano, entregador e entrega, as chaves estrangeiras e os schemas
de entrada/saída. A decisão de não devolver endereços na consulta pública foi
registrada antes de implementar o endpoint.

**Rodada 2 — Geografia e capacidade.** Foi implementada a fórmula Haversine e
foram identificados os limites: coordenadas inválidas são rejeitadas na
fronteira HTTP; distância negativa não é válida; uma frota vazia não pode
produzir uma janela fictícia.

**Rodada 3 — Reserva e concorrência.** O serviço passou a selecionar o
entregador mais próximo entre os disponíveis. No PostgreSQL a seleção usa
lock de linha com `skip_locked`, e a alteração de disponibilidade permanece
na transação da criação da entrega. A revisão deve considerar rollback em caso
de falha posterior no cálculo ou persistência.

**Rodada 4 — Integração e API.** O endpoint exige bearer token, traduz erros de
domínio para respostas HTTP controladas, valida data futura e mantém uma
resposta pública reduzida. Os testes usam SQLite em memória para regras
portáveis e um dublê de sessão para confirmar a chamada à sequência PostgreSQL.

## Matriz de entregadores

| Cenário | Preparação | Resultado esperado |
|---|---|---|
| Zero entregadores | Nenhum disponível | Erro explícito; não cria entrega. |
| Um entregador | Um candidato disponível | Reserva esse entregador. |
| N entregadores | Candidatos com distâncias distintas | Reserva o mais próximo. |
| Empate de distância | Dois candidatos equivalentes | Reserva um dos mais próximos; nenhum é reservado duas vezes na mesma transação. |
| Dois pedidos concorrentes | Workers diferentes | Locks do banco evitam reservar a mesma linha simultaneamente. |

O teste unitário cobre zero capacidade, prioridade, seleção do mais próximo e
a construção da consulta de sequência. O teste de concorrência real deve ser
executado contra PostgreSQL em uma etapa de integração antes de produção; o
SQLite não reproduz fielmente `FOR UPDATE SKIP LOCKED`.

## Princípio de colaboração

Em cada rodada, uma pessoa implementa e a outra revisa o diff e os testes. A
IA pode sugerir uma alteração, mas não aprova a própria mudança. O contexto
fornecido ao assistente inclui os modelos, o serviço relacionado e os
critérios de aceite; credenciais e dados reais de clientes ficam fora do
prompt.
