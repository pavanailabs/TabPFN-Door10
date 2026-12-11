# How many orders next week?

**About 720 orders** (distinct invoices, all countries) for **25 Nov – 1 Dec 2011**. The 80% range is about **620–740**.

For context:
- Last 7 days (18–24 Nov): 684 orders
- Same week last year: 669 orders
- Average week over the last 28 days: 624 orders

The simple rule "same week as last year" did better than the model in the backtest. Its figure is **669**. A planning figure of 670–720 is reasonable.

## Why this is a prediction
The data ends on 2011-11-24. "Next week" means 25 Nov – 1 Dec 2011, and none of those days are in the file.

## How sure
- I tested the method on the 8 most recent weeks we can check (Oct–Nov 2011). It missed by about 57 orders a week on average, or roughly 10%.
- It overshot the last two weeks by 47 and 104 orders. The true count could therefore land at the low end of the range.
- "Same as last year" missed by 45 orders a week on average, which is better than the model. "Recent pace" missed by 74, which is worse.
- The 80% range contained the true value in 6 of the 8 backtest weeks.
- **Model note:** TabPFN wasn't available in this session. The forecast comes from a scikit-learn gradient boosting model trained on the same tables (`fit_gb.py`). TabPFN calls: 0.

## Spec used (`spec.json`)
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": null,
 "measure": {"agg": "nunique", "column": "Invoice"}, "horizon_days": 7, "predict_from": "2011-11-25",
 "target": {"type": "amount"}, "distinct_cols": ["CustomerID", "StockCode"], "backtest": true}
```
Steps: `python tools/frame.py spec.json --out frame` → `python fit_gb.py` (HistGradientBoostingRegressor on `frame/x_train.csv` and on `frame/bt_x_train.csv`) → `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 1`.
