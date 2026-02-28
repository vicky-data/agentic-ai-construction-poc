"""
Generate 90 days of synthetic construction project data.
Run: python -m app.data.demo_data  (from the backend/ directory)
"""

import os
import pandas as pd
import random
from datetime import datetime, timedelta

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
        "actual_cost": random.randint(180000, 260000)
    })

# Resolve path relative to this script's directory
_dir = os.path.dirname(os.path.abspath(__file__))
output_path = os.path.join(_dir, "construction_3_months.xlsx")
pd.DataFrame(rows).to_excel(output_path, index=False)
print(f"Demo data generated: {output_path}")