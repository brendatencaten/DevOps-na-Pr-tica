#!/usr/bin/env bash
set -e

echo "Criando ambiente virtual..."
python -m venv .venv

echo "Ativando ambiente virtual..."
source .venv/bin/activate

echo "Instalando dependências..."
pip install -r requirements.txt

echo "Executando aplicação..."
uvicorn app.main:app --reload
