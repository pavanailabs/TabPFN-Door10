# Top 5 products in the Netherlands, 25 Nov – 8 Dec 2011 (forecast)

| # | StockCode | Product | Forecast units | 80% range | Same 2 weeks last year | Last 28 days |
|---|---|---|---|---|---|---|
| 1 | 22629 | SPACEBOY LUNCH BOX | ~160 | 2 – 563 | 128 | 320 |
| 2 | 22630 | DOLLY GIRL LUNCH BOX | ~156 | 2 – 551 | 128 | 192 |
| 3 | 22326 | ROUND SNACK BOXES SET OF4 WOODLAND | ~95 | 1 – 334 | 336 | 240 |
| 4 | 21731 | RED TOADSTOOL LED NIGHT LIGHT | ~87 | 1 – 306 | 144 | 0 |
| 5 | 22029 | SPACEBOY BIRTHDAY CARD | ~80 | 1 – 284 | 288 | 72 |

Forecast total for all Dutch products in the window: about 6,470 units.

## Why this is a prediction
The data ends on 24 Nov 2011. "Next two weeks" means 25 Nov to 8 Dec 2011, and none of those dates are in the file.

## How sure
Not very sure. Dutch sales come from a few customers who place large, irregular orders, so a product's two-week total is often either zero or a big batch. That is why the 80% ranges run from almost zero to several hundred.
- Backtest on the last two weeks we could check (from 28 Oct 2011): **none of the 5 products the model picked were in the actual top 5**. The overall ranking only loosely matched what happened (rank correlation 0.24).
- Per-product error was still lower than two simple rules: TabPFN was off by about 16 units on average, "same as last year" by 17.6 and "recent pace" by 22.2.
- About 79% of actual values fell inside the 80% ranges, which is close to the target.

Read this list as "the products most likely to be big sellers", not as a firm ranking.

## Spec (`spec.json`)
```json
{
  "data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate",
  "entity": "StockCode", "measure": {"agg": "sum", "column": "Quantity"},
  "horizon_days": 14, "predict_from": "2011-11-25", "target": {"type": "amount"},
  "filter": "Country == 'Netherlands'",
  "distinct_cols": ["Invoice", "CustomerID"], "mean_cols": ["Price"],
  "static_cols": ["Description"], "backtest": true
}
```
Steps: `python tools/frame.py spec.json --out frame`, then a TabPFN regression for the forecast and one for the backtest, then `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 5`.
