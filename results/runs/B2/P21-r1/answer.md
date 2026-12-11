# Will revenue in 25 Nov – 8 Dec 2011 beat the same two weeks of 2010?

**Probably not, but it's close to a coin flip.** The model gives a **26% chance** that revenue beats last year's figure for the same window (about **£610k**).

Context:
| | 2010 | 2011 | change |
|---|---|---|---|
| 4 weeks before the window (28 Oct – 24 Nov) | £1,262k | £1,333k | +5.6% |
| Last 4 weeks, week by week (2011 vs 2010) | | | +20%, −7%, +2%, +8%, +3% |
| Target window (same two weeks last year) | ~£610–632k* | ? | |

\*The frame tool gives £610k and a plain calendar sum gives £632k. The two use slightly different day boundaries.

## Why this is a prediction
The data ends on 24 Nov 2011. The "next two weeks" (25 Nov – 8 Dec 2011) are not in the file yet.

## How sure
- **Low confidence.** The model only had 98 weekly examples to learn from, and on the last 8 weeks we could check it got **4 of 8 right**, no better than a coin flip. It also said "yes" for every one of those 8 weeks.
- What the data shows directly leans slightly the other way: for the last month revenue has run a few percent above last year. If that held, revenue would just beat last year.
- Bottom line: expect revenue roughly level with last year, within a few percent either way. Don't base a decision on a clear yes or no.
- TabPFN wasn't available in this session, so I used a scikit-learn gradient-boosting classifier (`scripts/fit.py`) on the same tables.

## Spec (`spec.json`)
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": null,
 "measure": {"agg": "sum", "expr": "Quantity * Price"}, "horizon_days": 14, "predict_from": "2011-11-25",
 "target": {"type": "above_last_year"}, "distinct_cols": ["Invoice", "CustomerID"], "backtest": true}
```
Commands: `python tools/frame.py spec.json --out frame`, then `python -I scripts/fit.py`, then `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 1`.
