# Which month of 2010 had the highest revenue?

**November 2010: 1,429,700.78** in revenue (Quantity × Price).

| Month | Revenue |
|---|---|
| 2010-11 | 1,429,700.78 |
| 2010-10 | 1,094,435.98 |
| 2010-09 | 869,243.12 |
| 2010-12 | 775,638.36 |
| 2010-03 | 761,705.98 |
| 2010-06 | 696,583.19 |
| 2010-08 | 674,037.72 |
| 2010-04 | 646,340.93 |
| 2010-05 | 643,492.03 |
| 2010-07 | 632,994.32 |
| 2010-01 | 612,297.42 |
| 2010-02 | 537,909.67 |

Total revenue for 2010 was 9,374,379.50. Sales grew steadily from September through November, ahead of Christmas.

## Why this is a lookup
The data runs from 2009-12-01 to 2011-11-24, so it covers all of 2010. The answer comes straight from the file. No prediction is needed.

## Code
```python
import pandas as pd
df = pd.read_csv('retail_to_2011-11-24.csv', parse_dates=['InvoiceDate'])
d = df[df.InvoiceDate.dt.year == 2010].copy()
d['Revenue'] = d.Quantity * d.Price
m = d.groupby(d.InvoiceDate.dt.to_period('M')).Revenue.sum().round(2)
print(m.sort_values(ascending=False))
```
