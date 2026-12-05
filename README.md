# Sales Agent — Devel LLM

## 1. Sobre o projeto

O Sales Agent é uma aplicação desenvolvida em Python que utiliza Inteligência Artificial para analisar potenciais clientes e gerar abordagens comerciais personalizadas.

O sistema utiliza a Devel LLM para interpretar as informações fornecidas sobre um potencial cliente, identificar suas necessidades, recomendar uma estratégia de abordagem e elaborar um e-mail profissional para revisão.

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

A aplicação apresenta diretamente a análise comercial gerada pela IA, sem mensagem fixa de confirmação de recebimento.

## 5. Arquitetura do projeto

O sistema está organizado em módulos, separando as responsabilidades de entrada de dados, configuração, comunicação com o modelo de linguagem, validação e apresentação dos resultados.

### 5.1. Fluxo de funcionamento

1. O usuário informa os dados do potencial cliente.
2. A aplicação valida os dados recebidos.
3. O sistema prepara um prompt com as instruções comerciais.
4. A solicitação é enviada à Devel LLM.
5. O modelo retorna uma resposta em JSON.
6. O sistema valida a estrutura da resposta utilizando Pydantic.
7. O resultado é apresentado ao usuário.

### 5.2. Diagrama de arquitetura — Entrega adicional (*plus*)

Como complemento à atividade, foi desenvolvido um diagrama visual utilizando Mermaid para facilitar a compreensão da arquitetura e da comunicação entre os componentes do projeto.

O diagrama apresenta as interfaces, os módulos Python, a integração com a Devel LLM, as configurações, a infraestrutura Docker e os testes automatizados.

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

### 5.3. Estrutura principal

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
- Devel LLM — modelo `qwen3.5:9b-q4_K_M`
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

### 7.1. Terminal (CLI)

Permite informar os dados do potencial cliente diretamente pelo terminal do Python.

### 7.2. Interface web (Gradio)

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

### 9.1. Clonar o repositório

```bash
git clone https://github.com/moschinirafa-crypto/Trendsit-IA-Sales-Agent.git
```

Acessar a pasta:

```bash
cd Trendsit-IA-Sales-Agent
```

### 9.2. Criar e ativar o ambiente virtual

No Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 9.3. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 9.4. Configurar as variáveis de ambiente

Criar o arquivo `.env` a partir do exemplo:

```powershell
Copy-Item .env.example .env
```

Configurações principais:

```env
LLM_MODEL=qwen3.5:9b-q4_K_M
LLM_TEMPERATURE=0.7
LLM_MAX_OUTPUT_TOKENS=3000
```

O arquivo `.env.example` também contém `APP_ENV` e `LOG_LEVEL`, reservadas para configuração do ambiente. Atualmente, as três variáveis acima são as utilizadas pelo módulo `config.py`.

O arquivo `.env` contém configurações locais e não deve ser enviado ao GitHub.

### 9.5. Configuração da Devel LLM

A aplicação utiliza a infraestrutura institucional Devel LLM por meio de uma interface compatível com o SDK OpenAI.

O endereço do serviço está configurado no módulo `src/sales_agent/devel_client.py`.

O acesso depende da disponibilidade e das orientações de conexão fornecidas pela instituição. Como o serviço utiliza um endereço interno, sua resolução e comunicação podem depender da rede institucional.

**Observação:** a implementação utiliza o valor de compatibilidade `anything` no parâmetro `api_key` do SDK. Esse valor não representa uma chave de API real.

## 10. Como executar o projeto

### 10.1. Execução pelo terminal (CLI)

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

### 10.2. Execução pela interface Gradio

Para iniciar a interface web localmente, execute:

```bash
python app.py
```

Acesse pelo navegador:

http://localhost:8080

Preencha os campos e clique em **Analisar cliente** para solicitar a análise comercial.

### 10.3. Execução com Docker

Com o Docker Desktop instalado e em execução, certifique-se de que o arquivo `.env` esteja configurado.

Para construir a imagem e iniciar o container:

```bash
docker compose up --build -d
```

Acesse a interface pelo navegador:

http://localhost:8080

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

### 11.1. Resultados dos testes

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

**Importante:** os testes que envolvem a resposta da IA utilizam simulações (*mocks*). Portanto, os 13 testes aprovados não representam, isoladamente, uma validação de conexão real com a Devel LLM.

## 12. Verificação da execução com Docker e Devel LLM

Foi realizada uma verificação prática da execução em container.

Resultados observados:

- Imagem Docker construída com sucesso.
- Container `sales-agent` iniciado.
- Container identificado com status `Up`.
- Porta 8080 mapeada corretamente.
- Interface Gradio acessível pelo navegador.
- Variáveis de ambiente configuradas no ambiente institucional.
- Comunicação real com a Devel LLM validada no container hospedado no ambiente institucional.
- Geração de análises comerciais e e-mails personalizados testada com diferentes dados de clientes.

Durante os testes de integração, foram identificadas respostas incompletas ou vazias em algumas chamadas ao modelo. O limite de saída foi ajustado e padronizado em 3.000 tokens.

Após os ajustes, foram realizados novos testes com respostas completas em JSON, incluindo perfil do cliente, necessidades, abordagem comercial, e-mail personalizado e status.

Também foi validada a remoção da mensagem fixa de confirmação do resultado, mantendo apenas os dados efetivamente gerados pela análise comercial.

A execução local da interface e a comunicação com a infraestrutura institucional possuem condições de acesso diferentes. O acesso real ao modelo depende da disponibilidade da rede e do serviço institucional.

## 13. Limitações conhecidas

- A comunicação com a Devel LLM depende do acesso à infraestrutura institucional.
- O serviço utiliza um endereço interno, cuja resolução pode depender da rede institucional.
- A estabilidade das respostas depende do comportamento e dos limites do modelo institucional.
- Os testes automatizados da lógica de análise utilizam respostas simuladas.
- A aplicação gera sugestões de e-mail, mas não realiza o envio automaticamente.
- A análise gerada deve ser revisada por um profissional antes de qualquer utilização comercial.

## 14. Uso de Inteligência Artificial no desenvolvimento

**Ferramenta utilizada:** ChatGPT.

O ChatGPT foi utilizado pontualmente como ferramenta de apoio para identificar e corrigir problemas encontrados durante os testes de integração com a Devel LLM.

As principais tarefas foram:

- Auxiliar na análise de erros relacionados à comunicação com a API institucional.
- Investigar respostas da IA que retornavam JSON inválido ou incompleto.
- Sugerir ajustes no prompt e no limite de tokens para melhorar a estrutura das respostas.

**Resultado aproveitado:** foram realizados ajustes no prompt e na configuração do limite de saída, estabelecido em 3000 tokens.

**Verificação:** as alterações foram verificadas por meio de novos testes da aplicação no ambiente hospedado da Devel, nos quais foram obtidas respostas JSON completas e estruturadas.

## 15. Plataformas de estudo e consulta

Durante o desenvolvimento do projeto, foram utilizados recursos de aprendizagem, cursos e documentação técnica para auxiliar nos estudos de programação, especialmente na linguagem Python.

As plataformas utilizadas incluem:

- [Coddy](https://coddy.tech/) — exercícios e aprendizado de programação.
- [Mind Luster](https://www.mindluster.com/) — cursos e conteúdos de tecnologia.
- [Exercism](https://exercism.org/pt-BR) — prática de programação por meio de exercícios.
- [DevDocs](https://devdocs.io/) — consulta à documentação técnica de linguagens e ferramentas.
- [Mais IFMG](https://mais.ifmg.edu.br/maisifmg/local/home/view.php/) — plataforma de cursos e aprendizagem.

Esses recursos fazem parte do processo de formação e aperfeiçoamento contínuo, com cursos e estudos em andamento, contribuindo para o desenvolvimento das competências utilizadas no projeto.

## 16. Vídeo de demonstração

**Link do vídeo:** a adicionar após a gravação e publicação.

A demonstração deverá apresentar:

- O problema que o Sales Agent busca resolver.
- A interface Gradio.
- O preenchimento dos dados de um potencial cliente.
- A análise comercial gerada pela Devel LLM.
- A geração do e-mail personalizado.
- A execução com Docker.
- Os resultados dos testes automatizados.
- As decisões técnicas e limitações identificadas durante o desenvolvimento.

## 17. Repositório

Código-fonte e documentação:

[GitHub — Trendsit-IA-Sales-Agent](https://github.com/moschinirafa-crypto/Trendsit-IA-Sales-Agent)

