# Top 5 products in the Netherlands, 25 Nov to 8 Dec 2011 (forecast)

| # | StockCode | Product | Forecast units | 80% range | Same 2 weeks last year | Last 28 days |
|---|---|---|---|---|---|---|
| 1 | 22029 | Spaceboy Birthday Card | 86 | 1–499 | 288 | 72 |
| 2 | 21212 | Pack of 72 Retrospot Cake Cases | 79 | 1–459 | 240 | 120 |
| 3 | 22630 | Dolly Girl Lunch Box | 74 | 1–429 | 128 | 192 |
| 4 | 20724 | Red Retrospot Charlotte Bag | 64 | 1–372 | 0 | 200 |
| 5 | 21731 | Red Toadstool LED Night Light | 63 | 1–368 | 144 | 0 |

Close behind: 85099B Jumbo Bag Red Retrospot (58) and 22629 Spaceboy Lunch Box (56).

**Why this is a prediction:** the data ends on 24 Nov 2011, and the question asks about the two weeks after that.

**How sure:** not very. Sales in the Netherlands come from a small number of large wholesale orders, so any single product can sell 0 or several hundred units. The ranges show this.
- Backtest (the 28 Oct to 10 Nov 2011 window): none of the 5 products the model picked made the actual top 5. Its ranking of all products only loosely matched what really sold (rank correlation 0.19).
- The model still beat both simple rules. Its average error was 14.4 units per product. "Same as last year" was off by 17.6 and "recent pace" by 22.2.
- Read this as a list of strong candidates, not a firm top 5.

**Method:** TabPFN was not available, so I used a scikit-learn gradient boosting model (`scripts/gbm.py`, numeric features only). It ran on the tables from `tools/frame.py`, built with this `spec.json`:

```json
{"data":"retail_to_2011-11-24.csv","time_col":"InvoiceDate","entity":"StockCode",
 "measure":{"agg":"sum","column":"Quantity"},"horizon_days":14,"predict_from":"2011-11-25",
 "target":{"type":"amount"},"filter":"Country == 'Netherlands'",
 "distinct_cols":["Invoice","CustomerID"],"mean_cols":["Price"],"static_cols":["Description"],"backtest":true}
```

Then: `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 5`. Full forecast: `frame/predictions.csv`.
