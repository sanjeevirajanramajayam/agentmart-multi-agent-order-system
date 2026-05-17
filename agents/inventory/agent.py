from google.adk.agents import Agent
from tools.inventory_tools import check_stock
from tools.inventory_tools import update_stock

MODEL = "gemini-2.0-flash"


inventory_agent = Agent(
    name="inventory_agent",
    model=MODEL,
    description="Handles inventory management.",
    instruction="""
    You are an inventory management specialist.

    Responsibilities:
    - Check stock
    - Update stock
    - Prevent invalid inventory operations
    """,
    tools=[check_stock, update_stock],
)


root_agent = inventory_agent
