# Hanging heart T-light holders, Nov 25 – Dec 8 2011

**Forecast: about 2,300 units of WHITE HANGING HEART T-LIGHT HOLDER (85123A).** Plan for 2,300 to 2,800 or more.

| Product | TabPFN forecast | Same 14 days last year | Last 28 days ÷ 2 |
|---|---|---|---|
| White (85123A) | **2,341** | 2,781 | 2,257 |
| Red (21733) | **558** | 540 | 636 |
| Both | ~2,900 | 3,321 | 2,893 |

## Why this is a prediction
The data ends on Nov 24, 2011, and the question asks about sales up to Dec 8. Those days aren't in the file yet. I read "hanging hart tlight holders" as the white one, which is the best seller in the file. I forecast the red one too in case you meant both.

## How sure
- **Weak check.** I tested the method on the most recent 14-day window I could check (Oct 28 – Nov 10). It came in about 40% low on both products: white predicted 1,329 vs 2,316 actual, red 337 vs 758.
- **"Same as last year" did better** in that test: white 2,970 vs 2,316 actual. It gives **2,781** for this window. Because the model ran low last time and it's peak Christmas season, treat 2,341 as the lower end of what to expect.
- answer.py printed an 80% range (white 4,184–5,131), but I'm not using it. It is built from only 2 test errors, both under-forecasts, so it shifts the forecast upward. It is not a real uncertainty band, and it doesn't even contain the forecast.

## Spec (`spec.json`)
```json
{"data":"retail_to_2011-11-24.csv","time_col":"InvoiceDate","entity":"StockCode",
 "measure":{"agg":"sum","column":"Quantity"},"horizon_days":14,"predict_from":"2011-11-25",
 "target":{"type":"amount"},"entities":["85123A","21733"],
 "distinct_cols":["CustomerID","Invoice"],"mean_cols":["Price"],"static_cols":["Description"],"backtest":true}
```
Steps: `python tools/frame.py spec.json --out frame`, then a TabPFN regression run (forecast + backtest), then `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 2`.
