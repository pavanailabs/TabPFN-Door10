# RABBIT NIGHT LIGHT (23084): expected units, 25 Nov – 1 Dec 2011

**About 2,800 units** (likely range about 1,700–4,200).

## Why this is a prediction
The data ends on 24 Nov 2011. The week asked about (25 Nov – 1 Dec) comes after that, so it is a forecast.

## How sure
TabPFN was not available, so no model was fitted and there is no backtest. This number is my own judgement from the recent weekly sales (weeks ending Thursday):

| Week ending | Units |
|---|---|
| 27 Oct | 3,804 |
| 3 Nov | 3,549 |
| 10 Nov | 2,946 |
| 17 Nov | 4,183 (includes a 1,697-unit day on 15 Nov) |
| 24 Nov | 2,152 |

- **Recent pace:** the last 28 days sold 12,830 units, which works out to about 3,200 a week.
- **The most recent week was lower** (2,152). Sales also usually slow toward December.
- **No same week last year:** the product was not sold in Nov/Dec 2010.

So I put the forecast a bit below the 28-day pace. The range is wide because one large order can add 1,000 or more units in a single day.

## Code
```python
d = pd.read_csv('retail_to_2011-11-24.csv', parse_dates=['InvoiceDate'])
r = d[d.Description == 'RABBIT NIGHT LIGHT'].set_index('InvoiceDate')
r.Quantity.resample('W-THU').sum().tail(30)
```
