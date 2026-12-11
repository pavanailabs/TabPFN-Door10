# Revenue in March 2012

**About 662,000** (Quantity × Price, all countries; probably £ for this UK retailer). A realistic range is **roughly 600k–800k**.

For context:

| | Revenue |
|---|---|
| March 2010 | 761,706 |
| March 2011 | 689,834 |
| Same 31-day window last year (2 Mar–1 Apr 2011) | 671,642 |
| Last 28 days (to 24 Nov 2011, the seasonal peak) | 1,332,620 |
| **TabPFN forecast, March 2012** | **661,810** |
| "Same as last year" rule | 671,642 |

## Why this is a prediction
The data ends on 2011-11-24. March 2012 starts 97 days later, so its revenue isn't in the file yet.

## How sure it is
- **Backtest:** I held out the 8 latest weeks we could check. From each one, the model forecast a 31-day window about 3 months ahead (those windows fell in Sep–Oct 2011). It was off by 21% on average and came in low every time, because it missed the autumn ramp-up. **The simple "same as last year" rule did much better** (average error 66k vs 242k). For March, that rule gives 671,642, about the same as TabPFN's figure.
- Both methods put March 2012 near last March. The two earlier Marches were 690k and 762k.
- The 80% range from `tools/answer.py` (772k–920k) **isn't usable**. It was built from 8 backtest errors that all went the same way, during a different season, so it doesn't even contain the forecast. The 600k–800k range above is my judgement, based on the two earlier Marches and the backtest error size. It is not a model output.
- There are only 2 years of history. That means 47 training rows and only one earlier "November → March" example, so treat this as a rough estimate.

## Method
`tools/frame.py` can only forecast windows that start right after the data ends. I used a small variant, `scripts/frame_lead.py`, that builds the same features with a 97-day lead. It uses weekly origins, and each row's target is revenue in the 31 days starting 97 days later. The model predicted that target as a multiple of the recent pace. The same `answer.py` then scored the forecast and the backtest.

Spec (`spec.json`):
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": null,
 "measure": {"agg": "sum", "expr": "Quantity * Price"}, "target": {"type": "amount"},
 "predict_from": "2011-11-25", "lead_days": 97, "horizon_days": 31, "scale": "recent", "backtest": true}
```
Commands: `python -I scripts/frame_lead.py retail_to_2011-11-24.csv frame` → TabPFN regression (forecast + backtest) → `python -I tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 1`.
