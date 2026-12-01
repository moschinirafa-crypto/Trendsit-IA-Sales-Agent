
import pytest

from src.sales_agent.config import get_settings


def test_missing_api_key(monkeypatch):
    monkeypatch.delenv("LLM_API_KEY", raising=False)
    monkeypatch.setenv("LLM_MODEL", "gemini-3.5-flash-lite")

    with pytest.raises(ValueError, match="chave de acesso"):
        get_settings()


def test_missing_model(monkeypatch):
    monkeypatch.setenv("LLM_API_KEY", "chave_ficticia")
    monkeypatch.delenv("LLM_MODEL", raising=False)

    with pytest.raises(ValueError, match="modelo"):
        get_settings()


def test_invalid_temperature(monkeypatch):
    monkeypatch.setenv("LLM_API_KEY", "chave_ficticia")
    monkeypatch.setenv("LLM_MODEL", "gemini-3.5-flash-lite")
    monkeypatch.setenv("LLM_TEMPERATURE", "abc")

    with pytest.raises(ValueError, match="LLM_TEMPERATURE"):
        get_settings()


def test_temperature_out_of_range(monkeypatch):
    monkeypatch.setenv("LLM_API_KEY", "chave_ficticia")
    monkeypatch.setenv("LLM_MODEL", "gemini-3.5-flash-lite")
    monkeypatch.setenv("LLM_TEMPERATURE", "3")

    with pytest.raises(ValueError, match="entre 0 e 2"):
        get_settings()


def test_invalid_max_output_tokens(monkeypatch):
    monkeypatch.setenv("LLM_API_KEY", "chave_ficticia")
    monkeypatch.setenv("LLM_MODEL", "gemini-3.5-flash-lite")
    monkeypatch.setenv("LLM_MAX_OUTPUT_TOKENS", "abc")

    with pytest.raises(ValueError, match="LLM_MAX_OUTPUT_TOKENS"):
        get_settings()


def test_max_output_tokens_zero(monkeypatch):
    monkeypatch.setenv("LLM_API_KEY", "chave_ficticia")
    monkeypatch.setenv("LLM_MODEL", "gemini-3.5-flash-lite")
    monkeypatch.setenv("LLM_MAX_OUTPUT_TOKENS", "0")

    with pytest.raises(ValueError, match="maior que zero"):
        get_settings()
