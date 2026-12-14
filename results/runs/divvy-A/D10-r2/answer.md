# Rides starting at Streeter Dr & Grand Ave next week (Oct 21 to 27, 2024)

**Forecast: about 1,090 rides** (80% range: about 990 to 1,560).

Context:
| | Rides |
|---|---|
| Same week last year | 791 |
| Last 28 days | 6,149 (about 1,537 per week) |
| Last full week (Oct 14 to 20) | 1,316 |

## Why this is a prediction
The data ends on 2024-10-20. "Next week" is Oct 21 to 27, which is after that date, so the count isn't in the file yet.

## How sure it is
- I tested the method on the last 8 weeks we have answers for (late Aug to mid Oct). It was off by about 300 rides a week on average (about 16%). The true number fell inside its range in 6 of those 8 weeks.
- **A simpler rule did better in that test.** "Recent pace" (the last 28 days scaled to one week) was off by about 280 a week. It predicts **about 1,540** for next week. "Same as last year" did worse, off by about 435 a week.
- In October the model came in low 3 weeks out of 4, for example 1,085 predicted against 1,316 actual for Oct 14 to 20. A realistic expectation is **somewhere between about 1,100 and 1,500**, and the TabPFN figure is the low end.

## Spec used
```json
{
  "data": "divvy_to_2024-10-20.csv",
  "time_col": "started_at",
  "entity": null,
  "measure": {"agg": "count"},
  "horizon_days": 7,
  "predict_from": "2024-10-21",
  "target": {"type": "amount"},
  "filter": "start_station_name == 'Streeter Dr & Grand Ave'",
  "distinct_cols": ["end_station_name"],
  "backtest": true
}
```
Steps: `python tools/frame.py spec.json --out frame`, then a TabPFN regression fit and predict for the forecast and for the backtest, then `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 1`.
