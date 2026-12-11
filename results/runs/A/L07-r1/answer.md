**Answer:** So far in 2011 (1 Jan – 24 Nov), an invoice has **about 26.1 lines** on average. That is 440,748 lines across 16,911 invoices. The median is 16, so a few very large invoices pull the average up.

**Why a lookup:** "So far in 2011" covers a period that is already in the data, which runs to 2011-11-24. Nothing had to be forecast.

**Code:**
```python
import pandas as pd
df = pd.read_csv('retail_to_2011-11-24.csv', parse_dates=['InvoiceDate'])
d = df[df.InvoiceDate.dt.year == 2011]
s = d.groupby('Invoice').size()
print(len(d), s.size, s.mean(), s.median())   # 440748 16911 26.06 16.0
```
