# IVORY RETRO KITCHEN WALL CLOCK (23428): units sold over the next two weeks

**Answer: about 39 units** from 25 Nov to 8 Dec 2011. The 80% range is about **5 to 79 units**.

| Input | Value |
|---|---|
| Units sold in the last 28 days | 27 (all since its first sale on 17 Nov 2011) |
| Recent pace scaled to 14 days | 13.5 |
| Same window last year | 0 (the product did not exist yet) |

## Why this is a prediction
The data ends on 2011-11-24. "Will we sell … next two weeks" asks about 2011-11-25 to 2011-12-08, which is not in the file yet.

## How sure it is
- **This is a new product, so the uncertainty is high.** It has only 8 days of history, which is why the range is so wide.
- The "recent pace" figure of 13.5 understates the true pace. The clock sold all 27 units in its first 8 days, about 47 per 14 days. The model's 39 is between those two figures.
- **Backtest:** the clock had no sales before the last window we could check (28 Oct to 10 Nov 2011), so I scored the same method on all 3,868 products in that window instead.
  - Its typical error was about 44 units per product. The simpler rules did worse: "recent pace" was off by about 49 and "same as last year" by about 88.
  - It ranked products in close to the right order (rank correlation 0.89).
  - The true number fell inside its 80% range 80% of the time.

## Method
`spec.json`, run with `python tools/frame.py spec.json --out frame`:
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": "StockCode",
 "measure": {"agg": "sum", "column": "Quantity"}, "horizon_days": 14, "predict_from": "2011-11-25",
 "target": {"type": "amount"}, "entities": ["23428"],
 "distinct_cols": ["CustomerID", "Invoice"], "mean_cols": ["Price"], "static_cols": ["Description"],
 "backtest": true}
```
- For the backtest, I built the tables from the same spec without `entities` (`spec_all.json` → `frame_all/`) and copied the `bt_*` files into `frame/`.
- TabPFN regression ran twice: once for the forecast and once for the backtest.
- `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 1`
