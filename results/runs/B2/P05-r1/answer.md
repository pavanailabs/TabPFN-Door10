# Which customers are likely to order again before 9 Dec 2011?

## Answer
- **192 customers** have a probability of 50% or more of placing an order between 25 Nov and 8 Dec 2011. **68** of them are at 70% or more.
- The full ranked list of all 4,325 active customers is in `frame/predictions.csv`.

| Rank | Customer | Chance of ordering | Orders in the last 28 days | Orders in the same 2 weeks last year |
|---|---|---|---|---|
| 1 | 17841 | 96% | 16 | 6 |
| 2 | 14606 | 96% | 8 | 4 |
| 3 | 13089 | 95% | 8 | 3 |
| 4 | 14527 | 94% | 5 | 3 |
| 5 | 15311 | 94% | 9 | 5 |
| 6 | 12971 | 94% | 12 | 6 |
| 7 | 12748 | 94% | 35 | 18 |
| 8 | 13408 | 93% | 5 | 3 |
| 9 | 14911 | 93% | 30 | 9 |
| 10 | 13798 | 93% | 5 | 2 |
| 11–20 | 14646, 14156, 16422, 16029, 18102, 15039, 13694, 14298, 16684, 17961 | 85–93% | | |

## Why this is a prediction
The data ends on 24 Nov 2011. The question asks about orders from 25 Nov to 8 Dec, which is 14 days that are not in the file yet.

## How sure it is
- **Ranking:** I tested the method on the last 2-week window I could check, 28 Oct to 10 Nov 2011.
  - 19 of its top 20 customers did order.
  - So did 42 of its top 50 and 80 of its top 100.
  - Of the customers it gave 50% or more, 79% ordered.
  - AUC was 0.76.
- **Total number of buyers:** the model is too cautious here. In that test it expected 386 customers to order and 748 did, because November is the peak season. It expects about 474 this time, so the real number is probably higher. Customers just below 50% also have a real chance of ordering.
- **Model:** TabPFN was not available in this session, so I used a scikit-learn gradient boosting classifier instead (`fit_gb.py`).

## Spec (`spec.json`) → `tools/frame.py`
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": "CustomerID",
 "measure": {"agg": "nunique", "column": "Invoice"}, "horizon_days": 14, "predict_from": "2011-11-25",
 "target": {"type": "any"}, "distinct_cols": ["StockCode"], "mean_cols": ["Price", "Quantity"],
 "static_cols": ["Country"], "backtest": true}
```
Then I ran `python fit_gb.py frame` (HistGradientBoostingClassifier) and `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 20`.
