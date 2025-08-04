"""
Search tools for the research system
"""
import os
from typing import Literal
from tavily import TavilyClient
from dotenv import load_dotenv

# Ensure environment variables are loaded
load_dotenv()


def tavily_search(
    query: str,
    max_results: int = 8,
    topic: Literal["general", "news", "finance"] = "general",
    include_raw_content: bool = True,
    search_depth: Literal["basic", "advanced"] = "advanced",
):
    """
    Run comprehensive web search using Tavily API.
    
    Args:
        query: The search query
        max_results: Number of results to return (1-20)
        topic: Search topic category
        include_raw_content: Whether to include full page content
        search_depth: Search depth level
    
    Returns:
        dict: Search results or error information
    """
    try:
        api_key = os.environ.get("TAVILY_API_KEY")
        if not api_key:
            return {"error": "TAVILY_API_KEY environment variable not set", "results": []}
            
        tavily_client = TavilyClient(api_key=api_key)
        search_results = tavily_client.search(
            query=query,
            max_results=max_results,
            include_raw_content=include_raw_content,
            topic=topic,
            search_depth=search_depth,
        )
        return search_results
    except Exception as e:
        return {"error": f"Search failed: {str(e)}", "results": []}