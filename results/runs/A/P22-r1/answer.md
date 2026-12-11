# Customer 14911: spend from 25 Nov to 8 Dec 2011

## Answer
**There is no reliable forecast.** The TabPFN service returned **≈ 7,329**, but I can't confirm the model was trained on our table. Do not use that number yet.

What the data does show for this customer (EIRE):

| Input | Value |
|---|---|
| Same 14 days last year | 4,617.74 |
| Last 28 days | 19,257.84 (→ 9,628.92 per 14 days at this pace) |
| Last 7 days | 4,843.37 |
| Last 365 days | 126,002.61 |

A reasonable range from simple rules is roughly **4,600 to 9,600**.

## Why this is a prediction
The data ends on 2011-11-24. "Will … next two weeks" asks about 2011-11-25 to 2011-12-08, which is not in the file.

## How sure
- **Server problem:** TabPFN reported 22 input columns, but our table has 16. Each test upload was also filed under a training-set ID I never created (`01a2646f-…`). I retried with a fresh upload and the same thing happened.
- **Same output for different inputs:** the forecast (7,328.5) and the backtest (7,327.9) are nearly identical, even though the inputs differ a lot. The 80% range came back as a single point (5,510–5,510), so there is no real range.
- **Backtest (28 Oct to 10 Nov 2011, actual 5,509.60):** TabPFN predicted 7,327.90 and was off by 1,818. "Same as last year" (7,913) was off by 2,404, and "recent pace" (8,646) was off by 3,136. Given the problems above, TabPFN's better score here doesn't count for much.

To get a trustworthy number, rerun once the TabPFN server's fit/upload mapping is fixed.

## Spec (`spec.json`)
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": "CustomerID",
 "measure": {"agg": "sum", "expr": "Quantity * Price"}, "horizon_days": 14, "predict_from": "2011-11-25",
 "target": {"type": "amount"}, "entities": [14911], "distinct_cols": ["Invoice", "StockCode"],
 "mean_cols": ["Price", "Quantity"], "static_cols": ["Country"], "backtest": true}
```
Run with: `python tools/frame.py spec.json --out frame` → TabPFN regression (main + backtest) → `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 1`.
