# Exercício 9 — Aplicação full-stack pública

## Banco de dados — Neon

O painel foi integrado ao banco de dados Neon.

Durante a avaliação, foram identificadas duas limitações no esquema:

- O nome do entregador foi armazenado como texto, sem uma chave estrangeira (FK) que o relacionasse a uma entidade de entregador.
- Não havia migrações versionadas para controlar a evolução do esquema.

## Página pública de rastreamento

A página pública foi construída no Lovable e realiza a leitura dos dados no Neon.

Foram definidos os seguintes cuidados de segurança:

1. Não expor o endereço completo nem o telefone do usuário.
2. Utilizar uma mensagem genérica em caso de erro, como “Confira o código”, sem revelar informações desnecessárias.
3. Aplicar *rate limiting* para limitar a frequência de requisições e reduzir abusos.

## Política de revisão

Engenheiros seniores e PMs devem revisar a aplicação antes do deploy.

A revisão deve verificar:

- Exposição indevida de dados.
- Autenticação e autorização.
- *Rate limiting*.
- Tratamento de erros.
- Testes de integração.
