# Power BI DAX measures (load outputs/churn_clean.csv)
```DAX
Customers = COUNTROWS(churn_clean)
Churned Customers = CALCULATE([Customers], churn_clean[churn_flag] = 1)
Churn Rate % = DIVIDE([Churned Customers], [Customers])
Revenue at Risk = CALCULATE(SUM(churn_clean[monthly_charges]), churn_clean[churn_flag] = 1)
Revenue at Risk % = DIVIDE([Revenue at Risk], SUM(churn_clean[monthly_charges]))
```
Visuals: churn rate by contract / tenure band / payment method, revenue-at-risk card, segment trend slicers.
