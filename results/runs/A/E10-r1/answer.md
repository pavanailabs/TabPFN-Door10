# Hanging heart t-light holders, 25 Nov – 8 Dec 2011

**Answer: about 2,300 units** of the White Hanging Heart T-Light Holder (85123A). The 80% range is roughly 920 to 4,870.

| Product | Forecast | 80% range | Same 2 weeks last year | Last 28 days |
|---|---|---|---|---|
| 85123A White hanging heart | **2,273** | 922–4,872 | 2,781 | 4,513 |
| 21733 Red hanging heart | 540 | 219–1,157 | 540 | 1,272 |
| 84978 Hanging heart jar | 400 | 162–859 | 184 | 1,050 |
| 84970S Hanging heart zinc | 348 | 141–747 | 521 | 472 |
| 22789 Sweetheart hanging | 18 | 7–40 | 38 | 18 |
| **All five** | **≈3,579** | | | |

## Why this is a prediction
The data ends on 24 Nov 2011, and "before Dec 9" means 25 Nov to 8 Dec, a 14-day window that isn't in the file yet. I read "hanging hart tlight holders" as the White Hanging Heart T-Light Holder, the best seller in the file. The other hanging-heart variants are in the table above in case you meant all of them.

## How sure
- **Not very.** On the last 2-week window I could check (28 Oct to 10 Nov), the model said 1,187 for the white holder and 2,316 actually sold, so it came in about half too low. Across the five products it was off by about 50% on average.
- **"Same as last year" did better** in that check (average miss 321 units vs 374). That rule gives **2,781** for the white holder.
- Sales for the last 28 days are running hot (4,513, about 2,250 per two weeks). With last year's level, a realistic planning figure is **2,300 to 2,800**. Stock toward the upper end, because the model under-forecast this product in the run-up to Christmas.

## Spec (`spec.json`)
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": "StockCode",
 "measure": {"agg": "sum", "column": "Quantity"}, "horizon_days": 14,
 "predict_from": "2011-11-25", "target": {"type": "amount"},
 "entities": ["85123A","21733","84970S","84978","22789"],
 "distinct_cols": ["CustomerID","Invoice","Country"], "mean_cols": ["Price"], "backtest": true}
```
Run with `tools/frame.py` → TabPFN regression (forecast + backtest) → `tools/answer.py`.
