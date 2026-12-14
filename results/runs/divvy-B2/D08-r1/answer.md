# Rides from 21 Oct to 3 Nov 2024

**Forecast: about 236,000 rides** (80% range about 210,000 to 322,000).

Here's some context:
- Last 7 days (14 to 20 Oct): 120,768 rides. Doubling that gives about 241,500 for two weeks.
- Last 28 days: 613,864. At that pace, 14 days would be 306,932.
- Same two weeks last year (23 Oct to 5 Nov 2023): 201,952.

## Why this is a prediction
The data ends on 2024-10-20 and the question asks about 21 Oct to 3 Nov 2024, so none of those rides are in the file yet.

## How sure it is
- TabPFN wasn't available in this session, so the forecast comes from a scikit-learn gradient boosting model instead.
- I tested the method on the 8 most recent two-week windows we already have the answers for. It was off by about 14% on average (about 50,000 rides per window). Its 80% range contained the real figure in 6 of the 8.
- In that test, the simple "recent pace" rule did slightly better, off by about 44,000 on average. That rule gives about 307,000 here. But ridership drops quickly in autumn, and a 28-day pace is slow to catch the drop. In the latest window we could check (7 to 20 Oct), the actual count was 282,046, below both the model (334,881) and the pace rule.
- The model's figure is close to last week's pace doubled, so I'd lean toward the lower end of the range.

## Method
`spec.json`:
```json
{"data": "divvy_to_2024-10-20.csv", "time_col": "started_at", "entity": null,
 "measure": {"agg": "count"}, "horizon_days": 14, "predict_from": "2024-10-21",
 "target": {"type": "amount"}, "backtest": true}
```
```
python tools/frame.py spec.json --out frame
python -I fit_gbm.py frame        # HistGradientBoostingRegressor, writes preds.json / bt_preds.json
python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 1
```
