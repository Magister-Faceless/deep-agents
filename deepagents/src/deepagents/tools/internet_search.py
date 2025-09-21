import os
from typing import Literal
from tavily import TavilyClient
from langchain_core.tools import tool

# Initialize Tavily client for web search
tavily_client = TavilyClient(api_key=os.environ.get("TAVILY_API_KEY", ""))

@tool("internet_search")
def internet_search(
    query: str,
    max_results: int = 5,
    topic: Literal["general", "news", "finance"] = "general",
    include_raw_content: bool = False,
):
    """Run a web search using Tavily API.
    
    Args:
        query: The search query string
        max_results: Maximum number of results to return (default 5)
        topic: Topic category for the search (general, news, finance)
        include_raw_content: Whether to include raw content in results
        
    Returns:
        Search results from Tavily API or error message
    """
    if not os.environ.get("TAVILY_API_KEY"):
        return "Error: TAVILY_API_KEY environment variable is not set. Please set it to use web search functionality."
    
    try:
        return tavily_client.search(
            query,
            max_results=max_results,
            include_raw_content=include_raw_content,
            topic=topic,
        )
    except Exception as e:
        return f"Error performing web search: {str(e)}"
