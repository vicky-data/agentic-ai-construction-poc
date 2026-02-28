# 🏗️ Agentic AI Construction POC

AI-powered construction project monitoring with **ML-driven delay prediction**, **automated risk classification**, and **real-time alerts** — ready for client demonstration.

![Architecture](https://img.shields.io/badge/Stack-FastAPI%20%2B%20React%20%2B%20Vite-blue?style=flat-square)
![ML](https://img.shields.io/badge/ML-scikit--learn-orange?style=flat-square)
![Status](https://img.shields.io/badge/Status-POC%20Ready-brightgreen?style=flat-square)

---

## ⚡ Quick Start (Windows)

**Double-click `start.bat`** — it handles everything automatically.

Or run manually:

### Prerequisites
- **Python 3.10+** → [Download](https://www.python.org/downloads/)
- **Node.js 18+** → [Download](https://nodejs.org/)

### Step-by-Step

```bash
# 1. Install backend dependencies
cd backend
pip install -r requirements.txt

# 2. Generate demo data (90 days of construction data)
python -m app.data.demo_data

# 3. Start backend API server
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

Open a **new terminal**:

```bash
# 4. Install frontend dependencies
cd frontend
npm install

# 5. Start frontend dev server
npm run dev
```

### Access

| Service       | URL                                |
|---------------|------------------------------------|
| Frontend      | http://localhost:3000               |
| Backend API   | http://localhost:8000               |
| API Docs      | http://localhost:8000/docs          |
| PDF Report    | http://localhost:8000/report/pdf    |

---

## 🧠 Architecture

```
┌──────────────────────────────────────────────────────┐
│                   React Frontend (Vite)              │
│   Progress Charts │ Cost Charts │ AI Chat │ Alerts   │
└────────────────────────┬─────────────────────────────┘
                         │ REST API
┌────────────────────────▼─────────────────────────────┐
│                FastAPI Backend                        │
│  ┌─────────┐  ┌─────────┐  ┌──────────┐             │
│  │Progress │→ │  Risk   │→ │ Decision │→ Alert/Email │
│  │ Agent   │  │  Agent  │  │  Agent   │              │
│  └────┬────┘  └────┬────┘  └──────────┘              │
│       │            │                                  │
│  ┌────▼────┐  ┌────▼────┐  ┌──────────┐             │
│  │  Delay  │  │  Risk   │  │   RAG    │              │
│  │ Model   │  │  Model  │  │Retriever │              │
│  │(LinReg) │  │(LogReg) │  │ (Chat)   │              │
│  └─────────┘  └─────────┘  └──────────┘              │
└──────────────────────────────────────────────────────┘
```

## 🤖 Agentic Workflow

1. **Progress Agent** — Predicts delay days using Linear Regression (rain_days + manpower)
2. **Risk Agent** — Classifies risk level (LOW / MEDIUM / HIGH) via Logistic Regression
3. **Decision Agent** — Maps risk to priority and generates recommended action
4. **Notification** — Sends email alerts (SMTP) + mock WhatsApp for HIGH priority

## 📁 Project Structure

```
agentic-ai-construction-poc/
├── start.bat                  # One-click launcher
├── backend/
│   ├── requirements.txt
│   └── app/
│       ├── main.py            # FastAPI app entry
│       ├── api/               # REST endpoints
│       ├── agents/            # Agentic workflow
│       ├── ml/                # ML models
│       ├── rag/               # AI chat retriever
│       ├── services/          # Alerts, reports, notifications
│       └── data/              # Demo data & generated files
└── frontend/
    ├── package.json
    ├── vite.config.js
    ├── index.html
    └── src/
        ├── App.jsx            # Main dashboard
        ├── ProgressChart.jsx
        ├── CostChart.jsx
        └── AlertLog.jsx
```

## 📊 API Endpoints

| Method | Endpoint       | Description                        |
|--------|----------------|------------------------------------|
| GET    | `/`            | Health check                       |
| GET    | `/trends`      | 30-day progress data               |
| GET    | `/cost-trends` | 30-day cost data with overrun      |
| POST   | `/progress`    | Submit data → full agentic flow    |
| GET    | `/alerts`      | View all triggered alerts          |
| POST   | `/approve`     | Manual approval for notifications  |
| POST   | `/chat`        | AI assistant (RAG-style Q&A)       |
| GET    | `/report/pdf`  | Download AI-generated PDF report   |

---

## 📝 License

Internal POC — For demonstration purposes.
