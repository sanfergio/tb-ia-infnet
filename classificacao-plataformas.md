# Exercício 3 — Comparação entre duas plataformas

## Plataformas escolhidas

A comparação utiliza:

- **Vercel v0:** primeira plataforma, com foco em geração de interfaces e aplicações baseadas em React/Next.js.
- **Lovable:** segunda plataforma, com foco em desenvolvimento full-stack e backend integrado.

A premissa do exercício é que ambas geram código real, e não apenas mockups.

## Execução dos mesmos 15 casos (T01–T15)

| Plataforma | Casos que passaram de primeira | Casos que exigiram ajuste | Total |
|---|---:|---:|---:|
| **Vercel v0** | 7/15 | 8/15 | 15 |
| **Lovable** | 10/15 | 5/15 | 15 |

## Justificativa com números concretos

- **Vercel v0:** gerou um componente React visualmente mais polido, mas concentrou as validações no frontend, com atributos HTML como `required` e `minlength`, sem garantir validação no submit. O material relata falhas em T05, T06, T09, T11 e T13; T14 e T15 também exigiram ajuste. A avaliação é que o v0 é forte na interface, mas a lógica de validação ainda precisa ser completada pelo desenvolvedor.
- **Lovable:** gerou o formulário com backend integrado ao Supabase, permitindo testar T09 (categoria inexistente) e T15 (limite superior) contra a persistência real, e não apenas no frontend. A validação foi gerada em duas camadas (frontend e edge function). Ainda assim, a lógica de e-mail foi considerada frouxa (T05/T06 falharam), e o Lovable tende a sugerir um esquema de banco que pode não corresponder ao domínio do Nimbus Desk.

## Classificação

1. **Lovable — melhor para o protótipo full-stack deste exercício.** Entrega formulário e persistência testável, permitindo validar o fluxo de ponta a ponta. Entretanto, o esquema de dados sugerido precisa ser revisto.
2. **Vercel v0 — melhor para validar a interface e a experiência do formulário.** É insuficiente, isoladamente, para testar validações que dependem do backend.

## Ressalva metodológica

Os números são apresentados como resultados da execução registrada no material. Para uma entrega oficial baseada em evidências, os mesmos casos devem ser executados nas duas contas reais, com os resultados documentados por capturas de tela ou registros equivalentes.

**Nota de consistência do registro:** a tabela informa que o Vercel v0 teve 7 casos aprovados e 8 que exigiram ajuste. A descrição enumera sete casos específicos que falharam (T05, T06, T09, T11, T13, T14 e T15), sem identificar o oitavo. O resultado de 7/15 foi mantido conforme informado, mas o oitavo caso precisa ser conferido nos registros da execução.
