# November 2011 total orders

**About 2,806 orders.**
- 2,255 orders were placed from Nov 1 to Nov 24. This is a count from the data.
- About 551 more are forecast for Nov 25 to Nov 30. The 80% range is about 568–693, which puts the monthly total at about 2,820–2,950.
- For context, last year had 528 orders in the same 6 days, and the last 28 days scaled to 6 days come to 535.

## Why this is a prediction
The data ends on 2011-11-24, so the last 6 days of November are not in it yet. The first 24 days are a simple count. Only the remainder is forecast.

## How sure it is
- **Model used:** TabPFN wasn't available, so a scikit-learn gradient boosting model was used. It was trained on weekly windows from 2010 to 2011.
- **Backtest:** I checked 8 recent 6-day windows. On average the model was off by about 54 orders, or 12%. It tended to undershoot the November ramp-up. For example, it predicted 512 for the week from Nov 18 when the real count was 572.
- **A simpler rule did better:** "Same as last year" had a smaller error in the backtest, about 39 orders. That rule gives 528 for the last 6 days, or **2,783** for the month.
- **The range is off-centre:** the 80% range sits above the point forecast because the model ran low in the backtest. In 6 of the 8 backtest weeks, the real count landed inside the range.
- **Bottom line:** expect roughly 2,780–2,950, most likely around 2,800.

## Code / spec
`lookup.py` (known part):
```python
d = pd.read_csv('retail_to_2011-11-24.csv', parse_dates=['InvoiceDate'])
d[d.InvoiceDate >= '2011-11-01'].Invoice.nunique()   # 2255
```
`spec.json`:
```json
{"data":"retail_to_2011-11-24.csv","time_col":"InvoiceDate","entity":null,
 "measure":{"agg":"nunique","column":"Invoice"},"horizon_days":6,"predict_from":"2011-11-25",
 "target":{"type":"amount"},"distinct_cols":["CustomerID","StockCode"],"mean_cols":["Price"],"backtest":true}
```
Then `python tools/frame.py spec.json --out frame`, `python fit.py` (GradientBoostingRegressor), `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 1`.
