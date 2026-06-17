Write-Host "Criando ambiente virtual..."
python -m venv .venv

Write-Host "Ativando ambiente virtual..."
.\.venv\Scripts\Activate.ps1

Write-Host "Instalando dependências..."
pip install -r requirements.txt

Write-Host "Executando aplicação..."
uvicorn app.main:app --reload
