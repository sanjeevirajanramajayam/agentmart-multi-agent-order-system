from google.adk.agents import SequentialAgent
from google.adk.agents import LoopAgent

from agents.inventory.agent import inventory_agent
from agents.orders.agent import order_agent
from agents.delivery.agent import delivery_agent
from agents.judge.agent import judge_agent


workflow_loop = LoopAgent(
    name="workflow_loop",
    description="Runs workflow validation loop.",
    sub_agents=[
        inventory_agent,
        order_agent,
        delivery_agent,
        judge_agent,
    ],
    max_iterations=2,
)


root_agent = SequentialAgent(
    name="agentmart_pipeline",
    description="AI-powered autonomous order management pipeline.",
    sub_agents=[workflow_loop],
)
