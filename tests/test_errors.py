
import json

import pytest

from src.sales_agent.sales_agent import analyze_lead


@pytest.fixture
def valid_lead():
    return {
        "name": "João Silva",
        "company": "Empresa Exemplo",
        "email": "joao@empresa.com",
        "segment": "Tecnologia",
        "product_interest": "Automação comercial",
        "need": "Melhorar o processo de vendas"
    }


@pytest.fixture
def settings():
    return {
        "model": "openai/gpt-oss-20b",
        "temperature": 0.7,
        "max_output_tokens": 1500
    }


def test_devel_service_error(valid_lead, settings, monkeypatch):
    def simulate_error(prompt, settings):
        raise RuntimeError("Serviço Devel indisponível.")

    monkeypatch.setattr(
        "src.sales_agent.sales_agent.call_devel_llm",
        simulate_error
    )

    with pytest.raises(RuntimeError, match="Devel indisponível"):
        analyze_lead(valid_lead, settings)


def test_invalid_json_response(valid_lead, settings, monkeypatch):
    monkeypatch.setattr(
        "src.sales_agent.sales_agent.call_devel_llm",
        lambda prompt, settings: "resposta inválida"
    )

    with pytest.raises(json.JSONDecodeError):
        analyze_lead(valid_lead, settings)


def test_invalid_response_structure(valid_lead, settings, monkeypatch):
    invalid_response = json.dumps({
        "lead_name": "João Silva",
        "company": "Empresa Exemplo"
    })

    monkeypatch.setattr(
        "src.sales_agent.sales_agent.call_devel_llm",
        lambda prompt, settings: invalid_response
    )

    with pytest.raises(ValueError, match="formato esperado"):
        analyze_lead(valid_lead, settings)
