# Exercício 4 — Avaliação arquitetural da plataforma escolhida (Lovable)

## Vantagens arquiteturais do Lovable para o protótipo

- **Backend integrado com Supabase:** banco de dados, autenticação, storage e edge functions em um só ambiente, sem configuração manual inicial. Para o protótipo do formulário, isso acelera a validação da persistência.
- **Git sync bidirecional:** o código gerado pode ser sincronizado com um repositório, reduzindo o lock-in em comparação com plataformas que não permitem levar o código.
- **Hosting gerenciado:** o hosting do Lovable é apresentado como capaz de escalar automaticamente com o tráfego, o que é conveniente para um protótipo que pode receber picos de acesso durante demonstrações.

## Limitações arquiteturais para produção no Nimbus Desk

### 1. Controle sobre o banco de dados

O Lovable utiliza Supabase como fundação e pode sugerir um esquema que não foi desenhado previamente para o domínio. No Nimbus Desk, o domínio de tickets possui relacionamentos como:

- ticket → cliente;
- ticket → agente;
- ticket → histórico.

Esses relacionamentos exigem chaves estrangeiras, índices e migrações versionadas. O esquema criado pela IA a partir do prompt precisa ser revisado pelo time. Se o painel crescer, é necessário garantir controle sobre a evolução do schema, como ocorreria no Flask com Alembic.

### 2. Integração com o backend existente em Flask

O Lovable gera um backend baseado em Supabase e edge functions. Para integrá-lo ao Flask do Nimbus Desk, há duas possibilidades principais:

- **Expor a API Flask e fazer o frontend do Lovable chamá-la:** mantém o backend existente, mas exige cuidado para evitar dois backends com regras ou fontes de verdade diferentes.
- **Substituir o backend Flask:** simplifica a arquitetura em alguns aspectos, mas descarta o investimento e as regras já implementadas no projeto.

O Vercel v0 foi considerado mais flexível nesse aspecto por permitir trabalhar com repositórios existentes e por não exigir, por si só, a substituição do backend Flask.

### 3. Auditoria do código gerado

O Lovable permite exportar e sincronizar o código via Git, o que favorece a auditoria. Entretanto, o código gerado responde aos prompts e não substitui uma especificação estruturada.

A auditoria de segurança — incluindo Row Level Security (RLS), validação de entrada e tratamento de erros — continua sendo responsabilidade do time. Em um sistema de tickets com dados de clientes, isso é crítico.

## Recomendação

**Não colocar a versão gerada pelo Lovable em produção sem revisão e adaptação.** O protótipo serve para validar a experiência e o fluxo, mas a produção exige:

1. controle do schema no banco utilizado pelo Nimbus Desk;
2. integração com a API Flask existente, sem duplicar regras de negócio;
3. migrações versionadas;
4. revisão de segurança, autenticação, autorização e políticas de acesso.

A recomendação é utilizar o Lovable para prototipação e validação e migrar ou integrar a solução ao código próprio (Flask + frontend separado) antes de qualquer lançamento com dados reais de clientes.

## Conclusão

O Lovable acelera a criação de uma prova de conceito full-stack, mas não elimina as responsabilidades arquiteturais da equipe. O protótipo precisa ser tratado como uma etapa de validação, não como substituto automático da arquitetura do Nimbus Desk.
