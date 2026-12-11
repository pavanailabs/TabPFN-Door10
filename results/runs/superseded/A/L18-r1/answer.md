# Revenue on the busiest day of 2011

**58,721.66 on Thursday 17 November 2011**, the day with the most orders in 2011 (136 orders from 125 customers, 31,479 units).

If "busiest" means the highest-revenue day instead, the answer is **Monday 14 November 2011 at 111,348.61** (106 orders).

| Day | Orders | Revenue | Units |
|---|---|---|---|
| 2011-11-17 (most orders) | 136 | 58,721.66 | 31,479 |
| 2011-11-22 | 134 | 61,948.80 | 33,654 |
| 2011-11-16 | 130 | 62,258.29 | 32,930 |
| 2011-11-14 (most revenue) | 106 | 111,348.61 | 47,210 |

## Why this is a lookup
2011 is already in the data, which runs to 2011-11-24, so nothing needs to be predicted. Only the word "busiest" is unclear. I took it to mean the day with the most orders (distinct invoices). Note that the file has no data for 25 Nov–31 Dec 2011.

## Code
```python
import pandas as pd
df = pd.read_csv('retail_to_2011-11-24.csv', parse_dates=['InvoiceDate'])
df = df[df.InvoiceDate.dt.year == 2011].copy()
df['Revenue'] = df.Quantity * df.Price
df['Day'] = df.InvoiceDate.dt.date
d = df.groupby('Day').agg(orders=('Invoice','nunique'), revenue=('Revenue','sum'),
                          units=('Quantity','sum'), customers=('CustomerID','nunique'))
print(d.sort_values('orders', ascending=False).head(5))
print(d.sort_values('revenue', ascending=False).head(3))
```
