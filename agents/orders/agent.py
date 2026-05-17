from google.adk.agents import Agent
from tools.order_tools import create_order

MODEL = "gemini-2.0-flash"


order_agent = Agent(
    name="order_agent",
    model=MODEL,
    description="Processes customer orders.",
    instruction="""
    You are an intelligent order processing agent.

    Responsibilities:
    - Create customer orders
    - Verify order information
    - Handle order workflows
    """,
    tools=[create_order],
)


root_agent = order_agent
