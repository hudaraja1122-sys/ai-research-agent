import os
from langchain_groq import ChatGroq
from langchain_core.tools import tool
from langchain.agents import create_agent
from tavily import TavilyClient
from dotenv import load_dotenv

load_dotenv()

#check if key is working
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


@tool

def web_search(query:str) -> str:
    """Search the web for current information."""
    result=tavily.search(query=query, max_results=2)
    return(str(result))

#create agent

agent = create_agent(
    model=llm,
    tools=[web_search],
    system_prompt=(
        "You are a helpful research assistant. "
        "Use web search when current information is required."
    )
)

# 5. Ask the agent

result = agent.invoke(
    {
        "messages": [
            {
                "role": "user",
                "content": "Research the latest developments in multimodal AI and give me a summary with the main companies involved."
            }
        ]
    }
)


# 6. Print final answer
'''
--- MESSAGE ---
content='Research the latest developments in multimodal AI and give me a summary with the main companies involved.' additional_kwargs={} response_metadata={} id='4897e6ab-3493-4fee-8a78-0b17242a7c48'

'''
print(result['messages'][-1].content)

# for message in result["messages"]:
#     print(type(message).__name__)
#     print(message.content)
#     print()

# from groq import Groq
# client = Groq(api_key=os.getenv("GROQ_API_KEY"))
# models = client.models.list()
# for model in models.data:
#     print(model.id)