# Distinct customers ordering 25 Nov – 8 Dec 2011

**Answer: about 950 different customers (likely range 800–1,050).**

| Part | Estimate |
|---|---|
| Existing customers (bought in the last 365 days, 4,325 of them) | ~830 (TabPFN raw sum 687; backtest-corrected 881) |
| New or lapsed customers (not in that pool) | ~115 (recent two-week windows: 98–158) |

For context, here are the actual counts for comparable two-week windows:

| Window | Distinct customers |
|---|---|
| 11–24 Nov 2011 (last two weeks) | 999 |
| 28 Oct – 10 Nov 2011 | 881 |
| 25 Nov – 8 Dec 2010 (same window last year) | 851 |
| 11–24 Nov 2010 (window before it last year) | 923 |

## Why this is a prediction
The data ends on 24 Nov 2011. The question asks about 25 Nov – 8 Dec, which hasn't happened yet in the data.

## How sure it is
- TabPFN gave each of the 4,325 active customers a probability of ordering in the window, and the expected number of buyers is the sum of those probabilities (687).
- **Backtest:** on the last window we could check (28 Oct – 10 Nov), the model ranked customers well (AUC 0.77) but expected 583 buyers when 748 actually bought. It **undercounted by about 22%**, probably because orders were ramping up for the season. Correcting for that bias gives about 881.
- The model only covers customers it has seen before, so I added the usual 85–160 new or lapsed customers per fortnight separately.
- Last year, this window had 8% fewer customers than the two weeks before it. Applying that drop to the latest 999 gives about 920. Together with the corrected model figure (~1,000), that points to roughly 950. The range covers both the raw model figure (~800) and the recent peak (~1,000+).

## Spec / code
`spec.json`:
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": "CustomerID",
 "measure": {"agg": "nunique", "column": "Invoice"}, "horizon_days": 14,
 "predict_from": "2011-11-25", "target": {"type": "any"},
 "distinct_cols": ["StockCode"], "mean_cols": ["Price", "Quantity"],
 "static_cols": ["Country"], "backtest": true}
```
Run with `python tools/frame.py spec.json --out frame`, then TabPFN classification (main + backtest), then `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json`. The context counts come from `scripts/ctx.py`.
