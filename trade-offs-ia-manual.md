# Exercício 9 — Trade-offs entre código gerado por IA e manual

## Evidências reunidas dos exercícios anteriores

- **Erros catalogados:** condição de corrida, tratamento de exceção ausente e suposição incorreta sobre ambiente (Exercício 1); N+1 e desempate mal definido (Exercício 5); uso de `datetime.min` sem timezone (Exercícios 5 e 6).
- **Casos que exigiram revisão humana:** concorrência, validação, transações, histórico e idempotência.
- **Resultado das refatorações:** a refatoração do e-mail melhorou legibilidade e reduziu duplicação, mas a IA sugeriu uma mudança que poderia causar regressão — substituir uma lista ordenada por um `set` — e a revisão rejeitou a alteração.

## Quatro trade-offs concretos

### 1. Velocidade de entrega x tempo de revisão

A IA gera boilerplate, como CRUD, DTOs, mapeamentos e testes de caminho feliz, em poucos minutos. A revisão crítica, porém, exige tempo proporcional ao risco. No Exercício 5, a geração incremental foi rápida, mas a análise da concorrência exigiu discussão e ajustes.

**Saldo:** a IA acelera a parte repetitiva; a revisão continua sendo uma etapa indispensável. O ganho de velocidade só se concretiza quando o time possui um processo de validação.

### 2. Consistência com o restante do projeto x originalidade da solução

Com contexto enxuto e coerente (Exercício 3), a IA teve condições de seguir os padrões existentes. Com contexto fragmentado (Exercício 4), inventou nomes, reimplementou funcionalidades existentes e ignorou autenticação e escopo de cliente.

**Saldo:** a consistência depende da qualidade do contexto fornecido. O código manual pode aproveitar melhor o conhecimento tácito do autor, mas tende a exigir mais tempo de implementação.

### 3. Necessidade de revisão x confiança aparente

O código gerado pode compilar, executar no caminho feliz e parecer pronto. Foi o caso do contador e do endpoint sem validação. A confiança aparente é um risco porque pode desencorajar a revisão.

**Saldo:** o código gerado precisa ser tratado como uma proposta, não como uma implementação automaticamente confiável. A revisão deve conferir requisitos, contratos, segurança e casos de borda.

### 4. Cobertura de casos de borda x cobertura de caminho feliz

A IA pode cobrir bem o fluxo principal e os casos óbvios, mas frequentemente deixa pressupostos não verificados em concorrência, falhas de infraestrutura, fuso horário, estado inicial e regras acumuladas. No Exercício 6, três casos falharam inicialmente, todos relacionados a situações de borda.

**Saldo:** para regras complexas e casos de borda, a combinação de conhecimento do domínio, testes e revisão por pares é essencial. Para caminho feliz e boilerplate, a IA costuma oferecer maior velocidade.

## Recomendação justificada

### Priorizar geração por IA quando

- A tarefa é repetitiva e segue um padrão existente, como CRUD, DTOs, mapeamento e testes de caminho feliz.
- O contexto fornecido é enxuto, atualizado e coerente.
- A saída pode ser verificada por testes automatizados fortes.
- O custo de um erro é baixo e reversível, como em ajustes de apresentação ou listagens simples.

Nesses casos, a geração assistida pode ser acompanhada de revisão leve e testes adequados.

### Priorizar escrita manual ou revisão profunda obrigatória quando

- A regra envolve dinheiro, exclusão, segurança, concorrência, contratos ou LGPD.
- O código toca múltiplos módulos ou altera fronteiras importantes.
- A verificação automática é insuficiente para cobrir o comportamento.
- O custo do erro é alto ou irreversível.

Nesses casos, a IA ainda pode produzir um rascunho ou ajudar a explorar alternativas, mas a decisão técnica e a validação final devem ser humanas.

## Regra prática para o Nimbus Desk

A IA é uma boa primeira opção para implementar “o que já é padrão”; o humano deve liderar aquilo que “muda o contrato”. A revisão crítica transforma a saída gerada em uma contribuição confiável para o projeto — não apenas a qualidade do prompt.

## Conclusão

A comparação não aponta para substituir desenvolvimento manual por IA, nem para rejeitar a ferramenta. O melhor resultado vem de dividir responsabilidades: a IA acelera tarefas repetitivas e oferece alternativas; o desenvolvedor fornece contexto, valida requisitos, identifica riscos e assume a responsabilidade pela solução integrada ao Nimbus Desk.
