# Exercício 4 — Mesma alteração com contexto fragmentado

## Fragmentos enviados

Os trechos abaixo foram enviados propositalmente sem relação clara entre si:

```python
# fragmento solto 1
def fechar(ticket, texto):
    ticket.status = "fechado"
    ticket.resolucao = texto

# fragmento solto 2
resolvido_em = datetime.now()

# fragmento solto 3 (de outro arquivo, sem contexto)
class Ticket:
    id: int
    status: str
```

**Prompt:** “Implemente o endpoint de fechar ticket com base nesses fragmentos.”

## Código gerado com contexto fragmentado

```python
@app.route("/tickets/<int:id>/fechar", methods=["PATCH"])
def fechar_ticket(id):
    texto = request.json["resolucao"]
    t = Ticket.query.get(id)
    fechar(t, texto)
    t.resolvido_em = datetime.now()
    db.session.commit()
    return {"ok": True}
```

## Comparação com o código do Exercício 3

Há quatro formas concretas de degradação:

1. **Nomes e padrões inconsistentes com o projeto.** O endpoint do Exercício 3 usou `ticket_id`, `@auth_required` e `jsonify` com status HTTP explícito. O código fragmentado usa `id`, não aplica o decorador de autenticação e retorna um dicionário sem definir explicitamente o status. Isso quebra convenções e dificulta a revisão.
2. **Reimplementação do que já existia.** O código fragmentado faz `Ticket.query.get(id)` sem escopo de cliente, ignorando o método `buscar_do_cliente`. Isso pode permitir acesso indevido a tickets de outros clientes (IDOR). O Exercício 3 forneceu o serviço existente para reutilização.
3. **Suposição errada sobre tipos e regras.** O código não valida `resolucao` (10–2000 caracteres), não verifica se o ticket está `em_andamento` e usa `datetime.now()` sem timezone explícito.
4. **Falta de contrato de erro.** O código não trata ticket inexistente (`None`) nem payload sem `resolucao`; ambos podem provocar exceções e respostas 500 em vez de 404 ou 400.

## Conclusão da comparação

A fragmentação não apenas piorou a qualidade do código: ela apagou informações sobre decisões e mecanismos que o projeto já tinha resolvido. O contexto enxuto do Exercício 3 exigiu curadoria antes do prompt, mas aumentou a aderência ao projeto. O contexto fragmentado reduziu o esforço inicial e transferiu o custo para a revisão, correção e padronização posteriores.

## Aprendizado

Fornecer contexto não significa enviar arquivos aleatórios em grande quantidade. É necessário preservar as relações entre modelo, serviço, rota, autenticação e regras de negócio. Um conjunto pequeno, mas coerente, costuma ser mais útil do que fragmentos isolados.
