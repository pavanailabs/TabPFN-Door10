# Customer 14911: spend from 25 Nov to 8 Dec 2011

**About £5,500.** A rough range is £4,100 to £6,900.

Context for 14911 (EIRE, one of the largest accounts): £4,618 in the same two weeks last year, £19,258 in the last 28 days, and £4,843 in the last 7 days.

## Why this is a prediction
The data ends on 2011-11-24. The question asks about the next two weeks, 2011-11-25 to 2011-12-08, and none of that period is in the file.

## How sure it is
- TabPFN was not available, so this forecast comes from a gradient boosting model (scikit-learn). It was trained on every customer's two-week spend at 4-weekly points since early 2010.
- **Backtest:** for the two weeks starting 28 Oct 2011, the model predicted £4,116. The customer actually spent £5,510, so the forecast was about 25% too low.
- Two simple rules did worse on that same window. "Same as last year" was off by £2,404, and "recent pace" (last 28 days scaled to two weeks, which gives £9,629 now) was off by £3,136.
- The backtest only covers one window for one customer, so the range above is just ±25% around the forecast. It is not a calibrated interval. answer.py's 80% range could not be estimated from a single backtest row, so I left it out.
- A version trained on log spend gave a lower figure (about £2,900). Big accounts like this tend to be under-forecast, so the real figure is more likely above £5,500 than below it.

## Spec and code
`spec.json`:
```json
{"data":"retail_to_2011-11-24.csv","time_col":"InvoiceDate","entity":"CustomerID",
 "measure":{"agg":"sum","expr":"Quantity * Price"},"horizon_days":14,"predict_from":"2011-11-25",
 "target":{"type":"amount"},"entities":[14911],"distinct_cols":["Invoice","StockCode"],
 "mean_cols":["Price"],"static_cols":["Country"],"backtest":true}
```
Commands run: `python tools/frame.py spec.json --out frame`, then `python gbm.py` (HistGradientBoostingRegressor, 400 iterations, learning rate 0.05, Country as a categorical feature), then `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 1`.
