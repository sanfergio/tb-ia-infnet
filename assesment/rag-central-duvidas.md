# Exercício 11 — Assistente RAG

## Documentos utilizados

Foram criados quatro documentos para formar a base de conhecimento do assistente:

1. Cancelamento.
2. Tarifa.
3. Repasse.
4. Reembolso.

## Testes

Foram realizadas cinco perguntas. Os resultados foram:

- Três respostas corretas.
- Uma falha: o assistente não relacionou o termo “dinheiro” ao conteúdo sobre “repasse”, pois a busca utilizada era baseada em palavras-chave.
- Uma pergunta fora do escopo, que foi bloqueada corretamente.

## DSL — Domain Specific Language

A DSL (*Domain Specific Language*) restringe o modelo ao vocabulário e aos conceitos do domínio da aplicação. Em conjunto com a recuperação de documentos, essa abordagem ajuda a reduzir respostas inventadas ou sem fundamento na base de conhecimento.

## Embeddings e melhorias

Organizar os documentos por tema permitiria melhorar as buscas semânticas com *embeddings*.

Essa organização também poderia apoiar a automação de respostas padrão e a validação de solicitações de reembolso.
