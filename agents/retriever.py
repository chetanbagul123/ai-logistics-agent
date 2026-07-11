import json

def retriever(state):

    print("\nRetrieval Agent")

    with open("data/carriers.json") as f:
        carriers = json.load(f)

    state["alternatives"] = carriers

    return state