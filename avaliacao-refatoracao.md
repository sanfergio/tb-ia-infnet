# Exercício 7 — Refatoração da notificação por e-mail

## Código acumulado (TP1, com ajustes de sprints)

```python
def notificar_mudanca_status(ticket, status_anterior, status_novo):
    if status_anterior == status_novo:
        return

    destinatarios = []
    if ticket.cliente and ticket.cliente.email and ticket.cliente.pref_notificacao:
        destinatarios.append(ticket.cliente.email)
    if ticket.agente and ticket.agente.email:
        destinatarios.append(ticket.agente.email)

    destinatarios = list(dict.fromkeys(destinatarios))
    if not destinatarios:
        registrar_log("sem_destinatario", ticket.id)
        return

    assunto = f"Ticket {ticket.id}: {status_anterior} -> {status_novo}"
    corpo = (
        f"Olá,\n\nO ticket {ticket.id} mudou de "
        f"{status_anterior} para {status_novo}.\n\n"
        "Atenciosamente,\nEquipe Nimbus"
    )

    try:
        enviar_email(destinatarios, assunto, corpo)
        registrar_log("enviado", ticket.id, status_anterior, status_novo)
    except Exception as erro:
        registrar_log("falha_envio", ticket.id, str(erro))
```

## Refatoração sugerida pela IA

A IA sugeriu extrair três responsabilidades:

- `_destinatarios`: montar e deduplicar a lista de destinatários.
- `_corpo`: montar assunto e corpo da mensagem.
- `notificar_mudanca_status`: coordenar o fluxo de notificação e registrar o resultado.

A IA também sugeriu trocar `list(dict.fromkeys(...))` por `set`. Essa alteração foi rejeitada porque `set` não preserva o contrato de ordenação desejado: cliente primeiro, agente depois.

## Código refatorado aplicado

```python
def _destinatarios(ticket) -> list[str]:
    emails = []

    if ticket.cliente and ticket.cliente.email and ticket.cliente.pref_notificacao:
        emails.append(ticket.cliente.email)

    if ticket.agente and ticket.agente.email:
        emails.append(ticket.agente.email)

    return list(dict.fromkeys(emails))


def _corpo(ticket, status_anterior, status_novo) -> tuple[str, str]:
    assunto = f"Ticket {ticket.id}: {status_anterior} -> {status_novo}"
    corpo = (
        f"Olá,\n\nO ticket {ticket.id} mudou de {status_anterior} "
        f"para {status_novo}.\n\nAtenciosamente,\nEquipe Nimbus"
    )
    return assunto, corpo


def notificar_mudanca_status(ticket, status_anterior, status_novo):
    if status_anterior == status_novo:
        return

    destinatarios = _destinatarios(ticket)
    if not destinatarios:
        registrar_log("sem_destinatario", ticket.id)
        return

    assunto, corpo = _corpo(ticket, status_anterior, status_novo)

    try:
        enviar_email(destinatarios, assunto, corpo)
        registrar_log("enviado", ticket.id, status_anterior, status_novo)
    except Exception as erro:
        registrar_log("falha_envio", ticket.id, str(erro))
```

## Avaliação da qualidade resultante

- **Legibilidade:** melhorou. Cada função tem uma responsabilidade nomeada; o fluxo principal expressa a regra de negócio sem concentrar toda a montagem de strings.
- **Duplicação:** a montagem da mensagem foi centralizada, evitando manter cópias diferentes do mesmo conteúdo em notificações para cliente, agente e lembretes.
- **Aderência às regras originais:** foram mantidas as regras: status repetido não notifica; cliente sem preferência não recebe; agente recebe quando possui e-mail; destinatários duplicados são removidos; falha de envio é registrada sem reverter a mudança de status.
- **Regressão de comportamento evitada:** a sugestão de substituir a lista ordenada por um `set` poderia alterar a ordem dos destinatários. A sugestão foi rejeitada e a ordenação explícita foi preservada.
- **Ponto de atenção:** a função não trata `ticket` nulo porque o chamador garante que o objeto existe. Essa pré-condição deve ser documentada e respeitada pelos pontos de chamada.

## Conclusão

A refatoração melhorou a separação de responsabilidades sem alterar o contrato funcional. O exemplo também mostra que uma sugestão aparentemente equivalente pode modificar um detalhe observável do comportamento. A revisão humana precisa validar não apenas se o código continua executando, mas se preserva a ordem, as condições e os efeitos esperados.
