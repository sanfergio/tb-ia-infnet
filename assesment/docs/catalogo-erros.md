# Catálogo de erros e controles

## 1. Contador ou lock em memória para rastreamento

Um contador protegido por `threading.Lock` pode funcionar em um processo
isolado, mas não coordena múltiplos workers, réplicas ou reinicializações.
Duas instâncias podem entregar o mesmo identificador. O controle adotado é
uma sequência PostgreSQL consultada com `nextval`, cuja operação é atômica no
banco. A sequência é criada durante a inicialização demonstrativa e o código
não tenta simular essa garantia com estado global.

## 2. SQL Injection na tarifa

Concatenar um plano recebido do cliente numa instrução SQL deixa dados serem
interpretados como código. `sqlalchemy.text` sozinho não é suficiente se a
string continuar sendo construída por interpolação. A consulta precisa ser
constante e usar bind parameters, por exemplo `WHERE nome = :nome`, passando
`{"nome": plano_nome}` separadamente. O teste inspeciona a consulta e os
parâmetros e confirma que um nome hostil não muda a estrutura da instrução.

## 3. Status inventado pelo agente

Um modelo pode sugerir estados plausíveis, como `EXTRAVIADA`, mesmo quando a
máquina de estados não os reconhece. Relatórios devem consumir o conjunto
autorizado (`PENDENTE`, `EM_TRANSITO`, `ENTREGUE`, `CANCELADA`) e rejeitar
qualquer valor fora dele. O relatório implementado contabiliza apenas registros
com região válida e status conhecido; informa quantos foram rejeitados sem
reclassificá-los nem inventar motivo.

## Outros modos de falha importantes

Uma consulta pública que retorna o objeto ORM inteiro pode expor endereço,
coordenadas ou relações por acidente. A resposta pública usa um schema
dedicado com uma lista explícita de campos. Uma resposta de exceção que inclua
`str(exc)` também pode expor detalhes de banco ou infraestrutura; erros
inesperados são registrados no servidor e respondidos com texto genérico.

Por fim, ausência de entregadores não deve resultar numa previsão otimista. O
serviço verifica a capacidade, rejeita o pedido sem criar entrega e deixa o
cliente receber conflito explícito. Em produção, esse comportamento deve ser
observado com métricas e alertas de capacidade, sem usar fallback silencioso.

## Nível de revisão

Revisão aprofundada é obrigatória para tarifação, identidade, autorização,
dados pessoais, geração de identificadores e transições de estado. Formatação
visual e documentação de baixa criticidade podem receber revisão mais leve,
mas ainda precisam de testes de aceitação e acessibilidade apropriados.
