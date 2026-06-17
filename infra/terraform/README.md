# Infraestrutura como Código — Terraform

Este diretório contém os arquivos Terraform usados para provisionar uma infraestrutura base em AWS.

## Recursos criados

- Bucket S3 para artefatos;
- Versionamento habilitado;
- Criptografia AES256;
- Bloqueio de acesso público;
- Tags padronizadas.

## Pré-requisitos

- Terraform instalado;
- Conta AWS;
- Credenciais AWS configuradas.

## Comandos

```bash
terraform init
terraform fmt
terraform validate
terraform plan
```

Para aplicar de fato a infraestrutura:

```bash
terraform apply
```

Antes de aplicar, altere o valor de `bucket_suffix` em `variables.tf` ou informe via linha de comando:

```bash
terraform plan -var="bucket_suffix=seu-nome-ou-ra"
```
