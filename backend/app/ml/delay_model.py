import os
import pandas as pd
from sklearn.linear_model import LinearRegression

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "construction_3_months.xlsx")

df = pd.read_excel(DATA_PATH)
X = df[["rain_days", "manpower"]]
y = (df["planned_progress"] - df["actual_progress"]).clip(lower=0)

model = LinearRegression().fit(X, y)


def predict_delay(rain, manpower):
    return round(max(model.predict([[rain, manpower]])[0], 0), 2)