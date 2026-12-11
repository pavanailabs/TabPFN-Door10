# Products likely to sell nothing, 25 Nov to 8 Dec 2011

## Answer
**573 of the 3,150 products** sold in the last three months (since 26 Aug 2011) are more likely than not to sell **zero units** in the next two weeks. About 413 of those 573 should really sell nothing.

For a shorter list you can trust more, use the **178 products with P(no sale) of 0.8 or more**. In the backtest, about 4 in 5 of the products flagged at that level really sold nothing.

Top of the list (full list, ranked: `frame/no_sale_list.csv`):

| StockCode | Description | P(no sale) | Last sold | Units, last 28 days | Units, same 2 weeks last year |
|---|---|---|---|---|---|
| 84201C | HAPPY BIRTHDAY CARD TEDDY/CAKE | 0.96 | 2011-08-28 | 0 | 0 |
| 22855 | FINE WICKER HEART | 0.96 | 2011-08-30 | 0 | 279 |
| 84725 | FREESTYLE CANVAS ART PICTURE | 0.95 | 2011-09-22 | 0 | 1 |
| 90020 | FILIGREE DIAMANTE CHAIN | 0.94 | 2011-08-30 | 0 | 0 |
| 22480 | RED TEA TOWEL CLASSIC DESIGN | 0.94 | 2011-08-28 | 0 | 53 |
| 22157 | ANGEL DECORATION WITH LACE PADDED | 0.94 | 2011-08-31 | 0 | 94 |
| 22760 | TRAY, BREAKFAST IN BED | 0.94 | 2011-09-05 | 0 | 8 |
| 21179 | NO JUNK MAIL METAL SIGN | 0.94 | 2011-09-12 | 0 | 48 |
| 22245 | HOOK, 1 HANGER, MAGIC GARDEN | 0.94 | 2011-09-01 | 0 | 64 |
| 21641 | ASSORTED TUTTI FRUTTI KEYRING BALL | 0.94 | 2011-09-16 | 0 | 8 |
| 79000 | MOROCCAN TEA GLASS | 0.94 | 2011-09-12 | 0 | 465 |
| 35597D | PINK/WHITE CHRISTMAS TREE 30CM | 0.93 | 2011-09-01 | 0 | 0 |

Most of the flagged products have not sold since August or September. A few sold well in the same two weeks last year (for example 40016 Chinese dragon paper lanterns, 851 units). If one of those is still stocked, it may be worth checking.

## Why a prediction
The data ends on 2011-11-24. "Next two weeks" means 25 Nov to 8 Dec 2011, which is not in the file yet, so it has to be forecast.

## How sure
I tested the method on a past two-week window we can check: forecasting from 28 Oct 2011 for 28 Oct to 10 Nov, using only data before 28 Oct, and comparing with what really happened.
- It separated sellers from non-sellers well: AUC 0.92, where 1.0 is perfect and 0.5 is guessing. Overall it was right 87% of the time.
- 602 products really sold nothing. At the "more likely than not" cut-off it flagged 699, and 444 of those really sold nothing (64%). It caught 74% of the real zero-sellers.
- With a stricter cut-off of P(no sale) ≥ 0.8, 79% of the flagged products really sold nothing, but it caught fewer of them (31%).

## Method
Each training row is one product at one past date. The features describe the product's sales history before that date. The label says whether it sold anything in the window that followed. TabPFN (classification) is trained on these rows and then scores each of the 3,150 products as of 2011-11-25.

`spec.json`:
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": "StockCode",
 "measure": {"agg": "sum", "column": "Quantity"}, "horizon_days": 14, "predict_from": "2011-11-25",
 "target": {"type": "any"}, "active_within_days": 91,
 "distinct_cols": ["CustomerID", "Invoice", "Country"], "mean_cols": ["Price"], "backtest": true}
```
Commands: `python tools/frame.py spec.json --out frame`, then TabPFN fit and predict (one run for the forecast, one for the backtest), then `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json`, then `python zero.py`. `zero.py` sets the cut-off, scores the no-sale call on the backtest and writes `frame/no_sale_list.csv`.
