# Will each German customer order again in the next two weeks (25 Nov – 8 Dec 2011)?

## Answer

We scored 92 German customers who bought in the last year. **About 14 of them are expected to order** in the next two weeks. Most of them are unlikely to: the median customer has a **12%** chance, 35 customers are under 10%, and only 8 are at 30% or more.

| Rank | CustomerID | Chance of ordering | Orders in last 28 days | Orders in same 2 weeks last year |
|---|---|---|---|---|
| 1 | 12569 | 61% | 5 | 0 |
| 2 | 12720 | 47% | 4 | 1 |
| 3 | 12621 | 46% | 1 | 2 |
| 4 | 12471 | 42% | 4 | 3 |
| 5 | 12474 | 35% | 2 | 1 |
| 6 | 12627 | 35% | 0 | 0 |
| 7 | 12708 | 33% | 2 | 1 |
| 8 | 12500 | 32% | 1 | 0 |
| 9 | 12712 | 29% | 1 | 2 |
| 10 | 12709 | 29% | 1 | 1 |
| 11 | 12647 | 28% | 1 | 3 |
| 12 | 12626 | 27% | 1 | 0 |
| 13 | 12600 | 27% | 1 | 2 |
| 14 | 12518 | 26% | 1 | 0 |
| 15 | 13812 | 26% | 1 | 0 |

The other 77 customers have chances between 4% and 24%. All 92 are listed in `frame/predictions.csv`.

## Why this is a prediction

The data ends on 24 Nov 2011, and the question asks about the two weeks after that, so the outcome isn't in the file yet. The question used the cues "how likely" and "next two weeks". To answer it, we turned past behaviour into a table with one row per customer per 4-week checkpoint and trained TabPFN on what happened in the two weeks after each checkpoint.

## How sure

- **The total is reliable.** In a backtest on the latest two-week window we could check (28 Oct – 10 Nov 2011), the model expected 14.5 German customers to order, and 14 actually did.
- **Picking out individual customers is only moderately reliable.** The ranking score (AUC) was 0.66, where 0.5 is a coin flip and 1.0 is perfect. Customers near the top of the list are more likely to order than those at the bottom, but the order is rough. Even the top customer is close to 50/50.
- Use the percentages as a priority list for outreach, not as a promise. The last two columns of the table are shown for context only. TabPFN doesn't say which inputs it relied on.

## Spec used (`spec.json`)

```json
{
  "data": "retail_to_2011-11-24.csv",
  "time_col": "InvoiceDate",
  "entity": "CustomerID",
  "measure": {"agg": "nunique", "column": "Invoice"},
  "horizon_days": 14,
  "predict_from": "2011-11-25",
  "target": {"type": "any"},
  "filter": "Country == 'Germany' and CustomerID == CustomerID",
  "distinct_cols": ["StockCode"],
  "mean_cols": ["Price", "Quantity"],
  "backtest": true
}
```

Pipeline: `python tools/frame.py spec.json --out frame` → TabPFN classification (forecast + backtest) → `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 92`.
