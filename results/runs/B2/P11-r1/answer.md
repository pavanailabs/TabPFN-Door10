# Christmas products: units forecast for 25 Nov – 8 Dec 2011

## Answer
We expect to sell about **30,200 units** of the 150 products with CHRISTMAS in their name. The backtest suggests the real total is probably 10–20% higher, so roughly 33–36k. 119 of the products are forecast to sell at least one unit. The full list, with an 80% range for each product, is in `frame/predictions.csv`.

| # | StockCode | Product | Forecast | 80% range | Same 2 wks last year | Last 28 days |
|---|---|---|---|---|---|---|
| 1 | 22086 | PAPER CHAIN KIT 50'S CHRISTMAS | 1,888 | 1,144–2,933 | 2,354 | 6,753 |
| 2 | 20668 | DISCO BALL CHRISTMAS DECORATION | 1,795 | 1,088–2,790 | 1,394 | 3,275 |
| 3 | 22578 | WOODEN STAR CHRISTMAS SCANDINAVIAN | 1,571 | 952–2,441 | 279 | 5,009 |
| 4 | 22910 | PAPER CHAIN KIT VINTAGE CHRISTMAS | 1,496 | 907–2,325 | 1,388 | 3,383 |
| 5 | 22577 | WOODEN HEART CHRISTMAS SCANDINAVIAN | 1,446 | 877–2,248 | 310 | 4,572 |
| 6 | 22952 | 60 CAKE CASES VINTAGE CHRISTMAS | 1,396 | 846–2,169 | 1,079 | 4,079 |
| 7 | 22579 | WOODEN TREE CHRISTMAS SCANDINAVIAN | 1,130 | 685–1,756 | 194 | 2,670 |
| 8 | 23344 | JUMBO BAG 50'S CHRISTMAS | 954 | 578–1,483 | 0 | 3,698 |
| 9 | 21810 | CHRISTMAS HANGING STAR WITH BELL | 850 | 515–1,322 | 66 | 2,852 |
| 10 | 22909 | SET OF 20 VINTAGE CHRISTMAS NAPKINS | 796 | 482–1,237 | 808 | 2,444 |

## Why this is a prediction
The data ends on 24 Nov 2011. "Will we sell over the next two weeks" asks about 25 Nov – 8 Dec 2011, which is not in the file yet.

## How sure it is
- **Backtest:** we checked the method on the last two-week window with known sales (11–24 Nov 2011). It ranked the products very well (rank correlation 0.90). The average error was about 112 units per product, with a total error of 35% of units sold.
- It beat both simple rules: "same as last year" (average error 253) and "recent pace" (average error 125).
- **It runs low:** in the backtest it forecast a total of 41.9k units against 49.0k actually sold, about 14% too low. Take the per-product numbers as conservative.
- **The ranges:** in the backtest, 80% of actual sales fell inside the 80% ranges.
- **The model:** TabPFN was not available in this session, so the forecast comes from a scikit-learn gradient boosting model instead (`gbm.py`, 5 seeds, trained on log units).

## Spec / code
`spec.json`:
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": "StockCode",
 "measure": {"agg": "sum", "column": "Quantity"}, "horizon_days": 14, "predict_from": "2011-11-25",
 "target": {"type": "amount"}, "filter": "Description.str.contains('CHRISTMAS', na=False)",
 "distinct_cols": ["CustomerID", "Invoice"], "mean_cols": ["Price"], "static_cols": ["Description"],
 "origin_step_days": 7, "backtest": true}
```
```
python tools/frame.py spec.json --out frame
python gbm.py frame            # writes frame/preds.json and frame/bt_preds.json
python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 150
```
