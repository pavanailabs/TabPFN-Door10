# Rides starting 21–27 October 2024

**Forecast: about 111,500 rides** (80% range roughly 99,500 – 152,800).

For context: the same week last year had 110,044 rides, the week just ended (14–20 Oct) had 120,768, and the last 28 days scaled to one week come to 153,466. Ridership has been falling every week since mid-September as the weather cools.

## Why this is a prediction
The data ends on 2024-10-20. The question asks about 21–27 October, which comes after that date ("will", "next week").

## How sure is it
TabPFN wasn't available in this session, so the forecast comes from a scikit-learn gradient boosting model trained on the weekly tables built by `tools/frame.py`.
- Backtest on the last 8 weeks we could check (26 Aug – 20 Oct): the forecast was off by about 24,800 rides a week on average (about 14%). The true number landed inside the 80% range in 6 of the 8 weeks.
- The simple "recent pace" rule did slightly better in that backtest (average error 24,100). Its figure for next week is **153,466**. That rule assumes the last four weeks continue, though. Ridership is dropping quickly into late autumn, so it probably runs high: last week alone was already 120,768.
- The "same week last year" rule (110,044) did a bit worse in the backtest (average error 26,800).

## Spec and code
`spec.json`:
```json
{"data": "divvy_to_2024-10-20.csv", "time_col": "started_at", "entity": null, "measure": {"agg": "count"},
 "horizon_days": 7, "predict_from": "2024-10-21", "target": {"type": "amount"}, "backtest": true}
```
```
python tools/frame.py spec.json --out frame
python fit.py   # HistGradientBoostingRegressor on frame/x_train.csv and frame/bt_x_train.csv
python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 1
```
