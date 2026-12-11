# Which products will outsell the same fortnight last year?

**Window:** 25 Nov – 8 Dec 2011, compared with the same 14 days of 2010 (units sold).

## Answer

- **About 1,110 of 3,802 active products** are more likely than not to beat last year's fortnight. Adding up all the probabilities gives about 1,360 expected.
- **629 of those are new lines** that sold almost nothing in that fortnight of 2010. They are near-certain winners just because they are already selling. Top of the list (≥99.4%): 23209 Lunch Bag Vintage Doily, 23240 Knick Knack Tins Doily, 22993 Pantry Jelly Moulds, 22720 Pantry Cake Tins, 23245 Regency Cake Tins, 23202 Jumbo Bag Vintage Leaf, 23206 Lunch Bag Apple, 22138 Baking Set 9 Piece Retrospot, 23480 Mini Lights Woodland Mushrooms, 23254 Children's Cutlery Dolly Girl.
- **Established lines (100+ units last year): 95 of 610 are likely to beat it.** These are the more useful ones:

| StockCode | Product | P(beat last year) | Same fortnight 2010 | Last 28 days |
|---|---|---|---|---|
| 21819 | Glitter Christmas Star | 92% | 103 | 1,236 |
| 22065 | Christmas Pudding Trinket Pot | 89% | 130 | 1,733 |
| 21891 | Traditional Wooden Skipping Rope | 88% | 125 | 1,346 |
| 22579 | Wooden Tree Christmas Scandinavian | 87% | 194 | 2,670 |
| 21108 | Fairy Cake Flannel Assorted | 85% | 142 | 2,245 |
| 22161 | Heart Decoration Rustic Hanging | 84% | 142 | 760 |
| 21975 | Pack of 60 Dinosaur Cake Cases | 84% | 179 | 721 |
| 21818 | Glitter Christmas Heart | 84% | 243 | 1,220 |
| 22578 | Wooden Star Christmas Scandinavian | 83% | 279 | 5,009 |
| 22577 | Wooden Heart Christmas Scandinavian | 82% | 310 | 4,572 |

The full list is in `frame/predictions.csv`.

## Why this is a prediction

The question says "will", and the fortnight it asks about starts the day after the last date in the data (24 Nov 2011).

## How sure

We tested the method on the last fortnight we could check (28 Oct – 10 Nov 2011). It sorted products that beat last year from those that didn't well: AUC 0.91, and 83% of its calls were right. It was a bit cautious: it expected about 1,120 to beat last year and 1,398 actually did. So the real count this time could be higher than ~1,110.

## Spec (`spec.json`)

```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": "StockCode",
 "measure": {"agg": "sum", "column": "Quantity"}, "horizon_days": 14, "predict_from": "2011-11-25",
 "target": {"type": "above_last_year"}, "distinct_cols": ["CustomerID", "Country"], "mean_cols": ["Price"],
 "backtest": true}
```

`python tools/frame.py spec.json --out frame` → TabPFN classification (forecast plus backtest) → `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 20`
