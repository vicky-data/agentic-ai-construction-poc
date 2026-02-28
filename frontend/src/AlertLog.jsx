import { useEffect, useState } from "react";

const API = import.meta.env.VITE_API_URL || "http://localhost:8000";

export default function AlertLog() {
    const [alerts, setAlerts] = useState([]);

    useEffect(() => {
        fetch(`${API}/alerts`)
            .then(res => res.json())
            .then(setAlerts)
            .catch(() => { });
    }, []);

    return (
        <div>
            <div className="card-header">
                <div className="card-icon red">🔔</div>
                <span className="card-title">Alert Log</span>
            </div>

            {alerts.length === 0 && (
                <div className="empty-state">
                    <span className="emoji">✅</span>
                    No alerts — all systems nominal
                </div>
            )}

            <div className="alert-list">
                {alerts.map((alert, index) => (
                    <div key={index} className="alert-item" style={{ animationDelay: `${index * 0.08}s` }}>
                        <span className={`alert-badge ${alert.priority}`}>
                            {alert.priority}
                        </span>
                        <span className="alert-message">{alert.message}</span>
                    </div>
                ))}
            </div>
        </div>
    );
}