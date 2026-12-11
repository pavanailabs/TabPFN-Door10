# Top 10 products French customers will buy, 25 Nov – 8 Dec 2011

| # | StockCode | Product | Forecast units | 80% range | Same 2 weeks last year | Last 28 days |
|---|---|---|---|---|---|---|
| 1 | 23084 | Rabbit Night Light | 515 | 46 – 2,944 | 0 | 2,080 |
| 2 | 22492 | Mini Paint Set Vintage | 107 | 9 – 614 | 72 | 432 |
| 3 | 21731 | Red Toadstool LED Night Light | 91 | 7 – 524 | 168 | 235 |
| 4 | 84879 | Assorted Colour Bird Ornament | 84 | 7 – 485 | 0 | 224 |
| 5 | 21212 | Pack of 72 Retrospot Cake Cases | 73 | 6 – 419 | 24 | 168 |
| 6 | 22554 | Plasters in Tin Woodland Animals | 69 | 5 – 401 | 48 | 180 |
| 7 | 21086 | Set/6 Red Spotty Paper Cups | 68 | 5 – 392 | 12 | 216 |
| 8 | 21080 | Set/20 Red Retrospot Paper Napkins | 65 | 5 – 374 | 12 | 204 |
| 9 | 21094 | Set/6 Red Spotty Paper Plates | 63 | 5 – 366 | 12 | 180 |
| 10 | 22556 | Plasters in Tin Circus Parade | 61 | 5 – 353 | 48 | 156 |

The Rabbit Night Light is clearly first. Positions 2–10 are close to each other and could swap.

## Why this is a prediction
The data ends on 2011-11-24. "The next two weeks" means 25 Nov – 8 Dec 2011, which is not in the file yet.

## How sure
- Backtest: we forecast the latest two-week window the data covers (from 28 Oct 2011). 6 of the forecast top 10 were in the real top 10. The rank agreement across all products was moderate (Spearman 0.39).
- TabPFN beat both simple rules: its average error was 7.5 units per product, against 7.85 for "same as last year" and 7.9 for "recent pace".
- The 80% ranges are wide, because French orders are few and large. In the backtest, 80% of actual results fell inside the range.

## Spec (`spec.json`)
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": "StockCode",
 "measure": {"agg": "sum", "column": "Quantity"}, "horizon_days": 14, "predict_from": "2011-11-25",
 "target": {"type": "amount"}, "filter": "Country == 'France'",
 "distinct_cols": ["CustomerID", "Invoice"], "mean_cols": ["Price"], "static_cols": ["Description"],
 "backtest": true}
```
Run: `python tools/frame.py spec.json --out frame` → TabPFN regression (forecast + backtest) → `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 10`.
