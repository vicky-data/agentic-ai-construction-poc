import { useEffect, useState } from "react";
import ProgressChart from "./ProgressChart";
import CostChart from "./CostChart";
import AlertLog from "./AlertLog";
import "./App.css";

const API = import.meta.env.VITE_API_URL || "http://localhost:8000";

export default function App() {
    const [progressData, setProgressData] = useState([]);
    const [costData, setCostData] = useState([]);
    const [chatMessages, setChatMessages] = useState([]);
    const [chatInput, setChatInput] = useState("");
    const [chatLoading, setChatLoading] = useState(false);

    useEffect(() => {
        fetch(`${API}/trends`)
            .then(res => res.json())
            .then(setProgressData)
            .catch(() => { });

        fetch(`${API}/cost-trends`)
            .then(res => res.json())
            .then(setCostData)
            .catch(() => { });
    }, []);

    const avgProgress = progressData.length
        ? (progressData.reduce((s, d) => s + (d.actual_progress || 0), 0) / progressData.length).toFixed(1)
        : "—";
    const avgCost = costData.length
        ? "₹" + Math.round(costData.reduce((s, d) => s + (d.actual_cost || 0), 0) / costData.length).toLocaleString()
        : "—";
    const totalOverrun = costData.length
        ? "₹" + costData.reduce((s, d) => s + (d.overrun || 0), 0).toLocaleString()
        : "—";

    const sendChat = async () => {
        const q = chatInput.trim();
        if (!q) return;

        setChatMessages(prev => [...prev, { role: "user", text: q }]);
        setChatInput("");
        setChatLoading(true);

        try {
            const res = await fetch(`${API}/chat`, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ question: q }),
            });
            const data = await res.json();
            setChatMessages(prev => [...prev, { role: "ai", text: data.answer }]);
        } catch {
            setChatMessages(prev => [...prev, { role: "ai", text: "⚠ Unable to reach the AI server." }]);
        }
        setChatLoading(false);
    };

    const handleKeyDown = (e) => {
        if (e.key === "Enter") sendChat();
    };

    return (
        <div className="app-wrapper">
            <div className="container">
                {/* ── Header ── */}
                <header className="header">
                    <div className="header-badge">
                        <span className="dot"></span>
                        AI Monitoring Active
                    </div>
                    <h1>🏗️ Agentic AI Construction</h1>
                    <p className="header-subtitle">
                        Real-time project intelligence with ML predictions &amp; automated risk analysis
                    </p>
                </header>

                {/* ── Stats Row ── */}
                <div className="stats-row">
                    <div className="stat-card blue">
                        <div className="stat-label">Data Points</div>
                        <div className="stat-value blue">{progressData.length}</div>
                    </div>
                    <div className="stat-card green">
                        <div className="stat-label">Avg Progress</div>
                        <div className="stat-value green">{avgProgress}%</div>
                    </div>
                    <div className="stat-card orange">
                        <div className="stat-label">Avg Daily Cost</div>
                        <div className="stat-value orange">{avgCost}</div>
                    </div>
                    <div className="stat-card purple">
                        <div className="stat-label">Total Overrun</div>
                        <div className="stat-value purple">{totalOverrun}</div>
                    </div>
                </div>

                {/* ── Charts ── */}
                <div className="grid-2">
                    <div className="card" style={{ animationDelay: "0.35s" }}>
                        <div className="card-header">
                            <div className="card-icon blue">📈</div>
                            <span className="card-title">Project Progress (30 Days)</span>
                        </div>
                        <ProgressChart data={progressData} />
                    </div>

                    <div className="card" style={{ animationDelay: "0.4s" }}>
                        <div className="card-header">
                            <div className="card-icon green">💰</div>
                            <span className="card-title">Cost Trend (30 Days)</span>
                        </div>
                        <CostChart data={costData} />
                    </div>
                </div>

                {/* ── Report ── */}
                <div className="card card-full" style={{ animationDelay: "0.45s" }}>
                    <div className="report-section">
                        <div>
                            <div className="card-header" style={{ marginBottom: 4 }}>
                                <div className="card-icon purple">📄</div>
                                <span className="card-title">AI Project Report</span>
                            </div>
                            <p className="report-info">
                                Generate a comprehensive PDF report with AI insights, cost analysis, and recommendations.
                            </p>
                        </div>
                        <button
                            className="btn btn-primary"
                            onClick={() => window.open(`${API}/report/pdf`, "_blank")}
                        >
                            ⬇ Download PDF
                        </button>
                    </div>
                </div>

                {/* ── Chat + Alerts ── */}
                <div className="grid-2">
                    <div className="card" style={{ animationDelay: "0.5s" }}>
                        <div className="card-header">
                            <div className="card-icon orange">🤖</div>
                            <span className="card-title">AI Project Assistant</span>
                        </div>
                        <div className="chat-container">
                            <div className="chat-messages" id="chat-scroll">
                                {chatMessages.length === 0 && (
                                    <div className="empty-state">
                                        <span className="emoji">💬</span>
                                        Ask about delays, costs, or risks
                                    </div>
                                )}
                                {chatMessages.map((m, i) => (
                                    <div key={i} className={`chat-bubble ${m.role}`}>
                                        {m.text}
                                    </div>
                                ))}
                                {chatLoading && (
                                    <div className="chat-bubble ai" style={{ opacity: 0.6 }}>
                                        Thinking…
                                    </div>
                                )}
                            </div>
                            <div className="chat-input-row">
                                <input
                                    className="chat-input"
                                    type="text"
                                    placeholder="Ask the AI assistant…"
                                    value={chatInput}
                                    onChange={e => setChatInput(e.target.value)}
                                    onKeyDown={handleKeyDown}
                                    id="chat-input"
                                />
                                <button className="btn btn-secondary" onClick={sendChat}>
                                    Send
                                </button>
                            </div>
                        </div>
                    </div>

                    <div className="card" style={{ animationDelay: "0.55s" }}>
                        <AlertLog />
                    </div>
                </div>
            </div>
        </div>
    );
}