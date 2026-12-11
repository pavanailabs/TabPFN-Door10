# New customers in November 2011

**163 customers** placed their very first order in November 2011, counting 1–24 November (the data ends on the 24th).

For context, there were 221 new customers in all of October 2011, and 271 by 24 November 2010 (326 in all of November 2010).

## Why this is a lookup (with a caveat)
The question is **ambiguous**. Most of November 2011 is in the data, but 25–30 November is not, because today is the 25th. I answered the part the data covers: November to date. A full-month figure would need a forecast for the last six days.

Notes: "first order" means the customer's earliest invoice in this file, which starts on 1 Dec 2009. Rows without a CustomerID (22%) can't be tied to a customer, so they are excluded.

## Code
```python
import pandas as pd
df = pd.read_csv('retail_to_2011-11-24.csv', usecols=['Invoice','InvoiceDate','CustomerID'], parse_dates=['InvoiceDate'])
df = df.dropna(subset=['CustomerID'])
first = df.groupby('CustomerID')['InvoiceDate'].min()
print(((first >= '2011-11-01') & (first < '2011-12-01')).sum())   # 163
```
