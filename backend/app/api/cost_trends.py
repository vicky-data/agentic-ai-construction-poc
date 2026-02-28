import os
import pandas as pd
from fastapi import APIRouter

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "construction_3_months.xlsx")

router = APIRouter(prefix="/cost-trends", tags=["Charts"])


@router.get("/")
def get_cost_trends():
    """
    Returns last 30 days planned vs actual cost + overrun
    """
    df = pd.read_excel(DATA_PATH).tail(30)

    df["overrun"] = (df["actual_cost"] - df["planned_cost"]).clip(lower=0)

    return df[
        ["date", "planned_cost", "actual_cost", "overrun"]
    ].to_dict(orient="records")