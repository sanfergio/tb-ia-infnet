# Refatoração, trade-offs e autonomia

## Refatoração segura

A refatoração separa cálculo geográfico, atribuição, estimativa, tarifa e
fronteira HTTP. Essa divisão permite testar cada regra com entradas pequenas e
torna mais visível quando uma alteração muda comportamento. A refatoração de
tarifas representa os campos como `Tarifa`, uma `NamedTuple` imutável, e
mantém a regra do mínimo no mesmo serviço responsável pelo cálculo monetário.
Os testes de comportamento devem passar antes e depois de uma refatoração.

## Quatro trade-offs: IA versus implementação manual

1. **Velocidade e custo de revisão.** Um assistente acelera scaffolding e
   testes mecânicos, mas texto gerado precisa de revisão. Economizar minutos
   na escrita pode aumentar o custo de incidentes se requisitos e permissões
   não forem conferidos.
2. **Padrões gerais e convenções locais.** O modelo conhece padrões comuns,
   mas pode inventar geocodificador, camada de persistência ou estado que não
   existe no projeto. A solução precisa aderir aos contratos e helpers reais.
3. **Exploração e autoridade de produto.** A IA ajuda a revelar requisitos
   ausentes e alternativas. Uma hipótese sua não se transforma em regra
   aprovada; políticas de tarifa e prioridade exigem validação de negócio.
4. **Automação e privacidade.** Um modelo em nuvem pode oferecer escala e
   desempenho, mas envia dados a um terceiro. Ollama local reduz essa
   transferência, embora exija hardware, atualização, controle de acesso e
   proteção dos próprios logs.

## Limites para agentes

Um agente de nível 3 que edita vários arquivos, executa comandos e decide
quando concluir não deve alterar sozinho tarifação, reembolso, pagamentos,
autorização ou decisões com impacto sobre entregadores. Nessas áreas a
aprovação humana do diff e dos resultados é obrigatória. Um agente pode
preparar uma proposta isolada e executar testes em ambiente controlado; a
fusão e a implantação permanecem sob controle humano.

Tarefas mecânicas e reversíveis, como gerar um relatório agregando registros
validados ou atualizar documentação a partir de uma especificação aprovada,
podem receber delegação limitada. O agente deve ter escopo fechado, entradas
tipadas, lista autorizada de estados e saída verificável. Falhas, regiões
desconhecidas e status inválidos são rejeitados, não completados por
inferência.
