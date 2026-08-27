import os
from langchain_groq import ChatGroq
from langchain_core.tools import tool
from langchain.agents import create_agent
from tavily import TavilyClient
from dotenv import load_dotenv

load_dotenv()

print("Groq key:", bool(os.getenv("GROQ_API_KEY")))
print("Tavily key:", bool(os.getenv("TAVILY_API_KEY")))

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0,
    api_key=os.getenv("GROQ_API_KEY")
)

tavily= TavilyClient(
    api_key=os.getenv('TAVILY_API_KEY')
)