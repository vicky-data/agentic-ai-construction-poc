"""
Notification service.
- Real Email (SMTP)
- Mock WhatsApp (console)
"""

import smtplib
from email.mime.text import MIMEText
from app.services.alert_store import add_alert

# ⚠️ CONFIGURE FOR YOUR EMAIL
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
SMTP_EMAIL = "YOUR_EMAIL@gmail.com"
SMTP_PASSWORD = "APP_PASSWORD"  # Gmail App Password

def send_notification(decision: dict):
    message = decision["message"]
    priority = decision["priority"]

    # ---------- REAL EMAIL ----------
    try:
        msg = MIMEText(message)
        msg["Subject"] = "🚧 AI Construction Alert"
        msg["From"] = SMTP_EMAIL
        msg["To"] = "manager@email.com"

        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(SMTP_EMAIL, SMTP_PASSWORD)
        server.send_message(msg)
        server.quit()

        email_status = "SENT"
    except Exception as e:
        email_status = f"FAILED: {e}"

    # ---------- MOCK WHATSAPP ----------
    print("📲 WHATSAPP (MOCK):", message)

    # ---------- STORE ALERT ----------
    add_alert({
        "priority": priority,
        "message": message,
        "channels": ["email", "whatsapp"],
        "email_status": email_status
    })