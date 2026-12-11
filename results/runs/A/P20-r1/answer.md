# Top 5 products expected to sell the most in the Netherlands, 25 Nov to 8 Dec 2011

| # | StockCode | Product | Predicted units | 80% range | Same 2 weeks last year | Last 28 days |
|---|---|---|---|---|---|---|
| 1 | 22629 | SPACEBOY LUNCH BOX | 138 | 3 to 606 | 128 | 320 |
| 2 | 22630 | DOLLY GIRL LUNCH BOX | 125 | 2 to 551 | 128 | 192 |
| 3 | 23084 | RABBIT NIGHT LIGHT | 90 | 1 to 396 | 0 (new product) | 216 |
| 4 | 22326 | ROUND SNACK BOXES SET OF4 WOODLAND | 82 | 1 to 360 | 336 | 240 |
| 5 | 21212 | PACK OF 72 RETROSPOT CAKE CASES | 77 | 1 to 340 | 240 | 120 |

All products together: about 7,400 units predicted for the two weeks.

## Why this is a prediction
The data ends on 24 Nov 2011. "Next two weeks" means 25 Nov to 8 Dec 2011, so none of those sales are in the file yet.

## How sure is it
**Not very sure.** Dutch orders are few and large: a handful of wholesale customers buy in big batches, so one order can change the ranking. That is why the ranges are so wide.
- **Backtest:** we ran the same method on the last two weeks we can check (28 Oct to 10 Nov 2011). It picked **none of the true top 5**, and its ranking of all products only loosely matched the real one (rank correlation 0.23).
- Its per-product errors were still smaller than two simple rules: "same as last year" and "last 28 days' pace". The actual 80% ranges contained the real value 81% of the time.
- Read the list as "products likely to be near the top", not as a firm ranking. The two lunch boxes have the most support: they are the leaders over the last 28 days, and they sold well in the same two weeks last year.

## Spec
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": "StockCode",
 "measure": {"agg": "sum", "column": "Quantity"}, "horizon_days": 14, "predict_from": "2011-11-25",
 "target": {"type": "amount"}, "filter": "Country == 'Netherlands'",
 "distinct_cols": ["Invoice", "CustomerID"], "mean_cols": ["Price"], "backtest": true}
```
Steps: `tools/frame.py` → TabPFN regression (once for the forecast, once for the backtest) → `tools/answer.py --top 5`. Predictions for all 767 products are in `frame/predictions.csv`.
