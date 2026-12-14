# Member rides, 21 Oct – 3 Nov 2024

## Answer
TabPFN forecasts **about 162,000 member rides** over the next two weeks (80% range 168,000–280,000).

**I'd plan on about 190,000 instead.** That's the "recent pace" rule: the last 28 days of member rides (380,970) cut to 14 days. It did much better than TabPFN in the backtest (see below).

For context, the same two weeks last year had 143,543 member rides.

## Why this is a prediction
The data ends on 2024-10-20. "Will" and "next two weeks" point to 21 Oct – 3 Nov 2024, and none of that period is in the file yet.

## How sure
- **Backtest:** I checked the last 8 two-week windows that already happened (starting 19 Aug to 7 Oct). TabPFN was off by about 51,000 rides per window on average (24%). It came in too low every time from September on, and by early October it was short by 70–90k.
- **Simple rules did better:** "recent pace" was off by about 20,000 on average, and "same as last year" by about 23,000. Recent pace was the best of the three.
- **The range doesn't hold together:** TabPFN's central figure (161,906) sits below its own 80% range (167,785–279,921). Its range held the true value in 6 of the 8 backtest windows.
- **Likely direction:** rides fall off in autumn, so the real number will probably be under 190,000. A reasonable expectation is 160,000–190,000, with last year's 143,543 as a low-end check.

## Spec used
```json
{"data": "divvy_to_2024-10-20.csv", "time_col": "started_at", "entity": null,
 "measure": {"agg": "count"}, "horizon_days": 14, "predict_from": "2024-10-21",
 "target": {"type": "amount"}, "filter": "member_casual == 'member'", "backtest": true}
```
Run with: `python tools/frame.py spec.json --out frame`, then TabPFN regression (main and backtest), then `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 1`.
