# Distinct customers in September 2011

**1,259 distinct customers** placed an order in September 2011.

Another 9,185 order lines that month have no CustomerID. They can't be counted as customers, so they are left out.

**Route: lookup.** September 2011 ends before the last date in the data (2011-11-24), so the answer is already in the file.

```python
import pandas as pd
df = pd.read_csv('retail_to_2011-11-24.csv', parse_dates=['InvoiceDate'])
m = df[(df.InvoiceDate >= '2011-09-01') & (df.InvoiceDate < '2011-10-01')]
print(m.CustomerID.nunique())  # 1259
```
