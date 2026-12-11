# Customers likely to order again before 9 December 2011

## Answer

Out of 4,325 customers who ordered in the past year, **242 have a 50% or higher chance of ordering between 25 Nov and 8 Dec 2011**, and 48 of them are above 80%. In total, about 687 of the 4,325 are expected to order in that window. The full list is in `frame/predictions.csv`.

The 20 most likely:

| CustomerID | Chance of ordering | Orders, same 2 weeks last year | Orders, last 28 days |
|---|---|---|---|
| 14606 | 98% | 4 | 8 |
| 17841 | 98% | 6 | 16 |
| 14527 | 98% | 3 | 5 |
| 15311 | 97% | 5 | 9 |
| 14156 | 97% | 2 | 4 |
| 13089 | 97% | 3 | 8 |
| 14646 | 96% | 6 | 12 |
| 14911 | 96% | 9 | 30 |
| 13798 | 95% | 2 | 5 |
| 12971 | 94% | 6 | 12 |
| 13408 | 94% | 3 | 5 |
| 16422 | 94% | 2 | 4 |
| 15039 | 93% | 2 | 4 |
| 17811 | 93% | 1 | 5 |
| 14096 | 92% | 0 | 4 |
| 12748 | 91% | 18 | 35 |
| 17377 | 91% | 3 | 5 |
| 13694 | 90% | 1 | 3 |
| 18102 | 90% | 4 | 5 |
| 16029 | 89% | 3 | 1 |

## Why this is a prediction

The data ends on 24 Nov 2011, and the question asks about 25 Nov to 8 Dec 2011 (14 days). Those orders are not in the file yet, so they have to be forecast.

## How reliable it is

To check the method, we went back to the last 2-week window we can verify (starting 28 Oct 2011). We trained only on data from before that window, then compared the predictions with what customers actually did:
- **The top of the list is reliable:** 19 of the top 20 customers did order (95%), 45 of the top 50 (90%) and 78 of the top 100.
- **Further down it is less sure:** about 77% of customers above 50% actually ordered. Overall, the method separates buyers from non-buyers reasonably well (AUC 0.77).
- **It tends to under-count:** it expected about 583 buyers and 748 actually ordered. The real number for this window may be higher than 687, especially because early December is peak season.

The table shows recent activity for context. TabPFN does not report which inputs drove each prediction.

## Spec used (`spec.json`)

```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": "CustomerID",
 "measure": {"agg": "nunique", "column": "Invoice"}, "horizon_days": 14, "predict_from": "2011-11-25",
 "target": {"type": "any"}, "distinct_cols": ["StockCode"], "mean_cols": ["Price", "Quantity"],
 "static_cols": ["Country"], "backtest": true}
```

Pipeline: `tools/frame.py` → TabPFN classification (real question + backtest) → `tools/answer.py --top 20`.
