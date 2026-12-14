# Will we have more rides next week than last week?

**Probably not.** The forecast for next week (Mon 21 Oct to Sun 27 Oct 2024) is about **111,500 rides**, with an 80% range of 99,500 to 152,800. Last week (14 to 20 Oct) had **120,768** rides, so the forecast is about 8% lower. Last week's number falls inside the range, so treat this as a lean, not a certainty.

| | Rides |
|---|---|
| Last week (Oct 14–20, 2024) | 120,768 |
| Week before (Oct 7–13) | 161,278 |
| Same week last year (Oct 23–29, 2023) | 110,044 |
| Last year, week before that (Oct 16–22, 2023) | 120,830 (rides fell 9% the next week) |
| Recent pace (last 28 days ÷ 4) | 153,466 |

## Why this is a prediction
The data ends on 2024-10-20, so next week is not in the file yet. Last week's count is a lookup. Next week's count has to be forecast.

## How sure
- I used a scikit-learn gradient boosting model on weekly history, because TabPFN was not available in this session.
- **Backtest:** on the last 8 weeks we could check, the forecast was off by about 24,800 rides a week on average (14%). The 80% range contained the true value in 6 of 8 weeks.
- The simple "recent pace" rule did slightly better in that backtest (average miss 24,100). It points the other way, at about 153,500 rides, which would be more than last week. However, it averages in the busier September weeks and does not account for the October slowdown. Last week fell sharply, and the same weeks last year kept falling. Both of those support "fewer".
- The forecast is a moderate-confidence "no". Weather can easily swing a single week by 20–30%.

## Spec / code
`spec.json`:
```json
{"data": "divvy_to_2024-10-20.csv", "time_col": "started_at", "entity": null, "measure": {"agg": "count"},
 "horizon_days": 7, "predict_from": "2024-10-21", "target": {"type": "amount"}, "backtest": true}
```
Then I ran `python tools/frame.py spec.json --out frame`, `python fit.py` (HistGradientBoostingRegressor) and `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 1`. Weekly actuals come from `weeks.py`.
