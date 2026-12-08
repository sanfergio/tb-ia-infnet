# Exercício 15 — CI/CD e métricas

## Pipeline de CI/CD

O pipeline proposto segue esta sequência:

1. Executar os testes automatizados com `unittest`.
2. Executar SAST para verificar vulnerabilidades no código.
3. Construir a imagem Docker.
4. Realizar o deploy.

```text
Testes (unittest) → SAST → Build (Docker) → Deploy
```

## DevSecOps

O projeto já possui verificação de dependências com `pip-audit` e checagem de vulnerabilidades.

Ainda faltam:

- Adicionar uma varredura de segredos expostos utilizando `trufflehog`.
- Automatizar as verificações de segurança descritas no Exercício 13.

## Métricas

1. **Taxa de código gerado por IA que precisa de correção após o merge:** indica a qualidade dos prompts e dos resultados gerados.
2. **Tempo de deploy:** mede a eficiência do pipeline.
3. **Taxa de falha do RAG em perguntas fora do escopo:** acompanha a confiabilidade do assistente ao lidar com solicitações que não pertencem à sua base de conhecimento.

### Justificativa

Essas métricas ajudam a medir a saúde real do sistema em produção, e não apenas se o código compila ou se o pipeline termina sem erros.
