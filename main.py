from dotenv import load_dotenv

load_dotenv()
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import AzureChatOpenAI
from langchain_tavily import TavilySearch

tavily = TavilySearch(
    max_results=4,
    topic="general",
    # optional settings...
)

@tool("search")
def search(query: str) -> str:
    """
    Tool that searches over internet
    Args:
        query: The search query for
    Returns:
        Search results
    """
    print(f"Searching for: {query}")
    return tavily.run(query)

llm = AzureChatOpenAI(azure_deployment="gpt-4.1")
tools = [TavilySearch()]
agent = create_agent(llm, tools)
def main():
    print("Hello from langchain-demos!")
    result = agent.invoke({"messages":HumanMessage(content="Search for 3 job postings for an ai engineer using langchain in the bay area on linkedin and list their details ")})
    print(result)


if __name__ == "__main__":
    main()
