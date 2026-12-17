from langchain.agents import create_agent
from langchain.tools import tool

agent = create_agent(model="openai:gpt-6.1-sol", tools=tool)

dasdadd