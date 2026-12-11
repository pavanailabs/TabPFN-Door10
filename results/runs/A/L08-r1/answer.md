# Customer 12347: invoices in 2011 so far

**Answer: 5 invoices** (1 Jan to 24 Nov 2011)

| Invoice | Date |
|---|---|
| 542237 | 2011-01-26 |
| 549222 | 2011-04-07 |
| 556201 | 2011-06-09 |
| 562032 | 2011-08-02 |
| 573511 | 2011-10-31 |

**Why this is a lookup:** "So far in 2011" means 1 Jan 2011 up to today. Here "today" is 25 Nov 2011, the day after the last date in the data (24 Nov 2011). That whole period is in the file, so I counted the invoices directly. No forecast was needed.

**Code:**
```python
import pandas as pd
df = pd.read_csv('retail_to_2011-11-24.csv', parse_dates=['InvoiceDate'])
c = df[(df.CustomerID==12347) & (df.InvoiceDate.dt.year==2011)]
print(c.Invoice.nunique())   # 5
```
