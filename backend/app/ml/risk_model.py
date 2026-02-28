import os
import pandas as pd
from sklearn.linear_model import LogisticRegression

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "construction_3_months.xlsx")

df = pd.read_excel(DATA_PATH)
df["delay"] = (df["planned_progress"] - df["actual_progress"]).clip(lower=0)
df["risk"] = df["delay"].apply(lambda x: 2 if x > 5 else 1 if x > 2 else 0)

X = df[["rain_days", "delay"]]
y = df["risk"]

model = LogisticRegression(max_iter=1000).fit(X, y)


def classify_risk(rain, delay):
    return ["LOW", "MEDIUM", "HIGH"][model.predict([[rain, delay]])[0]]