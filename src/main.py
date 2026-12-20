import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_openai import ChatOpenAI
from tools import consultar_repositorio
from agent import agent_repositorio, agent_user, agent_decisorio


load_dotenv(override=True)


def github_assistente():
    pergunta = input("Realize uma pergunta: ")

    resposta = agent_decisorio.invoke({
        "messages":[
            {
                "role": "user",
                "content": pergunta
            }
        ]
    })

    print(resposta["messages"][-1].text)


def main():
    github_assistente()


if __name__ == "__main__":
    main()