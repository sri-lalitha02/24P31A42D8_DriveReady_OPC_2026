
from typing import TypedDict


class HealthcareState(TypedDict, total=False):
    # User's original message – app.py writes; all agents read
    message: str

    # Final response – agents write; app.py reads
    reply: str

    # Healthcare service request – Support writes; Approval and Operations read
    request: dict

    # Human's decision – Approval writes; Supervisor and routing read
    approved: bool

    # Medical reference sources – Q&A writes; app.py reads
    sources: list

    # Safety classification – Safety writes; Supervisor and app.py read
    urgency: str

    # Next agent selected – Supervisor writes; Router reads
    next: str

    # Completed agent names – Agents write; Supervisor reads
    done: list
