
def build_sales_prompt(lead):
    """
    Cria as instruções que serão enviadas à Devel LLM.
    """

    return f"""
Você é um especialista em vendas consultivas B2B.

Sua tarefa é analisar o perfil de um potencial cliente
e criar um e-mail comercial personalizado.

DADOS DO LEAD:

Nome: {lead["name"]}
Empresa: {lead["company"]}
E-mail: {lead["email"]}
Segmento: {lead["segment"]}
Produto de interesse: {lead["product_interest"]}
Necessidade informada: {lead["need"]}

INSTRUÇÕES:

1. Analise o perfil do potencial cliente.
2. Identifique suas necessidades comerciais.
3. Recomende uma abordagem de vendas personalizada.
4. Escreva um e-mail profissional, natural e persuasivo.
5. Não invente informações sobre o cliente ou a empresa.
6. Não prometa resultados que não foram comprovados.
7. Não utilize linguagem exagerada ou insistente.
8. Seja objetivo e utilize frases curtas.
9. Limite cada campo de texto a no máximo 2 frases.
10. Retorne todos os campos obrigatórios, sem explicações adicionais.

RETORNE SOMENTE UM JSON VÁLIDO COM ESTA ESTRUTURA:

{{
    "lead_name": "Nome do cliente",
    "company": "Nome da empresa",
    "analysis": {{
        "profile": "Descrição do perfil",
        "needs": ["Necessidade identificada"],
        "sales_approach": "Abordagem recomendada"
    }},
    "email": {{
        "recipient": "E-mail do destinatário",
        "subject": "Assunto do e-mail",
        "greeting": "Saudação",
        "body": "Corpo do e-mail",
        "call_to_action": "Chamada para ação"
    }},
    "status": "ready_for_review"
}}
"""
