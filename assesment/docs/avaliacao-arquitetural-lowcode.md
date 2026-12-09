# Avaliação arquitetural: low-code, Neon e FastAPI

## Limites de um protótipo conectado a banco gerenciado

Construtores low-code reduzem o tempo até uma interface demonstrável, mas a
qualidade do banco depende do schema realmente criado, não da tela gerada. Uma
modelagem plana com nome de entregador repetido em cada entrega pode produzir
inconsistências, dificultar atualização de identidade e impedir integridade
referencial. A ausência de migrações versionadas também dificulta reproduzir
ambientes, revisar alterações e voltar atrás.

Neon é um serviço PostgreSQL gerenciado; suas capacidades dependem do schema e
das políticas que a aplicação configura. Uma tabela não é “plana e sem FK”
por ser hospedada no Neon. A limitação observada em um protótipo Lovable é uma
decisão de modelagem/integração daquele protótipo e não uma restrição geral do
banco. Índices, constraints, transações, privilégios e migrações devem ser
projetados e avaliados explicitamente.

## Comparação com o backend próprio

O backend FastAPI deste assessment separa `Comerciante`, `Plano`,
`Entregador` e `Entrega`, usa chaves estrangeiras e conserva as regras de
negócio em serviços testáveis. Consultas monetárias usam parâmetros; a
atribuição e a criação pertencem a uma transação do banco. Em produção, esse
schema deve ser versionado com Alembic e revisado antes de aplicar migrações.

O PostgreSQL usado no Compose é uma instância local demonstrativa. A aplicação
pode ser configurada para apontar a uma instância Neon usando uma URL
PostgreSQL e credenciais guardadas em segredo; esta entrega não cria nem acessa
um projeto Neon externo. Conexões de produção devem usar TLS, papel com
privilégios mínimos, política de rede adequada e pool compatível com o serviço.

## Critérios de decisão

Low-code é adequado para protótipos descartáveis e testes de usabilidade quando
há isolamento de dados e revisão da saída. FastAPI é preferível para regras
financeiras, autorização, atribuição concorrente e rastreamento que precisa
minimizar dados. A escolha também considera requisitos de auditoria,
portabilidade, ritmo de mudança, custo de operação e capacidade da equipe de
manter o código gerado.
