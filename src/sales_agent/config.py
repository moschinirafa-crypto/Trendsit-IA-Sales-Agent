
import os
import math

from dotenv import load_dotenv

# Carrega as variáveis do arquivo .env
load_dotenv()


def get_settings():
    """
    Carrega e valida as configurações necessárias
    para executar o Sales Agent.
    """

    api_key = os.getenv("LLM_API_KEY")
    model = os.getenv("LLM_MODEL")

    if not api_key:
        raise ValueError(
            "A chave de acesso do Gemini não foi configurada."
        )

    if not model:
        raise ValueError(
            "O modelo de Inteligência Artificial não foi configurado."
        )

    try:
        temperature = float(os.getenv("LLM_TEMPERATURE", "0.7"))
    except ValueError as error:
        raise ValueError(
            "LLM_TEMPERATURE precisa ser um número válido."
        ) from error

    if not math.isfinite(temperature) or not 0 <= temperature <= 2:
        raise ValueError(
            "LLM_TEMPERATURE deve estar entre 0 e 2."
        )

    try:
        max_output_tokens = int(
            os.getenv("LLM_MAX_OUTPUT_TOKENS", "1500")
        )
    except ValueError as error:
        raise ValueError(
            "LLM_MAX_OUTPUT_TOKENS precisa ser um número inteiro."
        ) from error

    if max_output_tokens <= 0:
        raise ValueError(
            "LLM_MAX_OUTPUT_TOKENS precisa ser maior que zero."
        )

    return {
        "api_key": api_key,
        "model": model,
        "temperature": temperature,
        "max_output_tokens": max_output_tokens
    }
