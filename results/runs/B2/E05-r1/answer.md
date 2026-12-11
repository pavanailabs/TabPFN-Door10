# Will next week beat last week's orders?

**Probably yes, but it's close. Don't count on it.**

- Last week (Nov 18–24, 2011): **684 orders** (actual count)
- Forecast for next week (Nov 25 – Dec 1): **about 752 orders**, 80% range **642–774**
- Same week last year: 669 orders. Over the same two weeks last year, orders *fell* from 709 to 669.

## Why this is a prediction
The data ends on 2011-11-24. Next week comes after that, so its orders aren't in the file yet.

## How sure
- The 80% range goes below 684, so the answer could still be no.
- We tested the model on the last 8 weeks we have results for. It was off by about 56 orders a week (about 10%) and guessed **too high in 6 of the 8 weeks**, so 752 is probably on the high side.
- In the same test, a simpler rule did better: "same as last year" was off by about 45 orders a week. That rule predicts **669**, which would be a **no**.
- For yes: weekly orders have gone up four weeks running before Christmas (505 → 640 → 668 → 684). Against that, last year's orders peaked in late November.
- TabPFN wasn't available, so the forecast comes from a scikit-learn gradient boosting model trained on the same table.

## Method
Last week's count:
```python
w = d[(d.InvoiceDate >= '2011-11-18') & (d.InvoiceDate < '2011-11-25')]
w.Invoice.nunique()   # 684
```
spec.json:
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": null,
 "measure": {"agg": "nunique", "column": "Invoice"}, "horizon_days": 7, "predict_from": "2011-11-25",
 "target": {"type": "amount"}, "distinct_cols": ["CustomerID", "StockCode"], "backtest": true}
```
`tools/frame.py` → HistGradientBoostingRegressor (99 weekly training rows; 8 held out for the backtest) → `tools/answer.py`.
