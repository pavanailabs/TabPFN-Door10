# Top 5 products by units sold, November 2010

| # | StockCode | Product | Units |
|---|-----------|---------|------:|
| 1 | 84347 | ROTATING SILVER ANGELS T-LIGHT HLDR | 12,437 |
| 2 | 17003 | BROCADE RING PURSE | 10,643 |
| 3 | 84077 | WORLD WAR 2 GLIDERS ASSTD DESIGNS | 9,557 |
| 4 | 84879 | ASSORTED COLOUR BIRD ORNAMENT | 9,255 |
| 5 | 22197 | SMALL POPCORN HOLDER | 9,182 |

**Why a lookup:** November 2010 falls inside the data (2009-12-01 to 2011-11-24), so the answer is a direct count, not a forecast.

Scope: all countries, 74,769 line items dated 1–30 Nov 2010. The file has no returns or negative quantities (minimum Quantity is 1).

```python
import pandas as pd
df = pd.read_csv('retail_to_2011-11-24.csv', parse_dates=['InvoiceDate'], dtype={'StockCode': str})
m = df[(df.InvoiceDate >= '2010-11-01') & (df.InvoiceDate < '2010-12-01')]
desc = m.groupby('StockCode').Description.agg(lambda s: s.mode().iat[0])
top = m.groupby('StockCode').Quantity.sum().sort_values(ascending=False).head(5)
print(pd.DataFrame({'units': top, 'desc': desc[top.index]}))
```
