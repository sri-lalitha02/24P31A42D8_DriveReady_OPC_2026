# Day 8 – Healthcare Agent Role Cards

## 1. Healthcare Q&A Agent
- **Job:** Answer general healthcare questions using trusted medical documents (RAG).
- **Tools:** LLM, search_healthcare_docs.
- **Reads:** User message, retrieved medical documents.
- **Writes:** reply, sources, done.
- **Approval:** Not required for general health information.
- **Never:** Diagnose, prescribe medicines, or invent medical facts.

## 2. Healthcare Service Support Agent
- **Job:** Collect appointment, follow-up and healthcare service requests.
- **Tools:** Pydantic structured output.
- **Reads:** User message and request details.
- **Writes:** request, reply, done.
- **Approval:** Human approval required before confirming requests.
- **Never:** Confirm appointments without approval or diagnose users.

## 3. Healthcare Safety Agent
- **Job:** Identify potentially urgent health concerns and provide safe next steps.
- **Tools:** Urgency classification and LLM.
- **Reads:** User message and safety rules.
- **Writes:** reply, urgency, done.
- **Approval:** No approval required before urgent safety guidance.
- **Never:** Delay emergency guidance, diagnose, or recommend unsafe self-treatment.

## 4. Supervisor
- **Job:** Classify user intent and route requests to the correct agent.
- **Tools:** Intent classification and LangGraph routing.
- **Reads:** message, done, request, urgency.
- **Writes:** next.
- **Approval:** Does not approve requests; human reviewer handles approval.
- **Never:** Allow endless agent loops or route urgent concerns through ordinary appointment handling first.