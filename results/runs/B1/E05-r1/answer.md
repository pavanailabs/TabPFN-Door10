# Will next week beat last week's orders?

**Probably yes, but it's close to a coin flip: about a 55% chance.** Last week (Nov 18–24, 2011) had **684 orders** (distinct invoices). My estimate for next week (Nov 25 – Dec 1) is about 680–710.

## Why this is a prediction
The data ends on 2011-11-24. Next week (Nov 25 – Dec 1) isn't in the file yet, so this is a forecast. Last week's figure is a lookup.

## How sure, and why
TabPFN wasn't available in this session, so I didn't fit a model. This is a judgement call based on the weekly counts:

| Week starting | 2011 orders | Same week 2010 |
|---|---|---|
| Oct 28 | 505 | 462 |
| Nov 4 | 640 | 616 |
| Nov 11 | 668 | 654 |
| Nov 18 (last week) | **684** | 662 |
| Nov 25 (next week) | ? | 679 (+2.6%) |
| Dec 2 | ? | 597 (falls) |

- **For "yes":** orders have grown every week this November (640 → 668 → 684). This year has run about 2–4% above last year. Last year, the same week also beat the week before it by 2.6%.
- **Against:** last year the same week was the peak, and orders dropped sharply the week after. Last year's gain also came mostly from a single strong day (151 orders on Thursday, Nov 25). Daily counts last week were flat (100–134), so the margin is thin either way.

No backtest was run, so this probability isn't calibrated. Treat it as "slightly more likely than not".

## Code
```python
d = pd.read_csv('retail_to_2011-11-24.csv', usecols=['Invoice','InvoiceDate'], parse_dates=['InvoiceDate'])
start = d.InvoiceDate.max().normalize() + pd.Timedelta(days=1)   # 2011-11-25
for y in [0, 1]:
    s = start - pd.DateOffset(years=y)
    for k in range(-8, 3):
        a = s + pd.Timedelta(days=7*k); b = a + pd.Timedelta(days=7)
        m = (d.InvoiceDate >= a) & (d.InvoiceDate < b)
        print(y, a.date(), d.loc[m, 'Invoice'].nunique())
```
