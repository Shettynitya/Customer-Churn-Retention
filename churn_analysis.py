import sqlite3, pandas as pd, numpy as np
from scipy import stats

df = pd.read_csv("data/churn_raw.csv")
log = {"raw_rows": len(df)}
# ---- Cleaning ----
df["total_charges"] = pd.to_numeric(df.total_charges, errors="coerce")           # blank strings -> NaN
log["blank_total_charges"] = int(df.total_charges.isna().sum())
df["total_charges"] = df.total_charges.fillna(df.monthly_charges * df.tenure_months)  # impute from known fields
log["missing_internet_service"] = int(df.internet_service.isna().sum())
df["internet_service"] = df.internet_service.fillna("Unknown")
assert df.customer_id.is_unique
# ---- Encoding & feature engineering ----
df["churn_flag"] = (df.churn == "Yes").astype(int)
df["tenure_band"] = pd.cut(df.tenure_months, [0, 12, 24, 48, 72], labels=["0-12", "13-24", "25-48", "49-72"])
df["avg_monthly_spend"] = df.total_charges / df.tenure_months.clip(lower=1)
df["is_month_to_month"] = (df.contract == "Month-to-month").astype(int)
df = pd.concat([df, pd.get_dummies(df[["payment_method", "internet_service"]], prefix=["pay", "net"], dtype=int)], axis=1)
pd.Series(log).to_csv("outputs/cleaning_log.csv", header=["count"]); print(pd.Series(log))
df.to_csv("outputs/churn_clean.csv", index=False)

# ---- SQL ----
con = sqlite3.connect(":memory:")
df.assign(tenure_band=df.tenure_band.astype(str))[["customer_id", "contract", "tenure_months", "tenure_band", "payment_method", "monthly_charges", "churn_flag"]].to_sql("customers", con, index=False)
for i, q in enumerate([q.strip() for q in open("sql/churn.sql").read().split(";") if "SELECT" in q]):
    r = pd.read_sql(q, con); r.to_csv(f"outputs/sql_result_{i+1}.csv", index=False); print("\n", r)
print("\nOverall churn rate: %.1f%%" % (100 * df.churn_flag.mean()))

# ---- Hypothesis tests ----
print("\n--- Chi-square tests (categorical vs churn) ---")
rows = []
for col in ["contract", "payment_method", "internet_service", "gender", "tenure_band"]:
    chi2, p, dof, _ = stats.chi2_contingency(pd.crosstab(df[col], df.churn_flag))
    rows.append((col, "chi-square", round(chi2, 2), p, p < 0.05))
print("--- t-tests (numeric, churned vs retained) ---")
for col in ["tenure_months", "monthly_charges"]:
    t, p = stats.ttest_ind(df[df.churn_flag == 1][col], df[df.churn_flag == 0][col], equal_var=False)
    rows.append((col, "welch t-test", round(t, 2), p, p < 0.05))
res = pd.DataFrame(rows, columns=["feature", "test", "statistic", "p_value", "significant_at_0.05"])
res["p_value"] = res.p_value.map(lambda x: float(f"{x:.3g}")); print(res); res.to_csv("outputs/hypothesis_tests.csv", index=False)
