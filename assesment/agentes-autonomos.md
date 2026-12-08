# Exercício 12 — Agentes autônomos

## Agente utilizado — Aider

O Aider foi utilizado para criar um script de relatório semanal de forma autônoma. Apesar de conseguir produzir o script, foram necessárias três intervenções:

1. O agente não validou corretamente os dados vazios.
2. Extraiu a região de forma incorreta, identificando “Janeiro” em vez de “Rio de Janeiro”.
3. Inventou um status chamado `EXTRAVIADA`, que não fazia parte dos status definidos.

## Critério de delegação

A profundidade da revisão deve acompanhar o risco da tarefa:

- **Revisão leve:** tarefas mecânicas e verificáveis, como a geração de relatórios, desde que os resultados sejam conferidos.
- **Revisão aprofundada:** tarefas com impacto financeiro, como o cálculo de custos.

O fato de um agente conseguir executar uma tarefa sozinho não elimina a necessidade de validar as regras e os dados utilizados.
