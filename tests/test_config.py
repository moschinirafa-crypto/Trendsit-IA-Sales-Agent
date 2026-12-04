
import pytest

from src.sales_agent.config import get_settings


def test_default_settings(monkeypatch):
    monkeypatch.delenv("LLM_MODEL", raising=False)
    monkeypatch.delenv("LLM_TEMPERATURE", raising=False)
    monkeypatch.delenv("LLM_MAX_OUTPUT_TOKENS", raising=False)

    settings = get_settings()

    assert settings["model"] == "openai/gpt-oss-20b"
    assert settings["temperature"] == 0.7
    assert settings["max_output_tokens"] == 1500


def test_invalid_temperature(monkeypatch):
    monkeypatch.setenv("LLM_TEMPERATURE", "abc")

    with pytest.raises(ValueError, match="LLM_TEMPERATURE"):
        get_settings()


def test_temperature_out_of_range(monkeypatch):
    monkeypatch.setenv("LLM_TEMPERATURE", "3")

    with pytest.raises(ValueError, match="entre 0 e 2"):
        get_settings()


def test_invalid_max_output_tokens(monkeypatch):
    monkeypatch.setenv("LLM_MAX_OUTPUT_TOKENS", "abc")

    with pytest.raises(ValueError, match="LLM_MAX_OUTPUT_TOKENS"):
        get_settings()


def test_max_output_tokens_zero(monkeypatch):
    monkeypatch.setenv("LLM_MAX_OUTPUT_TOKENS", "0")

    with pytest.raises(ValueError, match="maior que zero"):
        get_settings()
