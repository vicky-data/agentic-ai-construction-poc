"""
Agentic AI Construction POC — FastAPI Backend
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import alerts, approve, chat, cost_trends, progress, report, trends

app = FastAPI(
    title="Agentic AI Construction POC",
    description="AI-powered construction project monitoring with ML predictions, risk analysis, and automated alerts.",
    version="1.0.0",
)

# CORS — allow frontend dev server
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers
app.include_router(trends.router)
app.include_router(cost_trends.router)
app.include_router(progress.router)
app.include_router(alerts.router)
app.include_router(approve.router)
app.include_router(chat.router)
app.include_router(report.router)


@app.get("/", tags=["Health"])
def health_check():
    return {"status": "ok", "service": "Agentic AI Construction POC"}
