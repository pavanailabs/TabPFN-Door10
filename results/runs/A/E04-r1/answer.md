# Was October 2011 busier than September 2011 (orders)?

**Yes.** October 2011 had **2,005 orders** and September 2011 had **1,818**. That is 187 more orders, or about 10.3% more.

**Why this is a lookup:** the question says "will", but the data runs to 2011-11-24, so both months are already complete in the file. Nothing has to be forecast. An order is counted as one distinct `Invoice`, across all countries.

```python
import pandas as pd
df = pd.read_csv('retail_to_2011-11-24.csv', parse_dates=['InvoiceDate'])
m = df[df.InvoiceDate.dt.to_period('M').astype(str).isin(['2011-09','2011-10'])]
print(m.groupby(m.InvoiceDate.dt.to_period('M')).Invoice.nunique())
# 2011-09    1818
# 2011-10    2005
```
