# Exercício 9 — Portal de acompanhamento full-stack com scaffolding AI-native

## O que foi construído

Foi desenvolvido um portal público no qual o cliente informa um código de protocolo e consulta o status do ticket.

Foi utilizado scaffolding AI-native (Vercel v0) para gerar a estrutura inicial, baseada em Next.js, React e uma rota de API. A solução foi integrada ao endpoint `GET /tickets` do TP1 (Flask), que retorna tickets associados a um cliente autenticado.

Para permitir a consulta pública, foi criado um endpoint derivado no Flask:

`GET /tickets/protocolo/{codigo}`

Esse endpoint retorna somente os campos:

- `id`;
- `status`;
- `atualizado_em`;
- `titulo`.

A intenção é não expor dados pessoais do cliente.

## Limitações arquiteturais para produção

### 1. Segurança do endpoint exposto ao público

O portal é público, pois o cliente não precisa fazer login. Nesse cenário, o código de protocolo funciona como credencial de consulta.

Se o protocolo for sequencial, como no exemplo do contador do Exercício 1 do TP1, uma pessoa pode tentar enumerar valores (`1`, `2`, `3`...) e consultar tickets de outros clientes.

As medidas indicadas são:

- utilizar protocolo não sequencial, como UUID ou identificador aleatório de alta entropia;
- aplicar rate limiting por IP;
- validar o formato do protocolo;
- registrar logs de acesso;
- retornar 404 para protocolo inexistente sem revelar detalhes que facilitem a enumeração.

O v0 gerou a rota sem rate limiting e sem validação do formato do protocolo, exigindo ajustes manuais.

### 2. Tratamento de erros

O código gerado pelo v0 tratava o caminho feliz: protocolo válido e exibição do status. Não tratava adequadamente todos os cenários:

- protocolo inválido (400);
- protocolo inexistente (404);
- timeout da API Flask;
- erro 500 no backend;
- resposta vazia.

Os ajustes incluíram mensagens distintas para o usuário e tratamento que não expõe stack trace. Em um portal público, uma mensagem genérica — “não foi possível consultar agora” — é preferível a exibir detalhes técnicos. A equipe, entretanto, precisa diferenciar as causas nos logs internos.

### 3. Organização do código gerado

O v0 gerou um componente React monolítico, reunindo requisição, estado, renderização e tratamento de erro no mesmo arquivo.

Para produção, a recomendação é separar responsabilidades em:

- cliente de API, com timeout e política de retry;
- componente de apresentação;
- gerenciamento dos estados `loading`, `error` e `success`;
- testes.

Para um portal simples, a estrutura inicial pode funcionar. A separação torna-se importante para manutenção e evolução. A IA não necessariamente organiza o código dessa forma por padrão; o desenvolvedor precisa revisar e refatorar.

## Trade-offs das ferramentas AI-native usadas neste TP

| Dimensão | Geração por linguagem natural (v0/Lovable) | Scaffolding automático (v0 com repositório) |
|---|---|---|
| **Velocidade de entrega** | Muito alta para protótipos e UI; formulário e painel podem ser gerados rapidamente. | Alta para a estrutura inicial, mas exige que o desenvolvedor saiba onde integrar o código. |
| **Risco arquitetural** | Alto: a IA sugere schema, autenticação, validação e organização sem conhecer integralmente o domínio. O código é plausível, mas precisa ser validado. | Médio: a estrutura é gerada, mas o desenvolvedor revisa e integra ao backend existente. O risco concentra-se na integração. |
| **Adequação para produção** | Baixa para o núcleo do Nimbus Desk, que manipula tickets e dados pessoais; pode ser considerada para funcionalidades de borda após revisão. | Média para funcionalidades de borda, desde que segurança, erros e organização sejam revisados. |
| **Lock-in** | Pode haver dependência da stack, como Supabase, Next.js ou Vercel. A exportação via Git reduz, mas não elimina, essa dependência. | Menor quando o scaffolding parte de um repositório controlado pelo time. |

## Conclusão

As ferramentas AI-native entregam velocidade real e são úteis para prototipação, validação de experiência e demonstrações. Para produção no Nimbus Desk, esse ganho não elimina os riscos arquiteturais do núcleo do sistema.

A recomendação é utilizar AI-native para funcionalidades de borda — como portal de acompanhamento, painel de satisfação e formulários públicos — com revisão humana obrigatória de segurança, tratamento de erros e organização do código. O núcleo (tickets, autenticação e cobrança) deve continuar no Flask, com código próprio e testes.

O portal de acompanhamento pode avançar para produção somente após garantir protocolo não enumerável, rate limiting, tratamento explícito de erros, logs de acesso e refatoração da estrutura gerada. Sem essas medidas, deve permanecer como demonstração ou protótipo.
