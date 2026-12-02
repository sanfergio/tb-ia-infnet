# Exercício 2 — Critério de revisão leve x revisão profunda

## Classificação das cinco tarefas

### a. Formatação de data para exibição

**Revisão leve.** O risco costuma ser baixo; um erro de formato é geralmente cosmético e facilmente detectável. A complexidade da regra também tende a ser baixa.

Entretanto, se a data for exibida em contexto contratual, como fatura ou SLA, o risco aumenta: formato, fuso e interpretação podem ter implicações legais ou operacionais.

### b. Cálculo do valor a ser cobrado no fim do mês

**Revisão humana aprofundada.** Envolve dinheiro, impostos, arredondamento e regras de negócio acumuladas. Um erro de centavos pode gerar reclamações; um erro de fórmula pode causar problemas fiscais.

A complexidade da regra e o custo do erro são altos. É necessário validar fórmulas, limites, arredondamentos, cenários de exceção e resultados com exemplos independentes.

### c. Geração de identificador único para novo ticket

**Revisão humana aprofundada** se for uma implementação customizada, como um contador global em memória. **Revisão leve, acompanhada de testes adequados**, se a solução delegar a geração a uma primitiva confiável, como UUID ou sequência do banco.

O critério não é simplesmente “é um ID”, mas o mecanismo escolhido, o escopo da unicidade e a necessidade de funcionar entre processos e instâncias.

### d. Exclusão definitiva de ticket e anexos

**Revisão humana aprofundada.** A exclusão pode ser irreversível e envolve LGPD, direito ao esquecimento, integridade referencial e risco de apagar dados do cliente errado.

É preciso revisar autorização, escopo da exclusão, dependências, retenção legal, backups e política de recuperação.

### e. Tradução de mensagem de erro para outro idioma

**Revisão leve**, desde que exista glossário e revisão humana de idioma. O risco técnico costuma ser baixo, mas uma tradução ruim pode confundir o usuário. A validação de conteúdo e terminologia é suficiente na maioria dos casos.

## Critério geral aplicável a novas tarefas

O nível de revisão deve ser proporcional ao risco, considerando:

**Risco de revisão = (impacto × irreversibilidade × complexidade) ÷ verificabilidade automática**

Essa expressão é um guia qualitativo, não uma fórmula matemática com escala universal. Na prática, devem ser avaliados:

1. **Impacto:** a saída afeta dinheiro, dados de cliente, segurança, contratos ou obrigações legais? Se sim, a revisão deve ser aprofundada.
2. **Irreversibilidade:** se o código errar em produção, é possível desfazer sem perda? Rollback de uma tela é diferente de exclusão definitiva, cobrança ou envio de comunicação.
3. **Verificabilidade automática:** existem testes automatizados capazes de detectar o erro com confiança? Testes fortes reduzem o risco, mas não substituem a revisão de regras críticas.
4. **Complexidade da regra:** há múltiplas condições, exceções ou dependência de contexto acumulado? Quanto maior a complexidade, maior a necessidade de revisão.

## Aplicação prática

| Tarefa | Revisão recomendada | Motivo |
|---|---|---|
| Endpoint de listagem paginada com filtro simples | Leve + testes | Regra simples e facilmente verificável |
| Cálculo de reembolso parcial | Profunda | Dinheiro, arredondamento e regras de negócio |
| Migração de schema | Profunda | Impacto sobre dados e compatibilidade |
| Template de e-mail | Leve | Conteúdo verificável, desde que regras de destinatário estejam cobertas |
| Exclusão de ticket e anexos | Profunda | Operação destrutiva e risco de autorização |

## Conclusão

A revisão não deve ser definida apenas pelo tamanho do código ou pela dificuldade aparente da tarefa. O fator determinante é o impacto de uma falha. Quanto maior o dano potencial e menor a capacidade de detectá-lo automaticamente, maior deve ser a participação humana na validação.
