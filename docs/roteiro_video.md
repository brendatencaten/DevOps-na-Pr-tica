# Roteiro para Vídeo Tutorial

## 1. Introdução

Apresentar o objetivo do projeto:

"Este projeto foi desenvolvido para a Fase 1 de DevOps, com foco em configuração inicial, integração contínua, testes automatizados e infraestrutura como código."

---

## 2. Mostrar estrutura do projeto

Abrir o VS Code e mostrar as pastas:

- app;
- tests;
- docs;
- infra/terraform;
- .github/workflows.

Explicar brevemente a função de cada uma.

---

## 3. Mostrar a aplicação

Abrir o arquivo:

```text
app/main.py
```

Explicar que ele contém:

- rota inicial;
- health check;
- endpoint de cálculo de disponibilidade.

---

## 4. Rodar o projeto localmente

Executar:

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Abrir no navegador:

```text
http://127.0.0.1:8000/docs
```

---

## 5. Rodar os testes

Executar:

```bash
pytest -v
```

Mostrar que os testes passaram.

---

## 6. Mostrar o pipeline CI

Abrir:

```text
.github/workflows/ci.yml
```

Explicar as etapas:

- instalação;
- lint;
- testes;
- Docker build;
- validação Terraform.

---

## 7. Mostrar Terraform

Abrir:

```text
infra/terraform/main.tf
```

Explicar que a infraestrutura está declarada como código.

---

## 8. Encerramento

Finalizar explicando que o projeto atende aos requisitos:

- documentação;
- pipeline configurado;
- scripts de infraestrutura como código;
- testes automatizados integrados.
