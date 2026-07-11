from prompts.prompts import RISK_PROMPT
from services.llm_service import LLMService


def risk_agent(state):

    print("Risk Agent")

    prompt = f"""
{RISK_PROMPT}

Carriers

{state["alternatives"]}
"""

    state["risk_report"] = LLMService.invoke(
        state,
        "Risk Agent",
        prompt
    )

    return state