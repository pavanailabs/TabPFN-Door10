# Top 10 customers by spend, 25 Nov – 8 Dec 2011 (forecast)

| # | CustomerID | Forecast spend | 80% range | Same 2 weeks last year | Last 28 days |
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

All customers together are forecast to spend about £443k in the window.

## Why this is a prediction
The data ends on 24 Nov 2011. "Next two weeks" means 25 Nov – 8 Dec 2011, which isn't in the file yet, so the spend has to be forecast.

## How sure it is
- **The list is a better guide than the exact amounts.** Big customers order in lumps. Any one of them might place a large order or none at all in a given two weeks, which is why each 80% range runs from almost nothing to several times the forecast.
- **Backtest on the last two weeks we could check (28 Oct – 10 Nov 2011):** 4 of the model's top 10 were in the actual top 10. The model was off by about £120 per customer on average. "Same as last year" was off by £160 and "recent pace" by £148, so TabPFN did best of the three.
- The top two (18102 and 14646) stand clearly apart. They lead on both last year's figures and recent spend. Below them, expect some changes in the order.

## Method
TabPFN regression, with one row per customer for each 28-day starting point. The inputs were:
- spend over the last 7, 28, 91 and 365 days
- spend in the same window last year
- days since the customer's first and last purchase
- number of invoices and distinct products in the last 91 days
- average price and quantity
- country

Rows without a CustomerID were left out.

`spec.json`:
```json
{
  "data": "retail_to_2011-11-24.csv",
  "time_col": "InvoiceDate",
  "entity": "CustomerID",
  "measure": {"agg": "sum", "expr": "Quantity * Price"},
  "horizon_days": 14,
  "predict_from": "2011-11-25",
  "target": {"type": "amount"},
  "filter": "CustomerID == CustomerID",
  "distinct_cols": ["Invoice", "StockCode"],
  "mean_cols": ["Price", "Quantity"],
  "static_cols": ["Country"],
  "backtest": true
}
```
Commands: `python tools/frame.py spec.json --out frame`, then TabPFN fit and predict for the real question and the backtest, then `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 10`. The full per-customer forecast is in `frame/predictions.csv`.
