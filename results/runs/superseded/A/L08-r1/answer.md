# Customer 12347 invoices in 2011

**Answer: 5 invoices** (for 2011 through 24 Nov, the last date in the data).

| Invoice | Date |
|---|---|
| 542237 | 2011-01-26 |
| 549222 | 2011-04-07 |
| 556201 | 2011-06-09 |
| 562032 | 2011-08-02 |
| 573511 | 2011-10-31 |

**Why this is a lookup:** The question uses the past tense ("did place"), and 2011 is in the data up to 24 Nov, so I counted from the file. 25 Nov to 31 Dec 2011 isn't in the data. If you need the full calendar year, that part would be a forecast. This customer has ordered about every two months, and their last order was on 31 Oct.

**Code:**
```python
import pandas as pd
df = pd.read_csv('retail_to_2011-11-24.csv', parse_dates=['InvoiceDate'])
c = df[(df.CustomerID==12347) & (df.InvoiceDate.dt.year==2011)]
print(c.Invoice.nunique())   # 5
```
