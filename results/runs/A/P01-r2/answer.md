# Top 10 products by forecast units, 25 Nov to 8 Dec 2011

| # | StockCode | Product | Forecast units | 80% range | Same 2 weeks last year | Last 28 days |
|---|---|---|---:|---|---:|---:|
| 1 | 22086 | Paper Chain Kit 50's Christmas | 3,977 | 1,287–6,298 | 2,354 | 6,753 |
| 2 | 22197 | Small Popcorn Holder | 3,606 | 1,167–5,711 | 1,740 | 12,961 |
| 3 | 23084 | Rabbit Night Light | 3,503 | 1,134–5,547 | 0 (new) | 12,830 |
| 4 | 85099B | Jumbo Bag Red Retrospot | 2,962 | 959–4,691 | 2,592 | 5,597 |
| 5 | 84077 | World War 2 Gliders Asstd Designs | 2,923 | 946–4,629 | 4,101 | 4,080 |
| 6 | 22578 | Wooden Star Christmas Scandinavian | 2,724 | 881–4,314 | 279 | 5,009 |
| 7 | 84879 | Assorted Colour Bird Ornament | 2,650 | 858–4,197 | 1,936 | 5,077 |
| 8 | 22577 | Wooden Heart Christmas Scandinavian | 2,417 | 782–3,827 | 310 | 4,572 |
| 9 | 85123A | White Hanging Heart T-Light Holder | 2,238 | 724–3,544 | 2,781 | 4,513 |
| 10 | 22910 | Paper Chain Kit Vintage Christmas | 2,110 | 683–3,341 | 1,388 | 3,383 |

Across all 3,802 active products, the forecast total is about 334,000 units.

## Why this is a prediction
The data ends on 24 Nov 2011. "The next fortnight" means 25 Nov to 8 Dec 2011, which is not in the file yet, so the numbers have to be forecast.

## How sure
- **Ranking:** on the last two-week window we could check (from 28 Oct 2011), the overall product ranking was strongly right (rank correlation 0.89). However, only **5 of the model's top 10 were in the real top 10**. Treat the list as "very likely high sellers", not an exact order.
- **Amounts:** the 80% ranges are wide, roughly ±60%. In the backtest, 80% of actual values fell inside their range.
- **Simple rules:** TabPFN beat both "same as last year" (average error 88 units per product) and "recent pace" (49) with an average error of 44 units.
- **Watch:** Small Popcorn Holder and Rabbit Night Light sold about 6,400 units per fortnight over the last 28 days. The forecast for them is lower. Their real totals could come in above the forecast if bulk orders repeat.

## Spec (`spec.json`)
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": "StockCode",
 "measure": {"agg": "sum", "column": "Quantity"}, "horizon_days": 14, "predict_from": "2011-11-25",
 "target": {"type": "amount"}, "distinct_cols": ["CustomerID", "Invoice", "Country"], "mean_cols": ["Price"],
 "static_cols": ["Description"], "backtest": true}
```
Run: `python tools/frame.py spec.json --out frame`, then TabPFN regression (forecast plus backtest), then `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 10`.
