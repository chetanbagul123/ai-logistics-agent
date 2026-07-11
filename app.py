import json

from graph.workflow import graph

with open("data/telemetry.json") as f:
    state = json.load(f)

# Default values
state["model"] = "llama"      # change to "llama" to test Groq
state["trajectory"] = []

from evaluation.benchmark import save_benchmark
result = graph.invoke(state)

print("\n===== DEBUG =====")
print(type(result))
print(result.keys())

print("\nTrajectory exists:", "trajectory" in result)

if "trajectory" in result:
    print("Trajectory length:", len(result["trajectory"]))

save_benchmark(result)

print("\nTrajectory")
for step in result["trajectory"]:
    print(step)

print("\nFinal Recommendation")
print(result["recommendation"])

print("\nCustomer Notification")
print(result["notification"])