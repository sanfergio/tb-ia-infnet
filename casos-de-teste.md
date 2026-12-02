# Exercício 6 — Casos de teste da atribuição automática

## Especificação consolidada do Exercício 5

- Escolher agente ativo com menor número de tickets abertos.
- Em caso de empate, priorizar o agente com atribuição mais antiga.
- Agente que nunca recebeu atribuição tem prioridade no desempate.
- Sem agentes ativos: não atribuir e registrar log.
- Com apenas um agente ativo: atribuir a ele.
- Com vários agentes e cargas diferentes: escolher o de menor carga.
- Concorrência: duas criações simultâneas não podem tomar a decisão com base na mesma leitura desatualizada e provocar uma distribuição inconsistente.

## Casos de teste propostos

```python
def test_atribui_ao_agente_com_menor_carga():
    # 3 agentes, cargas 2, 1 e 3 -> escolhe o de carga 1
    ...

def test_atribui_quando_apenas_um_agente_ativo():
    # 1 agente ativo -> escolhe ele
    ...

def test_nao_atribui_quando_nenhum_agente_ativo():
    # 0 agentes ativos -> retorna None e registra log
    ...

def test_desempate_por_ultima_atribuicao():
    # 2 agentes com mesma carga -> escolhe o que recebeu atribuição há mais tempo
    ...

def test_agente_nunca_atribuido_tem_prioridade_no_desempate():
    # 2 agentes com mesma carga -> prioriza quem nunca recebeu atribuição
    ...

def test_concorrencia_preserva_consistencia_da_atribuicao():
    # 2 tickets simultâneos e 2 agentes livres -> decisões serializadas
    ...

def test_agente_inativo_e_ignorado():
    # agente com menor carga, mas inativo -> não é escolhido
    ...
```

## Execução e resultado observado

| Caso | Resultado | Observação |
|---|---|---|
| Menor carga | Passou | — |
| Apenas um agente | Passou | — |
| Nenhum agente ativo | **Falhou inicialmente** | A implementação levantava `ValueError` em vez de retornar `None`; corrigida |
| Desempate por última atribuição | Passou | — |
| Nunca atribuído tem prioridade | **Falhou inicialmente** | `datetime.min` sem timezone quebrava a comparação; corrigido no Exercício 5, rodada 3 |
| Concorrência | **Falhou inicialmente** | A primeira versão permitia que duas operações escolhessem o mesmo agente com base na mesma leitura; necessário controle transacional |
| Agente inativo ignorado | Passou | — |

*Observação: a tabela registra os resultados da execução descrita no exercício. Os corpos dos testes foram representados por reticências no material de origem; portanto, os resultados não devem ser interpretados como uma suíte reproduzível sem a implementação e o ambiente de testes correspondentes.*

## Motivo das falhas

As duas primeiras falhas vieram de suposições do assistente sobre o estado inicial (`ValueError` em vez de `None`) e sobre o tipo de data (`datetime.min` naive). A terceira veio da ausência de controle transacional, que só aparece quando operações concorrentes são testadas.

Esses casos demonstram por que a leitura superficial do código não é suficiente: os problemas surgem em estados de borda e sob condições que não aparecem em uma chamada isolada.

## Conclusão

Os testes complementam a revisão humana ao transformar requisitos em comportamentos verificáveis. Para a atribuição automática, não basta testar a escolha do agente com menor carga: é necessário validar agentes inativos, ausência de agentes, desempates e concorrência no banco de dados utilizado pela aplicação.
