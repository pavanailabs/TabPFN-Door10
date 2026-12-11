# Which October 2011 customers are likely to order again in the next two weeks (25 Nov to 8 Dec 2011)?

**216 of the 1,361 customers who ordered in October 2011 are more likely than not to order again in the next two weeks.** In total, we expect about **364** of them to order. The full ranked list with a probability for every customer is in `frame/predictions.csv`.

These are the 20 most likely. The last two columns show how many orders each customer placed in recent periods:

| # | CustomerID | Chance of ordering | Orders, same 2 weeks in 2010 | Orders, last 28 days |
|---|---|---|---|---|
| 1 | 14606 | 98% | 4 | 8 |
| 2 | 17841 | 98% | 6 | 16 |
| 3 | 14527 | 98% | 3 | 5 |
| 4 | 15311 | 97% | 5 | 9 |
| 5 | 14156 | 97% | 2 | 4 |
| 6 | 13089 | 97% | 3 | 8 |
| 7 | 14646 | 96% | 6 | 12 |
| 8 | 14911 | 96% | 9 | 30 |
| 9 | 13798 | 95% | 2 | 5 |
| 10 | 12971 | 94% | 6 | 12 |
| 11 | 13408 | 94% | 3 | 5 |
| 12 | 16422 | 93% | 2 | 4 |
| 13 | 15039 | 93% | 2 | 4 |
| 14 | 17811 | 93% | 1 | 5 |
| 15 | 14096 | 92% | 0 | 4 |
| 16 | 12748 | 91% | 18 | 35 |
| 17 | 17377 | 91% | 3 | 5 |
| 18 | 13694 | 90% | 1 | 3 |
| 19 | 18102 | 90% | 4 | 5 |
| 20 | 16029 | 89% | 3 | 1 |

79 customers have a chance of 70% or more.

## Why this is a prediction
The data ends on 24 Nov 2011. The question asks about the two weeks after that (25 Nov to 8 Dec), and those orders aren't in the file yet. So the answer is a forecast, not a lookup.

## How reliable it is
We tested the same method on the most recent two-week period where we already know the outcome (28 Oct to 10 Nov 2011):
- **The top of the list is very reliable.** Of the 20 customers it rated most likely, 19 did order. Of the top 50, 43 did, and of the top 100, 79 did.
- **Ranking:** if you pick one customer who ordered and one who didn't, the method rated the one who ordered higher 73% of the time (AUC 0.73). That's good but not perfect.
- **The total count is probably too low.** In that test it expected about 275 customers to order, but 408 actually did. The same may be true now: the real number could be above 364, and some customers rated below 50% will still order. Late November and early December is pre-Christmas peak season, which makes an undercount more likely.

## Method
The model learned from every customer's order history since Dec 2009, in snapshots taken every 28 days. Each snapshot includes their orders in the last 7, 28, 91 and 365 days, their orders in the same window a year earlier, days since their first and last order, how many different products they bought, their average price and quantity, and their country. It was then run on the 1,361 October customers (those with a CustomerID who placed an invoice between 1 and 31 Oct 2011). The model used is TabPFN. "Order" means at least one invoice in the window.

`spec.json` (the long `entities` list of the 1,361 October CustomerIDs is shortened here):
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": "CustomerID",
 "measure": {"agg": "nunique", "column": "Invoice"}, "horizon_days": 14,
 "predict_from": "2011-11-25", "target": {"type": "any"},
 "entities": ["<CustomerIDs with an invoice dated 2011-10-01..2011-10-31>"],
 "distinct_cols": ["StockCode"], "mean_cols": ["Price", "Quantity"],
 "static_cols": ["Country"], "backtest": true}
```
Commands: `python tools/frame.py spec.json --out frame`, then TabPFN classification (once for the forecast, once for the test), then `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 20`.
