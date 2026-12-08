# Exercício 5 — Contexto, pair programming e testes

## Contexto reduzido

Para fornecer contexto suficiente à IA sem incluir partes desnecessárias do projeto, foram selecionados:

- O modelo `Entrega`.
- O modelo `Entregador`.
- A função `_haversine_km`.
- A rota do endpoint relacionado à atribuição.

As rotas de autenticação e os relatórios foram descartados por não serem necessários para a tarefa específica.

## Contexto fragmentado

No segundo cenário, foi fornecida apenas a função de atribuição, de forma isolada. A IA inventou um geocodificador que não existe no projeto e assumiu que a persistência dos dados era feita em memória.

A qualidade do resultado piorou em três pontos:

1. Nomes inconsistentes com os utilizados no projeto.
2. Reimplementação de funcionalidades que já poderiam existir.
3. Suposições incorretas sobre serviços e persistência.

## Pair programming em quatro rodadas

O desenvolvimento foi dividido em quatro etapas:

1. Definição do modelo.
2. Implementação da função Haversine.
3. Implementação da função de atribuição.
4. Integração da função com o endpoint.

A divisão permitiu revisar cada parte antes de avançar para a próxima.

## Testes

Foram considerados os seguintes cenários:

| Cenário | Resultado esperado |
|---|---|
| Mais de um entregador disponível | Selecionar o entregador mais próximo. |
| Apenas um entregador disponível | Selecionar esse entregador. |
| Nenhum entregador disponível | Retornar `null` ou erro HTTP 422. |

Os testes descritos para esses cenários passaram com sucesso.
