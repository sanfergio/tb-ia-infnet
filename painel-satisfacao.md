# Exercício 6 — Especificação e protótipo do painel de satisfação

## Especificação de produto

O painel de satisfação do Nimbus Desk apresenta, para o último mês, a nota média de avaliação dos tickets resolvidos, agrupada por agente de suporte.

**Entradas:** período correspondente ao mês anterior, tickets com status `resolvido` e avaliação registrada entre 1 e 5.

**Saída:** tabela com agente, total de tickets resolvidos, nota média e distribuição percentual por nota (1–5).

**Regras:**

- Tickets sem avaliação não entram no cálculo da média.
- Agentes sem tickets resolvidos aparecem com o estado “sem dados”.
- A ordenação padrão é por nota média decrescente.
- O painel é somente leitura e acessível a gestores autenticados.
- Os dados são atualizados diariamente.
- Valores simulados devem ser consistentes: a média deve ser calculada a partir das notas, não inventada.

## Protótipo gerado (Lovable, com dados simulados)

**Prompt enviado:**

> Crie um painel com tabela de agentes, total de tickets resolvidos, nota média e distribuição percentual por nota (1–5). Use dados simulados de 5 agentes, 60 tickets resolvidos no mês, notas entre 1 e 5. A média de cada agente deve ser a média aritmética das notas, não um valor aleatório. Ordenar por nota média decrescente. Sem login nesta versão.

## O que o protótipo atendeu integralmente

- Tabela com agente, total de tickets, nota média e distribuição por nota.
- Ordenação por nota média decrescente.
- Dados simulados de cinco agentes, com médias calculadas a partir das notas.
- Estado “sem dados” para agente sem tickets.

## O que exigiu ajuste manual

- **Cálculo da média:** a primeira versão gerou médias plausíveis, mas não calculadas a partir das notas. O prompt foi ajustado para exigir cálculo no backend com `AVG(nota)`, em vez de valor fixo no frontend.
- **Distribuição percentual:** a IA gerou números que não somavam 100%. O cálculo foi ajustado para normalizar a soma.
- **Filtro de período:** o protótipo ignorou o filtro de “último mês” e mostrou todos os tickets. O ajuste foi feito para filtrar por `resolvido_em` no intervalo correto.
- **Formato da data:** a IA utilizou `MM/DD/YYYY`; foi ajustado para `DD/MM/YYYY`.

## Conclusão

O protótipo atendeu à estrutura visual e à maior parte da especificação, mas falhou na consistência aritmética dos dados simulados e no filtro de período. Esses problemas mostram que uma interface visualmente convincente pode apresentar informações incorretas.

O mesmo padrão observado no TP1 se repete: a IA ajuda a construir a forma, mas o conteúdo precisa ser validado pelo desenvolvedor. Em painéis gerenciais, médias, percentuais e filtros temporais devem ser conferidos por cálculos e consultas reproduzíveis.
