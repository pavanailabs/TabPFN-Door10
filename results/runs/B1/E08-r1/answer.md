# Will a new German customer reorder within two weeks?

**About 8–9%, or roughly 1 in 12.** A plausible range is **4–16%**.

Of the 94 German customers whose first order came early enough to see a full two weeks afterwards, **8 ordered again on a later day within 14 days** (8.5%).

| Group (first-time customers) | Customers | Reordered in 14 days | Rate |
|---|---|---|---|
| Germany, all periods | 94 | 8 | 8.5% |
| Germany, first order in 2011 | 33 | 6 | 18% |
| Germany, first order Oct–Dec | 19 | 1 | 5% |
| All countries | 4,926 | 364 | 7.4% |
| All countries outside the UK, first order Oct–Dec | 112 | 4 | 3.6% |
| All countries, first order in November | 404 | 52 | 13% (mostly UK) |

## Why this is a prediction
"Tomorrow" is 2011-11-25, the day after the data ends, and the customer is hypothetical. Whether they come back has not happened yet, so the answer has to be estimated.

## How sure it is
- The German sample is small (94 customers), so the range is wide: the 95% interval for 8 of 94 is about 4–16%.
- The signals pull in opposite directions. German newcomers in 2011 came back more often (18%, but only 33 customers). Foreign newcomers in the run-up to Christmas came back less often (about 4%). I kept the overall German rate of about 8.5% as the central figure.
- No model was used. TabPFN wasn't available in this session, so this is a historical base rate and wasn't backtested.

## Code
Customer IDs are required, and invoice counts are per customer. A "reorder" is an invoice on a later calendar day, no more than 14 days after the first order day. Customers whose first order fell within 14 days of the data's end are excluded, and so is the first two weeks of the data, where existing customers look new. Script: `work/rr.py`

```python
df = pd.read_csv(path, parse_dates=['InvoiceDate']).dropna(subset=['CustomerID'])
inv = df.groupby(['CustomerID','Invoice']).agg(t=('InvoiceDate','min'), c=('Country','first')).reset_index()
first = inv.groupby('CustomerID').t.min().rename('first'); inv = inv.join(first, on='CustomerID')
country = inv.sort_values('t').groupby('CustomerID').c.first()
later = inv[inv.t.dt.normalize() > inv['first'].dt.normalize()]
later = later[(later.t.dt.normalize() - later['first'].dt.normalize()) <= pd.Timedelta(days=14)]
f = first.to_frame().join(country); f['re14'] = f.index.isin(later.CustomerID)
f = f[(f['first'].dt.normalize() <= last.normalize() - pd.Timedelta(days=14)) & (f['first'] >= '2009-12-15')]
f[f.c == 'Germany'].re14.mean()   # 8 / 94 = 0.085
```
