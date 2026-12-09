# Protótipo low-code e casos TDD

## Escopo do protótipo

A tela de confirmação contém código de rastreamento no padrão S10 brasileiro,
foto de evidência e observação opcional. A validação acontece no cliente para
dar feedback imediato; o backend ainda precisa repetir validações antes de
aceitar qualquer arquivo ou transição de estado. No protótipo, o callback de
confirmação é explicitamente injetado, para que a interface não simule uma
persistência que não foi implementada.

## Casos de teste

Os casos são definidos antes da implementação da tela:

| Caso | Entrada/ação | Resultado esperado |
|---|---|---|
| Código válido | `AB123456789BR` | O envio pode prosseguir. |
| Código inválido | Menos de duas letras, dígitos incorretos ou sufixo ausente | Erro acessível; callback não é chamado. |
| Foto ausente | Código válido e nenhum arquivo | Erro de validação; envio não ocorre. |
| Arquivo não imagem | Selecionar PDF ou outro tipo | Erro de validação; callback não é chamado. |
| Observação longa | Texto acima de 500 caracteres | Entrada limitada e validação no envio. |
| Envio em andamento | Callback assíncrono ainda pendente | Botão desabilitado e estado “Enviando”. |
| Erro de rede | Callback rejeita a promessa | Mensagem genérica, sem detalhe interno. |
| Duplo clique | Usuário tenta enviar repetidamente | O estado de envio impede nova interação enquanto a operação está ativa. |

O teste de integração deve ainda confirmar que o arquivo é validado no servidor,
que há limite de tamanho, que o armazenamento não fica público por padrão e
que uma repetição não cria duas confirmações.

## Comparação de ferramentas

Na comparação pedagógica registrada para o assessment, Lovable recebeu 8/10
para aderência às regras do protótipo e Vercel v0 recebeu 6/10; o primeiro
resultado destacou validação mais próxima do padrão solicitado, enquanto o
segundo favoreceu a apresentação visual. Essas notas são avaliações
qualitativas do exercício, não uma medição automatizada nem uma garantia de
qualidade do produto. Uma avaliação real deve usar a mesma rubrica, prompts,
versões, casos de teste e avaliadores para ambas as ferramentas.

## Decisão

Ferramentas low-code são úteis para validar fluxo e aparência. Não são a fonte
autoritativa para segurança, transações, custo ou estado de entrega. O
protótipo React neste diretório permite revisar as três telas, e a API deve
continuar sendo responsável pelas regras de domínio.
