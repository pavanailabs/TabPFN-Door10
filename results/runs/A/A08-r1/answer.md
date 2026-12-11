# Is Germany growing?

**Yes.** Here are like-for-like windows ending 24 Nov 2011, each compared with the same days a year earlier:

| Window | Revenue | Units | Orders | Customers |
|---|---|---|---|---|
| 12 months (1 Dec to 24 Nov) | £171.6k → £195.2k (**+13.8%**) | +10.6% | 300 → 417 (+39%) | 65 → 91 (+40%) |
| Last 90 days | £57.2k → £71.7k (**+25.4%**) | +26.5% | +63% | +57% |
| Last 28 days | £24.0k → £22.8k (**−5.0%**) | −9.2% | 33 → 61 (+85%) | 25 → 41 (+64%) |

- The customer base is growing quickly. Germany has about 40% more customers and orders than a year ago.
- Germany's share of total revenue went up slightly, from 1.88% to 2.08%. That means it grew faster than the business overall.
- One caveat: revenue in the last 28 days is 5% below last year, even though there were nearly twice as many orders. The average order is smaller (about £373 now vs. £726 a year ago).

## Why a lookup
The question doesn't name a period, so it could mean "has Germany been growing" or "will it grow". I took the first reading because the data can answer it directly with year-over-year comparisons. A forecast for a future window would be a separate prediction question.

## Code (`python de_growth.py retail_to_2011-11-24.csv`)
```python
df = pd.read_csv(path, parse_dates=["InvoiceDate"])
df["rev"] = df.Quantity * df.Price
de = df[df.Country == "Germany"]
def agg(d, a, b):
    s = d[(d.InvoiceDate >= a) & (d.InvoiceDate < b)]
    return dict(revenue=s.rev.sum(), units=s.Quantity.sum(),
                orders=s.Invoice.nunique(), customers=s.CustomerID.nunique())
# windows: 2009-12-01..2010-11-24 vs 2010-12-01..2011-11-24;
# 2010-08-27..2010-11-24 vs 2011-08-27..2011-11-24;
# 2010-10-28..2010-11-24 vs 2011-10-28..2011-11-24
```
