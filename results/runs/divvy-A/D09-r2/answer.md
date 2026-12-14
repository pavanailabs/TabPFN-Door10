# Member rides, 21 Oct – 3 Nov 2024

**TabPFN forecast: about 162,000 member rides** (80% range 168,000–280,000).

**The "recent pace" rule did better in the backtest. It gives about 190,000.** That figure is the last 28 days (380,970 rides) scaled to 14 days.

For context: the same two weeks last year had 143,543 member rides.

## Why this is a prediction
The data ends on 2024-10-20. "Will" and "next two weeks" refer to 21 Oct – 3 Nov 2024, and none of that period is in the file.

## How sure is it
- The forecast was checked on 8 recent two-week windows (starting 19 Aug to 7 Oct). TabPFN was off by about 51,000 rides on average, roughly 24%. From mid-September on it came in far too low every time: for example, it forecast 103,000 when the real count was 175,000.
- Over the same windows, simple rules were off by much less: "recent pace" by about 20,000 and "same as last year" by about 23,000.
- The 80% range contained the real count in 6 of the 8 windows. The point forecast (162k) sits slightly below its own range, which is another sign the TabPFN number is unreliable here.
- **My read:** expect roughly 165,000–190,000. Ridership usually drops into November, so the true count will probably land between last year's 143k and the recent-pace 190k.

## Spec used
```json
{"data": "divvy_to_2024-10-20.csv", "time_col": "started_at", "entity": null,
 "measure": {"agg": "count"}, "horizon_days": 14, "predict_from": "2024-10-21",
 "target": {"type": "amount"}, "filter": "member_casual == 'member'", "backtest": true}
```
Steps: `python tools/frame.py spec.json --out frame`, then TabPFN regression (one forecast run, one backtest run), then `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 1`.
