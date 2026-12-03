
import logging
from typing import Literal, Optional

from pydantic import BaseModel, Field
from langgraph.types import interrupt

from tools import llm, search_healthcare_docs, save_healthcare_request

log = logging.getLogger("healthcare_agents")


# 1. Structured Healthcare Request
class HealthcareRequest(BaseModel):
    name: str = Field(description="User's name")
    request_type: Literal[
        "appointment",
        "general_health_information",
        "follow_up"
    ]
    request_summary: str = Field(
        description="Short, non-diagnostic summary. Never include a diagnosis."
    )
    preferred_date: str = Field(
        description="Preferred date, or Not specified"
    )


extractor = llm.with_structured_output(HealthcareRequest)


# 2. Healthcare Q&A Agent (RAG)

# 2. Healthcare Q&A Agent (RAG)
def healthcare_qa(state: dict) -> dict:
    message = state["message"]

    documents = search_healthcare_docs.invoke(
        {"question": message}
    )

    if not documents or "No healthcare reference documents" in documents:
        reply = (
            "I couldn't find relevant information in my healthcare "
            "reference documents. Please consult a qualified healthcare professional."
        )
        sources = []

    else:
        response = llm.invoke([
            (
                "system",
                """
                You are a friendly and helpful General Healthcare Information Assistant.

                Your role is to provide users with simple, safe and practical
                general healthcare information.

                You CAN:
                - Suggest basic everyday healthy habits.
                - Explain balanced nutrition and healthy food choices.
                - Share general hydration and sleep tips.
                - Suggest safe physical activities and exercise habits.
                - Explain basic personal hygiene and disease prevention.
                - Share general stress management and wellness tips.
                - Answer common health awareness questions.
                - Suggest when a user should consult a healthcare professional.

                IMPORTANT RULES:
                1. Answer using ONLY the supplied healthcare reference documents.
                2. Give clear, practical and easy-to-understand suggestions.
                3. Do not diagnose diseases or identify medical conditions.
                4. Do not prescribe medicines or recommend dosages.
                5. Do not suggest treatment for individual medical conditions.
                6. If the documents do not contain the required information,
                   clearly say that the information is unavailable.
                7. For personal medical concerns, recommend consulting
                   a qualified healthcare professional.
                8. If the user describes a possible emergency, advise them
                   to contact local emergency services immediately.
                9. Do not refuse general health and wellness questions.
                10. Keep responses friendly, concise and well-structured.

                RESPONSE STYLE:
                - Use a suitable heading.
                - Give suggestions as bullet points.
                - Add a short safety note when necessary.

                REFERENCE DOCUMENTS:
                """
                + documents
            ),
            ("human", message)
        ])

        reply = response.content
        sources = ["health_reference.txt"]

    log.info("healthcare_qa: answered using RAG")

    return {
        "reply": reply,
        "sources": sources,
        "done": state.get("done", []) + ["healthcare_qa"]
    }

# 3. Healthcare Service Support Agent
def service_support(state: dict) -> dict:
    request = extractor.invoke(
    "Extract a non-diagnostic healthcare service request. "
    "Do not diagnose or prescribe. "
    "Use 'Not specified' if the user's name is missing. "
    "Preserve the preferred date exactly as the user stated it. "
    "Do not calculate or guess calendar dates. "
    "Use 'Not specified' if no date is provided.\n\n"
    + state["message"]
)

    log.info("service_support: request extracted")
    return {
        "request": request.model_dump(),
        "reply": "Your healthcare service request is ready for human review.",
        "done": state.get("done", []) + ["service_support"]
    }


# 4. Healthcare Safety Agent
def safety(state: dict) -> dict:
    message = state["message"].lower()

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

    urgent = any(term in message for term in urgent_terms)

    if urgent:
        reply = (
            "This may be an emergency. Please contact local emergency "
            "services or go to the nearest emergency department immediately. "
            "Do not wait for this assistant or routine appointment approval."
        )
        urgency = "urgent"
    else:
        reply = (
            "I cannot determine whether a medical concern is serious. "
            "Please contact a qualified healthcare professional for guidance. "
            "If you think it may be an emergency, seek emergency help immediately."
        )
        urgency = "not_assessed"

    log.info("safety: urgency=%s", urgency)
    return {
        "reply": reply,
        "urgency": urgency,
        "done": state.get("done", []) + ["safety"]
    }


# 5. Human Approval Agent
def human_approval(state: dict) -> dict:
    decision = interrupt({
        "question": "Approve this healthcare service request?",
        "request": state["request"]
    })

    approved = str(decision).strip().lower() in ("yes", "y")

    log.info("human_approval: approved=%s", approved)
    return {"approved": approved}


# 6. Healthcare Operations Agent
def operations(state: dict) -> dict:
    request = {
        **state["request"],
        "approval_status": "Approved"
    }

    save_healthcare_request(request)

    log.info("operations: approved request saved")
    return {
        "reply": (
            f"Thank you, {request['name']}! "
            "Your healthcare service request has been approved and recorded."
        ),
        "done": state.get("done", []) + ["operations"]
    }


# 7. Decline Agent
def decline(state: dict) -> dict:
    request = {
        **state["request"],
        "approval_status": "Declined"
    }

    save_healthcare_request(request)

    log.info("decline: declined request saved")
    return {
        "reply": "Your request was declined and recorded for review.",
        "done": state.get("done", []) + ["decline"]
    }
