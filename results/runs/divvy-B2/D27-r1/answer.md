# October 2024 total rides

**About 599,000 rides** (80% range roughly 577,000–667,000).

- Oct 1–20 already happened: **418,380 rides**, counted from the data.
- Oct 21–31 is forecast: **~180,700 rides** (80% range 158,900–249,000).

For context: in 2023, Oct 21–31 had 156,982 rides. October 2023 had 537,113 in total. The last 28 days ran at a pace that would mean ~241,000 rides over 11 days, but ridership drops sharply in late October. In 2023, Oct 21–31 had only 44% as many rides as Oct 1–20. Applying that ratio to 2024 gives ~184,000, which is close to the model's figure.

## Why this is a prediction
The data ends on 2024-10-20. Part of October is in the file and part isn't, so the month total is the observed count plus a forecast for the last 11 days.

## How sure
- TabPFN wasn't available, so I used a scikit-learn gradient boosting model (`scripts/fit.py`) on the tables from `tools/frame.py`.
- I tested it on 8 recent 11-day windows (Aug 19 – Oct 7). It was off by about 39,000 rides per window on average (~14%). Its 80% range contained the real number in 6 of the 8 windows.
- **The simple "recent pace" rule did a bit better in that test** (average miss ~35,400). That rule gives ~241,000 rides for Oct 21–31, or **~660,000 for the month**. But the test windows were in late summer and early fall, when ridership was flat or rising. In the windows where ridership was falling (Sep 30 and Oct 7), recent pace overshot. Late October is a steep seasonal decline, so I'd go with the model's ~599,000.

## Spec / code
Count of Oct 1–20: `pd.to_datetime(df.started_at)` filtered to `[2024-10-01, 2024-10-21)` → 418,380.

`spec.json`:
```json
{"data": "divvy_to_2024-10-20.csv", "time_col": "started_at", "entity": null,
 "measure": {"agg": "count"}, "horizon_days": 11, "predict_from": "2024-10-21",
 "target": {"type": "amount"}, "backtest": true}
```
Then `python tools/frame.py spec.json --out frame`, `python scripts/fit.py frame`, `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 1`.
