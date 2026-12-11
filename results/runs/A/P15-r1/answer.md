# Units sold in the next 14 days (25 Nov – 8 Dec 2011)

**Forecast: about 313,000 units** (TabPFN). The 80% range is **about 318,000 to 397,000**.

The forecast sits slightly below its own range. That is another sign it is probably on the low side (see below), so plan for **roughly 313k–400k units, most likely in the mid-300ks**.

Context:

| Input | Units |
|---|---|
| Same 14 days last year | 280,029 |
| Last 28 days | 694,122 |
| Recent pace (last 28 days scaled to 14) | 347,061 |

## Why this is a prediction

The data ends on 2011-11-24. The question asks about the 14 days after that ("will", "next 14 days"), and none of those sales are in the file yet.

## How sure it is

- **Backtest:** We ran the method on the 8 most recent two-week windows we could check (late Sep to mid Nov). It was off by about **39,000 units per window on average, roughly 12%**. The true total fell inside the 80% range in 6 of 8 windows.
- **It ran low as the season picked up.** In the last three checked windows it underestimated by 49k, 82k and 76k units. The next two weeks are peak pre-Christmas trading, so the real number will probably be above 313k.
- **Simple rules did just as well.** "Same as last year" (280,029 units) had a backtest error of 38,900 per window, slightly better than TabPFN's 39,100. "Recent pace" (347,061 units) had 39,800. The three methods are effectively tied. Last year's figure looks too low given this year's growth. The recent-pace figure of about 347k sits in the middle of TabPFN's range.

## Spec used

`spec.json`, framed with `python tools/frame.py spec.json --out frame`, then TabPFN regression (one run for the forecast, one for the backtest), then `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 1`:

```json
{
  "data": "retail_to_2011-11-24.csv",
  "time_col": "InvoiceDate",
  "entity": null,
  "measure": {"agg": "sum", "column": "Quantity"},
  "horizon_days": 14,
  "predict_from": "2011-11-25",
  "target": {"type": "amount"},
  "distinct_cols": ["Invoice", "CustomerID", "StockCode"],
  "mean_cols": ["Price"],
  "backtest": true
}
```

The model trained on 98 weekly snapshots from Jan 2010 to Nov 2011. Each one had sales totals from the 7, 28, 91 and 365 days before it, the same window last year, and the number of invoices, customers and products.
