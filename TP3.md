# Trabalho Prático 2 — Nimbus Desk
## TDD, prototipação com IA, avaliação arquitetural e integração full-stack

**Projeto de referência:** Nimbus Desk — sistema de gerenciamento de tickets de suporte  
**Base de contexto:** TP1 DR3 e aprendizados do Trabalho Prático 1

## Apresentação

Este trabalho reúne nove exercícios sobre o uso de ferramentas de inteligência artificial no desenvolvimento de interfaces, protótipos e aplicações full-stack para o Nimbus Desk. O foco é avaliar como a IA pode apoiar a definição de requisitos, a escrita de testes, a geração de formulários e painéis, a comparação entre plataformas e a construção de soluções integradas a um backend existente.

Os exercícios também retomam aprendizados do TP1: código gerado precisa ser revisado, validações não devem ficar restritas ao frontend, contexto do domínio influencia a qualidade da solução e funcionalidades que lidam com dados de clientes exigem atenção especial à segurança, à persistência e à arquitetura.

## Organização dos exercícios

Os conteúdos estão separados por tema. Os links abaixo são relativos e funcionam quando os arquivos permanecem na mesma pasta.

| Exercício | Tema | Documento |
|---|---|---|
| 1 | Formulário de abertura de ticket com TDD | [casos-teste-formulario.md](casos-teste-formulario.md) |
| 2 | Casos de borda e falha | [avaliacao-cobertura.md](avaliacao-cobertura.md) |
| 3 | Comparação entre duas plataformas | [classificacao-plataformas.md](classificacao-plataformas.md) |
| 4 | Avaliação arquitetural da plataforma escolhida (Lovable) | [avaliacao-arquitetural.md](avaliacao-arquitetural.md) |
| 5 | Escalabilidade: low-code vs. Flask | [comparacao-escalabilidade.md](comparacao-escalabilidade.md) |
| 6 | Especificação e protótipo do painel de satisfação | [painel-satisfacao.md](painel-satisfacao.md) |
| 7 | Quando Vercel v0/Lovable servem apenas para protótipo | [vercel-lovable-analise.md](vercel-lovable-analise.md) |
| 8 | Integração com banco de dados real | [integracao-banco.md](integracao-banco.md) |
| 9 | Portal de acompanhamento full-stack com scaffolding AI-native | [avaliacao-fullstack.md](avaliacao-fullstack.md) |

## Como navegar

A sequência dos exercícios acompanha a evolução das atividades:

- Os Exercícios 1 e 2 definem e ampliam a cobertura de testes para o formulário público de abertura de tickets.
- Os Exercícios 3, 4 e 5 comparam plataformas e avaliam as consequências arquiteturais de adotar uma solução low-code em relação ao backend Flask existente.
- O Exercício 6 aplica a prototipação assistida por IA a um painel de satisfação.
- O Exercício 7 estabelece critérios para decidir entre manter uma funcionalidade em uma plataforma AI-native ou migrá-la para o backend próprio.
- O Exercício 8 examina a integração com persistência real e as limitações do schema sugerido pela plataforma.
- O Exercício 9 consolida a discussão em um portal full-stack conectado ao Nimbus Desk.

## Observações sobre os resultados apresentados

Os números e resultados de execução foram preservados conforme registrados no material do TP2. Em alguns pontos, há divergências internas entre o total informado e a contagem dos casos enumerados, ou entre a descrição de um teste e o exemplo de entrada/regex. Essas ocorrências estão sinalizadas nos documentos correspondentes para que possam ser conferidas com os protótipos e evidências originais, sem inventar resultados.

## Conclusão geral

As ferramentas AI-native podem acelerar a criação de interfaces, protótipos e estruturas iniciais. No entanto, os exercícios mostram que aparência visual e fluxo demonstrável não garantem correção das regras, consistência dos dados, segurança ou integração adequada ao domínio existente.

O TDD ajuda a transformar requisitos em comportamentos verificáveis antes da geração do código. A ampliação dos casos de borda demonstra que a IA pode cobrir situações genéricas, mas não necessariamente os detalhes específicos de um sistema de suporte. A comparação entre Lovable, Vercel v0 e Flask evidencia que cada ferramenta atende melhor a determinados estágios e responsabilidades.

Para o Nimbus Desk, a recomendação consolidada é utilizar plataformas AI-native para prototipação, validação de UX e funcionalidades de borda, mantendo no backend próprio o núcleo do domínio — como tickets, autenticação e cobrança — sempre que forem necessárias regras complexas, controle transacional, segurança e governança dos dados.

**Síntese:** a IA acelera a construção da primeira versão, mas a qualidade de produção depende de requisitos claros, testes, revisão humana e integração coerente com a arquitetura do Nimbus Desk.

---

## Documentos do trabalho

- [Exercício 1 — Casos de teste do formulário](casos-teste-formulario.md)
- [Exercício 2 — Avaliação da cobertura](avaliacao-cobertura.md)
- [Exercício 3 — Classificação das plataformas](classificacao-plataformas.md)
- [Exercício 4 — Avaliação arquitetural](avaliacao-arquitetural.md)
- [Exercício 5 — Comparação de escalabilidade](comparacao-escalabilidade.md)
- [Exercício 6 — Painel de satisfação](painel-satisfacao.md)
- [Exercício 7 — Análise Vercel v0/Lovable](vercel-lovable-analise.md)
- [Exercício 8 — Integração com banco](integracao-banco.md)
- [Exercício 9 — Avaliação full-stack](avaliacao-fullstack.md)
