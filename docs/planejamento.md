# Documentação de Planejamento — Fase 1

## 1. Nome do projeto

**DevOps na Prática — Fase 1: Configuração e Automação Inicial**

---

## 2. Objetivo do projeto

O objetivo deste projeto é estruturar uma aplicação com práticas iniciais de DevOps, contemplando versionamento, automação de testes, pipeline de integração contínua e infraestrutura como código.

A proposta é criar uma base profissional para que o projeto possa evoluir futuramente para entrega contínua, deploy automatizado e monitoramento.

---

## 3. Escopo da fase 1

A fase 1 contempla:

- criação de uma aplicação simples em Python;
- organização do código em uma estrutura limpa;
- criação de testes automatizados;
- configuração de pipeline de CI no GitHub Actions;
- criação de scripts de infraestrutura como código usando Terraform;
- documentação do planejamento, objetivos, requisitos e arquitetura.

---

## 4. Requisitos funcionais

| Código | Requisito | Descrição |
|---|---|---|
| RF01 | Endpoint inicial | A API deve disponibilizar uma rota inicial com status da aplicação. |
| RF02 | Health check | A API deve disponibilizar uma rota para verificação de saúde. |
| RF03 | Cálculo de disponibilidade | A API deve calcular o percentual de disponibilidade de um serviço. |
| RF04 | Classificação operacional | A API deve classificar o status com base na disponibilidade calculada. |

---

## 5. Requisitos não funcionais

| Código | Requisito | Descrição |
|---|---|---|
| RNF01 | Testabilidade | O projeto deve possuir testes automatizados. |
| RNF02 | Automação | O projeto deve executar validações automaticamente via GitHub Actions. |
| RNF03 | Padronização | O código deve passar por análise estática e verificação de formatação. |
| RNF04 | Portabilidade | A aplicação deve poder ser executada localmente e em container Docker. |
| RNF05 | Infraestrutura como código | A infraestrutura deve ser declarada em arquivos Terraform. |
| RNF06 | Documentação | O projeto deve conter documentação técnica e instruções de uso. |

---

## 6. Plano de integração contínua

O pipeline de CI será executado automaticamente em eventos de `push` e `pull_request`.

Etapas planejadas:

1. clonar o repositório;
2. configurar Python;
3. instalar dependências;
4. verificar formatação com Ruff;
5. executar análise estática com Ruff;
6. rodar testes automatizados com Pytest;
7. validar cobertura mínima;
8. construir imagem Docker;
9. validar arquivos Terraform.

---

## 7. Infraestrutura necessária

A infraestrutura proposta para esta fase é uma base inicial em AWS, declarada com Terraform.

Recursos definidos:

- bucket S3 para armazenamento de artefatos;
- versionamento de objetos;
- criptografia no lado do servidor;
- bloqueio de acesso público;
- padronização de tags.

A aplicação ainda não é publicada automaticamente nesta fase, pois o foco está na configuração e automação inicial.

---

## 8. Estratégia de testes

Os testes automatizados validam:

- funcionamento da rota inicial;
- funcionamento do health check;
- cálculo correto da disponibilidade;
- classificação do status operacional;
- tratamento de entradas inválidas.

Ferramentas utilizadas:

- Pytest;
- TestClient do FastAPI;
- pytest-cov para cobertura.

---

## 9. Link do repositório

Substituir após criar o repositório no GitHub:

```text
https://github.com/SEU-USUARIO/devops-fase1-profissional
```

---

## 10. Critérios de aceite

A fase será considerada concluída quando:

- o projeto estiver versionado no GitHub;
- a documentação estiver disponível no repositório;
- o pipeline de CI estiver configurado e executando;
- os testes automatizados estiverem passando;
- os arquivos Terraform estiverem criados e validados;
- o README apresentar instruções claras de execução.
