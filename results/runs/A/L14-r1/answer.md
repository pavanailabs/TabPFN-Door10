**43,005 units** were sold in the week 18–24 December 2010 (4,848 order lines across 181 invoices, all countries).

| Day | Units |
|---|---|
| Sun 19 Dec | 3,729 |
| Mon 20 Dec | 14,896 |
| Tue 21 Dec | 15,580 |
| Wed 22 Dec | 3,076 |
| Thu 23 Dec | 5,724 |

The data has no sales on Sat 18 or Fri 24 December.

**Route: lookup.** The data runs from 1 Dec 2009 to 24 Nov 2011, so it covers this whole week. The answer is a sum of recorded sales, not a forecast.

```python
import pandas as pd
df = pd.read_csv('retail_to_2011-11-24.csv', parse_dates=['InvoiceDate'])
w = df[(df.InvoiceDate >= '2010-12-18') & (df.InvoiceDate < '2010-12-25')]
print(w.Quantity.sum())  # 43005
```
