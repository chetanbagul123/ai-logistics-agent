from datetime import datetime
import json


def add_step(
    state,
    agent,
    model,
    prompt,
    response,
    latency,
    tokens,
):

    if "trajectory" not in state:

        state["trajectory"] = []

    state["trajectory"].append({

        "timestamp": str(datetime.now()),

        "agent": agent,

        "model": model,

        "latency": latency,

        "estimated_tokens": tokens,

        "prompt": prompt,

        "response": response

    })


def save(state):

    with open("outputs/trajectory.json","w") as f:

        json.dump(state["trajectory"],f,indent=4)
    print("Trajectory saved to outputs/trajectory.json")