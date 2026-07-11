from prompts.prompts import PLANNER_PROMPT
from services.llm_service import LLMService


def planner(state):

    print("Planner Agent")

    prompt = f"""
{PLANNER_PROMPT}

Shipment

{state}
"""

    state["plan"] = LLMService.invoke(
        state,
        "Planner Agent",
        prompt
    )

    return state