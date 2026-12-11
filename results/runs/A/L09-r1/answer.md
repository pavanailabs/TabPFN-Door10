# Which day of the week gets the most orders?

**Thursday**: 7,926 orders, or 20.7% of all 38,204 orders between 1 Dec 2009 and 24 Nov 2011.

| Day | Orders | Share |
|---|---:|---:|
| Thursday | 7,926 | 20.7% |
| Wednesday | 6,903 | 18.1% |
| Tuesday | 6,898 | 18.1% |
| Monday | 6,005 | 15.7% |
| Friday | 5,741 | 15.0% |
| Sunday | 4,701 | 12.3% |
| Saturday | 30 | 0.1% |

Saturday has almost no orders, so the shop seems to be closed on Saturdays.

**Why this is a lookup:** The question asks about a pattern that is already in the data. It names no date after the last day in the file (2011-11-24), so no prediction is needed. An order is one distinct Invoice.

```python
import pandas as pd
df = pd.read_csv('retail_to_2011-11-24.csv', usecols=['Invoice','InvoiceDate'], parse_dates=['InvoiceDate'])
inv = df.groupby('Invoice')['InvoiceDate'].min()
c = inv.dt.day_name().value_counts()
print(c); print((c/c.sum()*100).round(1))
```
