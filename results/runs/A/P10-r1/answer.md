# Top 10 customers by expected spend, 25 Nov – 8 Dec 2011

| # | CustomerID | Predicted spend | 80% range | Same 2 weeks last year | Last 28 days |
|---|---|---|---|---|---|
| 1 | 18102 | £15,546 | £63 – £60,198 | £27,835 | £15,045 |
| 2 | 14646 | £13,668 | £56 – £52,926 | £10,510 | £25,225 |
| 3 | 12415 | £9,102 | £37 – £35,245 | £16,555 | £6,355 |
| 4 | 17450 | £8,374 | £34 – £32,426 | £2,029 | £21,089 |
| 5 | 14911 | £7,302 | £29 – £28,278 | £4,618 | £19,258 |
| 6 | 16029 | £7,077 | £28 – £27,405 | £4,272 | £632 |
| 7 | 14096 | £6,962 | £28 – £26,959 | £0 | £20,082 |
| 8 | 14156 | £6,944 | £28 – £26,889 | £1,072 | £5,892 |
| 9 | 16684 | £6,641 | £26 – £25,716 | £0 | £6,994 |
| 10 | 17511 | £4,341 | £17 – £16,812 | £3,471 | £13,522 |

Predicted total spend from all customers with an ID: about £443k.

## Why this is a prediction
The data ends on 24 Nov 2011. "Will" and "next two weeks" refer to 25 Nov – 8 Dec 2011, which is not in the file yet.

## How sure is it
- **The ranking is a reasonable shortlist, but not a guarantee.** We checked the method on the last two weeks we have results for (from 28 Oct 2011). Of the 10 customers it picked, 4 were in the actual top 10. Its rank order across all customers matched the real order only loosely (Spearman 0.33).
- **The amounts for each customer are very uncertain.** The 80% ranges run from almost nothing to about 4× the forecast, because big wholesale buyers order in irregular lumps. In the backtest, 80% of actual amounts fell inside their range.
- **It beat both simple rules in the backtest.** The average error per customer was £120. "Same as last year" missed by £160 on average, and "recent pace" by £148.
- **Only customers with an ID are included.** About 22% of rows have no CustomerID, so they are left out.

## Spec (`spec.json`)
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": "CustomerID",
 "measure": {"agg": "sum", "expr": "Quantity * Price"}, "horizon_days": 14, "predict_from": "2011-11-25",
 "target": {"type": "amount"}, "filter": "CustomerID.notna()",
 "distinct_cols": ["Invoice", "StockCode"], "mean_cols": ["Price", "Quantity"], "static_cols": ["Country"],
 "backtest": true}
```
Run with `python tools/frame.py spec.json --out frame`. Then TabPFN regression (forecast plus backtest), then `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 10`.
