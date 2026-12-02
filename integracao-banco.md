# Exercício 8 — Integração com banco de dados real

## Integração realizada

Foi utilizado o backend integrado do Lovable (Supabase) para criar três tabelas:

| Tabela | Campos registrados |
|---|---|
| `agentes` | `id`, `nome` |
| `tickets` | `id`, `agente_id`, `status`, `resolvido_em` |
| `avaliacoes` | `id`, `ticket_id`, `nota` (1–5) |

O banco foi populado com cinco agentes, 60 tickets resolvidos no último mês e notas entre 1 e 5. A intenção foi garantir que a média exibida no painel viesse de dados persistidos, e não de um valor fixo.

## Limitações arquiteturais do esquema imposto ou sugerido pela plataforma

### 1. Tipos de dados limitados ou genéricos

O Lovable/Supabase utiliza tipos do PostgreSQL, o que oferece uma base relacional adequada. Entretanto, a IA pode escolher tipos genéricos — como `text` para diversos campos ou `integer` sem constraints — sem aplicar todas as regras exigidas pelo domínio.

No exemplo, a primeira versão criou `nota` como `text`, em vez de `integer` com uma restrição `CHECK (nota BETWEEN 1 AND 5)`. Isso permitiria valores inválidos, como `"cinco"` ou `10`.

A correção foi manual: alterar o tipo e adicionar a constraint. Em um sistema que cresce, esse tipo de ajuste deve ser registrado em migração, permitindo reproduzir a evolução do schema nos ambientes.

### 2. Dificuldade de expressar relacionamentos complexos

O schema gerado para o painel é simples, com três tabelas. O domínio real do Nimbus Desk possui relacionamentos adicionais, como:

- ticket → cliente;
- ticket → histórico;
- ticket → anexo;
- agente → equipe.

Se o painel crescer para incluir satisfação por categoria ou por cliente, será necessário rever as relações e consultas. A plataforma permite criar tabelas e relacionamentos, mas a modelagem continua sendo responsabilidade do time.

A integridade referencial precisa ser explicitamente definida e validada, não presumida a partir do código gerado.

### 3. Ausência de migrações versionadas no fluxo descrito

O Lovable permite exportar código via Git, mas o fluxo descrito para alterações do schema utiliza a interface da plataforma ou prompts, em vez de arquivos de migração revisados e aplicados pelo time.

Isso pode dificultar o histórico auditável de qual mudança foi aplicada, quando e por quê. No Flask, o Alembic oferece um fluxo de migrações versionadas. Para o Lovable/Supabase, o time precisaria estabelecer um processo próprio de versionamento e aplicação das alterações de banco.

## Como cada limitação afetaria o Nimbus Desk se o painel crescesse

- **Tipos sem constraints:** podem permitir dados inválidos, médias incorretas e relatórios de satisfação não confiáveis.
- **Relacionamentos não modelados:** podem impedir consultas como satisfação por cliente sem novas alterações de schema, além de incentivar duplicação de dados.
- **Ausência de migração versionada:** torna mais difícil reproduzir homologação e produção e aumenta o risco de alterações não rastreáveis.

## Conclusão

O Lovable atende à criação do protótipo do painel com dados persistidos, mas o schema inicial é suficiente para demonstrar a funcionalidade, não necessariamente para evoluí-la como parte do núcleo do Nimbus Desk.

A recomendação é migrar ou integrar o painel ao banco próprio (PostgreSQL utilizado pelo Flask) quando a funcionalidade passar da demonstração para uma solução mantida em produção, com schema, constraints e migrações sob controle do time.
