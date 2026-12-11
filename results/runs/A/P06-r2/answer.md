# Will German customers order again in the next two weeks? (25 Nov – 8 Dec 2011)

## Answer

We scored 92 German customers, everyone who ordered in the past year. For most of them, an order in the next two weeks is unlikely. About **14 of the 92** are expected to order.

| Rank | Customer | Chance of ordering | Orders, last 28 days | Orders, same 2 weeks last year |
|---|---|---|---|---|
| 1 | 12569 | 61% | 5 | 0 |
| 2 | 12720 | 47% | 4 | 1 |
| 3 | 12621 | 46% | 1 | 2 |
| 4 | 12471 | 42% | 4 | 3 |
| 5 | 12474 | 35% | 2 | 1 |
| 6 | 12627 | 35% | 0 | 0 |
| 7 | 12708 | 33% | 2 | 1 |
| 8 | 12500 | 32% | 1 | 0 |
| 9 | 12712 | 30% | 1 | 2 |
| 10 | 12709 | 29% | 1 | 1 |

- 8 customers have a chance of 30% or more.
- 49 are between 10% and 30%.
- 35 are below 10%.

The full list for all 92 customers is in `frame/predictions.csv`.

## Why this is a prediction

The data ends on 2011-11-24. The question asks about the two weeks after that, so the answer is not in the file yet and has to be forecast.

## How sure it is

We tested the method on the last two-week window we can check, starting 2011-10-28:

- **Total is reliable:** it predicted 14.5 German customers would order, and 14 did.
- **Ranking is only moderate:** if you pick one customer who ordered and one who didn't, the model rated the buyer higher about 2 times in 3 (AUC 0.66).

Use the percentages to prioritise follow-ups, not as certainties for any one customer.

## Method

- Each row is one German customer on one start date.
- The inputs come from that customer's order history before the start date:
  - orders in the last 7, 28, 91 and 365 days
  - orders in the same window last year
  - how many days they ordered on recently
  - days since their first and last order
  - how many different products they bought
  - average price and quantity
- The target: did they place at least one order in the next 14 days?
- The model (TabPFN classification) learned from 24 past start dates, spaced 28 days apart.

`spec.json`:

```json
{
  "data": "retail_to_2011-11-24.csv",
  "time_col": "InvoiceDate",
  "entity": "CustomerID",
  "measure": {"agg": "nunique", "column": "Invoice"},
  "horizon_days": 14,
  "predict_from": "2011-11-25",
  "target": {"type": "any"},
  "filter": "Country == 'Germany'",
  "distinct_cols": ["StockCode"],
  "mean_cols": ["Price", "Quantity"],
  "backtest": true
}
```

Commands:

- `python tools/frame.py spec.json --out frame`
- TabPFN fit and predict (once for the forecast, once for the backtest)
- `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 92`
