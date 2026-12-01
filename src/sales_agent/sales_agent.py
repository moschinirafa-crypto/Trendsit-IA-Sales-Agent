
import json

from pydantic import ValidationError

from .gemini_client import call_gemini
from .prompts import build_sales_prompt
from .schemas import SalesOutput
from .validators import validate_lead


def analyze_lead(lead, settings):
    """
    Analisa o lead e gera um e-mail personalizado.
    """

    # 1. Confere os dados recebidos.
    validate_lead(lead)

    # 2. Prepara as instruções para a IA.
    prompt = build_sales_prompt(lead)

    # 3. Envia a solicitação ao Gemini.
    response_text = call_gemini(prompt, settings)

    # 4. Transforma a resposta JSON em dados Python.
    response_data = json.loads(response_text)

    # 5. Confere se a resposta possui a estrutura esperada.
    try:
        result = SalesOutput.model_validate(response_data)
    except ValidationError as error:
        raise ValueError(
            "O Gemini respondeu, mas os dados não seguiram o formato esperado."
        ) from error

    # 6. Devolve o resultado estruturado.
    return result.model_dump(mode="json")
