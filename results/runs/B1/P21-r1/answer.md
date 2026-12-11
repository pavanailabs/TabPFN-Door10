# Will revenue in the next two weeks beat the same two weeks last year?

**Probably yes, at about 70%.** I expect revenue of about **£680k** for 25 Nov – 8 Dec 2011. The same two weeks in 2010 brought in **£631,549**.

## Why this is a prediction
The data ends on 2011-11-24, so "the next two weeks" (2011-11-25 to 2011-12-08) has not happened yet in the file.

## How sure
TabPFN wasn't available, so this is an analyst's judgement from the data. No model was fitted.

| Fortnight ending | 2011 | Same fortnight 2010 | Change |
|---|---|---|---|
| 24 Nov | 693,868 | 654,648 | **+6%** |
| 10 Nov | 638,752 | 649,537 | −2% |
| 27 Oct | 490,094 | 453,371 | +8% |
| 13 Oct | 530,056 | 564,431 | −6% |
| Year to date | | | **+2.6%** |

- In 2010, revenue in this window fell about 2% from the fortnight before it. If 2011 follows the same pattern from £694k, the window lands near £678k, about 7% above last year.
- The risk is that the year-on-year change swings by ±6–8% from one fortnight to the next. 2011 also looks like it hit its peak a little earlier. Either could wipe out the margin, so this is a lean towards yes, not a sure thing.
- Notes: revenue is Quantity × Price. The file has no returns (minimum Quantity is 1). Each window has 14 days, so each weekday appears twice in both years.

## Code
`scripts/a.py` (run as `python -I scripts/a.py retail_to_2011-11-24.csv`): it sums revenue by day, then compares 14-day windows with the same windows 364 days earlier.
