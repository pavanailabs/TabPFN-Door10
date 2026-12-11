# Did December 2010 revenue beat December 2009?

**No.** December 2010 revenue was **£775,638**, below December 2009's **£797,901**: down about **£22,263 (−2.8%)**.

| Month | Revenue | Trading days | Last sale |
|---|---|---|---|
| Dec 2009 | £797,901.16 | 21 | 23 Dec |
| Dec 2010 | £775,638.36 | 20 | 23 Dec |

December 2010 had one trading day fewer. Both months stop on 23 Dec, so neither month is cut short in the data.

**Why this is a lookup:** both months are earlier than the last date in the file (2011-11-24). The answer is already in the data, so nothing needs predicting.

**Code:**
```python
import pandas as pd
df = pd.read_csv('retail_to_2011-11-24.csv', parse_dates=['InvoiceDate'])
df['rev'] = df.Quantity * df.Price
m = df.groupby(df.InvoiceDate.dt.to_period('M')).agg(
    rev=('rev', 'sum'), days=('InvoiceDate', lambda s: s.dt.date.nunique()))
print(m.loc[['2009-12', '2010-12']])
```
