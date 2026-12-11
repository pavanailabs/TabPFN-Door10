# Hanging heart t-light holders, Nov 25 – Dec 8, 2011

**About 2,050 white hanging heart t-light holders (85123A).** A realistic range is about 2,000–3,500, and the risk is on the high side (see below).
The red version (21733) is forecast at about **590**.

| Product | Forecast | Same window last year | Last 28 days | Recent pace (14 d) |
|---|---|---|---|---|
| WHITE (85123A) | 2,048 | 2,781 | 4,513 | 2,257 |
| RED (21733) | 587 | 540 | 1,272 | 636 |

## Why this is a prediction
The data ends on 2011-11-24. "Before Dec 9" means Nov 25 – Dec 8 (14 days), and none of those sales are in the file yet.

## How sure
- I ran one backtest, on the 4 weeks from 2011-10-28. The model **undershot badly**: it forecast 982 white holders when 2,316 actually sold, and 423 red when 758 sold.
- The simple rule "same as last year" beat the model in that backtest. Its figure is **2,781** for white (540 for red). The recent pace gives **2,257**.
- I'm not showing the tool's 80% range because it doesn't contain the forecast itself, so I don't trust it. My rough range of 2,000–3,500 is a judgement call based on the error above.
- TabPFN wasn't available, so I used a scikit-learn gradient-boosting model (Poisson loss) instead.

## Method
`spec.json`:
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": "StockCode",
 "measure": {"agg": "sum", "column": "Quantity"}, "horizon_days": 14, "predict_from": "2011-11-25",
 "target": {"type": "amount"}, "entities": ["85123A", "21733"],
 "distinct_cols": ["Invoice", "CustomerID", "Country"], "mean_cols": ["Price"], "backtest": true}
```
```
python tools/frame.py spec.json --out frame
python fit_gbm.py          # HistGradientBoostingRegressor(loss='poisson') -> frame/preds.json, frame/bt_preds.json
python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 2
```
