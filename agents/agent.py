from google.adk.agents import Agent
from settings import get_settings
from google.adk.models.google_llm import Gemini
from google.adk.tools import AgentTool
from .prompt import  ROOT_AGENT_PROMPT
config = get_settings()

from agents import retry_config
from agents.researcher import research_agent

root_agent = Agent(
    name="MealCoordinator",
    model=Gemini(
        model="gemini-2.5-flash-lite",
        retry_options=retry_config
    ),
    instruction=ROOT_AGENT_PROMPT,
    tools=[AgentTool(research_agent)],
)

