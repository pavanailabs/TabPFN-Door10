# Top 10 customers by forecast spend, 25 Nov – 8 Dec 2011

| # | Customer | Forecast spend | 80% range | Same 2 weeks last year | Last 28 days |
|---|---|---|---|---|---|
| 1 | 18102 | 17,783 | 78 – 71,023 | 27,835 | 15,045 |
| 2 | 17450 | 17,502 | 77 – 69,903 | 2,029 | 21,089 |
| 3 | 14298 | 12,781 | 56 – 51,048 | 659 | 1,297 |
| 4 | 14646 | 10,905 | 48 – 43,556 | 10,510 | 25,225 |
| 5 | 12415 | 9,823 | 43 – 39,233 | 16,555 | 6,355 |
| 6 | 16333 | 7,902 | 34 – 31,563 | 0 | 5,727 |
| 7 | 16029 | 5,041 | 21 – 20,134 | 4,272 | 632 |
| 8 | 14156 | 4,899 | 21 – 19,567 | 1,072 | 5,892 |
| 9 | 14911 | 4,845 | 21 – 19,354 | 4,618 | 19,258 |
| 10 | 13777 | 4,147 | 18 – 16,566 | 6,840 | 6,486 |

Spend is the sum of Quantity × Price. Purchases with no customer ID are not included.

## Why this is a prediction
The data ends on 2011-11-24. The two weeks asked about (2011-11-25 to 2011-12-08) are not in the file yet, so they have to be forecast.

## How sure it is
- **The list is a reasonable guide, but not exact.** I checked the method on a past two-week window we already have (28 Oct – 10 Nov 2011). Four of its top 10 were in the real top 10.
- **It beat two simple rules.** The average error per customer was 128. Copying last year's figure was off by 160 on average. Using the last 28 days' pace was off by 148.
- **The single numbers are rough.** The 80% ranges are very wide because one big order can make or break a customer's two weeks. In the backtest, 80% of actual results fell inside their range.
- **The model is different from the one the skill expects.** TabPFN was not available, so the forecast comes from a scikit-learn gradient boosting model (Poisson loss) trained on the same tables. The `frame/answer.json` file labels this model's backtest result as "tabpfn"; that is just the tool's naming.

## Spec and code
`spec.json`:
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": "CustomerID",
 "measure": {"agg": "sum", "expr": "Quantity * Price"}, "horizon_days": 14,
 "predict_from": "2011-11-25", "target": {"type": "amount"},
 "filter": "CustomerID == CustomerID",
 "distinct_cols": ["Invoice", "StockCode"], "mean_cols": ["Price", "Quantity"],
 "static_cols": ["Country"], "backtest": true}
```
Commands run:
```
python tools/frame.py spec.json --out frame
python scripts/gbm.py        # HistGradientBoostingRegressor(loss="poisson"), writes frame/preds.json and frame/bt_preds.json
python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 10
```
