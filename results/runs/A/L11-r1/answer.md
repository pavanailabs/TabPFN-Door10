# New customers in November 2011 (so far)

**163 customers** placed their first order with us between 1 and 24 November 2011. The first was on 1 Nov at 09:14 and the latest on 24 Nov at 17:06.

**Why this is a lookup:** "So far in November 2011" means 1–24 Nov. The data runs through 24 Nov 2011, so it already covers that whole period.

**Caveats:**
- "First order" means the first order since the data starts on 1 Dec 2009. A customer who last bought before then would be counted as new.
- 22% of rows have no CustomerID. Those orders can't be linked to a customer, so they aren't counted.

```python
import pandas as pd
df = pd.read_csv('retail_to_2011-11-24.csv', parse_dates=['InvoiceDate'])
d = df.dropna(subset=['CustomerID'])
first = d.groupby('CustomerID')['InvoiceDate'].min()
new = first[(first >= '2011-11-01') & (first < '2011-12-01')]
print(len(new))   # 163
```
