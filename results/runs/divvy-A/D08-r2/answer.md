# Rides from 21 Oct to 3 Nov 2024

**Answer: about 264,000 rides** (TabPFN forecast, 80% range 292,000–525,000).
A simple "recent pace" rule (last 28 days scaled to 14 days) gives **about 307,000**. That rule beat TabPFN in the backtest, so treat it as the stronger figure.

Context: same 14 days in 2023 = 201,952 rides; last 28 days = 613,864 rides.

## Why a prediction
The data ends on 2024-10-20. The question asks about 21 Oct–3 Nov 2024, which is entirely after that date ("will").

## How sure
- Backtest on the 8 latest 14-day windows we could check (Aug–Oct 2024): TabPFN was off by 32% on average and kept undershooting (for example, it predicted 142k when the real count was 282k for the window starting 7 Oct).
- Average misses in the same backtest: "recent pace" 44k, "same as last year" 54k, TabPFN 111k.
- The TabPFN point forecast falls below its own 80% range, which is another reason to trust it less here.
- Ridership is dropping into autumn, so the real total is probably between last year's ~202k and the recent-pace ~307k.

## Spec
```json
{"data": "divvy_to_2024-10-20.csv", "time_col": "started_at", "entity": null,
 "measure": {"agg": "count"}, "horizon_days": 14, "predict_from": "2024-10-21",
 "target": {"type": "amount"}, "distinct_cols": ["start_station_name"], "backtest": true}
```
Run: `python tools/frame.py spec.json --out frame` → TabPFN regression (forecast + backtest) → `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 1`
