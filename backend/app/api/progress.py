from fastapi import APIRouter
from app.agents.progress_agent import progress_agent
from app.agents.risk_agent import risk_agent
from app.agents.decision_agent import decision_agent
from app.services.rules_engine import allow_notification
from app.services.notification_service import send_notification

router = APIRouter(prefix="/progress", tags=["Agentic Flow"])

@router.post("/")
def submit_progress(data: dict):
    """
    Core agentic workflow:
    Progress → Risk → Decision → Alert
    """

    # 1. Progress agent (ML delay prediction)
    progress = progress_agent(data)

    # 2. Risk agent (Logistic regression)
    risk = risk_agent(data, progress["delay_days"])

    # 3. Decision agent
    decision = decision_agent(progress["delay_days"], risk)

    # 4. Approval + notification
    if allow_notification(decision):
        send_notification(decision)

    return {
        "delay_days": progress["delay_days"],
        "risk_level": risk,
        "decision": decision
    }