# Top-50 customers unlikely to order from 25 Nov to 8 Dec 2011

## Answer
Of the 50 biggest customers by 2011 spend so far, **9 probably won't order** in the next two weeks:

| Customer | 2011 spend | P(orders) | Days since last order | Orders, last 28 days | Orders, same 2 weeks last year |
|---|---|---|---|---|---|
| 12346 | £77,184 | 2% | 311 | 0 | 0 |
| 15749 | £44,534 | 3% | 221 | 0 | 0 |
| 15098 | £39,916 | 4% | 168 | 0 | 0 |
| 12753 | £17,839 | 7% | 8 | 1 | 0 |
| 17404 | £27,710 | 18% | 11 | 1 | 0 |
| 14088 | £48,416 | 29% | 1 | 4 | 0 |
| 13081 | £23,847 | 34% | 15 | 2 | 2 |
| 12731 | £17,824 | 36% | 9 | 1 | 0 |
| 14607 | £15,022 | 41% | 1 | 4 | 0 |

The first three are the clearest cases. They are big spenders this year, but none has ordered in 5 to 10 months, so they look lapsed rather than just quiet. Two more are close to even: **12678 (50%)** and **17381 (51%)**. The other 39 all have probabilities of 53% or higher. The full list is in `frame/predictions.csv`.

## Why this is a prediction
The data ends on 2011-11-24. "The next two weeks" means 25 Nov to 8 Dec 2011, which isn't in the file yet.

## How sure
- **Method:** a gradient boosting classifier from scikit-learn, not TabPFN, which wasn't available in this session. It was trained on every customer's history at 28-day checkpoints from 2010 to 2011.
- **Backtest:** I tested the method on the last two-week window that can be checked against real orders (28 Oct to 10 Nov 2011), using the same 50 customers.
  - The model ranks customers fairly well. If you pick one customer who ordered and one who didn't, it gives the buyer the higher score about 3 times in 4 (AUC 0.76).
  - 74% of its yes/no calls were right.
  - It's too cautious. It expected about 31 of the 50 to order, but 39 did.
- **What that means here:** the three long-lapsed customers are strong calls. The 18–41% group is softer, so some of them will probably order anyway.

## Spec / code
Top 50: 2011 rows with a CustomerID, ranked by sum of Quantity*Price per customer.

`spec.json`:
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": "CustomerID",
 "measure": {"agg": "nunique", "column": "Invoice"}, "horizon_days": 14, "predict_from": "2011-11-25",
 "target": {"type": "any"}, "entities": ["<top 50 ids>"], "distinct_cols": ["StockCode"],
 "mean_cols": ["Price", "Quantity"], "static_cols": ["Country"], "backtest": true}
```

Steps:
1. `python tools/frame.py spec.json --out frame`
2. `python fitgb.py` (HistGradientBoostingClassifier)
3. `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 50`
