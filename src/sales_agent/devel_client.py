
import json
import logging

import httpx
from openai import (
    OpenAI,
    APIError,
    APITimeoutError,
    APIConnectionError,
    AuthenticationError,
    RateLimitError,
)

logger = logging.getLogger(__name__)

DEVEL_BASE_URL = "https://llm-internal.softex:9001/v1"


def call_devel_llm(prompt, settings):
    client = None

    try:
        # A documentação da Devel orienta desativar
        # a verificação do certificado TLS interno.
        http_client = httpx.Client(
            verify=False,
            timeout=300.0
        )

        client = OpenAI(
            base_url=DEVEL_BASE_URL,
            api_key="anything",
            http_client=http_client
        )

        response = client.chat.completions.create(
            model=settings["model"],
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=settings["temperature"],
            max_tokens=settings["max_output_tokens"]
        )

        if not response.choices:
            logger.warning("DEBUG - A API retornou zero opções.")
            raise ValueError("A IA não retornou nenhuma opção.")

        choice = response.choices[0]
        message = choice.message
        content = message.content

        # Diagnóstico dos campos retornados pela Devel.
        logger.warning(
            "DEBUG - Campos extras da mensagem: %s",
            list((message.model_extra or {}).keys())
        )
        logger.warning(
            "DEBUG - Reasoning content: %s",
            "presente" if getattr(message, "reasoning_content", None) else "vazio"
        )
        logger.warning(
            "DEBUG - Uso de tokens: %s",
            response.usage.model_dump() if response.usage else "indisponível"
        )

        logger.warning(
            "DEBUG - Motivo de finalização: %s",
            choice.finish_reason
        )
        logger.warning(
            "DEBUG - Papel da mensagem: %s",
            message.role
        )
        logger.warning(
            "DEBUG - Conteúdo recebido: %s",
            "presente" if content else "vazio"
        )
        logger.warning(
            "DEBUG - Chamadas de ferramentas: %s",
            len(message.tool_calls or [])
        )
        logger.warning(
            "DEBUG - Recusa informada: %s",
            bool(message.refusal)
        )

        if not content or not content.strip():
            raise ValueError(
                "O modelo institucional retornou uma resposta vazia."
            )

        content = content.strip()

        if content.startswith("```"):
            content = content.replace("```json", "", 1)
            content = content.replace("```", "").strip()

        start = content.find("{")
        end = content.rfind("}")

        if start == -1 or end == -1 or end < start:
            raise ValueError("A IA não retornou um objeto JSON.")

        content = content[start:end + 1]

        json.loads(content)
        return content

    except AuthenticationError as error:
        logger.warning("Falha de autenticação na API institucional.")
        raise RuntimeError(
            "A API institucional recusou a autenticação."
        ) from error

    except RateLimitError as error:
        logger.warning("Limite de solicitações da API institucional atingido.")
        raise RuntimeError(
            "O limite de solicitações da API institucional foi atingido."
        ) from error

    except APITimeoutError as error:
        logger.warning("Tempo limite da API institucional excedido.")
        raise RuntimeError(
            "A comunicação com a IA demorou demais."
        ) from error

    except APIConnectionError as error:
        logger.warning("Falha de conexão com a API institucional.")
        raise RuntimeError(
            "Não foi possível conectar à IA institucional da Devel."
        ) from error

    except APIError as error:
        status_code = getattr(error, "status_code", None)

        logger.warning(
            "Erro na API institucional. Código HTTP: %s. Tipo: %s",
            status_code,
            type(error).__name__
        )

        raise RuntimeError(
            f"Falha na API institucional. Código HTTP: {status_code}."
        ) from error

    except json.JSONDecodeError as error:
        logger.warning("A IA institucional retornou JSON inválido.")
        raise ValueError(
            "A IA retornou uma resposta que não é um JSON válido."
        ) from error

    finally:
        if client is not None:
            client.close()
