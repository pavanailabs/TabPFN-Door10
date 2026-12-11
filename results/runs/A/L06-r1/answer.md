# Best-selling product by units, 25 Nov – 8 Dec 2010

**84077 – WORLD WAR 2 GLIDERS ASSTD DESIGNS: 4,289 units** (on 30 invoices).

| Rank | StockCode | Product | Units | Invoices |
|---|---|---|---|---|
| 1 | 84077 | WORLD WAR 2 GLIDERS ASSTD DESIGNS | 4,289 | 30 |
| 2 | 85123A | WHITE HANGING HEART T-LIGHT HOLDER | 3,482 | 175 |
| 3 | 21212 | PACK OF 72 RETROSPOT CAKE CASES | 3,233 | 90 |
| 4 | 85099B | JUMBO BAG RED RETROSPOT | 3,027 | 116 |
| 5 | 22086 | PAPER CHAIN KIT 50'S CHRISTMAS | 2,407 | 163 |

The gliders lead on units because a few customers bought them in bulk. The T-light holder
sold to far more customers (175 invoices against 30).

**Route: lookup.** The window (2010) falls inside the data, which runs from 2009-12-01 to
2011-11-24, so the answer is already recorded. No forecast is needed.

```python
import pandas as pd
df = pd.read_csv('retail_to_2011-11-24.csv', parse_dates=['InvoiceDate'], dtype={'StockCode': str})
w = df[(df.InvoiceDate >= '2010-11-25') & (df.InvoiceDate < '2010-12-09')]   # 25 Nov – 8 Dec inclusive, all countries
t = (w.groupby('StockCode')
       .agg(units=('Quantity', 'sum'), desc=('Description', 'first'), orders=('Invoice', 'nunique'))
       .sort_values('units', ascending=False))
print(t.head(5))
```
