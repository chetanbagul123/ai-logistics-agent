from pathlib import Path

folders = [
    "agents",
    "graph",
    "models",
    "prompts",
    "data",
    "evaluation",
    "outputs",
]

files = [
    "app.py",
    "requirements.txt",
    "README.md",
    ".env",
    "state.py",
    "agents/supervisor.py",
    "agents/planner.py",
    "agents/retriever.py",
    "agents/risk.py",
    "agents/decision.py",
    "agents/notifier.py",
    "graph/workflow.py",
    "models/llm.py",
    "prompts/prompts.py",
    "data/telemetry.json",
    "data/carriers.json",
    "evaluation/trajectory.py",
]

for folder in folders:
    Path(folder).mkdir(parents=True, exist_ok=True)

for file in files:
    Path(file).touch(exist_ok=True)

print("Project structure created successfully!")