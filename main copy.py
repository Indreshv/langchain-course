import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
load_dotenv()


def main():
    print("Hello from langchain-course!")
    info="""
    •	Experienced Solution Architect with over 18 years of experience in designing and implementing innovative solutions in ECM (Enterprise Content Management), Cloud, AI, and Automation. Expertise in translating complex client requirements into actionable, scalable, and secure solutions. Proficient in leveraging cloud computing platforms, advanced AI technologies, and automation tools to optimize business processes and drive efficiency. Adept at leading cross-functional teams, managing client relationships, and delivering impactful, value-driven proposals

    """

    summary_template="""

    Given the information {info} about a person. I want to create 
    1. a short summary
    2. Two interesting facts about them
  
    """
    summary_prompt_template= PromptTemplate(
        input_variables=["info"], template=summary_template
    )
    #llm= ChatOpenAI(temperature=0,model="gpt-5-nano")
    llm= ChatOllama(temperature=0,model="gemma3:270m")
    chain= summary_prompt_template|llm
    response=chain.invoke(input={"info":info})
    print(response.content)

if __name__ == "__main__":
    main()
