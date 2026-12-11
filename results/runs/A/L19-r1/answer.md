# PAPER CHAIN KIT 50'S CHRISTMAS, 25 Nov – 8 Dec 2010

**2,407 units** (StockCode 22086), across 169 order lines on 163 invoices, all countries.

**Why this is a lookup:** the period (25 Nov – 8 Dec 2010) falls inside the data, which runs from 2009-12-01 to 2011-11-24, so the answer is a sum of recorded sales.

**Code:**
```python
import pandas as pd
df = pd.read_csv('retail_to_2011-11-24.csv', parse_dates=['InvoiceDate'])
m = df.Description.str.strip().eq("PAPER CHAIN KIT 50'S CHRISTMAS")
w = m & (df.InvoiceDate >= '2010-11-25') & (df.InvoiceDate < '2010-12-09')
print(df[w].Quantity.sum())   # 2407
```
