"""Testes da API e da camada de serviços."""

from fastapi.testclient import TestClient
import pytest

from app.main import app
from app.services import calcular_indicador_disponibilidade, classificar_status


client = TestClient(app)


def test_home_deve_retornar_api_online():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["status"] == "online"


def test_health_check_deve_retornar_healthy():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "healthy",
        "service": "devops-fase1-api",
    }


def test_calculo_disponibilidade_deve_retornar_classificacao_excelente():
    response = client.post(
        "/disponibilidade",
        json={
            "tempo_total": 100,
            "tempo_indisponivel": 1,
        },
    )

    assert response.status_code == 200
    assert response.json() == {
        "disponibilidade_percentual": 99.0,
        "classificacao": "excelente",
    }


def test_calculo_disponibilidade_deve_rejeitar_tempo_indisponivel_maior_que_total():
    response = client.post(
        "/disponibilidade",
        json={
            "tempo_total": 10,
            "tempo_indisponivel": 20,
        },
    )

    assert response.status_code == 400
    assert "não pode ser maior" in response.json()["detail"]


@pytest.mark.parametrize(
    ("tempo_total", "tempo_indisponivel", "esperado"),
    [
        (100, 0, 100.0),
        (100, 5, 95.0),
        (200, 20, 90.0),
        (80, 20, 75.0),
    ],
)
def test_calcular_indicador_disponibilidade(tempo_total, tempo_indisponivel, esperado):
    assert calcular_indicador_disponibilidade(tempo_total, tempo_indisponivel) == esperado


@pytest.mark.parametrize(
    ("disponibilidade", "classificacao"),
    [
        (99.0, "excelente"),
        (97.0, "adequado"),
        (91.0, "atenção"),
        (80.0, "crítico"),
    ],
)
def test_classificar_status(disponibilidade, classificacao):
    assert classificar_status(disponibilidade) == classificacao


def test_calcular_indicador_deve_rejeitar_tempo_total_invalido():
    with pytest.raises(ValueError, match="maior que zero"):
        calcular_indicador_disponibilidade(0, 0)
