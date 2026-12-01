import pytest

from src.sales_agent.validators import validate_lead


def valid_lead():
    return {
        "name": "Carlos Silva",
        "company": "ABC Automação",
        "email": "carlos@abc.com.br",
        "segment": "Indústria",
        "product_interest": "Inversores de frequência",
        "need": "Reduzir o consumo de energia"
    }


def test_valid_lead():
    assert validate_lead(valid_lead()) is True


def test_missing_name():
    lead = valid_lead()
    lead["name"] = ""

    with pytest.raises(ValueError):
        validate_lead(lead)


def test_invalid_email():
    lead = valid_lead()
    lead["email"] = "email_invalido"

    with pytest.raises(ValueError):
        validate_lead(lead)