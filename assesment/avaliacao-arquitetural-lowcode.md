# Exercício 8 — Avaliação arquitetural

## Especificação do painel

O produto proposto é um painel administrativo interno. A tela deve:

1. Exibir cartões de resumo com a quantidade de entregas concluídas.
2. Exibir cartões de resumo com a quantidade de entregas canceladas.
3. Apresentar uma tabela de entregas.
4. Permitir ordenar a tabela por entregador.
5. Considerar os dados da última semana.
6. Utilizar a paleta de cores da marca.

## Avaliação arquitetural

A principal vantagem da abordagem low-code é a rapidez de desenvolvimento.

Entretanto, foram observadas limitações:

- O Lovable Cloud não oferece controle fino sobre índices e transações.
- A integração com FastAPI é possível, mas não apresenta, por si só, uma camada de abstração claramente definida.
- A auditoria do código pode ser feita por meio da exportação para o GitHub.

## Comparação e critérios de escolha

A abordagem low-code pode atender bem à construção de interfaces, mas não é a melhor escolha para centralizar regras de negócio complexas.

Para decidir se uma solução pode ir para produção, devem ser avaliados:

1. **Complexidade da regra:** quanto mais complexa a regra, maior a necessidade de controle no backend.
2. **Necessidade de compliance:** requisitos de auditoria e conformidade podem exigir maior controle sobre a implementação.
3. **Frequência de mudança:** regras que mudam frequentemente precisam de uma estrutura que facilite manutenção e testes.

Para telas públicas e cálculos financeiros, a recomendação é utilizar FastAPI para manter as regras críticas no backend.
