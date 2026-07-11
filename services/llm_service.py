import time
from datetime import datetime
from models.model_selector import get_model
from evaluation.scoring import score_response


class LLMService:

    @staticmethod
    def invoke(state, agent_name, prompt):

        model = get_model(state["model"])

        start = time.time()

        response = model.invoke(prompt)

        end = time.time()

        latency = round(end - start, 2)

        # Extract text
        if isinstance(response.content, list):
            text = "\n".join(
                item.get("text", "")
                for item in response.content
                if isinstance(item, dict)
            )
        else:
            text = response.content

        estimated_tokens = len(prompt.split()) + len(text.split())

        # Quality Score
        quality = score_response(text)

        state["trajectory"].append(
            {
                "timestamp": str(datetime.now()),
                "agent": agent_name,
                "model": state["model"],
                "latency_sec": latency,
                "prompt_length": len(prompt),
                "response_length": len(text),
                "estimated_tokens": estimated_tokens,
                "quality_score": quality,
                "response": text,
            }
        )

        return text