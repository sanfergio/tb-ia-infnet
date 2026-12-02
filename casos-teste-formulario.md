# Exercício 1 — Formulário de abertura de ticket com TDD

## Especificação do formulário

Formulário público de abertura de ticket para o Nimbus Desk, com quatro campos:

- **Nome:** obrigatório, de 2 a 80 caracteres, apenas letras e espaços.
- **E-mail:** obrigatório, formato válido e domínio com pelo menos um ponto.
- **Categoria:** obrigatória, com seleção entre `cobrança`, `acesso`, `bug`, `sugestão` e `outro`.
- **Descrição:** obrigatória, de 20 a 2000 caracteres, sem HTML.

O botão **“Abrir ticket”** só deve ser habilitado quando os quatro campos passarem nas validações. As mensagens de erro devem ser apresentadas por campo, e não de forma genérica. O formulário é público e não exige login.

## Casos de teste escritos antes da geração (TDD)

| # | Caso | Entrada | Resultado esperado |
|---|---|---|---|
| T01 | Nome vazio | `nome=""` | Erro “nome obrigatório” no campo; formulário não envia |
| T02 | Nome muito curto | `nome="A"` | Erro “mínimo 2 caracteres” |
| T03 | Nome válido | `nome="João Silva"` | Campo válido |
| T04 | E-mail vazio | `email=""` | Erro “e-mail obrigatório” |
| T05 | E-mail sem `@` | `email="joao.silva"` | Erro “e-mail inválido” |
| T06 | E-mail sem domínio | `email="joao@"` | Erro “e-mail inválido” |
| T07 | E-mail válido | `email="joao@empresa.com"` | Campo válido |
| T08 | Categoria não selecionada | `categoria=""` | Erro “categoria obrigatória” |
| T09 | Categoria inexistente | `categoria="urgente"` | Erro “categoria inválida” |
| T10 | Descrição vazia | `descricao=""` | Erro “descrição obrigatória” |
| T11 | Descrição com 19 caracteres | `descricao="Curta demais"` (19) | Erro “mínimo 20 caracteres” |
| T12 | Descrição válida | `descricao="Não consigo acessar minha conta desde ontem."` | Campo válido |
| T13 | Descrição com HTML | `descricao="<script>alert(1)</script> descrição válida aqui"` | Erro ou sanitização; nunca executar script |

## Prompt TDD enviado

> Implemente o formulário HTML/CSS/JS com os quatro campos e as validações descritas. Para cada validação, inclua o estado de erro visível e o bloqueio de submit. Não use biblioteca externa.

## Execução dos testes contra o protótipo gerado

| # | Passou de primeira? | Observação |
|---|---|---|
| T01–T04 | Sim | Validações de obrigatoriedade e nome curto funcionaram |
| T05 | **Não** | O protótipo aceitava `joao.silva` como válido; o material atribui o comportamento à regex `/^\S+@\S+$/`. O prompt foi ajustado para exigir ponto no domínio e pelo menos dois caracteres após o ponto |
| T06 | **Não** | O mesmo ajuste de validação de e-mail foi aplicado |
| T07 | Sim | — |
| T08 | Sim | — |
| T09 | **Não** | O `<select>` não permitia valor inexistente; o teste foi adaptado para payload adulterado via JavaScript, exigindo validação no submit |
| T10 | Sim | — |
| T11 | **Não** | A IA usou `minlength=20` no HTML, mas não validou novamente via JavaScript no submit; o prompt foi ajustado para exigir validação no submit, não apenas no atributo HTML |
| T12 | Sim | — |
| T13 | **Não** | O protótipo renderizava HTML da descrição no preview; foi ajustado para usar `textContent` em vez de `innerHTML` |

## Resultado informado

O material registra que **7 de 13 casos passaram de primeira** e que 6 exigiram ajuste no prompt ou no protótipo. Os ajustes se concentraram em validação no submit — e não apenas em atributos HTML — e em segurança da saída renderizada.

**Nota de consistência do registro:** a tabela marca como aprovados T01–T04, T07, T08, T10 e T12, totalizando 8 casos, e como reprovados T05, T06, T09, T11 e T13, totalizando 5. Portanto, a contagem da tabela resulta em 8/13, enquanto o texto original informa 7/13. Também há duas inconsistências no exemplo: a regex `/^\S+@\S+$/` não aceita `joao.silva` sem `@`, e a entrada `Curta demais` não possui 19 caracteres. Esses pontos foram mantidos sinalizados para conferência com o protótipo e os registros de execução.

## Conclusão

O exercício demonstra a importância de escrever os testes antes da geração do código. A IA produziu uma primeira versão funcional, mas os casos de validação efetiva no submit e de renderização segura exigiram revisão. O teste não deve verificar apenas o comportamento visual: também precisa considerar tentativas de contornar as validações e conteúdo enviado pelo usuário.
