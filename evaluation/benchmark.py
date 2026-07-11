import json
import os


def save_benchmark(state):
    """
    Save execution trajectory after each workflow run.
    """

    os.makedirs("outputs", exist_ok=True)

    with open("outputs/trajectory.json", "w") as f:
        json.dump(state["trajectory"], f, indent=4)

    print("Trajectory saved.")