# Top 10 products by units over the next fortnight (25 Nov – 8 Dec 2011)

| # | StockCode | Product | Forecast units | 80% range | Same 2 weeks last year | Last 28 days |
|---|---|---|---:|---|---:|---:|
| 1 | 22197 | Small Popcorn Holder | 3,448 | 1,138–5,990 | 1,740 | 12,961 |
| 2 | 23084 | Rabbit Night Light | 3,377 | 1,115–5,867 | 0 (new) | 12,830 |
| 3 | 22086 | Paper Chain Kit 50's Christmas | 3,333 | 1,100–5,790 | 2,354 | 6,753 |
| 4 | 84077 | World War 2 Gliders Asstd Designs | 2,875 | 949–4,995 | 4,101 | 4,080 |
| 5 | 85099B | Jumbo Bag Red Retrospot | 2,756 | 910–4,788 | 2,592 | 5,597 |
| 6 | 22578 | Wooden Star Christmas Scandinavian | 2,608 | 861–4,531 | 279 | 5,009 |
| 7 | 84879 | Assorted Colour Bird Ornament | 2,482 | 819–4,313 | 1,936 | 5,077 |
| 8 | 85123A | White Hanging Heart T-Light Holder | 2,271 | 750–3,946 | 2,781 | 4,513 |
| 9 | 22577 | Wooden Heart Christmas Scandinavian | 2,233 | 737–3,879 | 310 | 4,572 |
| 10 | 22952 | 60 Cake Cases Vintage Christmas | 2,047 | 676–3,557 | 1,079 | 4,079 |

The full forecast for all 3,802 active products is in `frame/predictions.csv`.

## Why this is a prediction
The data ends on 24 Nov 2011. "Will ship over the next fortnight" refers to 25 Nov – 8 Dec, which is not in the file yet. I treated "units shipped" as the sum of Quantity.

## How sure it is
- **Order:** Fairly reliable. In a test on the last fortnight we could check (from 28 Oct), the forecast order closely matched the real order (rank correlation 0.88). However, only 5 of its top 10 were in the real top 10. Treat positions 1–10 as "very likely high sellers", not as an exact order.
- **Amounts:** Rough. Each product's forecast was off by about 44 units on average, and by about 51% of total volume. The 80% ranges contained the real figure 80% of the time.
- **Simpler rules:** TabPFN beat both "same as last year" (average miss 88 units) and "recent pace" (last 28 days halved, average miss 49 units).
- **Caveat:** The top two products sold very heavily in the last 28 days (about 12,900 units each). The forecasts (about 3,400) are well below that recent pace. Large one-off orders can produce spikes like these. If those orders repeat, the real figures could be near the top of the range.

## Spec used (`spec.json`)
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": "StockCode",
 "measure": {"agg": "sum", "column": "Quantity"}, "horizon_days": 14, "predict_from": "2011-11-25",
 "target": {"type": "amount"}, "distinct_cols": ["CustomerID", "Invoice", "Country"], "mean_cols": ["Price"],
 "backtest": true}
```
Run: `python tools/frame.py spec.json --out frame`, then TabPFN regression (forecast + backtest), then `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 10`.
