# Rastreamento full-stack e segurança pública

## Contrato de rastreamento

A aplicação web consulta `GET /public/rastreamento/{codigo}`. O endpoint
retorna um schema dedicado com código, estado e estimativa em horas. Ele não
serializa diretamente o objeto SQLAlchemy e, portanto, não devolve por
acidente coordenadas, endereços, telefone, comerciante ou relação ORM. O
frontend mostra estados conhecidos e utiliza mensagens genéricas para falhas
de consulta.

Um identificador de rastreamento funciona como uma credencial portadora:
quem o conhece pode obter informação associada à entrega. Isso significa que
um código difícil de enumerar não é autorização suficiente para dados
sensíveis. O conjunto permitido de dados públicos deve continuar mínimo mesmo
se um atacante descobrir códigos válidos.

## Riscos e controles

**IDOR e autorização.** Operações internas, incluindo criação e painel
administrativo, exigem bearer token. A implementação de demonstração compara
um segredo de ambiente; não é um sistema completo de identidade, rotação de
tokens, escopos ou sessões. Em produção, usar um provedor de identidade,
tokens curtos com audiência/escopos e autorização por comerciante ou função.
Nunca confiar apenas em um `comerciante_id` enviado pelo cliente.

**Enumeração e abuso.** A rota pública deve receber rate limit no gateway,
monitoramento de tentativas, limites de comprimento e alertas de padrões de
enumeração. Uma resposta de não encontrado não deve revelar se uma pessoa,
endereço ou telefone está cadastrado. HTTPS é obrigatório fora do ambiente
local.

**Vazamento por logs.** Não registrar payload integral, cabeçalho de
autorização, endereço ou telefone. Erros internos devem receber um ID de
correlação e uma mensagem pública genérica; detalhes ficam em logs com acesso
restrito e retenção definida.

## Revisão humana e implantação

Antes do deploy, revisar schemas públicos, políticas de CORS, autenticação,
limites de tráfego, consultas SQL, tratamento de exceções e testes de
autorização. Códigos, custos e estados devem ser monitorados sem armazenar
PII desnecessária. Uma revisão de privacidade deve ocorrer quando campos
públicos forem alterados ou quando uma nova integração acrescentar dados.
