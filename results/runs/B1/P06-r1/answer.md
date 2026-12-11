# German customers: chance of ordering between 25 Nov and 8 Dec 2011

## Answer

About **29 of the 105** German customers are expected to order in the next two weeks. The full list is in `frame/predictions.csv`.

| Likelihood | Customers | Who they are |
|---|---|---|
| **~75%** | 12 | Ordered in the last 30 days and 4 or more times in the last 90 days: 12569, 12720, 12471, 12474, 12476, 12500, 12621, 12709, 12477, 12619, 12705, 12708 |
| ~50% | 21 | Ordered in the last 30 days, 2–3 orders in 90 days (e.g. 12498, 12518, 12626, 12647, 12662, 13813, 12427, 12472) |
| ~35% | 2 | Last order 31–60 days ago, 2 or more orders in 90 days |
| ~25% | 20 | One recent order (within 60 days) |
| ~15% | 15 | Last order 61–120 days ago |
| ~5% | 22 | Last order 4–12 months ago |
| ~2% | 13 | No order for more than a year |

Top customers and their order history (as of 24 Nov):

| CustomerID | Orders, last 90 days | Days since last order | Orders, all time |
|---|---|---|---|
| 12569 | 14 | 2 | 26 |
| 12720 | 9 | 1 | 28 |
| 12471 | 7 | 1 | 68 |
| 12474 | 6 | 3 | 29 |
| 12476 | 5 | 1 | 18 |

## Why this is a prediction

The data ends on 24 Nov 2011. The next two weeks (25 Nov to 8 Dec) are not in the file yet, so this has to be a forecast.

## How sure it is

- **No model was trained.** TabPFN was not available in this session. The probabilities come from a simple rule I set by hand, based on how recently each customer ordered and how often. I picked the percentages by looking at how German customers behaved in two past windows:
  - the same two weeks last year (from 25 Nov 2010), when 23% ordered
  - the last two weeks we have (11–24 Nov 2011), when 27% ordered
- **Rough check on 11–24 Nov 2011:**
  - The rule expected 26 customers to order, and 28 did.
  - Of the 28 customers it ranked highest, 18 really ordered.
  - Its error score (Brier) was 0.14, against 0.20 for giving everyone the same average chance.

  I used this same window to pick the percentages, so this check is generous. Expect it to do a bit worse on the new window.
- Treat these as tiers (very likely, maybe, unlikely), not exact odds. Most groups have only 10–30 customers.
- Late November to early December is the busy pre-Christmas season. The rule is based on that same season, so the seasonal lift is already included.

## Code

- `scripts/de_look.py` looks at the past windows.
- `scripts/de_predict.py` applies the rule and writes `frame/predictions.csv`.

The rule:

```python
def rule(r):
    rec, f = r.days_since_last_order, r.orders_last_90d
    if rec <= 30:  return 0.75 if f >= 4 else 0.5 if f >= 2 else 0.25
    if rec <= 60:  return 0.35 if f >= 2 else 0.25
    if rec <= 120: return 0.15
    if rec <= 365: return 0.05
    return 0.02
```

Only German rows with a CustomerID are used. An "order" is a distinct invoice.
