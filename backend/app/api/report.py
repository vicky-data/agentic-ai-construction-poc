from fastapi import APIRouter
from fastapi.responses import FileResponse
from app.services.report_service import generate_pdf_report

router = APIRouter(prefix="/report", tags=["Reports"])


@router.get("/pdf")
def download_report():
    """
    Generate and download the AI Construction Project Report as PDF.
    """
    path = generate_pdf_report()
    return FileResponse(
        path,
        media_type="application/pdf",
        filename="AI_Project_Report.pdf",
    )