# RAG para central de dúvidas

## Base documental e recuperação

O protótipo carrega apenas arquivos `.txt` de uma pasta controlada. Cada
documento é dividido em sentenças e indexado por sobreposição simples de
palavras-chave. Para uma pergunta, as sentenças com termos em comum são
ordenadas por pontuação e no máximo três são devolvidas com os nomes dos
arquivos-fontes. Se nenhum trecho corresponder, o sistema recusa a pergunta
com uma mensagem fixa.

Essa implementação é intencionalmente extrativa: ela não pede a um LLM para
completar uma resposta nem mistura conhecimentos externos. Assim, a resposta
substantiva é composta somente de sentenças presentes na base. Isso reduz a
alucinação de conteúdo, mas não garante recuperação correta: termos
sinônimos, flexões e consultas vagas podem não encontrar o documento
relevante. Uma sentença coincidente também pode ser insuficiente para
responder a uma pergunta complexa.

## Escopo e DSL de domínio

A base inicial contém política de cancelamento, tarifa, repasse e reembolso.
Esse vocabulário e os schemas de saída formam uma DSL operacional limitada:
os conceitos e estados reconhecidos são explícitos e a ferramenta não pode
inventar novos status, valores ou compromissos financeiros. Perguntas de clima,
opinião geral ou temas sem documento são recusadas.

Um RAG que acrescente geração deve preservar uma cadeia de evidências:
recuperar trechos, avaliar relevância, pedir resposta somente com as fontes
selecionadas e retornar citações verificáveis. A recusa deve ocorrer quando
não houver evidência suficiente, não apenas quando a busca retornar zero
palavras coincidentes.

## Avaliação e evolução

Manter um conjunto versionado de perguntas dentro e fora do domínio. Medir
precisão de recuperação, cobertura de perguntas respondíveis, taxa de recusa
correta, citação de fonte e taxa de resposta sem suporte. Embeddings e busca
híbrida podem melhorar a correspondência semântica, mas aumentam custo e
complexidade; precisam de avaliação contra o baseline por palavras-chave.
Nenhum resultado do RAG deve aprovar reembolso, movimentar dinheiro ou alterar
estado de entrega sem autorização determinística e revisão humana.
