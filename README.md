# DevOps na Prática — Fase 1

Projeto profissional desenvolvido para a **Fase 1 — Configuração e Automação Inicial**, contemplando:

- documentação de planejamento;
- aplicação Python com API REST;
- testes automatizados;
- pipeline de Integração Contínua com GitHub Actions;
- scripts de Infraestrutura como Código com Terraform;
- estrutura organizada para evolução em fases futuras.

> Repositório GitHub: **substituir pelo link do seu repositório após criar no GitHub**.

---

## 1. Visão geral

Este projeto implementa uma API simples para consulta de status e cálculo de métricas operacionais. A aplicação foi criada em Python com FastAPI e segue uma estrutura preparada para automação, testes e integração contínua.

A ideia é demonstrar, de forma prática, os principais conceitos da fase inicial de DevOps:

- versionamento de código;
- automação de testes;
- validação de qualidade;
- pipeline de CI;
- preparação de infraestrutura via código.

---

## 2. Estrutura do projeto

```text
devops-fase1-profissional/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   └── services.py
│
├── tests/
│   ├── __init__.py
│   └── test_app.py
│
├── docs/
│   ├── planejamento.md
│   ├── arquitetura.md
│   └── roteiro_video.md
│
├── infra/
│   └── terraform/
│       ├── main.tf
│       ├── variables.tf
│       ├── outputs.tf
│       ├── versions.tf
│       └── README.md
│
├── scripts/
│   ├── run_local.ps1
│   └── run_local.sh
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── pyproject.toml
├── .gitignore
└── README.md
```

---

## 3. Tecnologias utilizadas

- Python 3.12
- FastAPI
- Uvicorn
- Pytest
- Ruff
- GitHub Actions
- Docker
- Terraform

---

## 4. Como executar localmente

### 4.1 Criar ambiente virtual

No Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

No Linux/macOS:

```bash
python -m venv .venv
source .venv/bin/activate
```

### 4.2 Instalar dependências

```bash
pip install -r requirements.txt
```

### 4.3 Rodar a aplicação

```bash
uvicorn app.main:app --reload
```

Depois acesse:

```text
http://127.0.0.1:8000
```

Documentação automática da API:

```text
http://127.0.0.1:8000/docs
```

---

## 5. Como rodar os testes

```bash
pytest -v
```

Com cobertura:

```bash
pytest --cov=app --cov-report=term-missing
```

---

## 6. Como rodar com Docker

```bash
docker compose up --build
```

A aplicação ficará disponível em:

```text
http://127.0.0.1:8000
```

---

## 7. Pipeline de CI

O pipeline está configurado em:

```text
.github/workflows/ci.yml
```

Ele executa automaticamente a cada `push` ou `pull_request` para a branch `main`.

Etapas executadas:

1. checkout do código;
2. configuração do Python;
3. instalação das dependências;
4. verificação de formatação;
5. análise estática;
6. execução dos testes automatizados;
7. geração de cobertura;
8. validação do Dockerfile;
9. validação dos arquivos Terraform.

---

## 8. Infraestrutura como Código

Os arquivos Terraform estão em:

```text
infra/terraform
```

Eles definem uma infraestrutura base em AWS com:

- bucket S3 com versionamento;
- criptografia;
- bloqueio de acesso público;
- tags padronizadas;
- outputs para consulta após provisionamento.

A execução real exige uma conta AWS configurada localmente.

Comandos básicos:

```bash
cd infra/terraform
terraform init
terraform fmt
terraform validate
terraform plan
```

---

## 9. Entrega da fase

A entrega contempla:

- documentação de planejamento;
- pipeline CI funcional com GitHub Actions;
- scripts de infraestrutura como código;
- testes automatizados;
- aplicação versionada e organizada em repositório GitHub.

---

## 10. Próximas evoluções

Possíveis melhorias para fases futuras:

- deploy automatizado;
- ambiente de homologação;
- monitoramento;
- logs centralizados;
- alertas;
- esteira de CD;
- uso de secrets no GitHub Actions;
- publicação de imagem Docker em registry.
