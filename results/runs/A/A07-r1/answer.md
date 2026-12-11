# Paper chain kits per fortnight

**About 6,400 units: 6,406 kits sold in the last fortnight (11–24 Nov 2011, 258 invoices).**

| Kit | Units |
|---|---|
| 50'S CHRISTMAS | 3,802 |
| VINTAGE CHRISTMAS | 2,112 |
| RETROSPOT | 384 |
| LONDON | 104 |
| SKULLS | 4 |
| EMPIRE | 0 |

Context:
- Same fortnight last year (12–25 Nov 2010): 5,714 units
- Average over the whole data (Dec 2009 – Nov 2011): about **1,440 per fortnight**. This product is very seasonal. In summer a fortnight can be as low as about 140–350 units, and it climbs steeply from September.

## Route: ambiguous, answered as a lookup
The question asks what we "do" shift, with no date and no "will" or "next". I read it as our current fortnightly rate, which is already in the data (the last 14 days up to 24 Nov 2011). If you meant the **next** two weeks (25 Nov – 8 Dec), that needs a forecast. I can run one.

## Code
```python
import pandas as pd
df = pd.read_csv('retail_to_2011-11-24.csv', parse_dates=['InvoiceDate'])
m = df[df.Description.str.contains('PAPER CHAIN KIT', case=False)]
d = m.InvoiceDate.dt.normalize()
last = pd.Timestamp('2011-11-24'); start = last - pd.Timedelta(days=13)
rec = m[(d >= start) & (d <= last)]
print(rec.Quantity.sum(), rec.Invoice.nunique())               # 6406, 258
print(rec.groupby('Description').Quantity.sum())
ly = m[(d >= start - pd.Timedelta(days=364)) & (d <= last - pd.Timedelta(days=364))]
print(ly.Quantity.sum())                                       # 5714
days = (last - pd.Timestamp('2009-12-01')).days + 1
print(round(m.Quantity.sum() / days * 14))                     # 1439
```
