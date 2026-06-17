"""API principal do projeto DevOps Fase 1."""

from __future__ import annotations

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from app.services import calcular_indicador_disponibilidade, classificar_status


app = FastAPI(
    title="DevOps Fase 1 API",
    description="API exemplo para demonstrar CI, testes automatizados e IaC.",
    version="1.0.0",
)


class DisponibilidadeRequest(BaseModel):
    """Dados necessários para cálculo de disponibilidade."""

    tempo_total: float = Field(..., gt=0, description="Tempo total observado.")
    tempo_indisponivel: float = Field(..., ge=0, description="Tempo indisponível observado.")


class DisponibilidadeResponse(BaseModel):
    """Resposta do cálculo de disponibilidade."""

    disponibilidade_percentual: float
    classificacao: str


@app.get("/")
def home() -> dict[str, str]:
    """Endpoint inicial da aplicação."""
    return {
        "mensagem": "API DevOps Fase 1 em execução.",
        "status": "online",
    }


@app.get("/health")
def health_check() -> dict[str, str]:
    """Endpoint usado para verificação de saúde da aplicação."""
    return {
        "status": "healthy",
        "service": "devops-fase1-api",
    }


@app.post("/disponibilidade", response_model=DisponibilidadeResponse)
def calcular_disponibilidade(payload: DisponibilidadeRequest) -> DisponibilidadeResponse:
    """Calcula a disponibilidade percentual de um serviço."""
    try:
        disponibilidade = calcular_indicador_disponibilidade(
            tempo_total=payload.tempo_total,
            tempo_indisponivel=payload.tempo_indisponivel,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    return DisponibilidadeResponse(
        disponibilidade_percentual=disponibilidade,
        classificacao=classificar_status(disponibilidade),
    )
