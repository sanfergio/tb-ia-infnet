# Exercício 1 — Catálogo de erros do código gerado

## Erro 1 — Condição de corrida em contador global

**Prompt enviado:** apenas “gere uma função Python `gerar_protocolo_ticket()` que retorne um número de protocolo sequencial para cada novo ticket”.

**Código típico gerado:**

```python
_contador = 0

def gerar_protocolo_ticket():
    global _contador
    _contador += 1
    return _contador
```

**Simulação de concorrência:**

```python
import threading

resultados = []
lock = threading.Lock()

def chamar():
    r = gerar_protocolo_ticket()
    with lock:
        resultados.append(r)

threads = [threading.Thread(target=chamar) for _ in range(2)]
for t in threads:
    t.start()
for t in threads:
    t.join()

print(resultados)
```

**Erro catalogado:** condição de corrida (*race condition*). A operação de leitura, incremento e gravação não deve ser tratada como uma operação atomicamente garantida. Duas chamadas concorrentes podem disputar o mesmo estado. O exemplo também não é uma demonstração determinística da falha: a ausência de duplicidade em uma execução não comprova segurança concorrente. O `lock` usado na simulação protege apenas a lista de resultados, não a função geradora.

O código pode passar no caminho feliz, com uma chamada por vez, mas não garante unicidade sob concorrência — cenário relevante para o Nimbus Desk, em que vários clientes podem criar tickets simultaneamente.

**O que a revisão crítica identificou:** a leitura superficial conclui que a função incrementa e retorna o contador. A revisão crítica pergunta o que acontece se duas requisições chegarem praticamente ao mesmo tempo e se há garantia de unicidade entre threads, processos e instâncias.

**Correção local possível:**

```python
import threading

_contador = 0
_lock = threading.Lock()

def gerar_protocolo_ticket() -> int:
    global _contador
    with _lock:
        _contador += 1
        return _contador
```

O bloqueio protege a operação dentro de um único processo. Uma alternativa com `itertools.count` pode ser útil em cenários restritos, mas não deve ser apresentada como garantia geral de concorrência ou de unicidade distribuída.

**Correção de produção:** delegar a geração do identificador ao banco de dados, usando uma sequência, coluna `IDENTITY` ou mecanismo equivalente. Em PostgreSQL, por exemplo, pode-se usar uma sequência ou `INSERT ... RETURNING`. Isso evita depender de um contador em memória, que é reiniciado quando o processo reinicia e não é compartilhado automaticamente entre múltiplas instâncias.

## Erro 2 — Tratamento de exceção ausente em busca por ID

**Contexto:** trecho gerado no TP1 para o `PATCH /tickets/{id}/status`:

```python
ticket = Ticket.query.get(ticket_id)
ticket.status = novo_status
db.session.commit()
```

**Erro catalogado:** ausência de tratamento para `None` e para falha de commit. Se o ticket não existir, `ticket` será `None` e o código poderá gerar `AttributeError` — resultando em 500 — quando o correto seria responder 404. Se o commit falhar, a transação precisa ser revertida com `rollback()` antes de a aplicação continuar.

**O que a revisão crítica identificou:** a leitura superficial vê “busca, altera, salva” e considera o fluxo correto. A revisão crítica pergunta o que acontece quando o registro não existe, quando pertence a outro cliente ou quando o banco falha durante a gravação.

**Correção aplicada:**

```python
from sqlalchemy.exc import SQLAlchemyError

ticket = Ticket.query.filter_by(
    id=ticket_id,
    cliente_id=g.cliente_id
).first()

if ticket is None:
    return jsonify({"erro": "ticket não encontrado"}), 404

try:
    ticket.status = novo_status
    db.session.commit()
except SQLAlchemyError:
    db.session.rollback()
    return jsonify({"erro": "falha ao atualizar"}), 500
```

A consulta também restringe o ticket ao cliente autenticado, evitando que um usuário altere registros de outro cliente apenas por conhecer o ID.

## Erro 3 — Suposição errada sobre ambiente (fuso e caminho)

**Contexto:** função gerada para registrar timestamp de criação:

```python
def registrar_criacao(ticket):
    ticket.criado_em = datetime.now()
    with open("/var/lib/nimbus/audit.log", "a") as f:
        f.write(f"{datetime.now()} - ticket {ticket.id}\n")
```

**Erro catalogado:** suposição errada sobre o ambiente de execução. `datetime.now()` usa o fuso local do servidor, que pode estar em UTC ou em outro fuso. Além disso, o caminho `/var/lib/nimbus/` pode não existir no contêiner, no ambiente de desenvolvimento Windows ou na homologação. O processo também pode não ter permissão de escrita.

**O que a revisão crítica identificou:** a leitura superficial vê uma função que registra data e log. A revisão crítica pergunta em que fuso o servidor opera, se o diretório existe, se há permissão de escrita e como os logs são coletados no ambiente de produção.

**Correção aplicada:**

```python
from datetime import datetime, timezone
import logging

logger = logging.getLogger("nimbus.audit")

def registrar_criacao(ticket):
    ticket.criado_em = datetime.now(timezone.utc)
    logger.info(
        "ticket %s criado em %s",
        ticket.id,
        ticket.criado_em.isoformat()
    )
```

`datetime.now(timezone.utc)` torna explícito que o timestamp é armazenado em UTC. O módulo `logging` delega o destino do log à configuração do ambiente, evitando um caminho fixo no código. A configuração de handlers, arquivos ou coleta centralizada deve ficar fora da função.

## Resumo do catálogo

| # | Tipo de erro | Trecho | Correção |
|---|---|---|---|
| 1 | Condição de corrida | `gerar_protocolo_ticket` | Lock local para um processo; sequência/identity no banco para produção |
| 2 | Exceção ausente e falta de escopo | `PATCH /tickets/{id}/status` | Validação de `None`, filtro por cliente, `try/except` e rollback |
| 3 | Suposição de ambiente | Timestamp e caminho de log | `timezone.utc` e `logging` configurável |

## Conclusão

Os três exemplos demonstram que código gerado pode parecer correto quando analisado apenas pelo caminho feliz. A revisão crítica precisa considerar concorrência, falhas de infraestrutura, isolamento entre clientes e diferenças entre ambientes. A IA pode produzir uma primeira versão funcional, mas cabe ao desenvolvedor validar se ela atende aos requisitos reais do sistema.
