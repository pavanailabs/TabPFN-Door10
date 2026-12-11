# Products likely to sell nothing from 25 Nov to 8 Dec 2011

## Answer
In the last three months, **3,150 products** sold at least once. Of these, **528 are more likely than not to sell nothing** in the next two weeks (25 Nov to 8 Dec 2011). For **140** of them, the chance of selling anything is below 20%. We expect about 370 of the 528 to actually sell zero.

The full ranked list is in `frame/predicted_zero.csv`. Every product's probability is in `frame/predictions.csv`. These are the 10 least likely to sell:

| StockCode | Description | P(sells any) | Days since last sale | Units last 28d | Units last 91d | Same 2 weeks last year |
|---|---|---|---|---|---|---|
| 21179 | NO JUNK MAIL METAL SIGN | 0.05 | 74 | 0 | 297 | 48 |
| 16162L | THE KING GIFT BAG | 0.05 | 73 | 0 | 10 | 0 |
| 79000 | MOROCCAN TEA GLASS | 0.05 | 74 | 0 | 48 | 465 |
| 85032D | YULETIDE IMAGES GIFT WRAP SET | 0.05 | 50 | 0 | 340 | 46 |
| 10133 | COLOURING PENCILS BROWN TUBE | 0.05 | 79 | 0 | 258 | 40 |
| 84725 | FREESTYLE CANVAS ART PICTURE | 0.06 | 64 | 0 | 29 | 1 |
| 22855 | FINE WICKER HEART | 0.06 | 87 | 0 | 26 | 279 |
| 40016 | CHINESE DRAGON PAPER LANTERNS | 0.06 | 65 | 0 | 938 | 851 |
| 20773 | BLUE PAISLEY NOTEBOOK | 0.07 | 74 | 0 | 2 | 20 |
| 85230E | STRAWBRY SCENTED VOTIVE CANDLE | 0.07 | 75 | 0 | 96 | 0 |

The products at the top of the list have one thing in common: none of them has sold in the last 7 to 12 weeks.

## Why this is a prediction
The data ends on 24 Nov 2011. The question asks about the two weeks after that, which are not in the file yet.

## How sure it is
I tested the same method on the last four weeks the data covers. The model was trained only on sales before 28 Oct 2011, then I checked its predictions for 28 Oct to 10 Nov against what actually happened:
- It flagged 613 products as "won't sell". **402 (66%) really sold nothing.** That caught 402 of the 602 products that went to zero.
- For the products it was most confident about (under 20% chance of selling), **81% really sold nothing**.
- It ranks products well overall (AUC 0.92).

Expect roughly 1 in 3 products on the full list to sell something after all. If you need a list you can act on without checking each item, use the 140 products below 20%.

TabPFN was not available, so I used a scikit-learn gradient boosting classifier instead.

## Method
Spec (`spec.json`, run with `python tools/frame.py spec.json --out frame`):
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": "StockCode",
 "measure": {"agg": "sum", "column": "Quantity"}, "horizon_days": 14, "predict_from": "2011-11-25",
 "target": {"type": "any"}, "active_within_days": 91, "distinct_cols": ["CustomerID", "Invoice"],
 "mean_cols": ["Price"], "static_cols": ["Description"], "backtest": true}
```
Model: `scripts/model.py` (HistGradientBoostingClassifier on the framed features, without Description). Selection and backtest: `scripts/zero.py`. Summary: `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json`.
