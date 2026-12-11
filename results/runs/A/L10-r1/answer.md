**About 83.9%** of revenue so far in 2011 came from the United Kingdom: £7,226,057 out of £8,611,291 in total (1 Jan – 24 Nov 2011).

**Why this is a lookup:** "so far in 2011" covers 1 Jan to 24 Nov 2011. The data runs to 24 Nov 2011, so every sale in that period is already in the file. Revenue is Quantity × Price. The file has no negative quantities, so returns are not part of this figure.

```python
import pandas as pd
d = pd.read_csv('retail_to_2011-11-24.csv', parse_dates=['InvoiceDate'])
d = d[d.InvoiceDate >= '2011-01-01']
d['rev'] = d.Quantity * d.Price
t = d.rev.sum(); uk = d.loc[d.Country == 'United Kingdom', 'rev'].sum()
print(uk / t)   # 0.8391
```
