# Which October 2011 customers will order again in the next two weeks?

## Answer

Of the **1,361 customers** who ordered in October 2011, **320** are likely (50% or higher) to place an order between **25 Nov and 8 Dec 2011**. I expect about **428** of the 1,361 to order in total.

The most likely customers have each ordered within the last few days and order several times a month:

| CustomerID | Probability | Days since last order | Orders, last 28d | Orders, last 90d | Ordered same 2 weeks last year |
|---|---|---|---|---|---|
| 15311 | 0.87 | 0 | 9 | 23 | yes |
| 17841 | 0.87 | 0 | 16 | 41 | yes |
| 12748 | 0.87 | 0 | 35 | 63 | yes |
| 12971 | 0.87 | 0 | 12 | 21 | yes |
| 14606 | 0.87 | 0 | 8 | 21 | yes |
| 13089 | 0.87 | 1 | 8 | 24 | yes |
| 14646 | 0.87 | 1 | 12 | 29 | yes |
| 14911 | 0.87 | 0 | 30 | 80 | yes |
| 13199 | 0.86 | 2 | 7 | 12 | yes |
| 16168 | 0.85 | 1 | 6 | 11 | yes |

The full ranked list of all 1,361 customers, with their inputs, is in `frame/predictions.csv`. The 320 likely customers are listed in `answer.json` under `value`.

## Why this is a prediction

The data ends on 24 Nov 2011. The two weeks the question asks about (25 Nov – 8 Dec 2011) are not in the file yet.

## How sure it is

- **No model was trained.** TabPFN wasn't available in this session, so I set the probabilities with a simple hand-made rule:
  - It starts from how many orders the customer placed in the last 90 days, which matters most.
  - It goes up if they ordered in the last 14 days or in the same two weeks last year.
  - It goes down if they haven't ordered in over 35 days.
- **I tested it on the same situation one year earlier.** I took the 1,492 customers who ordered in October 2010 and checked who ordered between 25 Nov and 8 Dec 2010:
  - Of the 100 customers the rule ranked highest, 81 did order.
  - It ranks customers well: about 74% of the time, a customer who ordered scores higher than one who didn't.
  - Predicted and actual rates match: customers rated about 78% ordered 77% of the time, and those rated about 39% ordered 33% of the time.
- **Treat the probabilities as approximate, not exact.** I adjusted the rule's levels after looking at that 2010 check, so the check flatters it a little. The ranking holds up better than the exact percentages.
- **Customers in the middle are close to a coin flip.** For customers who ordered only once or twice recently, the probability is between 13% and 35%.

## Code

- `scripts/feat.py` works out the inputs for each customer, applies the rule, runs the 2010 check and writes `frame/predictions.csv`. To run it: `python -I -W ignore scripts/feat.py retail_to_2011-11-24.csv`.
- `scripts/write_answer.py` writes `answer.json`.

The rule, as written in the script:

```python
s = 0.04 + 0.10*min(orders_last_90d, 6) + 0.07*ordered_same_window_last_year + 0.01*min(orders_last_28d, 8)
s += 0.08*(days_since_last_order <= 14) - 0.06*(days_since_last_order > 35)
probability = clip(s, 0.05, 0.92)
```
