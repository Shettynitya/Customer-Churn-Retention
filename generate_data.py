"""Generates a SYNTHETIC telecom-style churn dataset (7,000 customers) with missing values and messy fields."""
import numpy as np, pandas as pd
rng = np.random.default_rng(3)
N = 7000
contract = rng.choice(["Month-to-month", "One year", "Two year"], N, p=[.55, .25, .20])
tenure = np.where(contract == "Month-to-month", rng.integers(1, 40, N), rng.integers(6, 72, N))
pay = rng.choice(["Electronic check", "Mailed check", "Bank transfer", "Credit card"], N, p=[.35, .2, .22, .23])
monthly = np.round(rng.uniform(20, 115, N), 2)
logit = -1.5 + 1.3 * (contract == "Month-to-month") - 0.9 * (contract == "Two year") - 0.03 * tenure + 0.6 * (pay == "Electronic check") + 0.008 * (monthly - 60)
churn = rng.random(N) < 1 / (1 + np.exp(-logit))
df = pd.DataFrame({"customer_id": [f"CU{i:05d}" for i in range(N)], "contract": contract, "tenure_months": tenure,
                   "payment_method": pay, "monthly_charges": monthly, "gender": rng.choice(["Male", "Female"], N),
                   "internet_service": rng.choice(["DSL", "Fiber optic", "No"], N), "churn": np.where(churn, "Yes", "No")})
df["total_charges"] = (df.monthly_charges * df.tenure_months).round(2).astype(str)
df.loc[rng.choice(N, 80, replace=False), "total_charges"] = " "          # blank strings
df.loc[rng.choice(N, 120, replace=False), "internet_service"] = None
df.to_csv("data/churn_raw.csv", index=False); print(len(df), "rows")
