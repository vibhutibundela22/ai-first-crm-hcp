
from langgraph.graph import StateGraph, END
from typing import TypedDict
from tools.log_interaction import log_interaction_tool
from tools.summarize_interaction import summarize_interaction_tool
from tools.validate_compliance import validate_compliance_tool

class InteractionState(TypedDict):
    raw_text: str
    summary: str
    compliant: bool
    result: dict

def summarize(state: InteractionState):
    state["summary"] = summarize_interaction_tool(state["raw_text"])
    return state

def validate(state: InteractionState):
    state["compliant"] = validate_compliance_tool(state["summary"])
    return state

def log(state: InteractionState):
    state["result"] = log_interaction_tool(state["summary"])
    return state

graph = StateGraph(InteractionState)
graph.add_node("summarize", summarize)
graph.add_node("validate", validate)
graph.add_node("log", log)

graph.set_entry_point("summarize")
graph.add_edge("summarize", "validate")
graph.add_edge("validate", "log")
graph.add_edge("log", END)

hcp_agent = graph.compile()

def run(message: str):
    return hcp_agent.invoke({"raw_text": message})
