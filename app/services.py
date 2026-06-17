"""Camada de serviços da aplicação."""

from __future__ import annotations


def calcular_indicador_disponibilidade(tempo_total: float, tempo_indisponivel: float) -> float:
    """Calcula o percentual de disponibilidade de um serviço."""
    if tempo_total <= 0:
        raise ValueError("O tempo total deve ser maior que zero.")

    if tempo_indisponivel < 0:
        raise ValueError("O tempo indisponível não pode ser negativo.")

    if tempo_indisponivel > tempo_total:
        raise ValueError("O tempo indisponível não pode ser maior que o tempo total.")

    disponibilidade = ((tempo_total - tempo_indisponivel) / tempo_total) * 100
    return round(disponibilidade, 2)


def classificar_status(disponibilidade: float) -> str:
    """Classifica o status operacional com base na disponibilidade."""
    if disponibilidade >= 99:
        return "excelente"

    if disponibilidade >= 95:
        return "adequado"

    if disponibilidade >= 90:
        return "atenção"

    return "crítico"
