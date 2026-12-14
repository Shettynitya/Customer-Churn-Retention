# Customer Churn & Retention Analysis

End-to-end churn analysis on 7,000 customer records: Python cleaning pipeline, SQL churn metrics, statistical tests for churn drivers, and Power BI reporting.

> **Data note:** the dataset is **synthetic** (`generate_data.py`), modelled on a telecom churn schema with injected blanks and missing values. Replace `data/churn_raw.csv` with the public IBM Telco Churn dataset (same style of columns) if you prefer real data.

## Pipeline
1. **Clean (Pandas/NumPy):** blank strings to NaN, imputation, missing-category handling, uniqueness checks.
2. **Feature engineering:** churn flag, tenure bands, average monthly spend, one-hot encoding of categorical fields.
3. **SQL:** churn rate by contract type, tenure band, payment method; revenue at risk (window functions).
4. **Hypothesis testing:** chi-square (categorical vs churn) and Welch t-test (numeric), results in `outputs/hypothesis_tests.csv`.
5. **Power BI:** measures in `dax_measures.md`.

## Run
```bash
pip install pandas numpy scipy
python generate_data.py && python churn_analysis.py
```
