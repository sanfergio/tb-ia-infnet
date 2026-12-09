# RELATÓRIO TÉCNICO CONSOLIDADO — PROJETO ROTA CERTA

**Aluno:** Giovani Marlon dos Santos Ferreira  
**Disciplina:** Engenharia de Software Guiada por Modelos e IA (AI-MDE) — DR3  
**Avaliação:** AT (Assessment)  
**Data:** Dezembro de 2026

Links (Lovable): 

https://certo-parcel-confirmation.lovable.app
https://courier-completion-compass.lovable.app
https://caminho-certo-rastreio-facil.lovable.app

![alt text](image.png)
![alt text](image-1.png)
![alt text](image-2.png)

Video:

https://youtu.be/B7Mx0CWpWsM

---

## 1. Introdução

Este relatório documenta o desenvolvimento do núcleo do sistema da **Rota Certa Tecnologia**, uma plataforma de entregas. O projeto adotou uma cultura **spec-first** e o uso crítico de ferramentas de Inteligência Artificial (IA) generativa para acelerar a engenharia, garantindo que a IA atue como assistente e não como substituta do julgamento técnico e das regras de negócio.

## 2. Bloco 1: Fundamentos, Especificação e Geração de Código (Exercícios 1–3)

### Decisão técnica: Spec-First

Adotamos a especificação estruturada (*Spec-First*) em vez do *vibe coding*.

**Justificativa:** A IA tende a preencher lacunas com padrões presentes em seus dados de treinamento. No Exercício 1, ao gerar código sem uma especificação, a IA inventou uma stack (Spring Boot em vez de Python) e omitiu a autenticação. Com a especificação, geramos um código FastAPI com validações de data e autenticação.

### Auditoria e ciclo iterativo

A IA tentou inserir tarefas não previstas — como parâmetros configuráveis — na decomposição da janela de entrega. Isso mostrou a necessidade do ciclo iterativo:

**Planejar → Gerar → Revisar.**

### Revisão crítica de código

No cálculo de custo, a IA gerou uma falha de negócio (não aplicava a tarifa mínima) e uma falha grave de segurança (SQL Injection usando *f-string*).

**Decisão:** O código foi corrigido usando `SQLAlchemy text` com consulta parametrizada, e a especificação foi atualizada para incluir a regra da tarifa mínima.

## 3. Bloco 2: Gestão de Contexto, Erros e Refatoração (Exercícios 4–6)

### Catálogo de erros e contexto

Identificamos que a IA, sem contexto suficiente, pode inventar dados e componentes — como geocodificadores inexistentes. A solução foi aplicar a técnica de **Contexto Reduzido**, enviando à IA apenas os trechos relevantes de modelo, serviço e endpoint.

### Pair programming

A construção da atribuição automática de entregador foi feita em quatro rodadas de *pair programming*, o que garantiu que o código final respeitasse as regras de distância (Haversine) e concorrência.

### Refatoração e agentes autônomos

A IA sugeriu uma refatoração adequada para o cálculo de custo. No entanto, decidimos **não delegar tarefas financeiras a agentes autônomos (Nível 3) sem supervisão humana**. O risco de regressão silenciosa em cálculos financeiros é inaceitável.

## 4. Bloco 3: Prototipagem Low-Code e Full-Stack (Exercícios 7–9)

### TDD no Low-Code

Utilizamos as plataformas **Lovable** e **Vercel v0** para criar a tela de confirmação de entrega. O TDD fez com que a IA implementasse validações reais.

**Decisão:** O Lovable passou em 8 de 10 testes (validou o padrão dos Correios e tratou duplo clique), enquanto o V0 passou em 6 de 10 (apresentou uma UI melhor, mas validação genérica). O Lovable foi escolhido para regras de negócio.

### Avaliação arquitetural e Full-Stack

Construímos um painel administrativo no Lovable e o integramos ao banco **Neon**. Identificamos limitações importantes no esquema do Lovable, que incentiva tabelas planas, sem chaves estrangeiras e sem migrações versionadas.

**Decisão:** O protótipo atende à validação rápida, mas telas públicas e regras complexas devem ser migradas para o backend próprio em FastAPI.

## 5. Bloco 4: Automação com IA, RAG e Agentes Autônomos (Exercícios 10–12)

### Privacidade com LLM local (Ollama)

Para processar relatos com dados pessoais (PII), usamos o modelo local `qwen3:4b`. A IA resumiu o texto em JSON sem expor os dados à nuvem.

**Ressalva:** A privacidade não é absoluta. Criamos uma política de não registrar (*logar*) o texto bruto e de proteger o acesso à máquina host.

### Sistema RAG e DSL

Construímos um assistente RAG com as políticas da empresa. Ele restringiu o vocabulário ao domínio da Rota Certa, evitando alucinações.

**Decisão:** A evolução prevista é substituir a busca por palavras-chave por *embeddings* semânticos, para melhorar a recuperação de informações e automatizar respostas e validações de reembolso.

### Agente autônomo (Aider)

O agente gerou o relatório de falhas, mas precisou de intervenção humana em três pontos: não validou dados vazios, errou a extração da região e inventou um status.

**Decisão:** Tarefas mecânicas e verificáveis podem ser delegadas; tarefas com impacto financeiro exigem supervisão aprofundada.

## 6. Bloco 5: Segurança, Arquitetura e Operações (Exercícios 13–15)

### Segurança e ética

A auditoria encontrou vulnerabilidades, incluindo IDOR e vazamento de dados na página pública. Foi criada uma política de revisão humana obrigatória para código crítico — dados financeiros, informações pessoais identificáveis (PII) e decisões automatizadas — com foco em transparência e mitigação de viés.

### Arquitetura GenAI unificada

O sistema foi desenhado com a seguinte arquitetura:

```text
API Gateway (segurança e rate limit)
        ↓
AI Engine (Ollama, Aider, RAG)
        ↓
Data Layer (Neon + Vector DB)
```

### Pipeline CI/CD e DevSecOps

O pipeline executa testes (`unittest`), build em Docker e análise de segurança (SAST).

Foram definidas três métricas de saúde do sistema:

1. Taxa de correção manual do código gerado por IA após o *merge*.
2. Tempo de deploy.
3. Taxa de falha do RAG em perguntas fora do escopo.

---

**Fim do relatório.**
