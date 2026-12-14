# October 2024 total rides

**Answer: about 634,000 rides** = 418,380 counted for Oct 1–20 + ~215,300 forecast for Oct 21–31.
The simpler "recent pace" rule gives **about 660,000** (418,380 + 241,161), and it did better in the backtest.

## Why it's a prediction
The data ends on 2024-10-20. The first 20 days of October are counted directly. The last 11 days (Oct 21–31) aren't in the file yet, so they have to be forecast.

## How sure
- The forecast for Oct 21–31 has an 80% range of 226,600–394,300 rides, so the October total falls between about 645,000 and 813,000. The point forecast (215,300) sits *below* its own range, so treat the range as rough.
- Backtest (8 recent weekly windows, Aug 19–Oct 7): TabPFN was off by 81,000 rides per window on average (29%). It ran low every time from September on.
- Simple rules did better on the same windows: "recent pace" (last 28 days scaled to 11 days) was off by 35,000, and "same as last year" by 42,000. **The recent-pace figure is the best performer in the backtest.**
- Context for comparison: Oct 21–31 last year had about 157,000 rides, and the last 28 days had 613,864. Ridership is falling into late autumn, so recent pace may run a little high.

## Code / spec
```python
s = pd.to_datetime(pd.read_csv('divvy_to_2024-10-20.csv', usecols=['started_at']).started_at)
((s >= '2024-10-01') & (s < '2024-10-21')).sum()   # 418,380
```
spec.json:
```json
{"data": "divvy_to_2024-10-20.csv", "time_col": "started_at", "entity": null,
 "measure": {"agg": "count"}, "horizon_days": 11, "predict_from": "2024-10-21",
 "target": {"type": "amount"}, "backtest": true}
```
Then `tools/frame.py`, TabPFN regression (forecast + backtest), and `tools/answer.py`.
