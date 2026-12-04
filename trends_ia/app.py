
import gradio as gr

from src.sales_agent.config import get_settings
from src.sales_agent.sales_agent import analyze_lead


def process_lead(name, company, email, segment, product_interest, need):
    """
    Recebe os dados do possível cliente e executa a análise com IA.
    """

    lead = {
        "name": name,
        "company": company,
        "email": email,
        "segment": segment,
        "product_interest": product_interest,
        "need": need,
    }

    try:
        settings = get_settings()
        result = analyze_lead(lead, settings)
        return result

    except Exception as error:
        return {
            "erro": str(error)
        }


with gr.Blocks(title="Sales Agent - Devel") as demo:
    gr.Markdown("# Sales Agent")
    gr.Markdown("Assistente de análise de potenciais clientes com IA institucional.")

    name = gr.Textbox(label="Nome do contato")
    company = gr.Textbox(label="Nome da empresa")
    email = gr.Textbox(label="E-mail")
    segment = gr.Textbox(label="Segmento da empresa")
    product_interest = gr.Textbox(label="Produto ou serviço de interesse")
    need = gr.Textbox(
        label="Necessidade do possível cliente",
        lines=4
    )

    submit = gr.Button("Analisar cliente")

    output = gr.JSON(label="Resultado da análise")

    submit.click(
        fn=process_lead,
        inputs=[
            name,
            company,
            email,
            segment,
            product_interest,
            need,
        ],
        outputs=output,
    )


if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=8080,
    )
