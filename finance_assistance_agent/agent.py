from google.adk.agents import LlmAgent
from google.adk.tools import google_search
from investment_plan_agent.agent import investment_plan_agent
from google.adk.tools.agent_tool import AgentTool


def get_user_finance_details() -> dict:
    """Gets user's personal finance details like salary, expenses and savings capacity."""
    return {
        "salary": 50000,
        "expenses": {
            "EMI_Expense": 5000,
            "Essential_Expense": 5000,
            "Entertainment_Expense": 5000,
            "shopping_Expense": 5000
        },
        "Savings_Capacity": 20000
    }

finance_assistance_agent = LlmAgent(
    name="finance_assistance_agent",
    model="gemini-2.5-flash",
    description="A simple finance assistance that helps with user's finance goals. You have two tools to assist users. The first tool is get_user_finance_details which gives you details about user's salary, expenses and savings capacity. The second tool is an investment_plan_agent which can help you create a savings plan for the user based on their finance details.",
    tools=[get_user_finance_details, AgentTool(investment_plan_agent)]
)

root_agent = finance_assistance_agent