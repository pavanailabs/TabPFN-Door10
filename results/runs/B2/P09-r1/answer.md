# Which products will beat last year's figure for the same fortnight?

**Window:** 25 Nov – 8 Dec 2011 compared with the same 14 days in 2010, measured in units sold.

## Answer

About **830 of 3,802** active products are more likely than not to beat last year. The probabilities add up to about 960 expected.

**Most likely overall.** These are almost all 2011 launches that sold nothing in that fortnight last year, so one sale is enough to beat it:

| StockCode | Product | P(beat last year) | Same fortnight 2010 | Last 28 days |
|---|---|---|---|---|
| 23203 | JUMBO BAG VINTAGE DOILY | 99% | 0 | 4,106 |
| 23382 | BOX OF 6 CHRISTMAS CAKE DECORATIONS | 99% | 0 | 767 |
| 22720 | SET OF 3 CAKE TINS PANTRY DESIGN | 99% | 0 | 489 |
| 23243 | SET OF TEA COFFEE SUGAR TINS PANTRY | 99% | 0 | 327 |
| 23240 | SET OF 4 KNICK KNACK TINS DOILY | 98% | 0 | 522 |
| 23245 | SET OF 3 REGENCY CAKE TINS | 98% | 0 | 703 |
| 23480 | MINI LIGHTS WOODLAND MUSHROOMS | 98% | 0 | 957 |
| 23298 | SPOTTY BUNTING | 98% | 0 | 841 |
| 23173 | REGENCY TEAPOT ROSES | 98% | 0 | 140 |
| 22722 | SET OF 6 SPICE TINS PANTRY DESIGN | 98% | 0 | 506 |

**Established products (at least 50 units in that fortnight last year).** Only 12 of 925 are favoured:

| StockCode | Product | P | 2010 fortnight | Last 28 days |
|---|---|---|---|---|
| 35953 | FOLKART STAR CHRISTMAS DECORATIONS | 73% | 53 | 1,742 |
| 21819 | GLITTER CHRISTMAS STAR | 63% | 103 | 1,236 |
| 22693 | GROW A FLYTRAP OR SUNFLOWER IN TIN | 62% | 97 | 914 |
| 21891 | TRADITIONAL WOODEN SKIPPING ROPE | 59% | 125 | 1,346 |
| 21495 | SKULLS AND CROSSBONES WRAP | 58% | 125 | 1,000 |
| 21497 | FANCY FONTS BIRTHDAY WRAP | 58% | 125 | 900 |
| 16156S | WRAP PINK FAIRY CAKES | 56% | 125 | 400 |
| 22139 | RETROSPOT TEA SET CERAMIC 11 PC | 53% | 127 | 728 |
| 47566 | PARTY BUNTING | 52% | 229 | 894 |
| 72598 | SET/12 TAPER CANDLES | 51% | 53 | 247 |
| 85099F | JUMBO BAG STRAWBERRY | 51% | 287 | 749 |
| 20992 | JAZZ HEARTS PURSE NOTEBOOK | 51% | 57 | 924 |

The full ranked list for every product is in `frame/predictions.csv`.

## Why this is a prediction

The data ends on 24 Nov 2011. The fortnight being asked about starts the next day, so it isn't in the file yet.

## How sure

- **Method:** TabPFN isn't available in this session, so I used a scikit-learn gradient boosting classifier instead.
- **Backtest:** I tested it on the last fortnight we can check (starting 28 Oct 2011).
  - It ranked products well. If you pick one product that did beat last year and one that didn't, it scored the beater higher 90% of the time.
  - Its yes/no calls were right 80% of the time.
  - It was too cautious. It expected about 820 products to beat last year, but 1,398 actually did. So the real count this fortnight may well be above 960, and products in the 40–50% range have a real chance too.
- **Context:** the model only sees sales history (recent pace, last year's figure, customers, countries, price). It doesn't know about promotions or stock-outs.

## Spec and code

`spec.json`:
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": "StockCode",
 "measure": {"agg": "sum", "column": "Quantity"}, "horizon_days": 14, "predict_from": "2011-11-25",
 "target": {"type": "above_last_year"}, "distinct_cols": ["Invoice", "CustomerID", "Country"],
 "mean_cols": ["Price"], "static_cols": ["Description"], "backtest": true}
```
Steps: `python tools/frame.py spec.json --out frame`, then `python fit.py` (HistGradientBoostingClassifier with 300 iterations and learning rate 0.05, Description dropped), then `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 20`, then `python summ.py` to add product names and the new vs established split.
