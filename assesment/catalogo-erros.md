# Exercício 4 — Catalogando erros

## Erros identificados e correções

### Erro 1 — `gerar_codigo_rastreio`

A implementação utilizou `count + Lock` em memória para gerar códigos de rastreio. Em um cenário com chamadas concorrentes, duas execuções podem produzir o mesmo código, especialmente quando há múltiplos processos ou instâncias da aplicação.

**Correção:** utilizar `nextval` de uma sequência no banco de dados, garantindo a geração centralizada e única dos valores.

### Erro 2 — `calcular_custo` (Exercício 3)

A função não validava adequadamente quando o plano recebido era `None`.

**Correção:** verificar o valor antes de executar a consulta e lançar `ValueError` quando o plano for inválido.

### Erro 3 — `calcular_tempo_base` (Exercício 2)

A função utilizava uma base global mutável de endereços sem bloqueio. Isso poderia causar inconsistências e comprometer o determinismo do cálculo.

**Correção:** mover a base de endereços para o banco de dados, evitando depender de estado global mutável em memória.

## Classificação por nível de revisão

| Nível de revisão | Funcionalidades | Justificativa |
|---|---|---|
| Aprofundada | Cálculo do valor final | Tem impacto financeiro. |
| Aprofundada | Geração de código de rastreio | Afeta a integridade e a identificação das entregas. |
| Aprofundada | Cancelamento de entrega paga | Tem impacto financeiro e exige consistência. |
| Leve | Formatação de data | Afeta principalmente a apresentação visual e é simples de testar. |

A profundidade da revisão deve considerar o impacto de uma falha, e não apenas o tamanho ou a complexidade aparente do código.
