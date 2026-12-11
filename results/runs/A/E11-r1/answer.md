# 2010 customers with no 2011 orders

**1,590 customers.** That is 37.8% of the 4,205 customers who bought from us in 2010. None of them has ordered in 2011 so far (1 Jan to 24 Nov 2011).

**Why it's a lookup:** the data covers all of 2010 and 2011 up to 24 Nov, so I counted from the records and didn't need a forecast. 2011 isn't over yet, so a few of these customers may still order before year end. Rows without a CustomerID (about 22% of rows) can't be linked to a customer, so they're left out.

**Code:**
```python
import pandas as pd
df = pd.read_csv('retail_to_2011-11-24.csv', parse_dates=['InvoiceDate'])
df = df.dropna(subset=['CustomerID'])
y = df.InvoiceDate.dt.year
c2010 = set(df.loc[y==2010,'CustomerID'])
c2011 = set(df.loc[y==2011,'CustomerID'])
lapsed = c2010 - c2011
print(len(c2010), len(c2011), len(lapsed))   # 4205 4117 1590
```
