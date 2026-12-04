# Sales Agent — Devel LLM

## 1. Sobre o projeto

O Sales Agent é uma aplicação desenvolvida em Python que utiliza Inteligência Artificial para analisar potenciais clientes e gerar abordagens comerciais personalizadas.

O sistema utiliza a Devel LLM para interpretar as informações fornecidas sobre um potencial cliente, identificar suas necessidades comerciais, recomendar uma estratégia de abordagem e elaborar um e-mail profissional para revisão.

O projeto foi desenvolvido como parte da atividade P0 do programa Trends IT IA Softex Campinas.

## 2. Problema que o projeto resolve

Profissionais e equipes comerciais precisam analisar informações de potenciais clientes e preparar abordagens individualizadas.

Esse processo pode consumir tempo e dificultar a criação de comunicações personalizadas.

O Sales Agent automatiza parte desse trabalho, utilizando um modelo de linguagem para analisar as informações e preparar uma sugestão de abordagem comercial.

## 3. Público-alvo

- Profissionais de vendas consultivas B2B.
- Pequenas equipes comerciais.
- Empresas que trabalham com prospecção de clientes.

## 4. Funcionalidades

- Recebimento dos dados de um potencial cliente.
- Validação das informações fornecidas.
- Análise do perfil comercial.
- Identificação das necessidades do cliente.
- Recomendação de abordagem comercial.
- Geração de e-mail personalizado para revisão.
- Retorno estruturado em JSON.
- Interface web desenvolvida com Gradio.
- Execução em container Docker.

O sistema prepara uma sugestão de e-mail. O envio não é realizado automaticamente.

## 5. Arquitetura do projeto

O sistema está organizado em módulos, separando as responsabilidades de entrada de dados, configuração, comunicação com o modelo de linguagem, validação e apresentação dos resultados.

### Fluxo de funcionamento

1. O usuário informa os dados do potencial cliente.
2. A aplicação valida os dados recebidos.
3. O sistema prepara um prompt com as instruções comerciais.
4. A solicitação é enviada à Devel LLM, quando existe acesso ao ambiente institucional.
5. O modelo deve retornar uma resposta em JSON.
6. O sistema valida a estrutura da resposta utilizando Pydantic.
7. O resultado é apresentado ao usuário.

### Arquitetura do sistema

O diagrama abaixo apresenta a arquitetura do Sales Agent,
suas interfaces, módulos internos, integração com a Devel LLM,
configurações, infraestrutura Docker e testes automatizados.

```mermaid
flowchart TB
    U(["Usuário"])
    CLI["CLI — cli.py / main.py"]
    WEB["Gradio — app.py"]
    VALID["validators.py"]
    AGENT["sales_agent.py"]
    PROMPT["prompts.py"]
    SCHEMA["schemas.py"]
    ENV[".env"]
    CFG["config.py"]
    CLIENT["devel_client.py"]
    LLM["Devel LLM"]
    RESULT(["Resultado JSON"])

    U --> CLI
    U --> WEB
    CLI --> VALID
    WEB --> VALID
    VALID --> AGENT
    AGENT --> PROMPT
    PROMPT --> CLIENT
    ENV --> CFG
    CFG --> CLIENT
    CLIENT <--> LLM
    CLIENT --> SCHEMA
    SCHEMA --> AGENT
    AGENT --> RESULT

    DOCKER["Docker Compose + Dockerfile"]
    CONTAINER["Container — porta 8080"]
    DOCKER --> CONTAINER
    CONTAINER -.-> WEB

    TEST["Pytest — 13 testes com mocks"]
    TEST -.-> AGENT
    TEST -.-> VALID
    ```
    
### Estrutura principal

```text
Trendsit-IA-Sales-Agent/
│
├── src/
│   └── sales_agent/
│       ├── config.py
│       ├── cli.py
│       ├── main.py
│       ├── prompts.py
│       ├── schemas.py
│       ├── sales_agent.py
│       ├── devel_client.py
│       └── validators.py
│
├── tests/
│   ├── test_config.py
│   ├── test_errors.py
│   ├── test_sales_agent.py
│   └── test_validators.py
│
├── app.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## 6. Tecnologias utilizadas

- Python 3.12.10
- Devel LLM — modelo `openai/gpt-oss-20b`
- OpenAI Python SDK 2.3.0
- Gradio 6.3.0
- Pydantic
- HTTPX
- Python-dotenv
- Pytest
- Docker
- Docker Compose
- Git e GitHub

## 7. Interfaces de execução

O projeto possui duas formas de utilização:

### Terminal (CLI)

Permite informar os dados do potencial cliente diretamente pelo terminal do Python.

### Interface web (Gradio)

Disponibiliza uma interface gráfica para preenchimento dos dados e visualização do resultado da análise.

A interface Gradio utiliza a porta 8080 e pode ser executada localmente ou por meio do Docker.

## 8. Requisitos

Para executar o projeto, é necessário ter:

- Python 3.12.10.
- Git.
- Docker Desktop e Docker Compose (para execução em container).
- Acesso ao ambiente institucional Devel LLM para realizar chamadas reais ao modelo.

A interface pode ser iniciada e visualizada sem que a conexão com a Devel LLM esteja disponível. Entretanto, a análise real depende do acesso ao serviço institucional.

## 9. Instalação e configuração

### 9.1 Clonar o repositório

```bash
git clone https://github.com/moschinirafa-crypto/Trendsit-IA-Sales-Agent.git
```

Acessar a pasta:

```bash
cd Trendsit-IA-Sales-Agent
```

### 9.2 Criar e ativar o ambiente virtual

No Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 9.3 Instalar as dependências

```bash
pip install -r requirements.txt
```

### 9.4 Configurar as variáveis de ambiente

Criar o arquivo `.env` a partir do exemplo:

```powershell
Copy-Item .env.example .env
```

Configurações principais:

```env
LLM_MODEL=openai/gpt-oss-20b
LLM_TEMPERATURE=0.7
LLM_MAX_OUTPUT_TOKENS=1500
```

O arquivo `.env.example` também contém `APP_ENV` e `LOG_LEVEL`, reservadas para configuração do ambiente. Atualmente, as três variáveis acima são as utilizadas pelo módulo `config.py`.

O arquivo `.env` contém configurações locais e não deve ser enviado ao GitHub.

### 9.5 Configuração da Devel LLM

A aplicação utiliza a infraestrutura institucional Devel LLM por meio de uma interface compatível com o SDK OpenAI.

O endereço do serviço está configurado no módulo `src/sales_agent/devel_client.py`.

O acesso depende da disponibilidade e das orientações de conexão fornecidas pela instituição. Como o serviço utiliza um endereço interno, sua resolução e comunicação podem depender da rede institucional.

**Observação:** a implementação utiliza o valor de compatibilidade `anything` no parâmetro `api_key` do SDK. Esse valor não representa uma chave de API real.

## 10. Como executar o projeto

### 10.1 Execução pelo terminal (CLI)

Com o ambiente virtual ativado e as dependências instaladas, execute:

```bash
python -m src.sales_agent.main
```

O sistema solicitará os seguintes dados:

- Nome do cliente.
- Empresa.
- E-mail.
- Segmento da empresa.
- Produto de interesse.
- Necessidade do cliente.

Com acesso à infraestrutura institucional, a aplicação enviará as informações à Devel LLM e apresentará o resultado no terminal.

### 10.2 Execução pela interface Gradio

Para iniciar a interface web localmente, execute:

```bash
python app.py
```

Acesse pelo navegador:

```text
http://localhost:8080
```

Preencha os campos e clique em **Analisar cliente** para solicitar a análise comercial.

### 10.3 Execução com Docker

Com o Docker Desktop instalado e em execução, certifique-se de que o arquivo `.env` esteja configurado.

Para construir a imagem e iniciar o container:

```bash
docker compose up --build -d
```

Acesse a interface pelo navegador:

```text
http://localhost:8080
```

Para verificar o container:

```bash
docker ps
```

Para visualizar os logs:

```bash
docker compose logs -f sales-agent
```

Para interromper a aplicação:

```bash
docker compose down
```

## 11. Testes automatizados

Os testes automatizados são executados com Pytest.

Para executar todos os testes:

```bash
python -m pytest -v
```

### Resultados dos testes

Na última execução registrada:

| Arquivo de teste | Testes aprovados |
|---|---:|
| `test_config.py` | 5 |
| `test_errors.py` | 3 |
| `test_sales_agent.py` | 2 |
| `test_validators.py` | 3 |
| **Total** | **13** |

Resultado: **13 testes aprovados, nenhum teste reprovado ou com erro.**

Os cenários cobertos incluem:

- Validação das configurações.
- Validação dos dados do potencial cliente.
- Análise bem-sucedida com resposta simulada.
- E-mail inválido.
- Simulação de indisponibilidade do serviço.
- Resposta JSON inválida.
- Estrutura de resposta incompatível com o formato esperado.

**Importante:** os testes que envolvem a resposta da IA utilizam simulações (*mocks*). Portanto, os 13 testes aprovados não representam uma validação de conexão real com a Devel LLM.

## 12. Verificação da execução com Docker

Foi realizada uma verificação prática da execução em container.

Resultados observados:

- Imagem Docker construída com sucesso.
- Container `sales-agent` iniciado.
- Container identificado com status `Up`.
- Porta 8080 mapeada corretamente.
- Interface Gradio acessível pelo navegador em `http://localhost:8080`.

A interface foi exibida corretamente dentro do container. Entretanto, ao solicitar uma análise, a aplicação apresentou uma falha de conexão com a Devel LLM.

O diagnóstico identificou que o endereço interno da infraestrutura institucional não foi resolvido pelo DNS do container nem pelo próprio Windows no ambiente utilizado.

Assim, a execução da interface no Docker foi validada, mas a comunicação real com a Devel LLM permanece dependente do acesso à rede institucional.

## 13. Limitações conhecidas

- A comunicação com a Devel LLM depende do acesso à infraestrutura institucional.
- O ambiente de desenvolvimento utilizado não conseguiu resolver o endereço interno do serviço.
- A integração real com o modelo não pôde ser validada neste ambiente.
- Os testes automatizados da lógica de análise utilizam respostas simuladas.
- A aplicação gera sugestões de e-mail, mas não realiza o envio automaticamente.

## 14. Uso de Inteligência Artificial no desenvolvimento

Ferramentas de Inteligência Artificial foram utilizadas como apoio ao desenvolvimento do projeto, incluindo:

- Orientação na organização da estrutura do projeto.
- Apoio na implementação e revisão de código Python.
- Auxílio na configuração de Docker e Docker Compose.
- Apoio na criação e revisão dos testes automatizados.
- Apoio na elaboração e revisão da documentação.

As sugestões foram revisadas, adaptadas e verificadas por meio da execução do código, dos testes automatizados e das verificações práticas realizadas no ambiente local.

## 15. Vídeo de demonstração

**Link do vídeo:** a adicionar após a gravação e publicação.

A demonstração deverá apresentar a interface Gradio, a execução local, a execução com Docker e os resultados dos testes automatizados.

## 16. Repositório

Código-fonte e documentação:

[GitHub — Trendsit-IA-Sales-Agent](https://github.com/moschinirafa-crypto/Trendsit-IA-Sales-Agent)
