import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split

np.random.seed(42)

n_samples = 1000

age_years = np.random.randint(1, 13, size=n_samples)
km_driven = np.random.randint(2000, 90001, size=n_samples)
engine_cc = np.random.randint(100, 351, size=n_samples)
owners = np.random.randint(1, 4, size=n_samples)

noise = np.random.normal(loc=0, scale=4000, size=n_samples)
price_inr = (
    90000
    + 280 * engine_cc
    - 4500 * age_years
    - 0.35 * km_driven
    - 3000 * (owners - 1)
    + noise
)

df = pd.DataFrame({
    "age_years": age_years,
    "km_driven": km_driven,
    "engine_cc": engine_cc,
    "owners": owners,
    "price_inr": price_inr,
})

FEATURE_COLS = ["age_years", "km_driven", "engine_cc", "owners"]
X = df[FEATURE_COLS]
y = df["price_inr"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = RandomForestRegressor(n_estimators=100, max_depth=8, random_state=42)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print(f"Test MAE: Rs {mae:,.2f}")
print(f"Test R2:  {r2:.4f}")

joblib.dump(model, "two_wheeler_model.pkl")
print("Saved model to two_wheeler_model.pkl")