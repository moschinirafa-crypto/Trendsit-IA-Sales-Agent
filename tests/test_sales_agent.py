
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
def fake_settings():
    return {
        "model": "openai/gpt-oss-20b",
        "temperature": 0.7,
        "max_output_tokens": 1500
    }


def test_analyze_lead_success(
    valid_lead,
    fake_settings,
    monkeypatch
):
    fake_response = {
        "lead_name": "João Silva",
        "company": "Empresa Exemplo",
        "analysis": {
            "profile": "Empresa do setor de tecnologia",
            "needs": ["Melhorar o processo de vendas"],
            "sales_approach": "Apresentar solução de automação"
        },
        "email": {
            "recipient": "joao@empresa.com",
            "subject": "Solução para sua empresa",
            "greeting": "Olá, João!",
            "body": "Gostaria de apresentar nossa solução.",
            "call_to_action": "Vamos conversar?"
        },
        "status": "ready_for_review"
    }

    monkeypatch.setattr(
        "src.sales_agent.sales_agent.call_devel_llm",
        lambda prompt, settings: __import__("json").dumps(fake_response)
    )

    result = analyze_lead(valid_lead, fake_settings)

    assert result["lead_name"] == "João Silva"
    assert result["company"] == "Empresa Exemplo"
    assert result["status"] == "ready_for_review"


def test_analyze_lead_rejects_invalid_email(
    valid_lead,
    fake_settings,
    monkeypatch
):
    valid_lead["email"] = "email-invalido"

    def unexpected_call(prompt, settings):
        pytest.fail("A IA não deveria ser chamada com e-mail inválido.")

    monkeypatch.setattr(
        "src.sales_agent.sales_agent.call_devel_llm",
        unexpected_call
    )

    with pytest.raises(ValueError):
        analyze_lead(valid_lead, fake_settings)
