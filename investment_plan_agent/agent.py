from google.adk.agents import LlmAgent
from google.adk.tools import google_search

investment_plan_agent = LlmAgent(
    name="investment_plan_agent",
    model="gemini-2.5-flash",
    description="An investment plan assistant who can use Google Search to find latest information and assist users in creating a savings plan.",
    tools=[google_search]  
)