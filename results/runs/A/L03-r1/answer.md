# Germany revenue, 2011 so far

**Answer: 181,989.88** in revenue from customers in Germany, 1 Jan – 24 Nov 2011
(7,711 order lines, 388 invoices, 90 customers).

**Why it's a lookup:** "2011 so far" means 1 Jan 2011 up to today, which is 25 Nov 2011 (the day after the last date in the data). Every day in that period is already in the file, so the answer is a sum and not a forecast.

Revenue = Quantity × Price. The file has no currency column. In this dataset prices are normally GBP.

```python
import pandas as pd
df = pd.read_csv('retail_to_2011-11-24.csv', parse_dates=['InvoiceDate'])
d = df[(df.Country=='Germany') & (df.InvoiceDate.dt.year==2011)]
rev = (d.Quantity*d.Price).sum()   # 181989.88
```
