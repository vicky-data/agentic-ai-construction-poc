from app.ml.delay_model import predict_delay

def progress_agent(data):
    return {"delay_days": predict_delay(data["rain_days"], data["manpower"])}