# Exercício 2 — Da especificação de análise à decomposição

## Especificação de análise

O problema consiste em calcular o tempo estimado de uma entrega.

**Atores envolvidos:**

- **Comerciante:** solicita e consulta a estimativa de entrega.
- **Entregador:** representa a disponibilidade operacional na região.

A janela de entrega depende da distância entre origem e destino, da quantidade de entregadores disponíveis na região e do plano do comerciante. Comerciantes com plano premium têm prioridade na fila.

## Especificação estruturada

### Objetivo

Calcular a janela estimada de entrega, expressa em horas.

### Entradas

- Endereço de origem.
- Endereço de destino.
- Plano do comerciante.

### Saídas

A janela estimada de entrega, por exemplo: `2 a 4 horas`.

### Regras de negócio

1. Calcular a distância entre origem e destino.
2. Verificar a disponibilidade de entregadores na região.
3. Aplicar prioridade aos comerciantes com plano premium.
4. Caso não exista entregador disponível, retornar um erro explícito em vez de produzir uma estimativa sem fundamento.

### Critérios de aceite

- O cálculo deve considerar a prioridade do plano premium.
- A ausência de entregadores deve resultar em erro explícito.
- A resposta deve apresentar uma janela estimada de entrega quando houver condições para calculá-la.

## Prompting estruturado

Foi solicitado à IA:

> Decomponha a especificação acima em quatro tarefas: 1. Cálculo de distância (Haversine); 2. Consulta de entregadores disponíveis; 3. Regra de prioridade premium; 4. Endpoint de exposição.

## Implementação e comparação

A versão estruturada tratou o cenário sem entregadores retornando erro HTTP 422. Já a versão informal (*vibe coding*) devolveu uma janela de entrega mesmo com zero entregadores disponíveis e inventou uma regra de plano chamada `EXPRESS`.

**Conclusão:** A abordagem estruturada é superior neste cenário porque respeita as regras de negócio descritas e os planos efetivamente definidos para o sistema.
