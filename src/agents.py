from crewai import Agent, LLM
from crewai_tools import SerperDevTool, ScrapeWebsiteTool
import os
import time
import re
from dotenv import load_dotenv

# Load environment variables
load_dotenv(override=True)

def _build_llm() -> LLM:
    """Build the LLM, resolving the model name from env."""
    model_name = os.getenv("MODEL_NAME", "openrouter/auto")
    # Only prepend openrouter/ if not already namespaced
    if "/" not in model_name:
        model_name = f"openrouter/{model_name}"
    elif not model_name.startswith("openrouter/"):
        model_name = f"openrouter/{model_name}"

    return LLM(
        model=model_name,
        api_key=os.getenv("OPENROUTER_API_KEY"),
        max_retries=6,    # Retry up to 6 times on transient errors
        timeout=180       # 3-min timeout per call
    )

class TravelAgents:
    def __init__(self):
        self.llm = _build_llm()
        self.search_tool = SerperDevTool()
        self.scrape_tool = ScrapeWebsiteTool()


    def destination_research_agent(self):
        return Agent(
            role='Senior Travel Researcher',
            goal='Uncover amazing travel destinations based on user preferences',
            backstory="""You are an experienced travel researcher with a knack for discovering hidden gems and maximizing travel experiences.""",
            verbose=True,
            allow_delegation=False,
            cache=True,
            max_iter=5,
            llm=self.llm,
            tools=[self.search_tool, self.scrape_tool]
        )

    def budget_analysis_agent(self):
        return Agent(
            role='Travel Budget Specialist',
            goal='Analyze costs for flights, accommodation, food, and activities',
            backstory="""You are a financial wizard who estimates costs with high accuracy.""",
            verbose=True,
            allow_delegation=False,
            cache=True,
            max_iter=3,
            llm=self.llm,
            tools=[self.search_tool]
        )

    def itinerary_agent(self):
        return Agent(
            role='Master Travel Planner',
            goal='Create detailed daily plans including logistics and timing',
            backstory="""You are a meticulous planner who ensures every minute of a trip is well-organized.""",
            verbose=True,
            allow_delegation=False,
            cache=True,
            max_iter=3,
            llm=self.llm,
            tools=[] # Usually just processes previous data
        )

    def booking_agent(self):
        return Agent(
            role='Logistics Manager',
            goal='Find the best flight and hotel options',
            backstory="""You are responsible for the concrete details of getting there.""",
            verbose=True,
            allow_delegation=False,
            cache=True,
            max_iter=5,
            llm=self.llm,
            tools=[self.search_tool, self.scrape_tool]
        )
