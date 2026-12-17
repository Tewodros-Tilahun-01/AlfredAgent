from smolagents import Tool
from duckduckgo_search import DDGS


class DuckDuckGoSearchTool(Tool):
    name = "web_search"
    description = "Searches the web using DuckDuckGo and returns relevant results."
    inputs = {
        "query": {
            "type": "string",
            "description": "The search query to look up on the web"
        }
    }
    output_type = "string"

    def forward(self, query: str) -> str:
        """
        Performs a web search using DuckDuckGo.
        
        Args:
            query: The search query string
            
        Returns:
            Formatted search results as a string
        """
        try:
            ddgs = DDGS()
            results = ddgs.text(query, max_results=5)
            
            if not results:
                return f"No results found for query: {query}"
            
            formatted_results = f"Search results for '{query}':\n\n"
            for idx, result in enumerate(results, 1):
                formatted_results += f"{idx}. {result.get('title', 'No title')}\n"
                formatted_results += f"   URL: {result.get('href', 'No URL')}\n"
                formatted_results += f"   {result.get('body', 'No description')}\n\n"
            
            return formatted_results
        except Exception as e:
            return f"Error performing web search: {str(e)}"
