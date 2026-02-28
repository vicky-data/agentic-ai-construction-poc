"""
Approval rules engine.
Controls AUTO vs MANUAL alert sending.
"""

# Change this for demo:
# "AUTO"   -> alerts sent automatically
# "MANUAL" -> manager approval required
APPROVAL_MODE = "MANUAL"

def allow_notification(decision: dict) -> bool:
    if decision["priority"] != "HIGH":
        return False

    if APPROVAL_MODE == "MANUAL":
        return False

    return True