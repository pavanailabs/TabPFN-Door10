# Units sold in the next 14 days (25 Nov – 8 Dec 2011)

**Forecast: about 313,000 units** (TabPFN). The 80% range is 318,000 to 397,000.

| Reference point | Units |
|---|---|
| TabPFN forecast | 312,766 |
| Same 14 days last year | 280,029 |
| Recent pace (last 28 days ÷ 2) | 347,061 |

## Why this is a prediction
The data ends on 24 Nov 2011. The question says "will" and "next 14 days", so the window is 25 Nov – 8 Dec, which is not in the file yet.

## How sure is it
- **Backtest:** We tested the method on 8 past 14-day windows (late Sep to mid Nov 2011). On average it missed by about 39,000 units, roughly 12%. In 6 of those 8 windows the real figure fell inside the 80% range.
- **It has been forecasting too low.** In the latest windows it came in 15–22% under the actual figure (for example 300k predicted vs 382k actual for 4 Nov). Sales are climbing into the Christmas peak faster than the model expects.
- **A simple rule did just as well.** "Same as last year" (280,029) scored slightly better in the backtest: an average miss of 38,900 units vs 39,100 for TabPFN. In practice that is a tie.
- **Range quirk:** The point forecast sits just below its own 80% range. That comes from how the forecast is converted from a multiple of recent pace back into units. Given the recent under-forecasting, the range (318k–397k) and the recent-pace figure (~347k) are probably the better guide. **For planning, ~320k–350k is a sensible figure.**

## Spec used (`spec.json`)
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": null,
 "measure": {"agg": "sum", "column": "Quantity"}, "horizon_days": 14, "predict_from": "2011-11-25",
 "target": {"type": "amount"}, "distinct_cols": ["Invoice", "CustomerID", "StockCode"], "mean_cols": ["Price"],
 "backtest": true}
```
Run with `python tools/frame.py spec.json --out frame`, then TabPFN regression (forecast and backtest), then `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 1`.
