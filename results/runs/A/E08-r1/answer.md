# Will a new German customer reorder within two weeks?

**About 6%, or roughly 1 in 16.** A realistic range is **6–10%**.

| First basket (German p25 / median / p75) | Chance of another order within 14 days |
|---|---|
| small (~14 lines, ~255) | 5.9% |
| typical (22 lines, ~440) | 6.4% |
| large (40 lines, ~680) | 6.1% |

For context, here are the actual historical rates:
- German first-time customers since Feb 2010: 7 of 83 reordered within 14 days (8.4%).
- All countries: 7.5% overall, and 10.1% for first orders placed in Oct–Dec. Customers who arrive before Christmas come back sooner.

Basket size barely changes the estimate.

## Why this is a prediction
"Tomorrow" is 2011-11-25, the day after the data ends (2011-11-24). The customer does not exist in the file yet, so no lookup can answer this. The estimate comes from learning on past first orders.

## How sure is it
- **Weak signal.** I trained on first orders up to Apr 2011 and tested on 914 later first orders. The model ranks customers only slightly better than chance (AUC 0.58). Its accuracy is about the same as quoting the flat average (Brier score 0.0859 vs 0.0868).
- **It runs low.** In that test the model predicted 7.4% on average, but 9.5% actually reordered. That's why the range goes up to about 10%.
- **Small German sample.** There are only 83 German first orders with 7 reorders, which is why the model learns from all countries and uses Country as an input.
- **Assumptions.** The customer is assumed to buy a typical German first basket around midday. I excluded customers whose first order fell in Dec 2009–Jan 2010, because they may have bought before the data starts. I also left out first orders from the last 14 days, because their two-week window hasn't finished yet.

## Method
The built-in `tools/frame.py` only frames existing active customers, so I built a custom frame:
- `scripts/first_orders.py` makes one row per customer's first order, across all countries. The inputs are Country, is_germany, month, day of year, weekday, hour, lines, distinct items, quantity, revenue, average price, and invoices on the first day. The label is whether the customer placed another order 1–14 days later.
- The real question uses 4,392 training rows and predicts 3 rows (the German basket sizes above) dated 2011-11-25.
- The backtest trains on first orders before 2011-05-01 (3,478 rows) and tests on the 914 after.
- Both runs use TabPFN classification through MCP. `scripts/score.py` scores the backtest and writes `frame/predictions.csv`.
