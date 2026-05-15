from typing import List

from pydantic import BaseModel, Field

from dotenv import load_dotenv

load_dotenv()
import os


from langchain.agents import create_agent
from langchain.tools  import  tool
from langchain_core.messages import  HumanMessage
from langchain_openai import ChatOpenAI   
from tavily import TavilyClient 

class Source(BaseModel):
    """Schema for a source used by the agent """

    url:str =Field(descriptions="The url of the source")

class AgentResponse(BaseModel):
    """Schema for agnet response with answer and sources"""

    answer:str =Field("The agent answer to the query")
    sources: List[Source] = Field(default_factory=list, description="List of soruces used to generate the answer")


tavily= TavilyClient()

@tool
def search(query: str) -> str:
    """
    Tool that searched over internet
    Args:
        query: The query to search for 
    Returns:
        the search results
    """
    print(f"searching for {query}")
    print('--------------')
    return tavily.search(query=query)

llm = ChatOpenAI()
tools = [search]
agent = create_agent(model=llm,tools=tools,response_format=AgentResponse)



def main():
    print("Hello from search-agents!")
    
    result=agent.invoke({"messages":HumanMessage(content="what is the weather in tokyo")})
    print(result)


if __name__ == "__main__":
    main()
