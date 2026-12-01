import pytest

from src.sales_agent.gemini_client import call_gemini
from google.genai.errors import APIError

def test_empty_response(monkeypatch):
    class FakeResponse:
        text = ""

    class FakeModels:
        def generate_content(self, **kwargs):
            return FakeResponse()

    class FakeClient:
        def __init__(self, api_key):
            self.models = FakeModels()

    monkeypatch.setattr(
        "src.sales_agent.gemini_client.genai.Client",
        FakeClient
    )

    settings = {
        "api_key": "chave_ficticia",
        "model": "gemini-3.5-flash-lite",
        "temperature": 0.7,
        "max_output_tokens": 1500
    }

    with pytest.raises(ValueError, match="resposta vazia"):
        call_gemini("Teste", settings)



def test_gemini_service_unavailable(monkeypatch):
    class FakeModels:
        def generate_content(self, **kwargs):
            raise APIError(
                code=503,
                response_json={
                    "error": {
                        "message": "Service unavailable",
                        "status": "UNAVAILABLE"
                    }
                }
            )

    class FakeClient:
        def __init__(self, api_key):
            self.models = FakeModels()

    monkeypatch.setattr(
        "src.sales_agent.gemini_client.genai.Client",
        FakeClient
    )

    settings = {
        "api_key": "chave_ficticia",
        "model": "gemini-3.5-flash-lite",
        "temperature": 0.7,
        "max_output_tokens": 1500
    }

    with pytest.raises(RuntimeError, match="temporariamente indisponível"):
        call_gemini("Teste", settings)