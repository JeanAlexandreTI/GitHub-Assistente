[README.md](https://github.com/user-attachments/files/36604192/README.md)
# GitHub Assistente

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-Agents-1C3C3C?logo=langchain&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-LLM-412991?logo=openai&logoColor=white)
![GitHub API](https://img.shields.io/badge/GitHub-REST%20API-181717?logo=github&logoColor=white)
![Status](https://img.shields.io/badge/Status-Em%20desenvolvimento-E3B341)

Assistente de IA desenvolvido em Python para consultar informações públicas de usuários e repositórios do GitHub por meio de perguntas em linguagem natural. A aplicação integra um modelo de linguagem da OpenAI à API REST do GitHub utilizando agentes e ferramentas do LangChain.

O projeto surgiu como parte dos meus estudos iniciais sobre **LangChain e LangGraph**, com foco em agentes de IA, Tool Calling, integração de APIs e organização modular de aplicações com LLMs. Nesta versão, a implementação utiliza diretamente o LangChain.

## Funcionalidades

- Consultar repositórios públicos: nome, descrição, estrelas, forks e linguagem principal.
- Consultar perfis públicos: nome, biografia, empresa informada e disponibilidade declarada para contratação (quando disponíveis).
- Interpretar perguntas em linguagem natural e utilizar ferramentas externas para obter dados.
- Apresentar respostas no terminal, com instruções para respostas em português brasileiro nos agentes especializados.
- Tratar falhas de requisições HTTP, incluindo recursos não encontrados e timeout de 10 segundos nas consultas ao GitHub.

## Tecnologias

| Tecnologia | Aplicação |
| --- | --- |
| [Python](https://www.python.org/) | Linguagem de desenvolvimento |
| [LangChain](https://docs.langchain.com/oss/python/langchain/overview) | Criação de agentes com `create_agent` e definição de ferramentas com `@tool` |
| [OpenAI](https://platform.openai.com/docs/overview) / `langchain-openai` | Integração com LLM via `ChatOpenAI`, configurado para a Responses API |
| [GitHub REST API](https://docs.github.com/en/rest) | Fonte externa de informações públicas |
| [Requests](https://requests.readthedocs.io/) | Requisições HTTP e processamento das respostas JSON |
| [Python-dotenv](https://pypi.org/project/python-dotenv/) | Carregamento das variáveis de ambiente |

## Arquitetura

O fluxo principal utiliza um agente com acesso a duas ferramentas. A partir da pergunta recebida, o modelo pode selecionar uma consulta, utilizar o retorno da API e elaborar a resposta final.

```mermaid
flowchart TD
    U[Usuário] --> M[main.py — CLI]
    M --> A[agent.py — Agente decisório]
    A <--> L[LLM — OpenAI]
    A --> R[tools.py — consultar_repositorio]
    A --> P[tools.py — consultar_user]
    R <--> G[GitHub REST API]
    P <--> G
    R --> A
    P --> A
    A --> S[Resposta no terminal]
```

O arquivo `agent.py` também define dois agentes especializados (`agent_repositorio` e `agent_user`). A delegação para esses agentes ainda não está implementada no fluxo principal: o agente decisório recebe as ferramentas de consulta diretamente. A orquestração explícita com LangGraph é uma possibilidade de evolução.

### Estrutura do projeto

```text
GitHub-Assistente/
├── src/
│   ├── main.py          # Entrada da aplicação e exibição da resposta
│   ├── agent.py         # Configuração do LLM e dos agentes
│   └── tools.py         # Ferramentas de consulta à API do GitHub
├── .gitignore           # Arquivos e diretórios ignorados pelo Git
├── requirements.txt     # Dependências
└── README.md            # Documentação
```

Estrutura dos arquivos relevantes à aplicação (sem o ambiente virtual local).

## Instalação e execução

### Pré-requisitos

- Python 3.11 ou superior (recomendado para as versões atuais do LangChain).
- Git e acesso à internet.
- Chave de API da OpenAI com acesso a um modelo compatível com Tool Calling e Responses API. As chamadas ao modelo podem gerar custos.

### 1. Clone o repositório

```bash
git clone https://github.com/JeanAlexandreTI/GitHub-Assistente.git
cd GitHub-Assistente
```

### 2. Crie um ambiente virtual

Se houver um `.venv` proveniente do repositório, remova essa cópia local antes de criar seu próprio ambiente virtual.

**Linux / macOS**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows (PowerShell)**

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Instale as dependências

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip install langchain requests
```

> `langchain` e `requests` são utilizados diretamente pelo código, mas ainda não constam explicitamente no `requirements.txt` da versão atual. A instalação complementar garante que sejam solicitados ao gerenciador de pacotes.

### 4. Configure as variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto:

```dotenv
OPENAI_API_KEY=sua_chave_aqui
```

A chave pode ser gerenciada na [plataforma da OpenAI](https://platform.openai.com/api-keys). Não compartilhe nem versione esse arquivo.

Em `src/agent.py`, confira o parâmetro `model` de `ChatOpenAI`. O código atual utiliza `gpt-6-luna`; caso esse identificador não esteja disponível para sua conta, substitua-o por um modelo compatível ao qual você tenha acesso.

As consultas ao GitHub são realizadas sem autenticação nesta versão, portanto não exigem um token do GitHub, mas estão sujeitas aos limites da API pública.

### 5. Execute a aplicação

```bash
python src/main.py
```

Ao visualizar `Realize uma pergunta:`, informe sua consulta. A aplicação recebe uma pergunta por execução e apresenta a resposta no terminal.

## Exemplos de utilização

**Consulta de repositório**

```text
Qual é a linguagem principal do repositório pallets/flask?
```

```text
Qual é a descrição do repositório langchain-ai/langchain e quantas estrelas e forks ele possui?
```

**Consulta de perfil**

```text
Qual é o nome e a biografia do usuário JeanAlexandreTI no GitHub?
```

Esses exemplos são entradas sugeridas. Os resultados dependem dos dados disponíveis no momento da consulta e da resposta do modelo.

## Limitações e próximos passos

Esta é uma aplicação de estudo em desenvolvimento, com interface CLI, consultas a dados públicos e sem persistência de contexto entre execuções. O código ainda não analisa arquivos, commits ou linguagens utilizadas por um perfil. No retorno da ferramenta de usuários, os rótulos `area` e `tecnologias` precisam ser ajustados, pois correspondem atualmente aos campos `company` e `hireable` da API.

- [ ] Corrigir o mapeamento dos campos de perfil e consolidar as dependências.
- [ ] Implementar a orquestração entre agentes especializados com LangGraph.
- [ ] Adicionar memória de contexto e interação contínua.
- [ ] Ampliar as consultas para README, linguagens e outras informações dos repositórios.
- [ ] Implementar testes automatizados e tratamento específico de limites de requisições.

## Autor

**Jean Alexandre** — [GitHub (@JeanAlexandreTI)](https://github.com/JeanAlexandreTI)

Sugestões, feedbacks e discussões técnicas são bem-vindos por meio das [Issues](https://github.com/JeanAlexandreTI/GitHub-Assistente/issues).
