**Revenue on the busiest day of 2011 so far: 58,721.66, on Thursday 17 Nov 2011 (136 orders, 31,479 units).**

"Busiest" here means the day with the most orders. Other definitions of busiest pick different days:

| Busiest by | Day | Orders | Revenue | Units |
|---|---|---|---|---|
| Orders (used) | 2011-11-17 | 136 | 58,721.66 | 31,479 |
| Revenue | 2011-11-14 | 106 | 111,348.61 | 47,210 |
| Units | 2011-01-18 | 40 | 94,364.53 | 82,921 |
| Order lines | 2011-11-16 | 130 | 62,258.29 | 32,930 |

**Why this is a lookup:** "so far in 2011" means 1 Jan to 24 Nov 2011, and the data runs to 24 Nov 2011, so the whole period is already in the file. No forecast is needed.

Code:
```python
import pandas as pd
df = pd.read_csv('retail_to_2011-11-24.csv', parse_dates=['InvoiceDate'])
d = df[df.InvoiceDate.dt.year == 2011].copy()
d['Revenue'] = d.Quantity * d.Price
d['Day'] = d.InvoiceDate.dt.date
g = d.groupby('Day').agg(orders=('Invoice','nunique'), revenue=('Revenue','sum'),
                         units=('Quantity','sum'), lines=('Invoice','size'))
g.sort_values('orders', ascending=False).head(3)
```
