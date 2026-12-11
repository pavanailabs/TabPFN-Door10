# How many different customers will order between 25 Nov and 8 Dec 2011?

**About 930 customers** (80% range: roughly 880 to 1,050).

Context:
- Same two weeks last year: 995 customers
- Last two weeks in the data (11 to 24 Nov 2011): 1,183 customers

## Why this is a prediction
The data ends on 24 Nov 2011, and the question asks about the 14 days after that ("will order"). None of those orders are in the file yet.

## How sure it is
- **Backtest:** I checked the forecast against 8 two-week windows already in the data (late Sep to late Nov 2011). On average it was off by about 61 customers, about 7%. It beat the simple rules "same as last year" (off by 74) and "recent pace" (off by 146).
- **Caveat:** in the three most recent windows, where demand rose before Christmas, it under-forecast by 90 to 140 customers each time. The forecast of 930 is lower than the 1,183 customers seen in the last two weeks. The real number is likely closer to the top of the range, or a little above it.
- Only customers with a recorded CustomerID are counted. About 22% of rows have no ID.

## Spec used (`spec.json`, run with `tools/frame.py`, then TabPFN regression)
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": null,
 "measure": {"agg": "nunique", "column": "CustomerID"},
 "horizon_days": 14, "predict_from": "2011-11-25", "target": {"type": "amount"},
 "distinct_cols": ["Invoice", "StockCode", "Country"], "backtest": true}
```
Then: `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 1`
