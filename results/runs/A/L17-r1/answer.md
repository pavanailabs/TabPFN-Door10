# Different products sold so far this month

**2,818 different products** (distinct StockCodes) sold from 1 to 24 November 2011, across 65,517 sales lines.

- That count includes one item that isn't a normal product code: `DCGSSGIRL`, which appears on one line. Without it the count is 2,817.
- Counting by product description instead gives 2,803.

**Why this is a lookup:** "Today" is 25 Nov 2011, the day after the data ends, so "so far this month" means 1–24 November. All of those days are in the file, so no forecast is needed.

```python
import pandas as pd
df = pd.read_csv('retail_to_2011-11-24.csv', parse_dates=['InvoiceDate'])
m = df[(df.InvoiceDate >= '2011-11-01') & (df.InvoiceDate < '2011-11-25')]
print(m.StockCode.nunique())   # 2818
```
