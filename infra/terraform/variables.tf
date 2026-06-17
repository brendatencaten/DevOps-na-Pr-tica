variable "project_name" {
  description = "Nome do projeto usado para nomear recursos."
  type        = string
  default     = "devops-fase1"
}

variable "environment" {
  description = "Ambiente de implantação."
  type        = string
  default     = "dev"

  validation {
    condition     = contains(["dev", "staging", "prod"], var.environment)
    error_message = "O ambiente deve ser dev, staging ou prod."
  }
}

variable "aws_region" {
  description = "Região AWS."
  type        = string
  default     = "us-east-1"
}

variable "bucket_suffix" {
  description = "Sufixo único para evitar conflito global de nome do bucket S3."
  type        = string
  default     = "substituir-por-seu-nome-ou-ra"
}
