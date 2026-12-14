# How many rides will October 2024 have in total?

**About 643,000 rides.**

| Part | Rides |
|---|---|
| Oct 1–20 (in the data) | 418,380 |
| Oct 21–31 (TabPFN forecast) | ~224,400 |
| **October total** | **~642,800** |

## Why it's a prediction
The data ends on 2024-10-20. The last 11 days of October aren't in it yet, so the first 20 days are counted and the rest is forecast.

## How sure is it
- **This forecast is shaky.** In the backtest over the last 8 weekly windows (Aug 19 – Oct 7), TabPFN was off by about 80,000 rides per 11-day window (29%). In autumn it kept forecasting too low, by roughly 90,000–125,000 rides.
- **A simple rule did better.** "Recent pace" (the last 28 days scaled to 11 days) was off by about 35,000 per window, and "same as last year" by about 42,000. Recent pace gives **~241,000** for Oct 21–31, so **~659,000** for the month.
- **The 80% range is inconsistent.** It covers 238,600–399,700 rides for Oct 21–31 (657,000–818,000 for the month), but TabPFN's own number sits below it. In the backtest the range held the real value 6 times out of 8.
- **Cross-check against last year:** Oct 21–31, 2023 had 164,302 rides, 44% as many as Oct 1–20, 2023. The same ratio this year gives about 184,000, so roughly **602,000** for the month.

**Bottom line:** most likely between about 600,000 and 660,000 rides. TabPFN's ~643,000 is near the middle of that range.

## Code / spec
```python
d = pd.read_csv('divvy_to_2024-10-20.csv', usecols=['started_at'], parse_dates=['started_at'])
(d.started_at >= '2024-10-01').sum()   # 418,380
```
`spec.json`:
```json
{"data": "divvy_to_2024-10-20.csv", "time_col": "started_at", "entity": null,
 "measure": {"agg": "count"}, "horizon_days": 11, "predict_from": "2024-10-21",
 "target": {"type": "amount"}, "distinct_cols": ["start_station_name"], "backtest": true}
```
Then `tools/frame.py` → TabPFN regression (forecast + backtest) → `tools/answer.py`.
