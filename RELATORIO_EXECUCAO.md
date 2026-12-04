# Relatório de Execução — Sales Agent

## 1. Identificação do projeto

**Projeto:** Sales Agent — Devel LLM  
**Programa:** Trends IT IA Softex Campinas  
**Linguagem:** Python 3.12.10  
**Modelo de linguagem:** `openai/gpt-oss-20b`  
**Interface:** Terminal (CLI) e Gradio  
**Containerização:** Docker e Docker Compose  
**Repositório:** https://github.com/moschinirafa-crypto/Trendsit-IA-Sales-Agent

## 2. Objetivo

O objetivo do projeto é desenvolver uma aplicação em Python que utilize Inteligência Artificial para analisar informações de potenciais clientes e gerar sugestões personalizadas de abordagem comercial.

O Sales Agent recebe os dados de um potencial cliente, valida as informações, prepara um prompt comercial e solicita ao modelo de linguagem uma análise que identifica necessidades, recomenda uma estratégia de abordagem e elabora uma sugestão de e-mail profissional.

O projeto foi desenvolvido como atividade P0 do programa Trends IT IA Softex Campinas.

## 3. Evolução do projeto

### 3.1. Arquitetura do sistema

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

### 3.1. Nível Básico

Na etapa básica, foi desenvolvida a estrutura inicial da aplicação em Python.

As principais entregas foram:

- Implementação da aplicação em Python.
- Recebimento de informações de potenciais clientes pelo terminal.
- Preparação de prompts para análise comercial.
- Integração com uma interface de modelo de linguagem.
- Exibição dos resultados da análise.
- Organização inicial das dependências e configurações.
- Separação das configurações do código-fonte.

### 3.2. Nível Intermediário

Na etapa intermediária, o projeto foi organizado em módulos para facilitar a manutenção e a evolução da aplicação.

Foram implementados:

- Separação das responsabilidades em módulos Python.
- Validação dos dados de entrada.
- Validação do endereço de e-mail.
- Tratamento de erros de comunicação com o serviço de IA.
- Tratamento de respostas JSON inválidas.
- Validação da estrutura da resposta utilizando Pydantic.
- Configuração por variáveis de ambiente.
- Arquivo `.env.example`.
- Arquivo `.gitignore` para evitar o envio de configurações locais e informações sensíveis.
- Documentação de instalação e execução.
- Versionamento utilizando Git e GitHub.
- Integração da branch de desenvolvimento à branch principal por meio de Pull Request.

### 3.3. Nível Avançado

Na etapa avançada, foram implementadas melhorias de configuração, testes e execução da aplicação.

As principais entregas foram:

- Configuração do modelo utilizado.
- Configuração da temperatura de geração.
- Configuração do limite de tokens de saída.
- Criação de testes automatizados utilizando Pytest.
- Simulação de respostas da IA por meio de mocks, sem necessidade de conexão real com o serviço.
- Implementação de interface web utilizando Gradio.
- Criação de Dockerfile e Docker Compose.
- Construção da imagem Docker.
- Inicialização e verificação do container.
- Documentação das versões das principais tecnologias utilizadas.

## 4. Decisões técnicas

Durante o desenvolvimento, foram tomadas as seguintes decisões:

### Decisão 1 — Utilização da Devel LLM

**Alternativa considerada:** utilização de outro provedor de modelo de linguagem.

**Decisão:** utilizar a infraestrutura Devel LLM disponibilizada no contexto do programa.

**Justificativa:** atender à proposta do projeto e utilizar a infraestrutura institucional indicada para a atividade.

### Decisão 2 — Organização modular

**Alternativa considerada:** concentrar toda a aplicação em um único arquivo Python.

**Decisão:** separar a aplicação em módulos, como configuração, validação, prompts, comunicação com o modelo e lógica de análise.

**Justificativa:** facilitar a manutenção, os testes e a evolução do projeto.

### Decisão 3 — Utilização de Gradio

**Alternativa considerada:** manter somente a execução pelo terminal.

**Decisão:** adicionar uma interface web utilizando Gradio.

**Justificativa:** facilitar o preenchimento dos dados e a visualização dos resultados pelo usuário.

### Decisão 4 — Utilização de Docker

**Alternativa considerada:** executar a aplicação somente no ambiente Python local.

**Decisão:** utilizar Docker e Docker Compose.

**Justificativa:** permitir a construção de uma imagem e a execução da aplicação em um container, com ambiente mais padronizado.

### Decisão 5 — Testes com mocks

**Alternativa considerada:** depender exclusivamente de chamadas reais à Devel LLM para testar a aplicação.

**Decisão:** utilizar mocks nos testes automatizados.

**Justificativa:** permitir validar a lógica da aplicação, os tratamentos de erro e as estruturas de resposta sem depender da disponibilidade da infraestrutura institucional.

## 5. Testes e resultados

Os testes automatizados foram desenvolvidos utilizando Pytest.

A execução final foi realizada na branch `main`, após a integração do Pull Request.

**Comando utilizado:**

```powershell
.\.venv\Scripts\python.exe -m pytest -v
```

### 5.1. Resultado da execução

| Arquivo de teste | Testes aprovados |
|---|---:|
| `test_config.py` | 5 |
| `test_errors.py` | 3 |
| `test_sales_agent.py` | 2 |
| `test_validators.py` | 3 |
| **Total** | **13** |

**Resultado final:**

- Testes aprovados: 13.
- Testes reprovados: 0.
- Testes com erro: 0.
- Tempo de execução: 11,17 segundos.
- Versão do Python: 3.12.10.
- Versão
