from pathlib import Path

import joblib
import pandas as pd

BASE_DIR = Path(__file__).parent
model = joblib.load(BASE_DIR / "gym_churn_model.joblib")

high_risk_member = pd.DataFrame([{
    "age": 30,
    "visits_per_week": 0,
    "months_active": 1,
    "monthly_fee_inr": 1200,
}])
high_risk_prob = float(model.predict_proba(high_risk_member)[0][1])

low_risk_member = pd.DataFrame([{
    "age": 30,
    "visits_per_week": 6,
    "months_active": 24,
    "monthly_fee_inr": 1200,
}])
low_risk_prob = float(model.predict_proba(low_risk_member)[0][1])

print(f"High-risk case (0 visits, 1 month):   {high_risk_prob:.4f}")
print(f"Low-risk case  (6 visits, 24 months): {low_risk_prob:.4f}")

assert high_risk_prob > 0.60, f"Expected > 0.60, got {high_risk_prob:.4f}"
assert low_risk_prob < 0.20, f"Expected < 0.20, got {low_risk_prob:.4f}"

print("All churn model tests passed!")