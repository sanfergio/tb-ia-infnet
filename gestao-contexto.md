# Exercício 3 — Pacote de contexto enxuto

## Funcionalidade escolhida

**Fechar ticket com comentário de resolução.** A funcionalidade toca modelo, serviço e rota, por isso exige contexto suficiente para manter os contratos existentes sem enviar o projeto inteiro à IA.

## Trechos incluídos no pacote

Do arquivo `models/ticket.py`, apenas os campos relevantes:

```python
class Ticket(Base):
    __tablename__ = "tickets"
    id = Column(Integer, primary_key=True)
    cliente_id = Column(Integer, ForeignKey("clientes.id"), nullable=False)
    status = Column(String(20), nullable=False, default="aberto")
    resolvido_em = Column(DateTime(timezone=True), nullable=True)
    resolucao = Column(Text, nullable=True)
```

Do arquivo `services/ticket_service.py`, apenas a assinatura e o padrão de acesso:

```python
class TicketService:
    @staticmethod
    def buscar_do_cliente(ticket_id: int, cliente_id: int) -> Ticket | None:
        return Ticket.query.filter_by(
            id=ticket_id,
            cliente_id=cliente_id
        ).first()
```

Da rota `routes/ticket_routes.py`, apenas o padrão de endpoint existente:

```python
@tickets_bp.patch("/tickets/<int:ticket_id>/status")
@auth_required
def update_status(ticket_id):
    ...
    return jsonify({...}), 200
```

## Trechos descartados deliberadamente

- **Imports, `__repr__` e métodos não usados do modelo:** não afetam diretamente a alteração.
- **Outros métodos do `TicketService`, como listar e criar:** não são chamados pela nova funcionalidade.
- **Rotas de criação e listagem:** o padrão relevante é o endpoint PATCH existente.
- **Migrações Alembic, testes, configuração de logging e fixtures:** podem ser consultados em uma etapa posterior, caso a implementação exija alteração de schema, cobertura ou configuração.
- **Modelos de `Cliente` e `Agente`:** a alteração não os modifica diretamente. Se algum dado deles for necessário no retorno, deve-se incluir apenas o contrato relevante.

A curadoria não significa ignorar dependências reais. Antes de implementar, é necessário confirmar se os campos já existem no banco, se o serviço está disponível e se há regras adicionais de autorização ou transação.

## Prompt enviado com esse pacote

> Com base nos trechos abaixo, implemente o endpoint `PATCH /tickets/{id}/fechar` que recebe `resolucao` (texto obrigatório, de 10 a 2000 caracteres), só permite fechar ticket do cliente autenticado e só permite fechar se o status atual for `em_andamento`. Grave `resolvido_em` em UTC e `resolucao`. Retorne 404 se não encontrar o ticket, 409 se o status for inválido e 400 se `resolucao` for inválida. Siga o padrão do endpoint PATCH `/tickets/{id}/status` mostrado. Faça a alteração respeitando a transação existente e indique quais testes devem ser adicionados.

## Estratégia para projeto maior

- **Contexto por tarefa, não por projeto:** cada alteração carrega apenas os arquivos e trechos que realmente toca, delimitados por marcadores como `# --- trecho relevante ---`. O pacote pode ser descartado depois do merge.
- **Mapa de dependências por módulo:** manter um `context-map.md` por módulo (tickets, billing, auth), indicando “se mexer em X, leia Y e Z”. Atualizar o mapa quando um PR alterar as fronteiras.
- **Versionamento do pacote junto do PR:** registrar no corpo do PR quais arquivos e trechos serviram de contexto. Isso facilita a revisão e a reutilização na próxima tarefa.
- **Limite de tokens por pacote:** definir um teto, por exemplo 4 mil tokens. Se ultrapassar, avaliar dividir a tarefa em etapas, sem remover dependências necessárias apenas para respeitar o limite.
- **Poda periódica:** a cada sprint, revisar o mapa de contexto e remover referências obsoletas ou trechos que deixaram de representar o projeto.

## Conclusão

Um pacote de contexto enxuto reduz ruído e aumenta a chance de a IA seguir os padrões do Nimbus Desk. O objetivo não é fornecer o mínimo possível a qualquer custo, mas fornecer o mínimo suficiente para preservar contratos, dependências e regras relevantes.
