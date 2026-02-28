from fastapi import APIRouter
from app.services.notification_service import send_notification

router = APIRouter(prefix="/approve")

@router.post("/")
def approve(decision: dict):
    send_notification(decision)
    return {"status":"approved"}