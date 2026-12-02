# Exercício 5 — Pair programming para atribuição automática

## Funcionalidade

Atribuir automaticamente um novo ticket ao agente de suporte com menor carga de trabalho no momento.

### Rodada 1 — Definir o contrato

**Pedido:** “Defina a assinatura de uma função `escolher_agente(ticket)` que retorna o `Agente` com menor número de tickets abertos atribuídos. Não implemente ainda, só a assinatura e o que ela precisa receber.”

**Resposta gerada:** `def escolher_agente(ticket) -> Agente: ...`, com docstring indicando que a função consulta o banco.

**Ajuste realizado:** receber `ticket` é desnecessário, pois a função precisa avaliar os agentes e suas cargas. A assinatura foi alterada para:

```python
def escolher_agente(agentes: list[Agente]) -> Agente | None:
    ...
```

Isso reduz o acoplamento com o modelo de ticket e facilita testes.

### Rodada 2 — Lógica de menor carga

**Pedido:** “Implemente `escolher_agente(agentes)` retornando o agente com menor número de tickets abertos. Considere apenas agentes com `ativo=True`. Se a lista estiver vazia, retorne `None`.”

**Código inicialmente gerado:**

```python
def escolher_agente(agentes):
    if not agentes:
        return None
    return min(
        agentes,
        key=lambda a: len([
            t for t in a.tickets if t.status == "aberto"
        ])
    )
```

**Ajuste realizado:** o lambda percorre `a.tickets` em memória. Em produção, a relação pode ser lazy e provocar consultas N+1. A implementação foi direcionada para uma consulta agregada:

```python
from sqlalchemy import func

def cargas_por_agente(agentes_ids: list[int]) -> dict[int, int]:
    if not agentes_ids:
        return {}

    contagem = (
        db.session.query(Ticket.agente_id, func.count(Ticket.id))
        .filter(
            Ticket.agente_id.in_(agentes_ids),
            Ticket.status == "aberto"
        )
        .group_by(Ticket.agente_id)
        .all()
    )
    return {agente_id: qtd for agente_id, qtd in contagem}
```

A seleção pode então usar os IDs dos agentes ativos e as contagens retornadas. Agentes sem tickets abertos precisam receber carga zero.

### Rodada 3 — Desempate

**Pedido:** “Se dois agentes têm a mesma carga, escolha o que recebeu atribuição há mais tempo. Se nunca recebeu, priorize.”

**Resposta gerada:** comparação por `ultima_atribuicao`, com fallback `datetime.min`.

**Ajuste realizado:** `datetime.min` sem timezone pode causar erro ao ser comparado com datas timezone-aware, como `datetime.now(timezone.utc)`. A regra foi definida explicitamente: agentes sem atribuição anterior vêm primeiro; entre os demais, vence a data de atribuição mais antiga. A comparação deve usar valores com timezone consistente.

### Rodada 4 — Concorrência

**Pedido:** “A escolha e a atribuição precisam ser atômicas: dois tickets criados ao mesmo tempo não podem escolher o mesmo agente com base na mesma leitura. Como resolver?”

**Resposta gerada:** sugestão de `SELECT ... FOR UPDATE` no agente escolhido.

**Ajuste realizado:** bloquear apenas o agente escolhido depois de calcular a carga pode não ser suficiente se duas transações fizerem a mesma leitura antes de obter o bloqueio. A solução precisa serializar a decisão de atribuição de forma efetiva.

Uma alternativa é manter uma linha de controle/coordenação para a distribuição e bloqueá-la antes de consultar as cargas e atribuir o ticket. Outra opção é usar isolamento `SERIALIZABLE`, com tratamento e repetição de transações abortadas por conflito de serialização. A escolha e a gravação da atribuição devem ocorrer na mesma transação.

Também é possível usar uma fila de atribuição processada por um único worker. A estratégia escolhida precisa ser validada no banco e na arquitetura reais; apenas declarar uma transação como serializável sem implementar retry e tratar conflitos não resolve todo o problema.

## Diferença em relação a pedir tudo de uma vez

Pedir a funcionalidade completa em um único prompt poderia gerar uma função monolítica que funciona no caminho feliz, mas esconde N+1, desempate mal definido e corrida entre transações. O pair programming força a revisão de cada decisão antes de avançar. Cada rodada funciona como um ponto de inspeção.

A diferença é construir a funcionalidade em etapas verificáveis, em vez de aceitar um bloco grande de código sem discutir seus pressupostos.

## Conclusão

O pair programming com IA foi útil para estruturar a solução, mas as decisões de arquitetura, desempenho e concorrência exigiram intervenção humana. A IA sugeriu caminhos plausíveis; a revisão determinou quais eram adequados ao comportamento esperado do Nimbus Desk.
