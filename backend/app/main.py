"""
Agentic AI Construction POC — FastAPI Backend
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import os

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

# 🚀 Serve Frontend (Mount Static Files)
# Path to built React app
static_path = os.path.join(os.path.dirname(__file__), "..", "..", "frontend", "dist")
if os.path.exists(static_path):
    app.mount("/", StaticFiles(directory=static_path, html=True), name="static")


@app.get("/health", tags=["Health"])
def health_check():
    return {"status": "ok", "service": "Agentic AI Construction POC"}
