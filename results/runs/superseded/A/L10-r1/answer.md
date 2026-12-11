# UK share of 2011 revenue

**83.9%** of 2011 revenue came from the United Kingdom: £7,226,057 out of £8,611,291 in total.

This covers 2011 year to date, 4 Jan to 24 Nov 2011, because the data ends on 24 Nov. Revenue = Quantity × Price.

**Why it's a lookup:** every 2011 date asked about is already in the file. Nothing has to be forecast.

```python
import pandas as pd
df = pd.read_csv('retail_to_2011-11-24.csv', parse_dates=['InvoiceDate'])
d = df[df.InvoiceDate.dt.year == 2011].copy()
d['Revenue'] = d.Quantity * d.Price
tot = d.Revenue.sum()
uk = d.loc[d.Country == 'United Kingdom', 'Revenue'].sum()
print(uk / tot)   # 0.8391
```
