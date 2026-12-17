from smolagents import Tool
import requests
from bs4 import BeautifulSoup


class VisitWebpageTool(Tool):
    name = "visit_webpage"
    description = "Visits a webpage and extracts its text content."
    inputs = {
        "url": {
            "type": "string",
            "description": "The URL of the webpage to visit"
        }
    }
    output_type = "string"

    def forward(self, url: str) -> str:
        """
        Visits a webpage and extracts its text content.
        
        Args:
            url: The URL to visit
            
        Returns:
            The extracted text content from the webpage
        """
        try:
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Remove script and style elements
            for script in soup(["script", "style"]):
                script.decompose()
            
            # Get text
            text = soup.get_text()
            
            # Clean up text
            lines = (line.strip() for line in text.splitlines())
            chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
            text = '\n'.join(chunk for chunk in chunks if chunk)
            
            # Limit output size
            max_length = 5000
            if len(text) > max_length:
                text = text[:max_length] + "\n... (content truncated)"
            
            return f"Content from {url}:\n\n{text}"
        except Exception as e:
            return f"Error visiting webpage: {str(e)}"
