# Who are our best customers?

**Top 10 customers by revenue, 2009-12-01 to 2011-11-24**

| # | CustomerID | Country | Revenue | Orders | Last order |
|---|---|---|---|---|---|
| 1 | 18102 | United Kingdom | £569,215 | 141 | 2011-11-04 |
| 2 | 14646 | Netherlands | £515,024 | 142 | 2011-11-23 |
| 3 | 14156 | EIRE | £302,309 | 143 | 2011-11-16 |
| 4 | 14911 | EIRE | £261,737 | 358 | 2011-11-24 |
| 5 | 17450 | United Kingdom | £234,402 | 45 | 2011-11-21 |
| 6 | 13694 | United Kingdom | £192,510 | 140 | 2011-11-14 |
| 7 | 17511 | United Kingdom | £164,754 | 58 | 2011-11-23 |
| 8 | 12415 | Australia | £144,033 | 24 | 2011-11-15 |
| 9 | 16684 | United Kingdom | £140,548 | 52 | 2011-11-04 |
| 10 | 15061 | United Kingdom | £119,154 | 125 | 2011-11-20 |

- These 10 customers bring in **16.1%** of the £16.4M revenue from the 5,796 customers we can identify.
- All 10 are still active: each one ordered in November 2011.
- **14911** orders most often, with 358 orders.
- **Last 12 months:** the leaders are 14646 (£278k), 18102 (£248k), 17450 (£184k), 12415 (£141k) and 14911 (£126k). Customer 12346 ranks 8th on revenue for this period, but that comes from a single bulk order (74,215 units in Jan 2011), so it isn't a repeat customer.

**Caveat:** 22% of rows have no CustomerID. That revenue is left out of the ranking.

## Why this route
"Best customers" doesn't say which measure or which period, so the question is ambiguous. I read it as **highest revenue** over all the data, which is a **lookup** because it's about the past and the data covers it. The question has no future period, so this is not a prediction. If you want "who will be most valuable next month", that would be a prediction instead.

## Code
```python
import pandas as pd
df = pd.read_csv("retail_to_2011-11-24.csv", parse_dates=["InvoiceDate"]).dropna(subset=["CustomerID"])
df["CustomerID"] = df.CustomerID.astype(int)
df["Revenue"] = df.Quantity * df.Price
g = df.groupby("CustomerID").agg(revenue=("Revenue", "sum"), orders=("Invoice", "nunique"),
      last_order=("InvoiceDate", "max"), country=("Country", "first")).sort_values("revenue", ascending=False)
print(g.head(10))
# last 12 months: df[df.InvoiceDate > df.InvoiceDate.max() - pd.Timedelta(days=365)]
```
Full script: `best.py`
