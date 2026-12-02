# Trabalho Prático — Nimbus Desk
## Uso crítico de IA na geração, revisão e refatoração de código

**Projeto de referência:** Nimbus Desk — sistema de gerenciamento de tickets de suporte  
**Base de contexto:** TP1 DR3

## Apresentação

Este trabalho reúne nove exercícios sobre o uso de inteligência artificial no desenvolvimento e na manutenção do Nimbus Desk. O foco não é apenas demonstrar que a IA consegue produzir código, mas avaliar criticamente a qualidade das soluções geradas, identificar riscos, definir critérios de revisão e aplicar práticas de desenvolvimento colaborativo.

Os exercícios abordam erros comuns em código gerado, revisão proporcional ao risco, curadoria de contexto, consequências da fragmentação de informações, pair programming, testes de borda, refatoração e trade-offs entre implementação assistida por IA e implementação manual.

## Organização dos exercícios

Os conteúdos foram separados por tema para facilitar a leitura, a manutenção e a consulta. Cada link abaixo aponta para o arquivo Markdown correspondente, localizado na mesma pasta deste documento.

| Exercício | Tema | Documento |
|---|---|---|
| 1 | Catálogo de erros do código gerado | [catalogo-erros.md](catalogo-erros.md) |
| 2 | Critério de revisão leve x revisão profunda | [criterio-revisao.md](criterio-revisao.md) |
| 3 | Pacote de contexto enxuto | [gestao-contexto.md](gestao-contexto.md) |
| 4 | Mesma alteração com contexto fragmentado | [analise-fragmentacao.md](analise-fragmentacao.md) |
| 5 | Pair programming para atribuição automática | [pair-programming.md](pair-programming.md) |
| 6 | Casos de teste da atribuição automática | [casos-de-teste.md](casos-de-teste.md) |
| 7 | Refatoração da notificação por e-mail | [avaliacao-refatoracao.md](avaliacao-refatoracao.md) |
| 8 | Pair programming para histórico de interações | [estrategia-refatoracao.md](estrategia-refatoracao.md) |
| 9 | Trade-offs entre código gerado por IA e manual | [trade-offs-ia-manual.md](trade-offs-ia-manual.md) |

## Como navegar

Recomenda-se seguir a sequência dos exercícios, pois alguns resultados são reutilizados nos seguintes. Em especial:

- Os problemas identificados no Exercício 1 fundamentam os critérios de revisão do Exercício 2.
- Os Exercícios 3 e 4 comparam o efeito de fornecer contexto curado ou fragmentado.
- Os Exercícios 5 e 6 apresentam a construção incremental de uma funcionalidade e a validação por testes.
- Os Exercícios 7 e 8 tratam de refatoração e evolução de funcionalidades existentes.
- O Exercício 9 consolida os aprendizados em uma comparação entre código gerado por IA e código escrito manualmente.

## Conclusão geral

A utilização de IA no desenvolvimento do Nimbus Desk pode acelerar tarefas repetitivas, sugerir estruturas e apoiar a criação de testes. Entretanto, a geração de código não substitui o entendimento do domínio, a análise das dependências nem a responsabilidade pela qualidade da implementação.

Os exemplos mostram que soluções aparentemente corretas podem falhar em concorrência, tratamento de exceções, isolamento entre clientes, fusos horários, transações e regras de negócio. Também demonstram que a qualidade do contexto fornecido influencia diretamente a aderência do código aos padrões existentes no projeto.

A abordagem mais adequada é utilizar a IA como ferramenta de apoio, mantendo a revisão humana proporcional ao risco. Código de baixo impacto e facilmente verificável pode receber revisão mais leve, enquanto operações financeiras, exclusões, segurança, concorrência e integridade dos dados exigem análise aprofundada e testes específicos.

**Síntese:** no Nimbus Desk, a IA pode acelerar a implementação do que já é padrão; decisões que alteram contratos, regras de negócio ou integridade do sistema precisam permanecer sob controle humano.

---

## Documentos do trabalho

- [Exercício 1 — Catálogo de erros](catalogo-erros.md)
- [Exercício 2 — Critério de revisão](criterio-revisao.md)
- [Exercício 3 — Gestão de contexto](gestao-contexto.md)
- [Exercício 4 — Análise da fragmentação](analise-fragmentacao.md)
- [Exercício 5 — Pair programming: atribuição](pair-programming.md)
- [Exercício 6 — Casos de teste](casos-de-teste.md)
- [Exercício 7 — Avaliação da refatoração](avaliacao-refatoracao.md)
- [Exercício 8 — Estratégia de refatoração do histórico](estrategia-refatoracao.md)
- [Exercício 9 — Trade-offs entre IA e implementação manual](trade-offs-ia-manual.md)
