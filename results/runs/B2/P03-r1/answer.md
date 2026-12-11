# WHITE HANGING HEART T-LIGHT HOLDER (85123A): units in the next two weeks

**Answer: about 2,150 units** from 25 Nov to 8 Dec 2011. A realistic range is **about 2,000 to 2,800**.

| Context | Units |
|---|---|
| Model forecast (gradient boosting) | **2,151** |
| Same two weeks last year (26 Nov to 9 Dec 2010) | 2,781 |
| Last two-week block (11 to 24 Nov 2011) | 2,197 |
| Block before that (28 Oct to 10 Nov 2011) | 2,316 |
| Recent pace (last 28 days scaled to 14 days) | 2,257 |

## Why this is a prediction
The question says "will we sell… next two weeks". The data ends on 24 Nov 2011, so the window 25 Nov to 8 Dec is not in the file yet.

## How sure it is
- **Backtest:** On the last two-week window we could check (28 Oct to 10 Nov 2011), the model predicted 986 units. The actual figure was 2,316, so the model was far too low. The simple rule "same as last year" was closer, off by 654 units. That rule now says **2,781**. Treat 2,151 as the cautious end.
- The 80% range from `answer.py` is not usable. It rests on a single backtest row and does not contain the forecast. The range above (about 2,000 to 2,800) is a judgment call instead. It is based on this product's recent two-week totals (2,197 and 2,316) and last year's figure for the same window (2,781).
- TabPFN was not available in this session. The forecast comes from a scikit-learn gradient boosting model trained on the same table (`fit_gbm.py`).

## Spec and code
`spec.json`:
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": "StockCode",
 "measure": {"agg": "sum", "column": "Quantity"}, "horizon_days": 14, "predict_from": "2011-11-25",
 "target": {"type": "amount"}, "entities": ["85123A"], "distinct_cols": ["CustomerID", "Invoice"],
 "mean_cols": ["Price"], "backtest": true}
```
```
python tools/frame.py spec.json --out frame
python fit_gbm.py          # HistGradientBoostingRegressor -> frame/preds.json, frame/bt_preds.json
python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 1
```
