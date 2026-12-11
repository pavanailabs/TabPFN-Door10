# Average unit price of JUMBO BAG RED RETROSPOT in 2011

**£2.47**: the simple average Price across 1,887 order lines in 2011 (StockCode 85099B, 4 Jan – 24 Nov 2011).

- Weighted by quantity sold: **£1.94**. Big orders got the lower bulk prices (£1.65–£1.95).
- The most common price was £2.08 (1,020 lines). The next most common was £4.13 (402 lines).

**Why this is a lookup:** 2011 is already in the data. The file runs to 24 Nov 2011, so the figure covers 2011 up to that date. 25 Nov – 31 Dec is not in the file yet.

```python
import pandas as pd
df = pd.read_csv('retail_to_2011-11-24.csv', parse_dates=['InvoiceDate'])
s = df[(df.Description.str.strip()=='JUMBO BAG RED RETROSPOT') & (df.InvoiceDate.dt.year==2011)]
s.Price.mean()                                   # 2.474
(s.Price*s.Quantity).sum() / s.Quantity.sum()    # 1.944
```
