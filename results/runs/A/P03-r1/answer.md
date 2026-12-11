# WHITE HANGING HEART T-LIGHT HOLDER (85123A): units in the next two weeks

**Answer: about 2,200 units** from 25 Nov to 8 Dec 2011 (TabPFN forecast: 2,187).
Plan for roughly **2,200 to 2,800**. The top of that range is the "same as last year" figure (2,781), which did better than TabPFN in the backtest.

| Input | Units |
|---|---|
| Same two weeks last year | 2,781 |
| Last 28 days | 4,513 (≈ 2,257 per two weeks) |
| **TabPFN forecast** | **2,187** |

## Why this is a prediction
The data ends on 24 Nov 2011. The two weeks asked about (25 Nov to 8 Dec) are not in the file yet, so the number has to be forecast.

## How sure is it
Not very sure.
- **Backtest:** we checked the last two-week window we could (from 28 Oct 2011). TabPFN predicted 1,210 and the actual was 2,316, so it was **48% too low**.
- **Simple rules in the same backtest:** "same as last year" was off by 654 units, which beat TabPFN (off by 1,106). "Recent pace" was off by 1,595.
- This is a top seller heading into the December peak. The model may undershoot here because few products in its training data sell this much.
- The tool's 80% range came out empty (one backtest row isn't enough to calibrate it), so no range is reported. The 2,200 to 2,800 band above is a judgment based on the forecast and the two simple rules. It is not a statistical interval.

## Spec used
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": "StockCode",
 "measure": {"agg": "sum", "column": "Quantity"}, "horizon_days": 14, "predict_from": "2011-11-25",
 "target": {"type": "amount"}, "entities": ["85123A"], "distinct_cols": ["CustomerID", "Invoice"],
 "mean_cols": ["Price"], "backtest": true}
```
Run: `python tools/frame.py spec.json --out frame`, then TabPFN regression (forecast + backtest) through MCP, then `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 1`.
