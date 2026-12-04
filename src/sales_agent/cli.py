
import json

from .config import get_settings
from .sales_agent import analyze_lead


def collect_lead():
    """
    Recebe as informações do potencial cliente.
    """

    print("\n========== SALES AGENT ==========")
    print("Preencha os dados do novo potencial cliente.\n")

    lead = {
        "name": input("Nome do cliente: ").strip(),
        "company": input("Empresa: ").strip(),
        "email": input("E-mail: ").strip(),
        "segment": input("Segmento da empresa: ").strip(),
        "product_interest": input("Produto de interesse: ").strip(),
        "need": input("Necessidade do cliente: ").strip()
    }

    return lead


def run_cli():
    """
    Executa o fluxo principal pelo terminal.
    """

    lead = collect_lead()
    settings = get_settings()

    print("\nAnalisando o perfil do cliente com a Devel LLM...\n")

    result = analyze_lead(lead, settings)

    print("========== RESULTADO SALES AGENT ==========")
    print(json.dumps(
        result,
        indent=4,
        ensure_ascii=False
    ))
