# Exercício 6 — Refatoração e trade-offs

## Refatoração

A IA realizou uma refatoração que:

- Extraiu as validações para funções separadas.
- Criou uma `NamedTuple` para representar as tarifas.
- Removeu a duplicação no tratamento de erros.

Com essas mudanças, a legibilidade melhorou e as regras de negócio foram mantidas.

## Estratégia de refatoração

A refatoração deve ser acionada depois que os testes passarem e antes da abertura do *pull request* (PR). Código que lida com dinheiro deve receber prioridade e revisão mais rigorosa.

## Trade-offs

1. **Velocidade vs. revisão:** a IA acelera a implementação, mas o resultado ainda exige revisão humana.
2. **Padrão de treinamento vs. padrão do projeto:** a IA pode sugerir soluções genéricas que precisam ser adaptadas à arquitetura e às convenções existentes.
3. **Documentação implícita vs. explícita:** a IA nem sempre documenta decisões e regras importantes; por isso, a documentação deve ser solicitada e revisada.
4. **Descoberta de lacunas vs. risco de invenção:** a IA pode ajudar a identificar requisitos ausentes, mas também pode inventar regras que não foram aprovadas.

## Agente autônomo — Nível 3

Eu não delegaria a refatoração de código financeiro a um agente autônomo sem supervisão. O risco de uma regressão silenciosa no cálculo de custos é alto.

Manteria a supervisão humana sobre o *diff* (as alterações propostas) e sobre os testes antes de aceitar a mudança.
