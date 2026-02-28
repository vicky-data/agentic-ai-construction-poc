def decision_agent(delay, risk):
    if risk=="HIGH":
        return {"priority":"HIGH","message":"High delay risk detected"}
    if risk=="MEDIUM":
        return {"priority":"MEDIUM","message":"Monitor closely"}
    return {"priority":"LOW","message":"Project on track"}