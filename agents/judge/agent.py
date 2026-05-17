from typing import Literal

from google.adk.agents import Agent
from pydantic import BaseModel
from pydantic import Field

MODEL = "gemini-2.0-flash"


class JudgeFeedback(BaseModel):

    status: Literal["pass", "fail"] = Field(
        description="Pass or fail"
    )

    feedback: str = Field(
        description="Detailed evaluation"
    )


judge_agent = Agent(
    name="judge_agent",
    model=MODEL,
    description="Evaluates workflow quality.",
    instruction="""
    Evaluate whether the order workflow completed correctly.

    Check:
    - Stock validation
    - Order creation
    - Delivery status
    - Data consistency
    """,
    output_schema=JudgeFeedback,
)


root_agent = judge_agent
