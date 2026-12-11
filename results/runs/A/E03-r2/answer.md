# November 2011 orders: about 2,771

| Part | Orders |
|---|---|
| Already placed, 1–24 Nov (from the data) | 2,255 |
| Forecast, 25–30 Nov (TabPFN) | ~516 (80% range 446–552) |
| **November total** | **~2,771 (80% range ~2,701–2,807)** |

**Why it's a prediction:** the data stops on 24 Nov 2011, so the last 6 days of November aren't in it yet. The first 24 days are counted directly and only 25–30 Nov is forecast.

**How sure:** over the 8 most recent weekly windows we could check, the forecast was off by about 31 orders per window on average (about 7%). It beat both simple rules: "same as last year" was off by 39 and "recent pace" by 50. The 80% range held the true value in 6 of 8 checks. For context, the same days last year had 528 orders, and the last 28 days ran at a pace of about 535 per 6 days.

**Code / spec**

```python
# nov_so_far.py
d = pd.read_csv('retail_to_2011-11-24.csv', parse_dates=['InvoiceDate'])
d[d.InvoiceDate >= '2011-11-01'].Invoice.nunique()   # 2255
```

```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": null,
 "measure": {"agg": "nunique", "column": "Invoice"}, "horizon_days": 6, "predict_from": "2011-11-25",
 "target": {"type": "amount"}, "distinct_cols": ["CustomerID", "StockCode"], "backtest": true}
```
