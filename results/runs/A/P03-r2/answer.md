# WHITE HANGING HEART T-LIGHT HOLDER (85123A): units in the next two weeks

**Forecast: about 2,270 units** from 25 Nov to 8 Dec 2011, with an 80% range of **about 750 to 3,950**.

| Context | Units |
|---|---|
| TabPFN forecast | **2,270** |
| Same two weeks last year (25 Nov–8 Dec 2010) | 2,781 |
| Last 28 days, scaled to 14 days ("recent pace") | 2,257 |

## Why this is a prediction
The data ends on 24 Nov 2011, so "next two weeks" means 25 Nov to 8 Dec 2011. None of that window is in the file.

## How sure
- **Overall:** I tested the method on the most recent two weeks I could check (28 Oct–10 Nov 2011), across all 3,868 active products. It was the most accurate of the three methods on average: it was off by 44 units per product, compared with 49 for "recent pace" and 88 for "same as last year". 15 of its predicted top 20 products were in the actual top 20. The 80% range held the true figure for 80% of products.
- **For this product specifically:** in that same test the forecast was too low. It predicted 1,186 units, and the actual was 2,316. "Same as last year" predicted 2,970 and was closer for this one item. This is a seasonal best-seller going into the Christmas peak, so **the risk leans towards the high side.** If you're planning stock, 2,270–2,800 is a sensible working band.
- The range is wide because single products swing a lot from one fortnight to the next. For example, this item sold 418 units in late Dec 2010 and 4,439 in early Jan 2011.

## Spec used (`spec.json`)
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": "StockCode",
 "measure": {"agg": "sum", "column": "Quantity"}, "horizon_days": 14, "predict_from": "2011-11-25",
 "target": {"type": "amount"}, "entities": ["85123A"],
 "distinct_cols": ["CustomerID", "Invoice", "Country"], "mean_cols": ["Price"],
 "backtest": true}
```
`python tools/frame.py spec.json --out frame`, then TabPFN regression (90,229 training rows). With only this one product, the backtest gave a single error and so a meaningless range (`frame/answer.json` shows low = high = 4,434). I re-ran the backtest on all products (`spec_all.json` → `frame_all/`, same training table), and `range_check.py` computes the range and the scores above.
