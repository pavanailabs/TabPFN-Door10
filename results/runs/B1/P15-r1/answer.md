# Units in the next 14 days (25 Nov – 8 Dec 2011)

**About 335,000 units** (likely range 290,000–380,000).

**Why a prediction:** the data ends 24 Nov 2011; the question asks about the 14 days after that, which aren't in the file.

**How it was estimated (judgement, no model):** TabPFN was not available in this session, so no model was fitted and no backtest was run.

| Window | Units |
|---|---|
| Last 14 days (11–24 Nov 2011) | 359,482 |
| Last 28 days | 694,122 |
| Same 14 days last year (25 Nov – 8 Dec 2010) | 298,136 |
| 14 days before that last year (11–24 Nov 2010) | 320,390 |

Last year, these two weeks came in about 7% below the two weeks before them, as the mid-November peak eased. This year is running about 12% ahead of last year. Applying last year's 7% dip to the recent 359k gives about 335k. A simple "same as last year" rule would say 298k. A "recent pace" rule (last 28 days ÷ 2) would say 347k. The range covers both.

**Code:**
```python
d = pd.read_csv('retail_to_2011-11-24.csv', parse_dates=['InvoiceDate'])
s = d.groupby(d.InvoiceDate.dt.normalize()).Quantity.sum()
s['2011-11-11':'2011-11-24'].sum()  # last 14 days
s['2010-11-25':'2010-12-08'].sum()  # same window last year
s['2010-11-11':'2010-11-24'].sum()  # 14 days before it last year
```
