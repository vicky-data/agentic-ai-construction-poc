from app.ml.risk_model import classify_risk

def risk_agent(data, delay):
    return classify_risk(data["rain_days"], delay)