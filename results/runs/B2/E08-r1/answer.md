# Will a new German customer reorder within two weeks?

**About 10%, so roughly 1 in 10** (plausible range 5–13%). Most new German customers don't come back that fast.

- Past German first-time customers: **6 of 73 (8%)** ordered again within 14 days (80% range 5–13%).
- All countries: 7.7% overall, rising to **10.6% for first orders in Oct–Nov**, the pre-Christmas season this order falls in.
- A small model (country, season, trend; logistic regression) gives **12%** for a German first order on 2011-11-25.

## Why this is a prediction
The data ends on 2011-11-24. The order "tomorrow" (2011-11-25) and the customer are hypothetical, so the answer is an estimate based on how similar customers behaved before. It is not a count from the file.

## How sure
- The estimate rests on only 73 German new customers, so it is rough. The year-to-year swing is large (0 of 40 in 2010, 6 of 33 in 2011).
- Backtest (trained on first orders before Aug 2011, tested on Aug–Nov 2011): the model expected 12% and the actual rate was 9.6%. It barely beat a flat base rate (Brier 0.0867 vs 0.0873). For German customers it expected 1.8 reorders and saw 1 of 15. So it slightly overestimates, which is why I'd quote ~10% rather than 12%.
- No details of the order itself (size, products) are known, so the estimate can't be tailored to them.

## Method
TabPFN wasn't available and `frame.py` frames existing entities, not a hypothetical new one, so I built the table directly:
- Rows: each customer's first-ever order (with a CustomerID), from 2010-03-01 on (skipping the first 3 months, when customers may not have been truly new), up to 2011-11-10 (so the full 14 days can be observed).
- Country: the country of the first order.
- Label: an order on a later day, within days 1–14.
- Code: `work/base.py` (base rates, Wilson 80% intervals) and `work/model.py` (logistic regression with features is_Germany, is_UK, time trend, Q4 flag, plus the backtest).
