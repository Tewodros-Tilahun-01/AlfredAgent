import yaml
import os
from dotenv import load_dotenv
from smolagents import GradioUI, CodeAgent, LiteLLMModel

# Load environment variables
load_dotenv()

# Langfuse + OpenTelemetry instrumentation (following tutorial approach)
from langfuse import get_client
from openinference.instrumentation.smolagents import SmolagentsInstrumentor

# Verify Langfuse connection
langfuse = get_client()
if langfuse.auth_check():
    print("✓ Langfuse client is authenticated and ready!")
else:
    print("✗ Langfuse authentication failed. Check your credentials in .env")

# Automatically instrument smolagents - logs everything to Langfuse!
SmolagentsInstrumentor().instrument()
print("✓ OpenTelemetry instrumentation active - all agent activity will be logged to Langfuse")

# Get current directory path
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))

from tools.web_search import DuckDuckGoSearchTool as WebSearch
from tools.visit_webpage import VisitWebpageTool as VisitWebpage
from tools.suggest_menu import SimpleTool as SuggestMenu
from tools.catering_service_tool import SimpleTool as CateringServiceTool
from tools.superhero_party_theme_generator import SuperheroPartyThemeTool as SuperheroPartyThemeGenerator
from tools.final_answer import FinalAnswerTool as FinalAnswer



model = LiteLLMModel(
    model_id='openai/free/deepseek-v4-flash-0731',
    api_base='https://api.apinex.bond/v1',
    api_key=os.getenv('APINEX_API_KEY', 'your-api-key'),
    temperature=0.3,  # Lower temperature = more consistent formatting
    max_tokens=800,  # Limit response length to avoid long strings
)

web_search = WebSearch()
visit_webpage = VisitWebpage()
suggest_menu = SuggestMenu()
catering_service_tool = CateringServiceTool()
superhero_party_theme_generator = SuperheroPartyThemeGenerator()
final_answer = FinalAnswer()




with open(os.path.join(CURRENT_DIR, "prompts.yaml"), 'r') as stream:
    prompt_templates = yaml.safe_load(stream)

agent = CodeAgent(
    model=model,
    tools=[web_search, visit_webpage, suggest_menu, catering_service_tool, superhero_party_theme_generator],
    managed_agents=[],
    max_steps=10,
    verbosity_level=2,
    planning_interval=None,
    name="Alfred",
    description="Expert party planning assistant",
    prompt_templates=prompt_templates
)
if __name__ == "__main__":
    GradioUI(agent).launch()