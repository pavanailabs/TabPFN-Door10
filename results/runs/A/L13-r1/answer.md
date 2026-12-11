# Average unit price of JUMBO BAG RED RETROSPOT, 2011 so far

**£2.47**: the average listed price across the 1,887 order lines from 1 Jan to 24 Nov 2011 (StockCode 85099B).

- Weighted by bags sold (44,636 bags), the average is **£1.94**, because large orders got lower bulk prices (£1.65–£1.95).
- The most common price was £2.08 (1,020 lines). 402 lines were at £4.13, which pulls the simple average up.

**Why this is a lookup:** "so far in 2011" covers 1 Jan to 24 Nov 2011, and the data runs through 24 Nov 2011, so the answer is already in the file.

```python
import pandas as pd
df = pd.read_csv('retail_to_2011-11-24.csv', parse_dates=['InvoiceDate'])
s = df[(df.Description.str.strip()=='JUMBO BAG RED RETROSPOT') & (df.InvoiceDate>='2011-01-01')]
s.Price.mean()                                    # 2.474
(s.Price*s.Quantity).sum()/s.Quantity.sum()       # 1.944
```
