# Products likely to sell nothing from 25 Nov to 8 Dec 2011

## Answer

**573 of the 3,150 products** sold in the last three months (27 Aug to 24 Nov 2011) probably won't sell a single unit in the next two weeks (25 Nov to 8 Dec 2011). A product is on this list when the model gives it less than a 50% chance of any sale. The full ranked list is in `answer.json` (`value`). Every product's probability is in `frame/predictions.csv`.

These 15 are the most certain to sell nothing:

| StockCode | Description | Chance of any sale | Units sold, last 28 days | Units sold, same 2 weeks last year | Last sold |
|---|---|---|---|---|---|
| 84201C | HAPPY BIRTHDAY CARD TEDDY/CAKE | 4% | 0 | 0 | 2011-08-28 |
| 22855 | FINE WICKER HEART | 5% | 0 | 279 | 2011-08-30 |
| 84725 | FREESTYLE CANVAS ART PICTURE | 5% | 0 | 1 | 2011-09-22 |
| 90020 | FILIGREE DIAMANTE CHAIN | 6% | 0 | 0 | 2011-08-30 |
| 22480 | RED TEA TOWEL CLASSIC DESIGN | 6% | 0 | 53 | 2011-08-28 |
| 22157 | ANGEL DECORATION WITH LACE PADDED | 6% | 0 | 94 | 2011-08-31 |
| 22760 | TRAY, BREAKFAST IN BED | 6% | 0 | 8 | 2011-09-05 |
| 21179 | NO JUNK MAIL METAL SIGN | 6% | 0 | 48 | 2011-09-12 |
| 22245 | HOOK, 1 HANGER, MAGIC GARDEN | 6% | 0 | 64 | 2011-09-01 |
| 21641 | ASSORTED TUTTI FRUTTI KEYRING BALL | 6% | 0 | 8 | 2011-09-16 |
| 79000 | MOROCCAN TEA GLASS | 7% | 0 | 465 | 2011-09-12 |
| 35597D | PINK/WHITE CHRISTMAS TREE 30CM | 7% | 0 | 0 | 2011-09-01 |
| 21609 | SET 12 LAVENDER BOTANICAL T-LIGHTS | 7% | 0 | 22 | 2011-08-30 |
| 10133 | COLOURING PENCILS BROWN TUBE | 7% | 0 | 40 | 2011-09-07 |
| 84754 | S/15 SILVER GLASS BAUBLES IN BAG | 7% | 0 | 173 | 2011-09-23 |

None of the top 15 has sold anything in the last four weeks. Several sold well in the same two weeks last year, but they have stopped selling this autumn.

## Why this is a prediction

The data ends on 24 Nov 2011. The two weeks asked about (25 Nov to 8 Dec) come after that, so nothing in the file says what happens then. It has to be forecast.

## How sure it is

I tested the same method on the last two-week window we can check (28 Oct to 10 Nov 2011). It forecast from 28 Oct using only earlier data and was compared with what actually sold.
- It told "will sell" apart from "won't sell" well (AUC 0.92, where 1.0 is perfect).
- At the same 50% cut-off it flagged 699 products. **444 of them (64%) really sold nothing.** It caught 74% of the 602 products that went quiet.
- At a stricter cut-off (under 20% chance) it flagged 235 products, and 186 of them (79%) really sold nothing. That cut-off gives **178 products** this time. They are the first 178 rows of the ranked list.

So about two in three flagged products should sell nothing, and the top of the list is more reliable than the bottom. One caution: the coming two weeks are the run-up to Christmas, when more products sell, so a few listed items may pick up orders.

## Spec used (`spec.json`, run with `tools/frame.py`, then TabPFN classification)

```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": "StockCode",
 "measure": {"agg": "sum", "column": "Quantity"}, "horizon_days": 14, "predict_from": "2011-11-25",
 "target": {"type": "any"}, "active_within_days": 91,
 "distinct_cols": ["CustomerID", "Invoice", "Country"], "mean_cols": ["Price"], "backtest": true}
```

`active_within_days: 91` limits the products to those sold in the last three months. The label is whether the product sells at least one unit in the 14-day window. The model learned from 24 earlier windows covering 2010 and 2011.
