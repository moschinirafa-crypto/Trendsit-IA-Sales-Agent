
import json
import logging

from google import genai
from google.genai import types
from google.genai.errors import APIError

logger = logging.getLogger(__name__)


def call_gemini(prompt, settings):
    try:
        client = genai.Client(api_key=settings["api_key"])

        response = client.models.generate_content(
            model=settings["model"],
            contents=prompt,
            config=types.GenerateContentConfig(
                temperature=settings["temperature"],
                max_output_tokens=settings["max_output_tokens"],
                response_mime_type="application/json"
            )
        )

        if not response.text:
            raise ValueError("O Gemini retornou uma resposta vazia.")

        json.loads(response.text)
        return response.text

    except APIError as error:
        status_code = getattr(error, "code", None)

        logger.warning(
            "Falha na comunicação com Gemini. Código HTTP: %s. Tipo: %s",
            status_code,
            type(error).__name__
        )

        if status_code in (401, 403):
            raise RuntimeError(
                "A chave de acesso ao Gemini é inválida ou não autorizada."
            ) from error

        if status_code == 429:
            raise RuntimeError(
                "O limite de solicitações do Gemini foi atingido."
            ) from error

        if status_code == 503:
            raise RuntimeError(
                "O Gemini está temporariamente indisponível (erro 503)."
            ) from error

        raise RuntimeError(
            f"Falha na comunicação com Gemini. Código HTTP: {status_code}."
        ) from error

    except (TimeoutError, ConnectionError) as error:
        logger.warning(
            "Falha de conexão com Gemini. Tipo: %s",
            type(error).__name__
        )
        raise RuntimeError(
            "A comunicação com o Gemini falhou ou demorou demais."
        ) from error

    except json.JSONDecodeError as error:
        logger.warning("O Gemini retornou uma resposta JSON inválida.")
        raise ValueError(
            "O Gemini retornou uma resposta que não é um JSON válido."
        ) from error
