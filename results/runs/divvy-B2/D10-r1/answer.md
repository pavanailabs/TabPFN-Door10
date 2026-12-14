# Rides starting at Streeter Dr & Grand Ave next week

**About 1,160 rides** from Mon 21 Oct to Sun 27 Oct 2024. The 80% range is about 1,140 to 1,470.

For context:
- The same week last year had 791 rides.
- The last 28 days had 6,149 rides, about 1,537 a week.
- The week of 14–20 Oct had 1,316 rides.

Rides at this lakefront station drop off quickly in autumn, and the forecast continues that drop.

## Why this is a prediction
The data ends on 2024-10-20. "Next week" (21–27 Oct) is not in the file yet, so the number has to be forecast.

## How sure it is
- **Method:** TabPFN isn't available in this session. I used a scikit-learn gradient boosting model on the same weekly tables. It was trained on 90 weekly snapshots from 2023 to 2024.
- **Backtest:** I checked it on the last 8 weeks (26 Aug to 14 Oct). It was off by about 260 rides a week on average, or about 14%.
  - It beat both simple rules: "same as last year" was off by 436, and "recent pace" was off by 278.
  - It tended to **under-forecast**. In 6 of the 8 weeks the actual count was higher than predicted. That is why the range reaches much further up than down.
  - The 80% range contained the actual count in 6 of the 8 weeks.
- **Limits:** Weather matters a lot at this station, and the data has no weather information. A warm or a rainy week could move the count by several hundred rides.

## Spec used (`spec.json`)
```json
{"data": "divvy_to_2024-10-20.csv", "time_col": "started_at", "entity": null,
 "measure": {"agg": "count"}, "horizon_days": 7, "predict_from": "2024-10-21",
 "target": {"type": "amount"}, "filter": "start_station_name == 'Streeter Dr & Grand Ave'",
 "distinct_cols": ["end_station_name"], "backtest": true}
```
Steps: `tools/frame.py spec.json --out frame` → GradientBoostingRegressor (huber loss, 300 trees, depth 2) → `frame/preds.json` and `frame/bt_preds.json` → `tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 1`.
