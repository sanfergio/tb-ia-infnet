# Exercício 5 — Escalabilidade: low-code vs. Flask

## Comparação por critério

| Critério | Lovable (low-code) | Flask (tradicional) |
|---|---|---|
| **Escalabilidade sob carga** | O hosting é gerenciado e pode escalar automaticamente, mas o banco Supabase possui limites de instância e o custo cresce com o uso. Edge functions também podem ter limites de timeout e concorrência. | Pode escalar horizontalmente com Gunicorn e load balancer. O time controla dimensionamento do banco e cache. O custo depende da infraestrutura escolhida e pode ser otimizado. |
| **Manutenção do código** | O código gerado responde aos prompts; alterações podem afetar partes não relacionadas. A plataforma também pode orientar a solução para uma stack específica. | O código é mantido pelo time, com evolução por versionamento do repositório e decisões arquiteturais explícitas. |
| **Facilidade de depurar** | Logs e ferramentas de depuração dependem da plataforma. Há menos visibilidade sobre o runtime gerenciado, e alguns erros de RLS ou edge functions podem ser mais difíceis de reproduzir localmente. | Permite depuração local, logs estruturados, profiler e controle do ambiente. |
| **Testar** | Testes end-to-end dependem do ambiente da plataforma. Testes unitários são possíveis no código exportado, mas a integração com o backend gerenciado pode ser menos transparente. | Permite testes unitários, de integração e de contrato com pytest, além de CI/CD no repositório do time. |
| **Evoluir regras de negócio** | Cada regra nova pode depender de novos prompts e de alterações geradas pela plataforma. Regras complexas, como SLA e priorização, podem acabar distribuídas entre frontend e edge functions. | As regras ficam nos serviços, versionadas e cobertas por testes. A evolução é controlada e rastreável. |

## Recomendação por estágio do produto

### Protótipo

Low-code (Lovable) é uma boa escolha. A velocidade de validação e o custo inicial reduzido superam a falta de controle que ainda não é crítica nessa etapa. O objetivo principal é aprender e validar o fluxo, não escalar o produto.

### Validação de mercado (primeiros clientes reais)

Low-code ainda pode ser viável quando o volume é baixo e os dados tratados não apresentam alta sensibilidade. Mesmo assim, é necessário estabelecer um plano de saída: exportar o código via Git e começar a migrar regras críticas para o Flask.

### Escala

A recomendação é desenvolvimento tradicional, com Flask, banco próprio e CI/CD. A necessidade de controlar schema, segurança e desempenho aumenta conforme o sistema cresce.

## Regra prática para o Nimbus Desk

**Low-code para a borda; código próprio para o núcleo.**

Plataformas low-code podem atender formulários, painéis e protótipos. O núcleo — tickets, cobrança, autenticação e regras de negócio críticas — deve permanecer em código próprio quando exigir controle detalhado de segurança, dados, transações e desempenho.

## Conclusão

A escolha não precisa ser exclusiva para todo o produto. O estágio do Nimbus Desk e a criticidade de cada funcionalidade determinam a ferramenta. O low-code reduz o tempo até a primeira demonstração; o Flask oferece maior controle para evoluir o núcleo do sistema de forma rastreável.
