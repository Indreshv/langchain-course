import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
load_dotenv()
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import  HumanMessage
from langchain_openai import ChatOpenAI
from tavily import TavilyClient

tavily=TavilyClient()


@tool
def search(query: str)-> str:
    """
    Tool that searches over internet
    Args:
         query:The query to search for
    Returns:
          The search result
    """
    print(f"Searching for {query}")
    return tavily.search(query=query)


llm = ChatOpenAI()
tools =[search]
agent= create_agent(model=llm,tools=tools)

def main():
    print("Hi Indresh")
    result = agent.invoke({"messages":HumanMessage(content="search top paying Gen AI jobs in india")})
    print(result)
   
if __name__ == "__main__":
    main()
