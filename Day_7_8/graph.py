
from typing import Literal
from typing_extensions import TypedDict
from pydantic import BaseModel, Field

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt

from tools import llm, save_healthcare_request


# 1. Structured Handoff Model
class HealthcareRequest(BaseModel):
    """A non-diagnostic healthcare service request."""

    name: str = Field(
        description="User's first name"
    )

    request_type: Literal[
        "appointment",
        "general_health_information",
        "follow_up"
    ] = Field(
        description="Type of healthcare service request"
    )

    request_summary: str = Field(
        description="Short, non-diagnostic summary of the request. Do not include diagnoses or prescriptions."
    )

    preferred_date: str = Field(
        description="Preferred date, or 'Not specified'"
    )


# 2. Shared Graph State
class HealthcareState(TypedDict, total=False):
    message: str
    request: dict
    approved: bool
    reply: str


extractor = llm.with_structured_output(HealthcareRequest)


# 3. Healthcare Support
def support(state: HealthcareState) -> dict:
    """Prepare a healthcare service request."""

    request = extractor.invoke(
        "Extract a non-diagnostic healthcare service request. "
        "Do not diagnose or prescribe. "
        "If no preferred date is given, use 'Not specified'.\n\n"
        + state["message"]
    )

    return {"request": request.model_dump()}


# 4. Human Approval
def human_approval(state: HealthcareState) -> dict:
    """Pause and ask a human reviewer for approval."""

    decision = interrupt({
        "question": "Approve this healthcare service request?",
        "request": state["request"]
    })

    return {
        "approved": str(decision).strip().lower() in ("yes", "y")
    }


# 5. Operations: Save Approved Request
def operations(state: HealthcareState) -> dict:
    """Save an approved request."""

    request = {
        **state["request"],
        "approval_status": "Approved"
    }

    save_healthcare_request(request)

    return {
        "reply": (
            f"Thank you, {request['name']}! "
            "Your request has been approved and recorded."
        )
    }


# 6. Decline: Save Rejected Request
def decline(state: HealthcareState) -> dict:
    """Save a declined request for review."""

    request = {
        **state["request"],
        "approval_status": "Declined"
    }

    save_healthcare_request(request)

    return {
        "reply": (
            "Your request was declined and recorded for review."
        )
    }


# 7. Conditional Routing
def after_approval(state: HealthcareState) -> str:
    return "operations" if state["approved"] else "decline"


# 8. Build the Approval Graph
builder = StateGraph(HealthcareState)

builder.add_node("support", support)
builder.add_node("human_approval", human_approval)
builder.add_node("operations", operations)
builder.add_node("decline", decline)

builder.add_edge(START, "support")
builder.add_edge("support", "human_approval")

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


# 9. Compile Graph
graph = builder.compile(
    checkpointer=InMemorySaver()
)
