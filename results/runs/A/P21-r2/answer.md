# Will revenue in the next two weeks beat the same two weeks last year?

**Probably yes, but only just: there is a 59% chance.** The window is 25 Nov – 8 Dec 2011. To win, revenue has to beat **£610,155**, which is what the same 14 days took last year.

Context:
- Last 28 days: £1,332,620. At that pace, 14 days would bring in about £666k, which is above the £610k to beat.
- The same 28 days last year brought in £1,304,185. This year is only about 2% ahead, so the margin is thin.

## Why it's a prediction
The data ends on 2011-11-24. The question asks about the 14 days after that ("will", "next two weeks"), and those days aren't in the file yet.

## How sure it is
Not very sure. I checked the method on the 8 most recent two-week windows we already know the answer for. Revenue beat the year before in 4 of them. Each time the model gave about a 55–57% chance of a "yes", so it got 4 of 8 right, no better than a coin flip. Read the 59% as a slight lean towards yes, not a confident forecast.

## Spec (`spec.json`)
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": null,
 "measure": {"agg": "sum", "expr": "Quantity * Price"}, "horizon_days": 14,
 "predict_from": "2011-11-25", "target": {"type": "above_last_year"},
 "distinct_cols": ["Invoice", "CustomerID"], "backtest": true}
```
Steps: `python tools/frame.py spec.json --out frame` → TabPFN classification (main and backtest) → `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 1`.
