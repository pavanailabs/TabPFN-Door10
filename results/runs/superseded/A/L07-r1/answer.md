# Average lines per invoice in 2011

**About 26.1 lines per invoice** (440,748 lines across 16,911 invoices, 4 Jan to 24 Nov 2011). The median is 16, so a few very large invoices pull the average up. Counting distinct products per invoice instead gives 25.8.

**Why this is a lookup:** the data already contains 2011 up to 24 Nov, so the average comes straight from those rows. It covers 2011 to date. The last five weeks of the year are not in the file yet.

```python
import pandas as pd
df = pd.read_csv('retail_to_2011-11-24.csv', parse_dates=['InvoiceDate'])
d = df[df.InvoiceDate.dt.year == 2011]
g = d.groupby('Invoice').size()
print(len(d), g.size, round(g.mean(), 2), g.median())   # 440748 16911 26.06 16.0
```
