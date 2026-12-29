from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, f1_score, precision_score, recall_score
from sklearn.model_selection import train_test_split

BASE_DIR = Path(__file__).parent

np.random.seed(42)

n_rows = 600

age = np.random.randint(18, 61, size=n_rows)
visits_per_week = np.random.randint(0, 8, size=n_rows)
months_active = np.random.randint(1, 37, size=n_rows)
monthly_fee_inr = np.random.choice([800, 1200, 1800], size=n_rows)

logit = 2.5 - 0.9 * visits_per_week - 0.04 * months_active
churn_prob = 1 / (1 + np.exp(-logit))
churned = (np.random.rand(n_rows) < churn_prob).astype(int)

df = pd.DataFrame({
    "age": age,
    "visits_per_week": visits_per_week,
    "months_active": months_active,
    "monthly_fee_inr": monthly_fee_inr,
    "churned": churned,
})

csv_path = BASE_DIR / "gym_members.csv"
df.to_csv(csv_path, index=False)
print(f"Saved {csv_path.name} with {len(df)} rows (churn rate: {df['churned'].mean():.1%})")

FEATURE_COLS = ["age", "visits_per_week", "months_active", "monthly_fee_inr"]
X = df[FEATURE_COLS]
y = df["churned"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42
)

model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

precision = precision_score(y_test, y_pred)
recall = recall_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred)
cm = confusion_matrix(y_test, y_pred)

print(f"Churn Precision: {precision:.4f}")
print(f"Churn Recall:    {recall:.4f}")
print(f"Churn F1 Score:  {f1:.4f}")
print("Confusion Matrix:")
print(cm)

model_path = BASE_DIR / "gym_churn_model.joblib"
joblib.dump(model, model_path)
print(f"Saved model to {model_path.name}")