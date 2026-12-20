import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_openai import ChatOpenAI
from tools import consultar_repositorio, consultar_user

load_dotenv(override=True)

llm = ChatOpenAI(
    model="gpt-6-luna",
    use_responses_api=True
)

agent_repositorio = create_agent(
    model=llm,
    tools=[consultar_repositorio],
    system_prompt=("""
        Voce e um assistente especializado em GitHub.
        Sempre consulte a ferramenta para obter dados de repositorios.
        Solicite o proprietario e o nome caso nao consiga identifica-los.
        Nunca invente informacoes. Responda em Pt-BR.        
""")
)

agent_user = create_agent(
    model=llm,
    tools=[consultar_user],
    system_prompt=("""
        Voce e um assistente especializado em GitHub.
        Sempre consulte a ferramenta para obter dados do usuario.
        Solicite o nome da conta GitHub do usuario caso nao consiga identifica-lo.
        Voce deve informar de qual local do perfil as informacoes passadas foram coletadas.
        Nunca invente informacoes. Responda em Pt-BR.
""")
)

agent_decisorio = create_agent(
    model=llm,
    tools=[consultar_repositorio, consultar_user],
    system_prompt="""
    Voce deve atuar interpretando o conteudo na qual usuario deseja pesquisar: repositorio ou perfil.
    Em caso de perfil, deve rodar o agent_user.
    Em caso de repositorio, deve rodar o agent_repositorio."""
)