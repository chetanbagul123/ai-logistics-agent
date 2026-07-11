import json


def load(file):

    with open(file) as f:

        return json.load(f)


gemini = load("outputs/trajectory_gemini.json")

llama = load("outputs/trajectory_llama.json")


def avg_latency(data):

    return sum(x["latency_sec"] for x in data)/len(data)


def avg_tokens(data):

    return sum(x["estimated_tokens"] for x in data)/len(data)


print("\nBenchmark Results\n")

print("-"*60)

print(f"{'Metric':25}{'Gemini':15}{'Llama'}")

print("-"*60)

print(f"{'Average Latency':25}{avg_latency(gemini):<15.2f}{avg_latency(llama):.2f}")

print(f"{'Average Tokens':25}{avg_tokens(gemini):<15.0f}{avg_tokens(llama):.0f}")

print("-"*60)