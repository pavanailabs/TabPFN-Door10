# Top 10 products for French customers, 25 Nov – 8 Dec 2011 (forecast)

| # | StockCode | Product | Forecast units | 80% range | Same 2 weeks last year | Last 28 days |
|---|---|---|---|---|---|---|
| 1 | 22326 | Round Snack Boxes Set of 4 Woodland | 48 | 11–446 | 72 | 186 |
| 2 | 20725 | Lunch Bag Red Retrospot | 47 | 11–440 | 40 | 160 |
| 3 | 23084 | Rabbit Night Light | 46 | 11–431 | 0 | 2,080 |
| 4 | 23203 | Jumbo Bag Vintage Doily | 44 | 10–412 | 0 | 385 |
| 5 | 22556 | Plasters in Tin Circus Parade | 42 | 10–392 | 48 | 156 |
| 6 | 22629 | Spaceboy Lunch Box | 40 | 9–377 | 48 | 120 |
| 7 | 22382 | Lunch Bag Spaceboy Design | 37 | 9–345 | 20 | 140 |
| 8 | 21731 | Red Toadstool LED Night Light | 36 | 8–338 | 168 | 235 |
| 9 | 22551 | Plasters in Tin Spaceboy | 35 | 8–334 | 36 | 157 |
| 10 | 22630 | Dolly Girl Lunch Box | 35 | 8–329 | 24 | 48 |

All ten forecasts are close together, so the order within the list is uncertain. The unit forecasts are typical-case values and run low. One large order can push a product far above them, as 23084 did with 2,080 units in the last 28 days. Use the list for which products to stock, not for exact quantities.

## Why this is a prediction
The data ends on 24 Nov 2011. "Will … over the next two weeks" refers to 25 Nov – 8 Dec 2011, which is not in the file yet.

## How sure
- **Method:** TabPFN was not available in this session. I used a scikit-learn gradient boosting model trained on the log of units, on the same tables `tools/frame.py` built: one row per product per 4-week origin, using features from past French sales only.
- **Backtest:** On the last two-week window we could check (28 Oct – 10 Nov 2011), 6 of the model's top 10 were in the actual top 10.
- **Average error:** about 7.1 units per product. That beats both simple rules: "same as last year" (7.85) and "recent pace" (7.9). Those rules got 0 and 2 of the actual top 10.
- **Ranges:** The 80% ranges are wide. About 80% of products landed inside their range in the backtest.
- **Model choice:** I chose this setup after comparing a few model settings on that same backtest window, so the backtest score is somewhat optimistic.

## Spec and code
`spec.json`:
```json
{"data":"retail_to_2011-11-24.csv","time_col":"InvoiceDate","entity":"StockCode",
 "measure":{"agg":"sum","column":"Quantity"},"horizon_days":14,"predict_from":"2011-11-25",
 "target":{"type":"amount"},"filter":"Country == 'France'",
 "distinct_cols":["Invoice","CustomerID"],"mean_cols":["Price"],"static_cols":["Description"],
 "backtest":true}
```
Run:
```
python tools/frame.py spec.json --out frame
python fit_gb.py          # HistGradientBoostingRegressor on log1p(units), Description dropped
python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 10
```
`tune.py` holds the backtest comparison of model settings.
