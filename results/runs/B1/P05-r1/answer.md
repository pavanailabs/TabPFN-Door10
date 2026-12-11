# Who is likely to order again between 25 Nov and 8 Dec 2011?

## Answer
**316 customers have a 50% or higher chance of ordering again.** About **906** of the 5,796 known customers are expected to place at least one order in the window.

The surest customers (90–95%) order every week or more:

| CustomerID | chance | orders, last 90 days | orders, last 28 days | orders, same 2 weeks in 2010 | days since last order |
|---|---|---|---|---|---|
| 14911 | 95% | 80 | 30 | 8 | 0 |
| 12748 | 95% | 63 | 35 | 16 | 0 |
| 17841 | 95% | 41 | 16 | 5 | 0 |
| 18102 | 95% | 30 | 5 | 3 | 20 |
| 14646 | 95% | 29 | 12 | 6 | 1 |
| 13089 | 95% | 24 | 8 | 5 | 1 |
| 15311 | 95% | 23 | 9 | 5 | 0 |
| 12971 | 95% | 21 | 12 | 7 | 0 |

The full ranked list is in `frame/predictions.csv`, and the 316 IDs are in `answer.json`.

## Why this is a prediction
The data ends on 24 Nov 2011, and the question asks about orders after that date, up to 8 Dec.

## How sure it is
**Important:** TabPFN was not available in this session. These are **not** TabPFN forecasts. They come from a simple rule I set by eye, based on how many orders each customer placed in the last 90 days. A customer gets a few points more if they ordered in the same two weeks of 2010 or in the last 14 days. No model was trained.

I checked the rule against the same two weeks in 2010 (25 Nov–8 Dec 2010):
- Of the 100 customers it ranked highest, 78 did order.
- It ranks buyers above non-buyers well, but not perfectly (AUC 0.75).
- It expected 832 customers to order, and 753 did. That is about 10% too many, so treat the expected count of ~906 as a slight overestimate.

Customers who buy often are easy to call. The 50–65% group is less certain.

## Method
- One order means one distinct Invoice for a CustomerID. Rows with no CustomerID are left out.
- The chance starts from the number of orders in the last 90 days:

  | orders, last 90 days | 0 | 1 | 2 | 3–4 | 5–8 | 9+ |
  |---|---|---|---|---|---|---|
  | chance | 5% (2% if no order in over a year) | 14% | 25% | 36% | 60% | 90% |

- Add 10 points if they ordered in the same two weeks last year, and 5 points if their last order was within 14 days. The chance is capped at 95%.
- Code: `feats.py` builds the history for each customer, and `score.py` applies the rule, runs the 2010 check and writes `frame/predictions.csv`.
