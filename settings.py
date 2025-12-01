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
    ollama_api_base: str
    meal_planner_agent_model: str
    research_agent_model: str

    model_config = SettingsConfigDict(env_file=".env")

