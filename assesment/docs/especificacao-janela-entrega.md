# Especificação da janela de entrega

## Análise do problema

A operação precisa estimar a janela de uma nova entrega sem prometer capacidade
inexistente. A estimativa depende da distância geográfica entre origem e
destino, da capacidade corrente da frota e da categoria do plano do
comerciante. O sistema recebe coordenadas já validadas; geocodificação de
endereços e otimização de rotas ficam fora do escopo desta versão.

Os atores são o comerciante autenticado que solicita a entrega, o entregador
que pode ser reservado e a equipe de operações que acompanha o painel. A
consulta pública de rastreamento é um fluxo diferente: ela não deve revelar
coordenadas, endereço, telefone ou identidade do comerciante.

## Especificação estruturada

### Objetivo

Criar uma entrega e retornar um código de rastreamento, o estado inicial, uma
estimativa em horas e o custo calculado segundo o plano cadastrado.

### Entradas

- Token bearer válido para operações internas.
- Identificador do comerciante cadastrado.
- Latitude e longitude de origem e destino dentro dos limites geográficos.
- Data e hora agendadas no presente ou no futuro.

### Saídas

Uma resposta HTTP 201 com identificador, código no formato S10 brasileiro,
estado `PENDENTE`, janela estimada e custo. A rota pública de rastreamento
retorna exclusivamente código, estado e estimativa. Nenhuma saída pública
contém endereço, coordenadas, telefone ou nome de pessoa.

### Regras de negócio

1. Rejeitar uma data passada com HTTP 400; outros campos inválidos recebem
   resposta de validação sem ecoar valores enviados.
2. Rejeitar comerciante ou plano inexistente com erro explícito, sem calcular
   uma tarifa presumida.
3. Exigir pelo menos um entregador disponível. Sem capacidade, não criar a
   entrega e responder HTTP 409.
4. Calcular distância com Haversine. Reservar o entregador disponível mais
   próximo da origem, usando lock de linha `FOR UPDATE SKIP LOCKED` no
   PostgreSQL para evitar reservar simultaneamente a mesma pessoa.
5. Gerar o componente numérico do rastreio com `nextval` de uma sequência
   PostgreSQL, evitando contadores em memória.
6. Calcular a tarifa com consulta SQL parametrizada. O custo é o maior valor
   entre distância vezes tarifa por quilômetro e tarifa mínima do plano.
7. Uma conta premium reduz em uma hora a estimativa calculada, com limite
   inferior de uma hora. Para o plano padrão, a estimativa é o teto da
   distância dividida por 20 km/h, também com mínimo de uma hora.

### Critérios de aceite

- Um pedido passado produz HTTP 400 e não cria registro.
- Sem entregadores disponíveis, o serviço retorna erro explícito sem reservar
  ou persistir entrega.
- Com vários entregadores, o mais próximo é reservado e deixa de constar como
  disponível na transação.
- A prioridade premium altera a janela conforme a regra numérica acima.
- A tarifa mínima é aplicada em distâncias curtas; plano desconhecido lança
  erro.
- O rastreamento público não contém campos privados nem mensagens de exceção
  internas.

## Decomposição e implementação

O caso de uso é dividido em validação do contrato, cálculo geográfico,
estimativa de capacidade, reserva do entregador, cálculo de tarifa, geração do
código e persistência. Essa separação permite testar as regras sem depender de
um modelo de linguagem. A configuração inicial cria tabelas e a sequência no
PostgreSQL para o assessment; em produção, a evolução de schema deve usar
migrações versionadas.
