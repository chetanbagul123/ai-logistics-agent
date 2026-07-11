from langgraph.graph import StateGraph, END

from state import LogisticsState

from agents.supervisor import supervisor
from agents.planner import planner
from agents.retriever import retriever
from agents.risk import risk_agent
from agents.decision import decision_agent
from agents.notifier import notifier

builder = StateGraph(LogisticsState)

builder.add_node("Supervisor", supervisor)
builder.add_node("Planner", planner)
builder.add_node("Retriever", retriever)
builder.add_node("Risk", risk_agent)
builder.add_node("Decision", decision_agent)
builder.add_node("Notifier", notifier)

builder.set_entry_point("Supervisor")

builder.add_edge("Supervisor", "Planner")
builder.add_edge("Planner", "Retriever")
builder.add_edge("Retriever", "Risk")
builder.add_edge("Risk", "Decision")
builder.add_edge("Decision", "Notifier")
builder.add_edge("Notifier", END)

graph = builder.compile()