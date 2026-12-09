# Automação local e privacidade

## Fluxo do Ollama

O pipeline recebe texto de uma reclamação, remove padrões de telefone, e-mail
e endereço e envia apenas o conteúdo sanitizado à API local do Ollama em
`http://localhost:11434/api/generate` (ou à URL configurada no ambiente).
O modelo padrão é `qwen3:4b`; a solicitação pede JSON e desativa streaming. A
resposta é validada para aceitar somente categorias e níveis de urgência
permitidos e um código de rastreamento no padrão esperado. Conteúdo livre,
nomes e endereços retornados pelo modelo não são propagados.

Os testes injetam uma função `post` simulada e verificam a requisição sem
depender de chave de API, download de modelo ou serviço externo. O caminho de
produção continua sendo uma chamada HTTP real para Ollama.

## Latência, custo e qualidade

Execução local evita cobrança por token de um provedor remoto e reduz a
transferência de dados para terceiros. Em contrapartida, o hardware precisa
manter o modelo carregado, atender picos de tráfego e ser monitorado. O
primeiro pedido pode ter latência maior por carregamento do modelo; qualidade e
tempo variam com memória, CPU/GPU, quantização e versão. Uma API gerenciada
pode escalar com menos operação local, mas acrescenta custo variável, latência
de rede e obrigações de avaliação contratual e privacidade.

## Limites da garantia de privacidade

Local não significa automaticamente privado ou seguro. O host pode manter
logs, volumes, backups ou telemetria; usuários internos podem ter acesso
indevido; a sanitização baseada em padrões pode deixar passar formatos
inesperados. O sistema evita registrar o texto bruto, reduz PII antes da
chamada e restringe a saída, mas produção ainda exige testes com formatos
regionais, análise de risco, controle de acesso ao host e política de retenção.
Se a sanitização falhar, não se deve enviar o conteúdo bruto a um provedor
remoto como fallback silencioso.
