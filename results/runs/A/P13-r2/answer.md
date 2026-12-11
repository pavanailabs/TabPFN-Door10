# Will PAPER CHAIN KIT 50'S CHRISTMAS (22086) beat last year in the next two weeks?

**Probably not, but it's close. There is a 36% chance it sells more units in 25 Nov – 8 Dec 2011 than the 2,354 units it sold in the same window last year.**

| | Units |
|---|---|
| Same 14 days last year | 2,354 |
| Last 28 days (28 Oct – 24 Nov 2011) | 6,753 |
| Same 28-day run-up last year | about 6,500 |

The run-up this year is about the same as last year's. Last year, weekly sales peaked in mid-November (1,875 units in the week to 18 Nov) and then fell through December. If this year follows the same curve, it will land near last year's figure. That is why the result is close to a coin flip, leaning towards "no".

## Why this is a prediction
The question asks about 25 Nov – 8 Dec 2011. The data ends on 24 Nov 2011, so none of those sales are in the file yet.

## How sure
- The 36% is a lean, not a firm call. A result just above or just below 2,354 units are both realistic.
- Backtest: we checked the last two-week window with known results (28 Oct – 10 Nov 2011). The model gave an 8% chance that the product would beat last year, and it did not. That is one correct call on one window, which is too little to judge how well the method works.

## Spec
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": "StockCode",
 "measure": {"agg": "sum", "column": "Quantity"}, "horizon_days": 14, "predict_from": "2011-11-25",
 "target": {"type": "above_last_year"}, "entities": ["22086"],
 "distinct_cols": ["CustomerID", "Invoice"], "mean_cols": ["Price"], "backtest": true}
```
Run: `python tools/frame.py spec.json --out frame`, then TabPFN classification (main + backtest), then `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 1`.
