# Which customers will order again before 9 December 2011?

## Answer

I scored 4,325 customers who were active in the past year. **242 of them have a probability of 50% or more** of ordering between 25 Nov and 8 Dec 2011, and **48 are above 80%**. In total, about **687 customers** are expected to place an order in that window.

These are the 20 most likely. For context, each row also shows the customer's recent orders:

| # | CustomerID | Chance of ordering | Orders in the same 2 weeks last year | Orders in the last 28 days |
|---|---|---|---|---|
| 1 | 14606 | 98% | 4 | 8 |
| 2 | 17841 | 98% | 6 | 16 |
| 3 | 14527 | 98% | 3 | 5 |
| 4 | 15311 | 97% | 5 | 9 |
| 5 | 14156 | 97% | 2 | 4 |
| 6 | 13089 | 97% | 3 | 8 |
| 7 | 14646 | 96% | 6 | 12 |
| 8 | 14911 | 96% | 9 | 30 |
| 9 | 13798 | 95% | 2 | 5 |
| 10 | 12971 | 94% | 6 | 12 |
| 11 | 13408 | 94% | 3 | 5 |
| 12 | 16422 | 94% | 2 | 4 |
| 13 | 15039 | 93% | 2 | 4 |
| 14 | 17811 | 93% | 1 | 5 |
| 15 | 14096 | 92% | 0 | 4 |
| 16 | 12748 | 91% | 18 | 35 |
| 17 | 17377 | 91% | 3 | 5 |
| 18 | 13694 | 90% | 1 | 3 |
| 19 | 18102 | 90% | 4 | 5 |
| 20 | 16029 | 89% | 3 | 1 |

The full ranked list for every customer is in `frame/predictions.csv`.

## Why this is a prediction

The data ends on 24 Nov 2011. The question asks about 25 Nov to 8 Dec 2011, which is a 14-day window. None of those orders are in the file yet.

## How sure

- **The test:** I hid the last two weeks we could check (from 28 Oct 2011) and predicted them. The model ranked buyers above non-buyers 77% of the time (AUC 0.77), and 84% of its yes/no calls were correct.
- **It under-counts buyers:** in that test it expected 583 customers to order, but 748 actually did. The real number for this window is probably also above the ~687 forecast, so treat customers in the 40–50% range as likely buyers too.
- **Who is missing:** guest orders without a CustomerID are left out. So are customers who have not ordered in the past year.

## Spec used

```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": "CustomerID",
 "measure": {"agg": "nunique", "column": "Invoice"}, "horizon_days": 14, "predict_from": "2011-11-25",
 "target": {"type": "any"}, "filter": "CustomerID == CustomerID",
 "distinct_cols": ["StockCode"], "mean_cols": ["Price", "Quantity"], "static_cols": ["Country"], "backtest": true}
```

Steps: `tools/frame.py spec.json --out frame`, then TabPFN classification (one forecast run and one test run), then `tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 20`.
