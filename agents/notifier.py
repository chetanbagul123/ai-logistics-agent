from prompts.prompts import NOTIFICATION_PROMPT
from services.llm_service import LLMService


def notifier(state):

    print("Notification Agent")

    prompt = f"""
{NOTIFICATION_PROMPT}

Recommendation

{state["recommendation"]}
"""

    state["notification"] = LLMService.invoke(
        state,
        "Notification Agent",
        prompt
    )

    return state