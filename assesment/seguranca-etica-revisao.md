# Exercício 13 — Segurança, ética e revisão

## Auditoria de segurança

Foram identificados três pontos que exigem atenção:

1. **Exercício 1 — IDOR:** ausência de autenticação adequada pode permitir acesso indevido a recursos de outros usuários.
2. **Exercício 5 — Atribuição:** ausência de *rate limiting* na atribuição pode permitir excesso de requisições ou abuso do endpoint.
3. **Exercício 9 — Página pública:** existe risco de vazamento de dados na página pública de rastreamento.

## Questões éticas

Dois riscos foram destacados:

- **Viés geográfico:** a lógica de distribuição pode prejudicar regiões mais distantes.
- **Falta de transparência:** decisões relacionadas à atribuição de entregadores podem não ser claras para as pessoas afetadas.

## Política de revisão

A política de revisão deve considerar o tipo de dado ou decisão envolvida:

| Área | Nível de revisão | Cuidados principais |
|---|---|---|
| Dados financeiros | Rigoroso | Conferir cálculos, consistência e efeitos sobre pagamentos. |
| Dados pessoais | Rigoroso | Verificar acesso, armazenamento e exposição. |
| Decisões automatizadas | Revisão de viés e transparência | Avaliar critérios utilizados e explicar decisões relevantes. |

A revisão deve considerar tanto a segurança técnica quanto os impactos das decisões do sistema sobre os usuários.
