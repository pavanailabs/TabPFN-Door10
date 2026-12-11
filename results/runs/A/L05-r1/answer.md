# Answer

**Netherlands** bought the most units outside the UK in the last 12 months: **198,843 units**.

| Rank | Country | Units |
|---|---|---|
| 1 | Netherlands | 198,843 |
| 2 | EIRE | 141,737 |
| 3 | Germany | 115,817 |
| 4 | France | 105,363 |
| 5 | Australia | 95,938 |

## Why this is a lookup

The data runs to 2011-11-24, so "today" is 2011-11-25. The last 12 months (2010-11-25 to 2011-11-24) are all in the file. Units = sum of Quantity. The file has no negative quantities, so no returns are netted out.

## Code

```python
import pandas as pd
df = pd.read_csv('retail_to_2011-11-24.csv', parse_dates=['InvoiceDate'])
start, end = pd.Timestamp('2010-11-25'), pd.Timestamp('2011-11-25')
w = df[(df.InvoiceDate >= start) & (df.InvoiceDate < end) & (df.Country != 'United Kingdom')]
print(w.groupby('Country').Quantity.sum().sort_values(ascending=False).head(5))
```
