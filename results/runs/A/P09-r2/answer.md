# Which products will beat their figures from the same fortnight last year?

**Window:** 25 Nov – 8 Dec 2011, compared with the same 14 days in 2010 (units sold).

**About 1,100 of the 3,802 active products** are more likely than not to beat last year. Adding up the probabilities gives about 1,320 expected to do so.

**Most certain (≈99.7%).** These are mostly new 2011 lines that sold almost nothing a year ago:

| StockCode | Product | P(beat) | Same fortnight 2010 | Last 28 days |
|---|---|---|---|---|
| 22993 | SET OF 4 PANTRY JELLY MOULDS | 99.8% | 0 | 1,653 |
| 23206 | LUNCH BAG APPLE DESIGN | 99.8% | 0 | 1,193 |
| 23307 | SET OF 60 PANTRY DESIGN CAKE CASES | 99.8% | 0 | 985 |
| 22720 | SET OF 3 CAKE TINS PANTRY DESIGN | 99.8% | 0 | 489 |
| 23245 | SET OF 3 REGENCY CAKE TINS | 99.7% | 0 | 703 |
| 23209 | LUNCH BAG VINTAGE DOILY | 99.7% | 0 | 1,549 |
| 23199 | JUMBO BAG APPLES | 99.7% | 0 | 1,430 |

**Established products (100+ units last year):** 91 of 610 are likely to beat last year.

| StockCode | Product | P(beat) | Same fortnight 2010 | Last 28 days |
|---|---|---|---|---|
| 22578 | WOODEN STAR CHRISTMAS SCANDINAVIAN | 94% | 279 | 5,009 |
| 22579 | WOODEN TREE CHRISTMAS SCANDINAVIAN | 94% | 194 | 2,670 |
| 22577 | WOODEN HEART CHRISTMAS SCANDINAVIAN | 93% | 310 | 4,572 |
| 21819 | GLITTER CHRISTMAS STAR | 93% | 103 | 1,236 |
| 22065 | CHRISTMAS PUDDING TRINKET POT | 92% | 130 | 1,733 |
| 21891 | TRADITIONAL WOODEN SKIPPING ROPE | 90% | 125 | 1,346 |
| 21818 | GLITTER CHRISTMAS HEART | 87% | 243 | 1,220 |

The full list, with a probability for every product, is in `frame/predictions.csv`.

## Why this is a prediction
The data ends on 24 Nov 2011. The fortnight asked about, 25 Nov – 8 Dec 2011, is not in the file yet, so it has to be forecast.

## How sure
I checked the method on the last fortnight I could test, starting 28 Oct 2011. Without seeing the answers, it ranked the real beaters well: AUC 0.91, and 83% of yes/no calls were right. It was slightly cautious. It expected about 1,130 products to beat last year, and 1,398 actually did. So the true count this time may be a bit above 1,100.

## Spec
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": "StockCode",
 "measure": {"agg": "sum", "column": "Quantity"}, "horizon_days": 14, "predict_from": "2011-11-25",
 "target": {"type": "above_last_year"}, "distinct_cols": ["CustomerID", "Invoice"], "mean_cols": ["Price"],
 "static_cols": ["Description"], "backtest": true}
```
Ran `tools/frame.py`, then TabPFN classification twice (the forecast and the backtest), then `tools/answer.py --top 20`.
