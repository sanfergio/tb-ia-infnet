# Exercício 3 — Auditoria da decomposição e do código gerado

## Auditoria da decomposição

A Tarefa 1, referente ao tempo-base calculado por distância, não estava explícita na especificação original. A Tarefa 4, que previa parâmetros configuráveis, foi inserida pela IA.

Foi necessário reescrever a especificação para incluir duas regras:

- Os parâmetros de tempo e distância devem ser configuráveis no banco de dados.
- Endereços que não puderem ser localizados devem gerar erro.

## Ciclo iterativo

O ciclo de trabalho utilizado foi:

1. **Planejar:** ler e compreender a especificação.
2. **Gerar:** solicitar à IA a implementação correspondente.
3. **Revisar:** auditar o código gerado em relação à especificação e aos requisitos de segurança.

Na segunda rodada, foram adicionadas as exceções `EnderecoInvalidoError` e foi corrigida a consulta SQL.

## Revisão do código `calcular_custo`

### Falhas identificadas

- **Falha de especificação:** o código não aplicava a tarifa mínima para distâncias curtas.
- **Falha de segurança:** o código utilizava *f-string* na consulta SQL, criando risco de SQL Injection.

### Correção proposta

```python
from sqlalchemy import text

def calcular_custo(distancia_km, plano_comerciante):
    if not isinstance(plano_comerciante, str) or not plano_comerciante:
        raise ValueError("Plano inválido")

    query = text(
        "SELECT tarifa_km, tarifa_minima FROM planos WHERE nome = :nome"
    )
    result = db.execute(
        query, {"nome": plano_comerciante}
    ).fetchone()

    if not result:
        raise PlanoNaoEncontradoError()

    valor = distancia_km * result.tarifa_km
    return max(valor, result.tarifa_minima)
```

A consulta utiliza um parâmetro nomeado (`:nome`) em vez de interpolar diretamente o valor recebido na instrução SQL. A função também valida o plano e aplica a tarifa mínima por meio de `max()`.

## Ajustes finais na especificação

1. Incluir a regra: plano inexistente deve gerar erro.
2. Incluir a regra: a tarifa mínima deve ser aplicada mesmo para distâncias curtas.
