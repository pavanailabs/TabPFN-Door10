# PAPER CHAIN KIT 50'S CHRISTMAS (22086): more units than last year in the next two weeks?

**Probably not, with about a 36% chance of yes.** Last year it sold **2,354 units** in the same two weeks. The model puts the chance of beating that at about 36%, so it leans towards no, but not strongly.

| Context | Units |
|---|---|
| Same 2 weeks last year (the bar to beat) | 2,354 |
| Last 28 days (to 2011-11-24) | 6,753 |
| Last 7 days | 1,827 |

The context points both ways. This November has been strong: the week to 20 Nov sold 2,153 units, more than any week last year. But last year sales dropped off quickly in December. At the recent pace (about 3,400 units per two weeks) it would beat 2,354 easily. The model expects the usual December drop and so gives the lower chance.

## Why this is a prediction
The data ends on 2011-11-24. "The next two weeks" means 2011-11-25 to 2011-12-08, and that period is not in the file yet.

## How sure
- The probability is 0.36, which is close to a coin flip.
- Backtest: on the last two-week window we could check (starting 2011-10-28), the model gave this product a 10% chance of beating last year, and it did not. That is one right call. A single check says very little about how reliable the model is.
- Across all products and past windows in training, only about 17% of products beat their own figure from last year. Against that base rate, 36% is above average for this product.

## Spec (`spec.json`)
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": "StockCode",
 "measure": {"agg": "sum", "column": "Quantity"}, "horizon_days": 14, "predict_from": "2011-11-25",
 "target": {"type": "above_last_year"}, "entities": ["22086"],
 "distinct_cols": ["CustomerID", "Invoice"], "mean_cols": ["Price"], "backtest": true}
```
Run: `python tools/frame.py spec.json --out frame` → TabPFN classification (real question plus backtest) → `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 1`.
