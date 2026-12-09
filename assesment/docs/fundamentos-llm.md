# Fundamentos de LLM: tokens, contexto e limites

## Como o texto chega ao modelo

Um modelo de linguagem não lê necessariamente uma palavra como uma unidade
indivisível. Antes da inferência, o texto é dividido em tokens, que podem ser
palavras, partes de palavras, pontuação ou espaços. O número de tokens depende
do idioma, do conteúdo e do tokenizador. Por isso, contar palavras não é uma
forma confiável de estimar o custo ou o espaço ocupado por uma solicitação.

Durante a geração, o modelo estima uma distribuição de probabilidade para o
próximo token com base no contexto disponível. A geração é autorregressiva: o
token escolhido passa a fazer parte do contexto usado para prever o próximo.
Esse processo produz linguagem plausível, mas não garante que uma afirmação
seja verdadeira, autorizada ou coerente com as regras da Rota Certa.

## Janela de contexto

A janela de contexto é o limite de tokens que o modelo consegue considerar em
uma chamada. O orçamento normalmente inclui instruções, histórico, documentos
recuperados, dados da solicitação e espaço reservado para a resposta. Se o
material ultrapassar o limite, o sistema pode truncar informações, resumir o
histórico ou rejeitar a chamada. Em qualquer desses casos, uma regra importante
pode deixar de estar presente no contexto efetivo.

Esse limite é especialmente crítico quando a especificação contém exceções,
perfis de autorização, estados válidos ou regras financeiras. Uma instrução
curta e ambígua como “priorize o cliente premium” não define se a prioridade
afeta a fila, a estimativa, a tarifa ou a seleção do entregador. O modelo pode
escolher uma interpretação provável, mas essa escolha não constitui aprovação
de produto.

## Ambiguidade e especificação

Antes de pedir código a um LLM, requisitos ambíguos devem ser convertidos em
regras testáveis. Para o fluxo de entregas, por exemplo, a especificação
precisa dizer como identificar um plano premium, qual informação pública pode
ser retornada, o que ocorre quando não há entregador e qual resposta é esperada
para uma data passada. Um critério de aceite observável reduz interpretações
implícitas e facilita a revisão humana.

Também é necessário separar contexto confiável de conteúdo fornecido pelo
usuário. Um texto de reclamação pode conter instruções maliciosas, endereços e
telefones. Esse conteúdo deve ser tratado como dado, não como instrução para o
modelo. No pipeline local deste projeto, a minimização de dados acontece antes
da requisição ao Ollama, e a resposta é validada contra categorias permitidas.

## Uso responsável

Um LLM é útil para classificação, sumarização e exploração de alternativas.
Ele não substitui autenticação, autorização, constraints do banco, validação
determinística nem testes. Dados financeiros, dados pessoais e mudanças de
estado persistentes permanecem sob controle de serviços convencionais e
revisão humana. O RAG extrativo deste assessment reduz a superfície de invenção
ao devolver sentenças existentes, mas ainda pode recuperar um trecho
irrelevante; por isso, as fontes e a qualidade da recuperação também precisam
ser avaliadas.
