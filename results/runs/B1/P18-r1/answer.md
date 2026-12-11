# Next week's expected units: top 100 products of the last 28 days

**Window forecast:** Fri 2011-11-25 to Thu 2011-12-01 (7 days). **Products:** the top 100 StockCodes by units sold from 2011-10-28 to 2011-11-24.

**Expected total: about 55,800 units** across the 100 products. The full per-product list is in `frame/predictions.csv`, and the inputs behind each figure are in `frame/context.csv`.

| # (by last 28d) | StockCode | Product | Last 28 days | Last week | Same week last year | **Expected next week** |
|---|---|---|---|---|---|---|
| 1 | 22197 | Small popcorn holder | 12,961 | 3,233 | 724 | **2,520** |
| 2 | 23084 | Rabbit night light | 12,830 | 2,152 | 0 | **3,228** |
| 3 | 22086 | Paper chain kit 50's Christmas | 6,753 | 1,827 | 1,314 | **1,544** |
| 4 | 85099B | Jumbo bag red retrospot | 5,597 | 819 | 1,778 | **1,534** |
| 5 | 84879 | Assorted colour bird ornament | 5,077 | 1,263 | 1,155 | **973** |
| 6 | 22578 | Wooden star Christmas Scandinavian | 5,009 | 1,600 | 212 | **1,216** |
| 7 | 22577 | Wooden heart Christmas Scandinavian | 4,572 | 1,354 | 198 | **950** |
| 8 | 85123A | White hanging heart T-light holder | 4,513 | 897 | 1,639 | **1,154** |
| 9 | 23203 | Jumbo bag vintage doily | 4,106 | 553 | 0 | **990** |
| 10 | 84077 | WW2 gliders asstd designs | 4,080 | 965 | 3,606 | **1,301** |
| … | | (90 more in `frame/predictions.csv`) | | | | |

One thing to note: **16014 (Small Chinese style scissor)** made the top 100 because of a single bulk order of about 3,000 units four weeks ago. Its normal pace is about 10 a week, so it is forecast at **13**.

## Why this is a prediction
The question asks about "next week", and the data ends on 2011-11-24. Those 7 days are not in the file yet, so the units have to be forecast.

## Method and how sure it is
TabPFN was not available in this session, so I did not fit any model. I used a simple, transparent rule instead:
- **Base:** each product's typical weekly sales over the last 4 weeks, mixing the median and a capped average so that one-off bulk orders don't inflate it.
- **Seasonal adjustment:** a nudge from last year's pattern. The rule compares how much the same week last year moved against the 4 weeks before it. That ratio is capped at 0.6 to 1.5 and only half of it is applied.

**Backtest.** I tested the rule on the three weeks starting 2011-11-04, 11-11 and 11-18, each time picking the top 100 and forecasting from data available before that week:

| Week of | Typical error per product (rule) | Recent pace | Same as last year | Overall % error |
|---|---|---|---|---|
| 2011-11-04 | 273 units | 331 | 488 | 48% |
| 2011-11-11 | 209 units | 238 | 441 | 35% |
| 2011-11-18 | 215 units | 234 | 380 | 45% |

- The rule beat both simple alternatives ("recent pace" and "same as last year") in all three weeks.
- Per product, it's rough. Weekly sales for this wholesaler swing a lot because of large one-off orders, so a single product's figure is often off by 35–50%.
- The ranking is only moderately reliable (rank correlation about 0.6).
- **Treat each number as roughly ±50%.** The 100-product total is steadier, but it missed by 11% to 27% in the backtest, sometimes high and sometimes low.
- No formal 80% ranges are available, because those come from TabPFN.

## Code
The rule is in `frame_rule.py`, run as `python -I frame_rule.py retail_to_2011-11-24.csv`. Core of it:

```python
wk   = last 4 weekly unit totals per product
base = 0.5*median(wk) + 0.5*min(mean(wk), 2*median(wk)+1)
ratio = clip((LY_same_week+5) / (LY_prior_28d/4+5), 0.6, 1.5)
expected = base * (1 + 0.5*(ratio-1))
```
