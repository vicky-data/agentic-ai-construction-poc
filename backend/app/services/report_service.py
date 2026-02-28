"""
PDF report generator using ReportLab.
"""

import os
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4
from datetime import datetime
import pandas as pd

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "construction_3_months.xlsx")
REPORT_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "AI_Project_Report.pdf")


def generate_pdf_report():
    styles = getSampleStyleSheet()
    doc = SimpleDocTemplate(REPORT_PATH, pagesize=A4)

    elements = []

    # Title
    elements.append(Paragraph(
        "<b>AI Construction Project Report</b>",
        styles["Title"]
    ))
    elements.append(Spacer(1, 12))

    # Date
    elements.append(Paragraph(
        f"Generated on: {datetime.now().strftime('%d %b %Y %H:%M')}",
        styles["Normal"]
    ))
    elements.append(Spacer(1, 12))

    # Load data
    df = pd.read_excel(DATA_PATH).tail(30)

    planned_progress = round(df["planned_progress"].mean(), 2)
    actual_progress = round(df["actual_progress"].mean(), 2)

    planned_cost = int(df["planned_cost"].sum())
    actual_cost = int(df["actual_cost"].sum())
    overrun = max(actual_cost - planned_cost, 0)

    # Summary
    elements.append(Paragraph("<b>Project Summary</b>", styles["Heading2"]))
    elements.append(Paragraph(
        f"""
        Planned Progress (Avg): {planned_progress}%<br/>
        Actual Progress (Avg): {actual_progress}%<br/><br/>
        Planned Cost (30 days): ₹{planned_cost:,}<br/>
        Actual Cost (30 days): ₹{actual_cost:,}<br/>
        Cost Overrun: ₹{overrun:,}
        """,
        styles["Normal"]
    ))

    elements.append(Spacer(1, 12))

    # AI Recommendation
    elements.append(Paragraph("<b>AI Recommendation</b>", styles["Heading2"]))
    elements.append(Paragraph(
        "AI recommends increasing manpower and closely monitoring cost "
        "to mitigate further delays and overruns.",
        styles["Normal"]
    ))

    doc.build(elements)
    return REPORT_PATH