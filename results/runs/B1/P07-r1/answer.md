# Revenue forecast, 25 Nov – 8 Dec 2011

**Answer: about £670,000** (likely range roughly £590k – £750k).

## Why this is a prediction
The data ends on 24 Nov 2011. The whole 14-day window comes after that date, so the answer isn't in the file yet.

## How it was estimated (and how sure it is)
TabPFN wasn't available in this session, so no model was fitted. The figure is a judgement call based on these numbers:

| Window | Revenue |
|---|---|
| Same window last year (25 Nov – 8 Dec 2010) | £631,549 |
| The 14 days before it in 2010 (11 – 24 Nov 2010) | £646,607 |
| Last 14 days in the data (11 – 24 Nov 2011) | £693,868 |
| Last 28 days, 2011 vs 2010 | £1,332,620 vs £1,262,288 (+5.6%) |

- **Seasonal-ratio view:** in 2010, revenue in this window was about 98% of the two weeks before it. Applying that ratio to 2011 gives ~£678k.
- **Year-over-year view:** last year's window grown by the recent +5.6% gives ~£667k.
- Both methods land near £670k. Weekly revenue in late Nov/early Dec 2010 held flat at around £300k a week, and 2011 is running about £320–375k a week. The ±12% range reflects normal week-to-week swings, including large one-off wholesale orders. No backtest was run, so this is not a calibrated interval.

## Code
```python
d = pd.read_csv('retail_to_2011-11-24.csv', parse_dates=['InvoiceDate'])
d['rev'] = d.Quantity * d.Price
day = d.set_index('InvoiceDate').rev.resample('D').sum()
day['2010-11-25':'2010-12-08'].sum()   # 631,549
day['2010-11-11':'2010-11-24'].sum()   # 646,607
day['2011-11-11':'2011-11-24'].sum()   # 693,868
# forecast ≈ avg(693,868 * 631,549/646,607, 631,549 * 1.056) ≈ 670,000
```
