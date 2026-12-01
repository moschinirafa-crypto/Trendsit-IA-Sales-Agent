
def validate_lead(lead):
    """
    Verifica se os dados obrigatórios do lead
    foram preenchidos corretamente.
    """

    required_fields = [
        "name",
        "company",
        "email",
        "segment",
        "product_interest",
        "need"
    ]

    for field in required_fields:
        value = lead.get(field)

        if not isinstance(value, str) or not value.strip():
            raise ValueError(
                f"O campo '{field}' é obrigatório."
            )

    if "@" not in lead["email"] or "." not in lead["email"].split("@")[-1]:
        raise ValueError(
            "O endereço de e-mail informado não parece válido."
        )

    return True
