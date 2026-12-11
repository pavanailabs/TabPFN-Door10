# Revenue yesterday (2011-11-24)

**£48,737.60**: 112 invoices, 3,637 line items, all countries.

**Why this is a lookup:** the data runs to 2011-11-24, so "today" is 2011-11-25 and "yesterday" is 2011-11-24. That day is already in the file, so nothing had to be predicted.

Revenue = sum of Quantity × Price. The file has no negative quantities, so there were no returns to subtract.

```python
import pandas as pd
df = pd.read_csv('retail_to_2011-11-24.csv', parse_dates=['InvoiceDate'])
d = df[df.InvoiceDate.dt.date == pd.Timestamp('2011-11-24').date()]
rev = (d.Quantity * d.Price).sum()   # 48737.6
```
