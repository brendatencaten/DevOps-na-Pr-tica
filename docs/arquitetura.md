# Arquitetura do Projeto

## 1. Visão geral

A arquitetura do projeto foi pensada para ser simples, organizada e profissional, permitindo fácil manutenção e evolução.

O projeto possui quatro camadas principais:

1. aplicação;
2. testes;
3. automação;
4. infraestrutura como código.

---

## 2. Componentes

```text
Usuário/Cliente
     |
     v
API FastAPI
     |
     v
Camada de serviços
     |
     v
Regras de cálculo e classificação
```

---

## 3. Pipeline de CI

```text
Push ou Pull Request
        |
        v
GitHub Actions
        |
        +--> Instala dependências
        |
        +--> Verifica formatação
        |
        +--> Executa análise estática
        |
        +--> Roda testes automatizados
        |
        +--> Gera cobertura
        |
        +--> Valida build Docker
        |
        +--> Valida Terraform
```

---

## 4. Infraestrutura como Código

A infraestrutura definida com Terraform cria uma base para armazenamento de artefatos em nuvem, incluindo segurança básica com criptografia e bloqueio de acesso público.

---

## 5. Justificativa técnica

O uso de FastAPI permite criar uma API moderna, leve e de fácil documentação.

O uso de Pytest garante testes automatizados simples e objetivos.

O GitHub Actions permite integrar o código automaticamente a cada alteração.

O Terraform permite documentar e versionar a infraestrutura da mesma forma que o código da aplicação.
