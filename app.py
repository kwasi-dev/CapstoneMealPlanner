from fastapi import FastAPI
from google.adk.cli.fast_api import get_fast_api_app
from settings import get_settings

settings = get_settings()

app: FastAPI = get_fast_api_app(
    agents_dir=settings.agent_dir,
    web=True,
    allow_origins=[settings.deployed_url],
)
app.title = "meal-planner"
app.description = "Meal planner agent for capstone project"

