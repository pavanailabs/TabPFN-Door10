# Member rides, Oct 21 – Nov 3, 2024

**About 153,000 member rides** (80% range: about 144,000 to 187,000).

Context:
| Input | Rides |
|---|---|
| Same two weeks last year (Oct 21 – Nov 3, 2023) | 143,543 |
| Last 7 days (Oct 14–20, 2024) | 77,867 (≈156k at that pace for two weeks) |
| Last 28 days, scaled to 14 days ("recent pace") | 190,485 |

## Why this is a prediction
The question says "will" and "next two weeks". The data ends on 2024-10-20, so the window (2024-10-21 to 2024-11-03) is not in the file yet.

## How sure
- I tested the method on the 8 latest two-week windows we can check (mid-Aug to mid-Oct 2024). It missed by about 20,500 rides on average, around 10%. The 80% range held the real number in 6 of the 8.
- The simple "recent pace" rule (last 28 days scaled to two weeks) did very slightly better in that backtest (average miss about 20,200). Its figure here is **190,485**. But it ignores the late-October drop: ridership is falling week by week, and last week's pace alone points to about 156k. So the model's 153k looks more believable.
- TabPFN wasn't available in this session. The forecast comes from a scikit-learn gradient-boosting model trained on the same tables, so `tabpfn_calls` is 0.

## Spec and code
`spec.json`:
```json
{"data": "divvy_to_2024-10-20.csv", "time_col": "started_at", "entity": null,
 "measure": {"agg": "count"}, "horizon_days": 14, "predict_from": "2024-10-21",
 "target": {"type": "amount"}, "filter": "member_casual == 'member'",
 "distinct_cols": ["start_station_name"], "backtest": true}
```
```
python tools/frame.py spec.json --out frame
python fit.py          # HistGradientBoostingRegressor -> frame/preds.json, frame/bt_preds.json
python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 1
```
