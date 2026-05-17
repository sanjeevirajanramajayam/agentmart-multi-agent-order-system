from google.adk.agents import Agent
from tools.delivery_tools import update_delivery_status

MODEL = "gemini-2.0-flash"


delivery_agent = Agent(
    name="delivery_agent",
    model=MODEL,
    description="Handles delivery workflows.",
    instruction="""
    You are a logistics and delivery management agent.

    Responsibilities:
    - Update delivery status
    - Track order state
    - Manage delivery lifecycle
    """,
    tools=[update_delivery_status],
)


root_agent = delivery_agent
