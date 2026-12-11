# Customer 14911: spend 25 Nov – 8 Dec 2011

**Forecast: about £7,700** (TabPFN: £7,677).

Context for this customer:
| | £ |
|---|---|
| Same two weeks last year | 4,618 |
| Last 28 days | 19,258 (≈ 9,629 per two weeks) |
| Last 8 two-week windows | 4,750 · 6,681 · 4,967 · 11,618 · 6,045 · 11,247 · 5,510 · 13,748 |

## Why this is a prediction
The data ends on 2011-11-24. "Next two weeks" means 25 Nov – 8 Dec 2011, which is not in the file yet.

## How sure
- **Backtest:** we only had one past window to check, the two weeks from 28 Oct 2011. The forecast was £7,662 and the actual was £5,510, so it was 39% too high. One window is too few to say how accurate the method is.
- In that window TabPFN still did better than the two simple rules. "Same as last year" was off by £2,404 and "recent pace" by £3,136. TabPFN was off by £2,153.
- This customer's spend jumps around: past fortnights ranged from about £5k to £14k. Treat £7.7k as a central estimate, not a tight number. With only one backtest row, the tool's 80% range collapsed to a single value, so it is not reported here.

## Spec
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": "CustomerID",
 "measure": {"agg": "sum", "expr": "Quantity * Price"}, "horizon_days": 14, "predict_from": "2011-11-25",
 "target": {"type": "amount"}, "entities": [14911], "distinct_cols": ["Invoice", "StockCode"],
 "mean_cols": ["Price"], "static_cols": ["Country"], "backtest": true}
```
Run with: `python tools/frame.py spec.json --out frame`. Then TabPFN regression (main and backtest), then `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 1`.
