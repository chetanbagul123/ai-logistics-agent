from prompts.prompts import DECISION_PROMPT
from services.llm_service import LLMService


def decision_agent(state):

    print("Decision Agent")

    prompt = f"""
{DECISION_PROMPT}

Carriers

{state["alternatives"]}

Risk

{state["risk_report"]}
"""

    state["recommendation"] = LLMService.invoke(
        state,
        "Decision Agent",
        prompt
    )

    return state