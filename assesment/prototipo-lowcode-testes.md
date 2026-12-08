# Exercício 7 — Prototipagem low-code orientada a testes

## Protótipo com Lovable e V0

Foi criada uma tela com os seguintes elementos:

- Código de rastreamento.
- Campo para foto.
- Campo para observação.

## Testes com TDD

Os testes foram escritos antes da implementação, considerando os cenários de:

1. Envio bem-sucedido.
2. Foto ausente.
3. Código inválido.
4. Envio duplicado.

### Resultados

| Ferramenta | Resultado | Observação |
|---|---:|---|
| Lovable | 8/10 | Implementou a regra real dos Correios. |
| V0 | 6/10 | Utilizou uma validação genérica de 6 a 30 caracteres. |

## Casos de borda identificados

Além dos testes iniciais, foram identificados dois pontos:

1. Ausência de `aria-live` para comunicar erros de forma acessível.
2. Ausência de máscara no campo de entrada do código.

## Classificação

O Lovable apresentou melhor resultado na implementação das regras de negócio, com nota 8/10. O V0 foi considerado mais adequado para UI/UX, apesar do resultado de 6/10 na avaliação realizada.
