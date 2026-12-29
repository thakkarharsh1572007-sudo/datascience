import numpy as np
import pandas as pd

np.random.seed(42)

months = pd.date_range("2024-01-01", periods=24, freq="MS")
block_bases = {
    "A": 1850,
    "B": 2100,
    "C": 2350,
    "D": 2600,
}

rows = []
for month in months:
    summer_boost = 300 if month.month in (4, 5, 6) else 0
    for block, base in block_bases.items():
        noise = np.random.normal(loc=0, scale=80)
        units_kwh = round(base + summer_boost + noise, 2)
        bill_inr = round(units_kwh * 7.5, 2)
        rows.append({
            "month": month.strftime("%Y-%m-%d"),
            "block": block,
            "units_kwh": units_kwh,
            "bill_inr": bill_inr,
        })

df = pd.DataFrame(rows)
df.to_csv("society_power.csv", index=False)
print(f"Saved society_power.csv with {len(df)} rows.")