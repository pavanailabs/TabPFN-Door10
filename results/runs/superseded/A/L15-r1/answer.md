# Top 3 customers by spend in 2011 (1 Jan – 24 Nov)

| Rank | CustomerID | Country | Revenue | Invoices |
|---|---|---|---|---|
| 1 | 14646 | Netherlands | 258,833.12 | 67 |
| 2 | 18102 | United Kingdom | 220,051.07 | 52 |
| 3 | 17450 | United Kingdom | 181,979.50 | 38 |

The next customer is 12415 (Australia) at 124,564.53, so 25th Nov–31st Dec would have to change a lot for this top 3 to change.

**Route: ambiguous, answered as a lookup.** The data runs to 2011-11-24, so most of 2011 is already in the file. "Spent" is past tense, so I read the question as "spent so far in 2011". The full-year total would need a forecast for December. Revenue is Quantity × Price. Rows without a CustomerID (22% of rows) are left out.

```python
import pandas as pd
df = pd.read_csv('retail_to_2011-11-24.csv', parse_dates=['InvoiceDate'])
d = df[(df.InvoiceDate.dt.year==2011) & df.CustomerID.notna()].copy()
d['Revenue'] = d.Quantity*d.Price
g = d.groupby('CustomerID').agg(revenue=('Revenue','sum'), invoices=('Invoice','nunique'),
                                country=('Country','first')).sort_values('revenue', ascending=False)
print(g.head(3))
```
