# 🚚 Autonomous Logistics Multi-Agent AI System

An autonomous multi-agent logistics decision intelligence system built using **LangGraph**, **LangChain**, **Gemini Flash (Google AI Studio)**, and **Llama 3.3 70B (Groq)**.

This project demonstrates how multiple AI agents collaborate to automatically recover from shipment delays by generating recovery plans, evaluating operational risks, selecting the optimal carrier, and notifying customers.

---

# Features

- Multi-Agent Architecture using LangGraph
- Shared Workflow State
- Gemini Flash Integration
- Llama 3.3 (Groq) Integration
- Automatic Model Switching
- Workflow Trajectory Logging
- Model Benchmarking
- Customer Notification Generation
- Modular Agent Design
- Experimental Evaluation

---

# Project Architecture

```

Telemetry Input
│
▼
Supervisor Agent
│
▼
Planner Agent
│
▼
Risk Analysis Agent
│
▼
Decision Agent
│
▼
Notification Agent
│
▼
Trajectory Logging
│
▼
Benchmark Evaluation

```

---

# Project Structure

```

ai-logistics-agent/

│

├── agents/

│ ├── supervisor.py

│ ├── planner.py

│ ├── risk.py

│ ├── decision.py

│ └── notification.py

│

├── data/

│ └── telemetry.json

│

├── evaluation/

│ ├── benchmark.py

│ ├── compare_models.py

│ ├── report.py

│ └── scoring.py

│

├── graph/

│ └── workflow.py

│

├── models/

│ ├── llm.py

│ └── model_selector.py

│

├── outputs/

│ ├── trajectory_gemini.json

│ ├── trajectory_llama.json

│ └── benchmark files

│

├── prompts/

│ └── prompts.py

│

├── services/

│ └── llm_service.py

│

├── app.py

├── requirements.txt

├── README.md

└── .env

```

---

# AI Agents

## 1. Supervisor Agent

Responsible for validating incoming telemetry and determining whether workflow execution should continue.

### Responsibilities

- Detect shipment delay
- Validate workflow
- Start autonomous execution

---

## 2. Planner Agent

Creates an operational recovery strategy for delayed shipments.

### Responsibilities

- Analyze delay
- Generate recovery plan
- Suggest logistics actions

---

## 3. Risk Analysis Agent

Evaluates available carriers and operational risks.

### Responsibilities

- ETA analysis
- Reliability assessment
- Cost comparison
- Risk evaluation

---

## 4. Decision Agent

Selects the best carrier using the planner and risk analysis outputs.

### Responsibilities

- Carrier selection
- Decision reasoning
- Final recommendation

---

## 5. Notification Agent

Generates customer-facing communication.

### Responsibilities

- Professional notification
- Updated ETA
- Apology message

---

# Technologies Used

| Category | Technology |
|----------|------------|
| Language | Python 3.11 |
| Agent Framework | LangGraph |
| LLM Framework | LangChain |
| Closed-source LLM | Gemini Flash |
| Open-source LLM | Llama 3.3 70B |
| Inference | Groq |
| Environment | dotenv |
| Benchmarking | Custom Evaluation Pipeline |

---

# Installation

Clone the repository

```bash
git clone <repository_url>

cd ai-logistics-agent
```

Create virtual environment

```bash
python -m venv venv
```

Activate

Windows

```bash
venv\Scripts\activate
```

Linux/Mac

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file.

```text
GOOGLE_API_KEY=your_google_api_key

GROQ_API_KEY=your_groq_api_key
```

---

# Running the Project

Execute

```bash
python app.py
```

---

# Running Benchmark

Gemini

```python
state["model"] = "gemini"
```

Run

```bash
python app.py
```

Rename output

```
trajectory_gemini.json
```

Now change

```python
state["model"] = "llama"
```

Run again

```bash
python app.py
```

Rename

```
trajectory_llama.json
```

---

# Compare Models

```bash
python evaluation/report.py
```

---

# Evaluation Metrics

The project evaluates each model using

- Execution Latency
- Estimated Token Usage
- Response Length
- Prompt Length
- Workflow Completion
- Agent Execution Order
- Response Quality Score

---

# Sample Benchmark

| Metric | Gemini | Llama |
|----------|---------|---------|
| Average Latency | 17.38 sec | 1.33 sec |
| Average Tokens | 323 | 220 |

---

# Example Workflow

Input

```json
{
    "shipment_id":"SHP-1001",
    "delay_hours":18,
    "destination":"London"
}
```

Output

- Supervisor validates shipment
- Planner generates recovery strategy
- Risk agent evaluates carriers
- Decision agent selects optimal carrier
- Notification agent informs customer

---

# Future Improvements

- Real-time logistics APIs
- Persistent memory
- RAG integration
- Vector database
- Human-in-the-loop approval
- Monitoring dashboard
- Docker deployment
- Kubernetes deployment
- Cloud deployment (AWS/GCP/Azure)

---

# Research Contribution

This project demonstrates a modular multi-agent architecture for autonomous logistics decision intelligence and compares proprietary and open-source Large Language Models using a shared benchmarking framework.

The implementation emphasizes explainability, modularity, reproducibility, and practical deployment considerations for enterprise AI systems.

---

# Author

**Chetan Bagul**

AI Engineer

Python | LangGraph | LangChain | Agentic AI | LLMs | RAG | Generative AI
