# Relatório de Execução — Sales Agent

## 1. Identificação do projeto

- **Projeto:** Sales Agent — Devel LLM
- **Programa:** Trends IT IA Softex Campinas
- **Linguagem:** Python 3.12.10
- **Modelo:** `qwen3.5:9b-q4_K_M`
- **Interfaces:** CLI e Gradio
- **Infraestrutura:** Docker e Docker Compose
- **Repositório:** https://github.com/moschinirafa-crypto/Trendsit-IA-Sales-Agent

## 2. Evolução por nível

**Básico:** desenvolvimento da aplicação em Python, recebimento dos dados de potenciais clientes pelo terminal, criação dos prompts e integração inicial com modelo de linguagem.

**Intermediário:** organização modular do código, validação dos dados e e-mails, tratamento de erros, utilização de Pydantic e configuração por variáveis de ambiente. Também foram realizados o versionamento com Git e a documentação do projeto.

**Avançado:** implementação da interface web com Gradio, integração com a Devel LLM, criação de testes automatizados com Pytest e execução por Docker e Docker Compose.

## 3. Decisões principais

### Decisão 1 — Utilização da Devel LLM

- **Alternativa considerada:** utilização de outro provedor de modelo de linguagem.
- **Decisão:** utilizar a infraestrutura institucional Devel LLM.
- **Justificativa:** atender à proposta da atividade e utilizar o modelo disponibilizado pelo programa.

### Decisão 2 — Organização modular

- **Alternativa considerada:** concentrar todo o código em um único arquivo.
- **Decisão:** separar configuração, validação, prompts, comunicação com a IA e lógica de negócio.
- **Justificativa:** facilitar a manutenção, os testes e a evolução do sistema.

### Decisão 3 — Interface Gradio e Docker

- **Alternativa considerada:** executar somente pelo terminal e ambiente Python local.
- **Decisão:** implementar uma interface web e disponibilizar a aplicação em container.
- **Justificativa:** facilitar o uso e padronizar a execução.

### Decisão 4 — Testes automatizados com mocks

- **Alternativa considerada:** depender exclusivamente de chamadas reais à Devel LLM.
- **Decisão:** utilizar mocks nos testes automatizados.
- **Justificativa:** testar a lógica da aplicação e os tratamentos de erro sem depender da disponibilidade da infraestrutura institucional.

## 4. Testes e resultados

Foram realizados testes automatizados com Pytest, utilizando respostas simuladas (mocks).

| Teste | Entrada ou situação | Resultado esperado | Resultado obtido |
| :---- | :------------------ | :----------------- | :--------------- |
| Análise de lead válida | Dados completos de um cliente | Retorno da análise estruturada em JSON | Aprovado |
| Validação de e-mail | Endereço inválido | Identificação da entrada inválida | Aprovado |
| Resposta inválida da IA | Conteúdo que não corresponde a JSON válido | Tratamento controlado do erro | Aprovado |
| Falha de comunicação | Erro na comunicação com o serviço de IA | Tratamento da exceção | Aprovado |
| Configurações | Variáveis e parâmetros da aplicação | Carregamento correto das configurações | Aprovado |

**Resultado da execução automatizada:**

- Total de testes: 13.
- Aprovados: 13.
- Reprovados: 0.
- Tempo de execução: aproximadamente 5,05 segundos.
- Ambiente: Python 3.12.10.

Além dos testes automatizados, foi realizada uma validação prática no ambiente hospedado da Devel. A aplicação recebeu dados de clientes e retornou análises comerciais em JSON com os campos esperados.

## 5. Falhas e limitações

Durante o desenvolvimento, foi identificada uma dificuldade de comunicação com a API institucional da Devel LLM no ambiente local.

- **O que aconteceu:** o ambiente local, inclusive o container Docker executado fora da infraestrutura institucional, não conseguiu resolver o endereço interno `llm-internal.softex`.
- **Como foi identificado:** por meio de testes de conexão e análise dos logs do container.
- **Como foi tratado:** a limitação foi documentada e a aplicação foi testada no ambiente hospedado da Devel, onde a comunicação com a API funcionou.
- **Limitação restante:** o acesso à API institucional depende da rede e do ambiente autorizado pela instituição.

Também foram observadas respostas incompletas da IA devido ao limite de tokens. O prompt foi simplificado e o limite de saída foi configurado para 3000 tokens. Em testes posteriores, foram obtidas respostas completas.

## 6. Uso de IA e recursos de aprendizagem no desenvolvimento

### 6.1. Uso de Inteligência Artificial

**Ferramenta utilizada:** ChatGPT.

O ChatGPT foi utilizado pontualmente como ferramenta de apoio para identificar e corrigir problemas encontrados durante os testes de integração com a Devel LLM.

As principais tarefas foram:

- Auxiliar na análise de erros relacionados à comunicação com a API institucional.
- Investigar respostas da IA que retornavam JSON inválido ou incompleto.
- Sugerir ajustes no prompt e no limite de tokens para melhorar a estrutura das respostas.

**Resultado aproveitado:** foram realizados ajustes no prompt e na configuração do limite de saída, estabelecido em 3000 tokens.

**Verificação:** as alterações foram verificadas por meio de novos testes da aplicação no ambiente hospedado da Devel, nos quais foram obtidas respostas JSON completas e estruturadas.

### 6.2. Plataformas de estudo e consulta

Durante o desenvolvimento do projeto, também foram utilizados recursos de aprendizagem e consulta para auxiliar nos estudos de programação, especialmente na linguagem Python.

As plataformas e ferramentas utilizadas incluem:

- [Coddy](https://coddy.tech/) — exercícios e aprendizado de programação.
- [Mind Luster](https://www.mindluster.com/) — cursos e conteúdos de tecnologia.
- [Exercism](https://exercism.org/pt-BR) — prática de programação por meio de exercícios.
- [DevDocs](https://devdocs.io/) — consulta à documentação técnica de linguagens e ferramentas.
- [Mais IFMG](https://mais.ifmg.edu.br/maisifmg/local/home/view.php/) — plataforma de cursos e aprendizagem.

Esses recursos fazem parte do processo de aprendizagem e aperfeiçoamento contínuo, com cursos e estudos em andamento, contribuindo para o desenvolvimento das competências utilizadas no projeto.

## 7. Entrega adicional — Diagrama de arquitetura

Como complemento às entregas previstas na atividade, foi desenvolvido um diagrama visual da arquitetura do Sales Agent utilizando Mermaid.

O diagrama apresenta a conexão entre as interfaces, os módulos Python, a Devel LLM, as configurações, o Docker e os testes automatizados, facilitando a compreensão da estrutura e do funcionamento do projeto.

Essa documentação visual foi adicionada como um diferencial (*plus*) para melhorar a apresentação e a compreensão técnica da solução.

### Diagrama da arquitetura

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

## 8. Reflexão final

O principal aprendizado foi compreender como estruturar uma aplicação que integra Python, modelos de linguagem, validação de dados, testes e containerização.

A competência mais desenvolvida foi a integração e depuração de sistemas com Inteligência Artificial, especialmente na identificação de falhas e análise das respostas do modelo.

Como aspecto a aprimorar, permanece o aprofundamento em integração de APIs, infraestrutura de rede, tratamento de respostas de modelos de linguagem e automação de testes.

