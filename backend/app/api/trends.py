import os
import pandas as pd
from fastapi import APIRouter

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "construction_3_months.xlsx")

router = APIRouter(prefix="/trends", tags=["Charts"])


@router.get("/")
def get_progress_trends():
    """
    Returns last 30 days planned vs actual progress
    """
    df = pd.read_excel(DATA_PATH)

    data = df.tail(30)[
        ["date", "planned_progress", "actual_progress"]
    ]

    return data.to_dict(orient="records")