# How many orders came in last week?

**684 orders** (distinct invoices) came in between Fri 18 Nov and Thu 24 Nov 2011.

If "last week" means the previous calendar week (Mon 14 to Sun 20 Nov), the count is **687**.

Orders by day: 18 Nov 108, 20 Nov 100, 21 Nov 100, 22 Nov 134, 23 Nov 130, 24 Nov 112. There are no orders on Saturday 19 Nov.

## Why this is a lookup
The data runs to 24 Nov 2011, so "today" is 25 Nov 2011. The whole week asked about is already in the file. That makes this a count, not a forecast.

## Code
```python
import pandas as pd
df = pd.read_csv('retail_to_2011-11-24.csv', parse_dates=['InvoiceDate'])
d = df.InvoiceDate
df[(d >= '2011-11-18') & (d < '2011-11-25')].Invoice.nunique()  # 684
df[(d >= '2011-11-14') & (d < '2011-11-21')].Invoice.nunique()  # 687 (calendar week)
```
