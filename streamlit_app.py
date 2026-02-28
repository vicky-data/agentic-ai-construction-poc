"""
🏗️ Agentic AI Construction POC — Streamlit Dashboard
All-in-one: Charts, ML Models, AI Chat, PDF Reports, Email & WhatsApp Notifications
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import random
import smtplib
import urllib.parse
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime, timedelta
from io import BytesIO
from sklearn.linear_model import LinearRegression, LogisticRegression
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors

# ─────────────────────────────────────────────
# 🎨 Page Config
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Agentic AI Construction POC",
    page_icon="🏗️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
# 🎨 Premium Dark Theme CSS
# ─────────────────────────────────────────────
st.markdown("""
<style>
    /* Import Google Font */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

    /* Global */
    .stApp {
        font-family: 'Inter', sans-serif;
    }

    /* KPI Card */
    .kpi-card {
        background: linear-gradient(135deg, rgba(30,30,60,0.9), rgba(20,20,50,0.95));
        border: 1px solid rgba(100,100,255,0.15);
        border-radius: 16px;
        padding: 24px;
        text-align: center;
        box-shadow: 0 8px 32px rgba(0,0,0,0.3);
        backdrop-filter: blur(12px);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    .kpi-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 12px 40px rgba(80,80,255,0.2);
    }
    .kpi-value {
        font-size: 2.2rem;
        font-weight: 800;
        background: linear-gradient(135deg, #60a5fa, #a78bfa);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 8px 0;
    }
    .kpi-label {
        font-size: 0.85rem;
        color: rgba(200,200,255,0.7);
        text-transform: uppercase;
        letter-spacing: 1.5px;
        font-weight: 600;
    }
    .kpi-icon {
        font-size: 1.8rem;
        margin-bottom: 4px;
    }

    /* Section Headers */
    .section-header {
        font-size: 1.4rem;
        font-weight: 700;
        margin: 2rem 0 1rem 0;
        padding-bottom: 8px;
        border-bottom: 2px solid rgba(100,100,255,0.2);
    }

    /* Alert Badges */
    .alert-high {
        background: linear-gradient(135deg, #ef4444, #dc2626);
        color: white;
        padding: 8px 16px;
        border-radius: 8px;
        font-weight: 600;
        display: inline-block;
        margin: 4px;
    }
    .alert-medium {
        background: linear-gradient(135deg, #f59e0b, #d97706);
        color: white;
        padding: 8px 16px;
        border-radius: 8px;
        font-weight: 600;
        display: inline-block;
        margin: 4px;
    }
    .alert-low {
        background: linear-gradient(135deg, #10b981, #059669);
        color: white;
        padding: 8px 16px;
        border-radius: 8px;
        font-weight: 600;
        display: inline-block;
        margin: 4px;
    }

    /* Chat bubbles */
    .chat-user {
        background: rgba(60,60,120,0.6);
        border: 1px solid rgba(100,100,255,0.2);
        border-radius: 16px 16px 4px 16px;
        padding: 12px 18px;
        margin: 8px 0;
        max-width: 80%;
        margin-left: auto;
    }
    .chat-ai {
        background: rgba(30,30,70,0.6);
        border: 1px solid rgba(100,200,255,0.2);
        border-radius: 16px 16px 16px 4px;
        padding: 12px 18px;
        margin: 8px 0;
        max-width: 80%;
    }

    /* Notification success */
    .notif-success {
        background: linear-gradient(135deg, rgba(16,185,129,0.2), rgba(5,150,105,0.2));
        border: 1px solid rgba(16,185,129,0.4);
        border-radius: 12px;
        padding: 16px;
        margin: 8px 0;
    }
    .notif-fail {
        background: linear-gradient(135deg, rgba(239,68,68,0.2), rgba(220,38,38,0.2));
        border: 1px solid rgba(239,68,68,0.4);
        border-radius: 12px;
        padding: 16px;
        margin: 8px 0;
    }

    /* Hide default streamlit elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# 📊 Data Generation & Loading
# ─────────────────────────────────────────────
@st.cache_data
def generate_demo_data():
    """Generate 90 days of synthetic construction project data."""
    random.seed(42)
    np.random.seed(42)
    rows = []
    start = datetime(2024, 1, 1)
    for i in range(90):
        rows.append({
            "date": start + timedelta(days=i),
            "planned_progress": min(100, i * 1.1),
            "actual_progress": min(100, i * random.uniform(0.85, 1.05)),
            "rain_days": random.choice([0, 0, 1, 2]),
            "manpower": random.randint(40, 60),
            "planned_cost": 200000,
            "actual_cost": random.randint(180000, 260000),
        })
    return pd.DataFrame(rows)


# ─────────────────────────────────────────────
# 🤖 ML Models
# ─────────────────────────────────────────────
@st.cache_resource
def train_delay_model(df):
    X = df[["rain_days", "manpower"]]
    y = (df["planned_progress"] - df["actual_progress"]).clip(lower=0)
    model = LinearRegression().fit(X, y)
    return model


@st.cache_resource
def train_risk_model(df):
    df2 = df.copy()
    df2["delay"] = (df2["planned_progress"] - df2["actual_progress"]).clip(lower=0)
    df2["risk"] = df2["delay"].apply(lambda x: 2 if x > 5 else 1 if x > 2 else 0)
    X = df2[["rain_days", "delay"]]
    y = df2["risk"]
    model = LogisticRegression(max_iter=1000).fit(X, y)
    return model


def predict_delay(model, rain, manpower):
    return round(max(model.predict([[rain, manpower]])[0], 0), 2)


def classify_risk(model, rain, delay):
    labels = ["LOW", "MEDIUM", "HIGH"]
    return labels[model.predict([[rain, delay]])[0]]


# ─────────────────────────────────────────────
# 🧠 RAG-Style AI Chat
# ─────────────────────────────────────────────
def answer_question(question: str, df: pd.DataFrame) -> str:
    q = question.lower()
    last30 = df.tail(30)
    avg_progress = round(last30["actual_progress"].mean(), 1)
    avg_cost = int(last30["actual_cost"].mean())
    overrun = int((last30["actual_cost"] - last30["planned_cost"]).clip(lower=0).sum())

    if "delay" in q:
        return (
            f"📊 **Delay Analysis**: The project delay is mainly due to weather impact "
            f"(rain days) and reduced manpower availability. Current average progress is "
            f"**{avg_progress}%**. AI recommends adding manpower or extending work hours "
            f"to recover the schedule."
        )
    if "cost" in q:
        return (
            f"💰 **Cost Analysis**: Actual project cost has exceeded planned cost in recent weeks. "
            f"Average daily cost is **₹{avg_cost:,}** with a total overrun of **₹{overrun:,}**. "
            f"AI suggests reviewing material procurement and labor efficiency."
        )
    if "risk" in q:
        return (
            "⚠️ **Risk Assessment**: The current risk level is based on predicted delay and "
            "rainfall trends. High risk indicates immediate corrective action is required. "
            "Consider increasing site supervision and contingency planning."
        )
    if "progress" in q:
        return (
            f"📈 **Progress Update**: Average progress over the last 30 days is **{avg_progress}%**. "
            f"The project has seen some variance between planned and actual milestones. "
            f"AI recommends focusing on critical-path activities."
        )
    if "recommend" in q or "suggest" in q:
        return (
            "🤖 **AI Recommendations**:\n"
            "1. Increase manpower during dry weather windows\n"
            "2. Pre-order materials to avoid supply chain delays\n"
            "3. Implement daily progress tracking with automated alerts\n"
            "4. Schedule overtime in weeks with favorable weather forecast"
        )
    return (
        f"🏗️ The project is under continuous AI monitoring. "
        f"Average progress: **{avg_progress}%**, Average daily cost: **₹{avg_cost:,}**. "
        f"No critical issues detected at this moment. Ask about *delay*, *cost*, *risk*, "
        f"*progress*, or *recommendations* for specific insights."
    )


# ─────────────────────────────────────────────
# 📄 PDF Report Generator
# ─────────────────────────────────────────────
def generate_pdf_report(df):
    buffer = BytesIO()
    last30 = df.tail(30)
    styles = getSampleStyleSheet()
    doc = SimpleDocTemplate(buffer, pagesize=A4)
    elements = []

    # Title
    title_style = ParagraphStyle(
        "CustomTitle", parent=styles["Title"],
        fontSize=22, spaceAfter=20, textColor=colors.HexColor("#1e3a5f")
    )
    elements.append(Paragraph("🏗️ AI Construction Project Report", title_style))
    elements.append(Spacer(1, 12))

    # Date
    elements.append(Paragraph(
        f"Generated on: {datetime.now().strftime('%d %b %Y %H:%M')}",
        styles["Normal"]
    ))
    elements.append(Spacer(1, 20))

    # Summary Stats
    planned_progress = round(last30["planned_progress"].mean(), 2)
    actual_progress = round(last30["actual_progress"].mean(), 2)
    planned_cost = int(last30["planned_cost"].sum())
    actual_cost = int(last30["actual_cost"].sum())
    overrun = max(actual_cost - planned_cost, 0)

    elements.append(Paragraph("<b>Project Summary (Last 30 Days)</b>", styles["Heading2"]))
    elements.append(Spacer(1, 8))

    summary_data = [
        ["Metric", "Value"],
        ["Data Points", str(len(last30))],
        ["Planned Progress (Avg)", f"{planned_progress}%"],
        ["Actual Progress (Avg)", f"{actual_progress}%"],
        ["Planned Cost (Total)", f"₹{planned_cost:,}"],
        ["Actual Cost (Total)", f"₹{actual_cost:,}"],
        ["Cost Overrun", f"₹{overrun:,}"],
    ]
    table = Table(summary_data, colWidths=[250, 200])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1e3a5f")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 11),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.HexColor("#f0f4f8"), colors.white]),
        ("ALIGN", (1, 0), (1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ]))
    elements.append(table)
    elements.append(Spacer(1, 20))

    # AI Recommendation
    elements.append(Paragraph("<b>AI Recommendation</b>", styles["Heading2"]))
    elements.append(Paragraph(
        "Based on ML analysis: increase manpower during dry weather windows, "
        "pre-order materials to avoid supply delays, and implement daily progress "
        "tracking with automated alerts to mitigate further delays and overruns.",
        styles["Normal"]
    ))
    elements.append(Spacer(1, 12))

    # Risk Assessment
    elements.append(Paragraph("<b>Risk Assessment</b>", styles["Heading2"]))
    gap = planned_progress - actual_progress
    risk_text = (
        "HIGH — Immediate corrective action required." if gap > 5 else
        "MEDIUM — Close monitoring required." if gap > 2 else
        "LOW — Project on track."
    )
    elements.append(Paragraph(f"Current Risk Level: <b>{risk_text}</b>", styles["Normal"]))

    doc.build(elements)
    buffer.seek(0)
    return buffer


# ─────────────────────────────────────────────
# 📧 Email Notification
# ─────────────────────────────────────────────
def send_email(smtp_server, smtp_port, sender_email, sender_password, recipient, subject, body):
    try:
        msg = MIMEMultipart()
        msg["From"] = sender_email
        msg["To"] = recipient
        msg["Subject"] = subject

        html_body = f"""
        <html>
        <body style="font-family: Arial, sans-serif; background: #f0f4f8; padding: 20px;">
            <div style="max-width: 600px; margin: auto; background: white; border-radius: 12px;
                        padding: 30px; box-shadow: 0 4px 20px rgba(0,0,0,0.1);">
                <h2 style="color: #1e3a5f;">🏗️ Agentic AI Construction Alert</h2>
                <hr style="border: 1px solid #e2e8f0;">
                <p style="font-size: 15px; line-height: 1.6; color: #334155;">{body}</p>
                <hr style="border: 1px solid #e2e8f0;">
                <p style="font-size: 12px; color: #94a3b8;">
                    This alert was generated by the Agentic AI Construction Monitoring System.<br>
                    Sent at: {datetime.now().strftime('%d %b %Y %H:%M')}
                </p>
            </div>
        </body>
        </html>
        """
        msg.attach(MIMEText(html_body, "html"))

        server = smtplib.SMTP(smtp_server, int(smtp_port))
        server.starttls()
        server.login(sender_email, sender_password)
        server.send_message(msg)
        server.quit()
        return True, "Email sent successfully!"
    except Exception as e:
        return False, str(e)


# ─────────────────────────────────────────────
# 📲 WhatsApp Message Generator
# ─────────────────────────────────────────────
def generate_whatsapp_link(phone_number, message):
    encoded_msg = urllib.parse.quote(message)
    # Remove any non-digit characters from phone
    phone = "".join(filter(str.isdigit, phone_number))
    return f"https://wa.me/{phone}?text={encoded_msg}"


# ═══════════════════════════════════════════════
# 🏗️ MAIN APP
# ═══════════════════════════════════════════════
def main():
    # Load data and train models
    df = generate_demo_data()
    last30 = df.tail(30)
    delay_model = train_delay_model(df)
    risk_model = train_risk_model(df)

    # Current predictions
    latest = df.iloc[-1]
    current_delay = predict_delay(delay_model, latest["rain_days"], latest["manpower"])
    current_risk = classify_risk(risk_model, latest["rain_days"], current_delay)

    # ─── SIDEBAR ─────────────────────────────
    with st.sidebar:
        st.markdown("## ⚙️ Control Panel")
        st.markdown("---")

        # Approval Mode
        st.markdown("### 🔐 Approval Mode")
        approval_mode = st.radio(
            "Alert Sending Mode",
            ["AUTO", "MANUAL"],
            index=1,
            help="AUTO: alerts sent immediately. MANUAL: requires approval."
        )

        st.markdown("---")

        # Email Configuration
        st.markdown("### 📧 Email Settings")
        smtp_server = st.text_input("SMTP Server", value="smtp.gmail.com")
        smtp_port = st.text_input("SMTP Port", value="587")
        sender_email = st.text_input("Sender Email", placeholder="your_email@gmail.com")
        sender_password = st.text_input("App Password", type="password", placeholder="Gmail App Password")
        recipient_email = st.text_input("Recipient Email", placeholder="manager@company.com")

        st.markdown("---")

        # WhatsApp Configuration
        st.markdown("### 📲 WhatsApp Settings")
        whatsapp_number = st.text_input(
            "Recipient Phone (with country code)",
            placeholder="+919876543210"
        )

        st.markdown("---")
        st.markdown(
            "<p style='text-align:center; color:rgba(200,200,255,0.5); font-size:0.75rem;'>"
            "Agentic AI Construction POC v1.0<br>Powered by ML & Streamlit</p>",
            unsafe_allow_html=True
        )

    # ─── HEADER ──────────────────────────────
    col_h1, col_h2 = st.columns([3, 1])
    with col_h1:
        st.markdown("# 🏗️ Agentic AI Construction")
        st.markdown(
            "*Real-time project intelligence with ML predictions, "
            "automated risk analysis & smart notifications*"
        )
    with col_h2:
        risk_color = {"LOW": "🟢", "MEDIUM": "🟡", "HIGH": "🔴"}[current_risk]
        st.markdown(f"""
        <div style="text-align:right; padding-top:20px;">
            <span style="font-size:2.5rem;">{risk_color}</span><br>
            <span style="font-size:1.2rem; font-weight:700;">Risk: {current_risk}</span><br>
            <span style="font-size:0.85rem; color:rgba(200,200,255,0.7);">
                Mode: {approval_mode}
            </span>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # ─── KPI CARDS ───────────────────────────
    c1, c2, c3, c4 = st.columns(4)

    avg_progress = round(last30["actual_progress"].mean(), 1)
    avg_cost = int(last30["actual_cost"].mean())
    total_overrun = int((last30["actual_cost"] - last30["planned_cost"]).clip(lower=0).sum())

    with c1:
        st.markdown(f'''
        <div class="kpi-card">
            <div class="kpi-icon">📊</div>
            <div class="kpi-value">{len(last30)}</div>
            <div class="kpi-label">Data Points</div>
        </div>
        ''', unsafe_allow_html=True)

    with c2:
        st.markdown(f'''
        <div class="kpi-card">
            <div class="kpi-icon">📈</div>
            <div class="kpi-value">{avg_progress}%</div>
            <div class="kpi-label">Avg Progress</div>
        </div>
        ''', unsafe_allow_html=True)

    with c3:
        st.markdown(f'''
        <div class="kpi-card">
            <div class="kpi-icon">💰</div>
            <div class="kpi-value">₹{avg_cost:,}</div>
            <div class="kpi-label">Avg Daily Cost</div>
        </div>
        ''', unsafe_allow_html=True)

    with c4:
        st.markdown(f'''
        <div class="kpi-card">
            <div class="kpi-icon">🔥</div>
            <div class="kpi-value">₹{total_overrun:,}</div>
            <div class="kpi-label">Total Overrun</div>
        </div>
        ''', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ─── CHARTS ──────────────────────────────
    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:
        st.markdown('<div class="section-header">📈 Project Progress (30 Days)</div>', unsafe_allow_html=True)
        fig_progress = go.Figure()
        fig_progress.add_trace(go.Scatter(
            x=last30["date"], y=last30["planned_progress"],
            name="Planned", mode="lines",
            line=dict(color="#60a5fa", width=2),
            fill="tozeroy", fillcolor="rgba(96,165,250,0.1)"
        ))
        fig_progress.add_trace(go.Scatter(
            x=last30["date"], y=last30["actual_progress"],
            name="Actual", mode="lines",
            line=dict(color="#f472b6", width=2, dash="dot"),
            fill="tozeroy", fillcolor="rgba(244,114,182,0.1)"
        ))
        fig_progress.update_layout(
            template="plotly_dark",
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            height=350,
            margin=dict(l=20, r=20, t=20, b=20),
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="center", x=0.5),
            yaxis_title="Progress (%)",
        )
        st.plotly_chart(fig_progress, use_container_width=True)

    with chart_col2:
        st.markdown('<div class="section-header">💰 Cost Trend (30 Days)</div>', unsafe_allow_html=True)
        fig_cost = go.Figure()
        fig_cost.add_trace(go.Scatter(
            x=last30["date"], y=last30["planned_cost"],
            name="Planned Cost", mode="lines",
            line=dict(color="#34d399", width=2),
            fill="tozeroy", fillcolor="rgba(52,211,153,0.1)"
        ))
        fig_cost.add_trace(go.Scatter(
            x=last30["date"], y=last30["actual_cost"],
            name="Actual Cost", mode="lines",
            line=dict(color="#fbbf24", width=2, dash="dot"),
            fill="tozeroy", fillcolor="rgba(251,191,36,0.1)"
        ))
        fig_cost.update_layout(
            template="plotly_dark",
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            height=350,
            margin=dict(l=20, r=20, t=20, b=20),
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="center", x=0.5),
            yaxis_title="Cost (₹)",
        )
        st.plotly_chart(fig_cost, use_container_width=True)

    # ─── AI RISK MONITOR + DECISION AGENT ────
    st.markdown('<div class="section-header">🤖 AI Risk Monitor & Decision Agent</div>', unsafe_allow_html=True)

    risk_col1, risk_col2, risk_col3 = st.columns(3)

    with risk_col1:
        st.markdown("**Predicted Delay**")
        st.markdown(f"### {current_delay} days")
        st.caption(f"Rain: {int(latest['rain_days'])} days | Manpower: {int(latest['manpower'])}")

    with risk_col2:
        st.markdown("**Risk Classification**")
        risk_class = {"LOW": "alert-low", "MEDIUM": "alert-medium", "HIGH": "alert-high"}[current_risk]
        st.markdown(
            f'<span class="{risk_class}">⚡ {current_risk} RISK</span>',
            unsafe_allow_html=True
        )

    with risk_col3:
        st.markdown("**Decision Agent**")
        if current_risk == "HIGH":
            decision_msg = "🚨 High delay risk detected — immediate action required"
        elif current_risk == "MEDIUM":
            decision_msg = "⚠️ Monitor closely — potential issues ahead"
        else:
            decision_msg = "✅ Project on track — no issues detected"
        st.info(decision_msg)

    st.markdown("---")

    # ─── PDF REPORT + NOTIFICATIONS ──────────
    action_col1, action_col2, action_col3 = st.columns(3)

    with action_col1:
        st.markdown("#### 📄 AI Project Report")
        st.caption("Generate a comprehensive PDF report with AI insights and cost analysis.")
        pdf_buffer = generate_pdf_report(df)
        st.download_button(
            label="⬇ Download PDF Report",
            data=pdf_buffer,
            file_name=f"AI_Construction_Report_{datetime.now().strftime('%Y%m%d')}.pdf",
            mime="application/pdf",
            use_container_width=True,
        )

    with action_col2:
        st.markdown("#### 📧 Send Email Alert")
        st.caption("Send current risk status and AI recommendations via email.")
        if st.button("📧 Send Email Notification", use_container_width=True):
            if not sender_email or not sender_password or not recipient_email:
                st.warning("⚠️ Please configure email settings in the sidebar first.")
            else:
                email_body = (
                    f"<b>Project Status Update</b><br><br>"
                    f"Risk Level: <b>{current_risk}</b><br>"
                    f"Predicted Delay: <b>{current_delay} days</b><br>"
                    f"Avg Progress: <b>{avg_progress}%</b><br>"
                    f"Avg Daily Cost: <b>₹{avg_cost:,}</b><br>"
                    f"Total Overrun: <b>₹{total_overrun:,}</b><br><br>"
                    f"<b>AI Recommendation:</b> Increase manpower during dry weather, "
                    f"pre-order materials, and implement daily automated tracking."
                )
                with st.spinner("Sending email..."):
                    success, msg = send_email(
                        smtp_server, smtp_port,
                        sender_email, sender_password,
                        recipient_email,
                        f"🏗️ AI Construction Alert — Risk: {current_risk}",
                        email_body
                    )
                if success:
                    st.markdown(
                        f'<div class="notif-success">✅ {msg}<br>'
                        f'<small>Sent to: {recipient_email}</small></div>',
                        unsafe_allow_html=True
                    )
                else:
                    st.markdown(
                        f'<div class="notif-fail">❌ Failed: {msg}</div>',
                        unsafe_allow_html=True
                    )

    with action_col3:
        st.markdown("#### 📲 Send WhatsApp Alert")
        st.caption("Share current project status via WhatsApp message.")
        wa_message = (
            f"🏗️ *Agentic AI Construction Alert*\n\n"
            f"📊 Risk: *{current_risk}*\n"
            f"⏱️ Delay: *{current_delay} days*\n"
            f"📈 Progress: *{avg_progress}%*\n"
            f"💰 Avg Cost: *₹{avg_cost:,}*\n"
            f"🔥 Overrun: *₹{total_overrun:,}*\n\n"
            f"🤖 AI: Increase manpower & pre-order materials.\n"
            f"_{datetime.now().strftime('%d %b %Y %H:%M')}_"
        )
        if whatsapp_number:
            wa_link = generate_whatsapp_link(whatsapp_number, wa_message)
            st.link_button("📲 Send via WhatsApp", wa_link, use_container_width=True)
        else:
            if st.button("📲 Send via WhatsApp", use_container_width=True):
                st.warning("⚠️ Please enter a phone number in the sidebar first.")

    st.markdown("---")

    # ─── AI CHAT ─────────────────────────────
    st.markdown('<div class="section-header">🤖 AI Project Assistant</div>', unsafe_allow_html=True)
    st.caption("Ask about delays, costs, risks, progress, or get AI recommendations.")

    # Initialize chat history
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    # Quick question buttons
    q_col1, q_col2, q_col3, q_col4 = st.columns(4)
    quick_q = None
    with q_col1:
        if st.button("🕐 Delay Analysis", use_container_width=True):
            quick_q = "What is causing the delay?"
    with q_col2:
        if st.button("💰 Cost Analysis", use_container_width=True):
            quick_q = "What about the cost overrun?"
    with q_col3:
        if st.button("⚠️ Risk Assessment", use_container_width=True):
            quick_q = "What is the current risk level?"
    with q_col4:
        if st.button("💡 Recommendations", use_container_width=True):
            quick_q = "What do you recommend?"

    # Chat input
    user_input = st.chat_input("Ask the AI assistant about your project...")

    # Process input (either quick question or typed)
    question = quick_q or user_input
    if question:
        st.session_state.chat_history.append(("user", question))
        response = answer_question(question, df)
        st.session_state.chat_history.append(("ai", response))

    # Display chat history
    for role, msg in st.session_state.chat_history:
        if role == "user":
            with st.chat_message("user"):
                st.write(msg)
        else:
            with st.chat_message("assistant", avatar="🤖"):
                st.write(msg)

    # ─── ALERT LOG ───────────────────────────
    st.markdown("---")
    st.markdown('<div class="section-header">🔔 Alert History</div>', unsafe_allow_html=True)

    if "alert_log" not in st.session_state:
        st.session_state.alert_log = []

    # Auto-generate alert if risk is high and mode is AUTO
    if approval_mode == "AUTO" and current_risk in ["HIGH", "MEDIUM"]:
        alert_entry = {
            "time": datetime.now().strftime("%H:%M:%S"),
            "risk": current_risk,
            "delay": current_delay,
            "message": f"Auto-alert: {current_risk} risk detected (delay: {current_delay} days)",
        }
        if not st.session_state.alert_log or st.session_state.alert_log[-1]["message"] != alert_entry["message"]:
            st.session_state.alert_log.append(alert_entry)

    if st.session_state.alert_log:
        for alert in reversed(st.session_state.alert_log[-10:]):
            risk_class = {
                "HIGH": "alert-high", "MEDIUM": "alert-medium", "LOW": "alert-low"
            }.get(alert["risk"], "alert-low")
            st.markdown(
                f'<span class="{risk_class}">{alert["risk"]}</span> '
                f'<small>{alert["time"]}</small> — {alert["message"]}',
                unsafe_allow_html=True
            )
    else:
        st.markdown(
            '<div style="text-align:center; padding:20px; color:rgba(200,200,255,0.5);">'
            '✅ No alerts — all systems nominal</div>',
            unsafe_allow_html=True
        )

    # ─── DATA TABLE ──────────────────────────
    st.markdown("---")
    with st.expander("📋 Raw Data (Last 30 Days)", expanded=False):
        st.dataframe(
            last30.style.format({
                "planned_progress": "{:.1f}%",
                "actual_progress": "{:.1f}%",
                "planned_cost": "₹{:,.0f}",
                "actual_cost": "₹{:,.0f}",
            }),
            use_container_width=True,
            height=400,
        )


if __name__ == "__main__":
    main()
