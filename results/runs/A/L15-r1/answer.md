# Top 3 customers by spend, 2011 so far (1 Jan to 24 Nov 2011)

| Rank | CustomerID | Country | Spend | Orders |
|---|---|---|---|---|
| 1 | 14646 | Netherlands | £258,833.12 | 67 |
| 2 | 18102 | United Kingdom | £220,051.07 | 52 |
| 3 | 17450 | United Kingdom | £181,979.50 | 38 |

Next were 12415 (Australia, £124,564.53) and 14911 (EIRE, £118,158.51).

**Why this is a lookup:** "so far in 2011" covers 1 Jan to 24 Nov 2011, and the data runs to 24 Nov 2011. Every sale in that period is already in the file, so nothing needs to be predicted.

**Notes:** spend = Quantity × Price. The file has no returns (the smallest Quantity is 1), so these are gross sales. 103,543 rows from 2011 (about 23%) have no CustomerID. They are left out because they can't be linked to a customer.

```python
import pandas as pd
df = pd.read_csv("retail_to_2011-11-24.csv", parse_dates=["InvoiceDate"])
d = df[(df.InvoiceDate >= "2011-01-01") & df.CustomerID.notna()].copy()
d["Revenue"] = d.Quantity * d.Price
s = d.groupby("CustomerID").agg(spend=("Revenue", "sum"), orders=("Invoice", "nunique"),
                                country=("Country", "first")).sort_values("spend", ascending=False)
print(s.head(5))
```
