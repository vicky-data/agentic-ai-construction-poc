"""
In-memory alert store for POC.
In production, this can be replaced with a database.
"""

ALERT_LOGS = []

def add_alert(alert: dict):
    ALERT_LOGS.append(alert)

def get_alerts():
    return ALERT_LOGS