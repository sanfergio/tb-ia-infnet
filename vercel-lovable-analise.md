# Exercício 7 — Análise: quando Vercel v0/Lovable servem apenas para protótipo

## Critérios para decidir entre manter na plataforma ou migrar para o backend próprio

### Critério 1 — Tipo de dado e sensibilidade

Se a funcionalidade exibe **dados agregados e anonimizados**, como médias e contagens, uma plataforma low-code pode ser adequada para protótipo e até para uma produção inicial, desde que os controles necessários estejam configurados.

Se a funcionalidade manipula **dados pessoais, financeiros ou de autenticação**, a plataforma não deve ir para produção sem controle de acesso, políticas de RLS e auditoria adequadas.

No Nimbus Desk, o painel de satisfação apresenta dados agregados e tem risco relativamente menor. Já o formulário de abertura coleta e-mail e descrição do problema, portanto trata dados pessoais e exige maior cuidado com a LGPD.

### Critério 2 — Necessidade de autenticação e autorização

Se a funcionalidade é pública e somente de demonstração, a plataforma pode atender ao protótipo. Se exige login, perfis (cliente, agente e gestor) e regras detalhadas de “quem vê o quê”, é necessário verificar se o modelo de autenticação da plataforma corresponde ao Nimbus Desk.

O Lovable utiliza Supabase Auth, enquanto o Nimbus Desk já possui autenticação no Flask. Manter dois modelos de identidade pode criar riscos de segurança e consistência.

### Critério 3 — Volume esperado e padrão de acesso

Para dezenas ou centenas de usuários e consultas esporádicas, o hosting gerenciado pode ser suficiente. Para milhares de usuários simultâneos, com SLA e picos previsíveis, passam a ser importantes o custo, os limites de instância, o controle de cache, os índices e o pool de conexões.

Nesse cenário, o controle disponível no backend próprio pode ser mais adequado às necessidades do sistema.

### Critério 4 — Integração com o domínio existente

Se a funcionalidade precisa escrever no banco de tickets do Nimbus Desk ou respeitar regras de negócio já implementadas no Flask, a plataforma low-code pode introduzir um segundo backend.

A integração via API é possível, mas exige cuidado para evitar duplicação de lógica e inconsistências transacionais. Para o núcleo do Nimbus Desk, o código próprio oferece maior controle.

## Conclusão

Vercel v0 e Lovable são adequados para protótipos, demonstrações e funcionalidades de borda, como painéis, formulários simples e landing pages. Para funcionalidades que tocam o núcleo do domínio — tickets, cobrança, autenticação e histórico — a migração ou integração controlada com o backend próprio deve ocorrer antes da produção.

A decisão não é se a plataforma é boa ou ruim, mas se a funcionalidade pertence à borda ou ao núcleo do Nimbus Desk e quais requisitos de segurança, integração e governança ela precisa cumprir.
