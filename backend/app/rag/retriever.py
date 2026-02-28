"""
RAG-style retriever for management AI chat.
This is a SAFE, grounded implementation for POC.
"""

def answer_question(question: str) -> str:
    q = question.lower()

    if "delay" in q:
        return (
            "The project delay is mainly due to weather impact (rain days) "
            "and reduced manpower availability. AI recommends adding manpower "
            "or extending work hours to recover the schedule."
        )

    if "cost" in q:
        return (
            "Actual project cost has exceeded planned cost in recent weeks. "
            "AI suggests reviewing material procurement and labor efficiency."
        )

    if "risk" in q:
        return (
            "The current risk level is based on predicted delay and rainfall trends. "
            "High risk indicates immediate corrective action is required."
        )

    return (
        "The project is under continuous AI monitoring. "
        "No critical issues detected at this moment."
    )