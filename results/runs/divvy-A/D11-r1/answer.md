# Rides starting at Kingsbury St & Kinzie St, 21 Oct – 3 Nov 2024

**Answer: about 2,020 rides** (TabPFN forecast).
The simple "recent pace" rule (last 28 days scaled to 14 days) gives **about 2,030**, and it did better in the backtest, so the two agree.

Context:

| | rides |
|---|---|
| Same two weeks last year | 1,387 |
| Last 28 days, halved (recent pace) | 2,033 |
| Last 7 days × 2 | 1,658 |

## Why this is a prediction
The data ends on 2024-10-20. "Will … next two weeks" refers to 2024-10-21 – 2024-11-03, which isn't in the file yet.

## How sure we are
- In the backtest (8 two-week windows from mid-Aug to mid-Oct 2024), TabPFN was off by about 450 rides on average (≈20%). It usually came in **too low** during the busy late-summer weeks. Its last check, starting 7 Oct, was very close: 1,891 predicted vs 1,860 actual.
- **The "recent pace" rule did better** in the backtest (average miss ≈283 rides). Its figure for this window is 2,033.
- The model's 80% range came out at 2,130–3,030. That range doesn't contain the model's own point forecast, so I don't trust it. The last week was slower (829 rides), and fall usage keeps dropping, so **roughly 1,700–2,300** is a more realistic band.

## Spec used (`spec.json`)
```json
{"data": "divvy_to_2024-10-20.csv", "time_col": "started_at", "entity": null,
 "measure": {"agg": "count"}, "horizon_days": 14, "predict_from": "2024-10-21",
 "target": {"type": "amount"}, "filter": "start_station_name == 'Kingsbury St & Kinzie St'",
 "backtest": true}
```
Run with `python tools/frame.py spec.json --out frame`. TabPFN regression was run twice (forecast and backtest), then `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 1`.
