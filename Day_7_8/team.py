
import logging
from typing import Literal

from pydantic import BaseModel, Field
from langgraph.graph import StateGraph, START, END

from state import HealthcareState
from tools import llm
from agents import (
    healthcare_qa,
    service_support,
    safety,
    human_approval,
    operations,
    decline
)

log = logging.getLogger("healthcare_team")


# 1. Supervisor Decision Model
class SupervisorDecision(BaseModel):
    next: Literal[
        "healthcare_qa",
        "service_support",
        "safety"
    ] = Field(
        description="Choose the most suitable healthcare agent."
    )


supervisor_checker = llm.with_structured_output(SupervisorDecision)


# 2. Supervisor
def supervisor(state: HealthcareState) -> dict:
    message = state["message"].lower()

    # Safety rules always get priority
    urgent_terms = [
        "difficulty breathing",
        "can't breathe",
        "cannot breathe",
        "severe chest pain",
        "unconscious",
        "not responding",
        "heavy bleeding",
        "severe bleeding",
        "signs of stroke",
        "suicidal",
        "self harm"
    ]

    if any(term in message for term in urgent_terms):
        next_agent = "safety"

    else:
        decision = supervisor_checker.invoke([
            (
                "system",
                "You are a healthcare request supervisor. "
                "Choose exactly one agent:\n"
                "- healthcare_qa: general healthcare information questions.\n"
                "- service_support: appointments, follow-ups and service requests.\n"
                "- safety: health concerns that need cautious guidance.\n"
                "Never diagnose or prescribe. "
                "When uncertain about a medical concern, choose safety."
            ),
            ("human", state["message"])
        ])

        next_agent = decision.next

    log.info("supervisor: selected %s", next_agent)
    return {"next": next_agent}


# 3. Router
def route_next(state: HealthcareState) -> str:
    return state["next"]


# 4. Build Healthcare Team Graph
builder = StateGraph(HealthcareState)

builder.add_node("supervisor", supervisor)
builder.add_node("healthcare_qa", healthcare_qa)
builder.add_node("service_support", service_support)
builder.add_node("safety", safety)
builder.add_node("human_approval", human_approval)
builder.add_node("operations", operations)
builder.add_node("decline", decline)


# Starting point
builder.add_edge(START, "supervisor")


# Supervisor routing
builder.add_conditional_edges(
    "supervisor",
    route_next,
    {
        "healthcare_qa": "healthcare_qa",
        "service_support": "service_support",
        "safety": "safety"
    }
)


# Q&A and Safety finish their tasks
builder.add_edge("healthcare_qa", END)
builder.add_edge("safety", END)


# Service requests require human approval
builder.add_edge("service_support", "human_approval")


# Approval decides the next step
def after_approval(state: HealthcareState) -> str:
    return "operations" if state["approved"] else "decline"


builder.add_conditional_edges(
    "human_approval",
    after_approval,
    {
        "operations": "operations",
        "decline": "decline"
    }
)

builder.add_edge("operations", END)
builder.add_edge("decline", END)


# 5. Compile with Memory Checkpointing
from langgraph.checkpoint.memory import InMemorySaver

team = builder.compile(
    checkpointer=InMemorySaver()
)
