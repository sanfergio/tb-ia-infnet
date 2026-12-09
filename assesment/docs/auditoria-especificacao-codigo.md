# Auditoria da especificação e do código

## Problemas encontrados no exemplo inicial

A auditoria do exemplo de `calcular_custo` identificou duas classes distintas
de defeito. A primeira era de segurança: o nome do plano era concatenado à
consulta por meio de uma f-string. Uma entrada maliciosa poderia alterar a
estrutura da instrução SQL, caracterizando SQL Injection. Escapar aspas ou
validar parcialmente o nome não é uma correção equivalente a parametrizar a
consulta.

A segunda era uma falha de especificação: o cálculo usava somente distância
vezes tarifa por quilômetro. Quando esse resultado ficava abaixo do valor
mínimo contratado, o código cobrava menos do que a regra de negócio permitia.
Além disso, uma tarifa inexistente poderia ser confundida com tarifa zero se o
caso não fosse explicitamente tratado.

## Correção adotada

O serviço `calcular_custo` executa uma instrução SQLAlchemy `text` estática e
envia o nome do plano separadamente no parâmetro `:nome`. A entrada nunca é
interpolada na string SQL. O resultado é convertido para o tipo `Tarifa`, uma
`NamedTuple` com os dois valores necessários para a decisão. A função rejeita
plano vazio, distância negativa e plano não cadastrado; para o plano válido
retorna `max(distância × tarifa_km, tarifa_minima)`.

Essa abordagem mantém a consulta revisável e torna o comportamento financeiro
explícito. A exceção `PlanoNaoEncontradoError` é traduzida pela API em uma
mensagem genérica, sem imprimir consulta, parâmetros ou traceback ao cliente.
O traceback pode ser registrado no servidor quando ocorrer uma falha
inesperada, sujeito à política de retenção e remoção de dados pessoais.

## Auditoria da janela

A expressão “prioridade premium” também era ambígua: poderia representar ordem
de fila, menor estimativa, escolha de entregador ou desconto. Para este
assessment, a especificação define uma regra reproduzível: o plano premium
reduz em uma hora a estimativa baseada em distância, sem permitir resultado
inferior a uma hora. O sistema não afirma que isso substitui planejamento de
rota ou capacidade real; trata-se de uma regra demonstrativa e deve ser
validada pelo responsável de operações antes de uma implantação comercial.

## Evidência e revisão

Os testes verificam a aplicação da tarifa mínima, o erro para plano inexistente
e o uso do parâmetro nomeado. Um teste que apenas executasse `SELECT 1` não
demonstraria ausência de injeção e, portanto, não é usado como evidência de
segurança. A revisão também verifica código gerado, regras de negócio,
permissões, consistência transacional e os campos retornados pela rota
pública.
