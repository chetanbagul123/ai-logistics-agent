import json

with open("outputs/trajectory.json") as f:
    data = json.load(f)

latencies = [x["latency_sec"] for x in data]

tokens = [x["estimated_tokens"] for x in data]

print("=" * 40)

print("MODEL :", data[0]["model"])

print("Agents :", len(data))

print("Average Latency :", round(sum(latencies)/len(latencies),2))

print("Average Tokens :", round(sum(tokens)/len(tokens),2))

print("=" * 40)