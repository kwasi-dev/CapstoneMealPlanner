from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache
from typing import Optional


@lru_cache
def get_settings():
    return Settings()

class Settings(BaseSettings):
    app_name: str
    agent_dir: str
    deployed_url: str
    google_api_key: str
    google_genai_use_vertexai: bool
    meal_planner_agent_model: str
    research_agent_model: str

    model_config = SettingsConfigDict(env_file=".env")

