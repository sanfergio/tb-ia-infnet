# Exercício 8 — Pair programming para histórico de interações

## Sessão de pair programming

### Rodada 1 — Modelo

**Pedido:** “Defina o modelo `HistoricoInteracao` com `id`, `ticket_id`, `tipo` (`status` ou `comentario`), `valor_anterior`, `valor_novo`, `autor_id` e `criado_em`.”

A IA gerou o modelo usando `String` para o campo `tipo`. O ajuste foi substituir a validação informal por um enum ou uma constraint no banco, garantindo que apenas os valores permitidos sejam armazenados. A escolha entre enum e constraint depende das convenções e da estratégia de migração do projeto.

### Rodada 2 — Serviço

**Pedido:** “Crie `registrar_status(ticket, anterior, novo, autor_id)` e `registrar_comentario(ticket, texto, autor_id)`, ambos gravando histórico.”

A IA gerou duas funções com trechos duplicados. O ajuste foi extrair uma função interna:

```python
def _registrar(ticket, tipo, anterior, novo, autor_id):
    ...
```

As funções públicas passam a chamar esse método, mantendo nomes específicos para cada tipo de interação e centralizando a persistência.

### Rodada 3 — Gatilho

**Pedido:** “Garanta que toda mudança de status passe pelo serviço de histórico, mesmo quando vier de outro serviço.”

A IA sugeriu um decorator no `TicketService`. O ajuste foi preferir uma chamada explícita no serviço responsável pela mudança de status. O decorator poderia esconder uma dependência importante e dificultar o entendimento do fluxo e dos testes.

A regra é que todos os caminhos de alteração de status devem passar pelo mesmo serviço de domínio ou por uma operação transacional comum, evitando atualizações diretas que não gerem histórico.

### Rodada 4 — Consulta

**Pedido:** “Crie o endpoint `GET /tickets/{id}/historico` com paginação e ordenação por `criado_em` desc.”

A IA gerou uma consulta sem paginação. O ajuste incluiu `limit` e `offset`, validação dos parâmetros e teste de borda. A consulta também deve restringir o ticket ao cliente ou usuário autorizado, conforme o modelo de permissões do Nimbus Desk.

## Estratégia de refatoração assistida por IA para o histórico

### Quando acionar

1. **Após os testes passarem, antes do PR:** refatorar legibilidade e duplicação, como extração de funções e renomeação. Os testes verdes funcionam como rede de segurança, embora não garantam ausência de regressões.
2. **Antes de adicionar um novo tipo de interação:** por exemplo, anexo ou menção. Avaliar se `_registrar` pode acomodar o novo tipo sem duplicação e sem enfraquecer as validações.
3. **Quando o arquivo de histórico crescer ou acumular responsabilidades:** por exemplo, ao ultrapassar aproximadamente 150 linhas ou concentrar escrita, consulta e regras de apresentação. O tamanho é um sinal para avaliação, não uma regra automática.
4. **Evitar refatorar durante a estabilização de uma sprint sem necessidade:** mudanças estruturais simultâneas a correções funcionais aumentam o risco e dificultam identificar a origem de regressões.

### O que priorizar na revisão do código gerado

- **Fronteira transacional:** o registro de histórico e a mudança de status precisam participar da mesma transação. Se o histórico falhar, a mudança de status não deve ser confirmada isoladamente.
- **Idempotência:** registrar duas vezes o mesmo evento pode criar histórico duplicado. Revisar gatilhos, retries e possíveis chaves de idempotência.
- **Ordenação e paginação:** uma consulta por ticket ordenada por `criado_em` pode exigir índice composto, por exemplo em `(ticket_id, criado_em)`. A decisão deve ser confirmada pelo plano de consulta e pelo banco utilizado.
- **Autor:** `autor_id` deve vir do contexto autenticado, e não de um valor livre enviado no payload, evitando falsificação de autoria.
- **Retenção e LGPD:** histórico pode conter dados pessoais. Definir política de retenção, acesso, anonimização ou expurgo conforme as obrigações aplicáveis.

## Uso da IA na refatoração

A IA recebe o código e os testes para sugerir mudanças, mas a aplicação é feita de forma controlada e seguida pela execução da suíte de testes. A IA costuma ajudar na extração de funções e renomeação; mudanças de contrato, ordenação, transações e idempotência exigem análise humana cuidadosa.

## Conclusão

O histórico de interações é uma funcionalidade transversal: precisa manter consistência com as alterações de ticket, preservar autoria e oferecer consulta segura e eficiente. O pair programming ajuda a dividir o problema em decisões menores, enquanto a revisão humana garante que as fronteiras transacionais e as regras de integridade sejam respeitadas.
