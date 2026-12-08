# Exercício 1 — Fundamentos e especificação da solicitação de entrega

## Tokens, janela de contexto e geração

Um LLM não processa necessariamente uma frase como um conjunto de palavras inteiras. O texto é dividido em fragmentos chamados *tokens*.

A frase “Endpoint POST /entregas cria uma nova solicitação de entrega vinculada a um comerciante” pode ser representada, de forma ilustrativa, pelos seguintes tokens:

```text
Endpoint, POST, /entregas, cria, uma, nova, solicitação, de, entrega,
vinculada, a, um, comerciante
```

A **janela de contexto** é a quantidade máxima de conteúdo que o modelo consegue considerar durante uma interação, incluindo o prompt e o conteúdo usado para gerar a resposta. A geração é **autorregressiva**: o modelo prevê o próximo token com base nos tokens anteriores.

## Crítica à explicação da IA

A IA simplificou o processo ao afirmar que “traduz regras em código de forma determinística”. Na prática, a geração de texto por um LLM é probabilística.

O ponto mais crítico omitido foi o limite da janela de contexto. Se a especificação for muito longa, parte das informações pode deixar de ser considerada. Além disso, quando há ambiguidades, o modelo pode preenchê-las com padrões aprendidos durante o treinamento, e não necessariamente com as regras de negócio da empresa. Isso pode gerar falhas silenciosas no código.

## Filosofia Spec-First e especificação do endpoint

Especificar antes de codificar significa definir primeiro o que deve ser feito e, depois, como isso será implementado. Essa abordagem reduz o espaço para a IA inventar regras ou tomar decisões sem autorização.

### Especificação do `POST /entregas`

- O endpoint deve receber os dados de origem, destino e a janela de horário desejada.
- O comerciante deve estar autenticado.
- O sistema deve validar se a data informada não está no passado.
- Caso a data esteja no passado, o endpoint deve retornar HTTP 400.
- Com os dados válidos, o sistema deve criar a solicitação com status `PENDENTE`.
- A resposta de sucesso deve retornar o ID único gerado e o status HTTP 201.

## Vibe Coding vs. Spec-First

Ao solicitar apenas “criar um endpoint de entrega”, a IA gerou um código em Spring Boot, embora o projeto utilize Python. O código também não validava a data, não exigia autenticação e retornava apenas um JSON vazio.

A versão orientada por especificação contemplou validação, autenticação e tratamento de erros.

**Conclusão:** Vibe coding pode ser aceitável para scripts descartáveis ou testes de ideias (*spikes*), mas não deve ser utilizado sem controle em fluxos de produção.
