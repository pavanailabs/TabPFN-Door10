# Will Christmas decorations beat last year?

**Yes for the season as a whole. That part is already settled.** The rest of December probably beats last year too, but that call is much less certain.

Christmas items here means any product with "CHRISTMAS" in its description (177 products). All figures are revenue.

| | 2010 | 2011 |
|---|---|---|
| Season so far (Jul 1 – Nov 24) | £279.5k | **£352.0k (+26%)** |
| Last 28 days (Oct 28 – Nov 24) | £128.1k | **£145.3k (+13%)** |
| Rest of the run (Nov 25 – Dec 24) | £52.5k | forecast **£64.6k** |

- **Whole season:** 2011 is already £72k ahead. Last year's entire Nov 25 – Dec 24 brought in only £52.5k, so 2011 beats last year's full season even if it sells nothing more.
- **The remaining 30 days:** TabPFN forecasts about £64.6k, roughly 23% above last year. That would fit the season's trend so far.

## Why this is a prediction
The data ends on 2011-11-24, and the question asks about sales that haven't happened yet ("going to"). The season-to-date figures are plain lookups.

## How sure
- **Low confidence in the £64.6k figure.** In 8 backtest windows (Sep–Oct 2011), TabPFN came out too high every time, by about £49k on average (47%).
- **A simpler rule did better.** In the backtest, "same as last year" missed by only about £12.7k on average, the best of the three methods. Applied here, it gives £52.5k, which is a tie by definition.
- **The model's 80% range (£38.6k – £50.8k) lies entirely below both its own forecast and last year's figure.** It contradicts the headline number, so don't rely on the forecast alone.
- **Bottom line:** the season beating last year is certain. The remaining weeks lean towards beating last year, because the season is up 26% and recent weeks are up 13%. Treat that as a lean, not a firm call.

## Spec and code
`spec.json`:
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": null,
 "measure": {"agg": "sum", "expr": "Quantity * Price"}, "horizon_days": 30,
 "predict_from": "2011-11-25", "target": {"type": "amount"},
 "filter": "Description.str.contains('CHRISTMAS', na=False)",
 "distinct_cols": ["StockCode", "CustomerID"], "backtest": true}
```
Run: `python tools/frame.py spec.json --out frame` → TabPFN regression (forecast + backtest) → `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 1`

Season-to-date lookup:
```python
x = d[d.Description.str.contains('CHRISTMAS', na=False)]; x['rev'] = x.Quantity * x.Price
s = lambda a, b: x[(x.InvoiceDate >= a) & (x.InvoiceDate < b)].rev.sum()
s('2010-07-01','2010-11-25'), s('2011-07-01','2011-11-25')   # 279,476 vs 351,975
```
