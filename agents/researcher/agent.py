from google.adk.agents import LlmAgent
from google.adk.models import Gemini
from google.adk.tools import google_search
from agents.researcher.prompt import RESEARCH_AGENT_PROMPT, RESEARCH_AGENT_DESCRIPTION
from settings import get_settings
from agents import retry_config

config = get_settings()


research_agent = LlmAgent(
    name="research_agent",
    model=Gemini(model=config.research_agent_model, retry_options=retry_config),
    description=RESEARCH_AGENT_DESCRIPTION,
    instruction=RESEARCH_AGENT_PROMPT,
    tools=[
        google_search
    ],
)