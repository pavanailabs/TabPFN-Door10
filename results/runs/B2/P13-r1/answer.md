# Will PAPER CHAIN KIT 50'S CHRISTMAS (22086) sell more units in the next two weeks than a year ago?

**Probably not, but it is close.** The target to beat is **2,354 units** (2010-11-26 to 2010-12-09, the same weekdays last year).

- The classifier gives a **~7% chance** of beating last year.
- An amount forecast gives a **median of ~1,860 units** (80% range 550 to 3,100).
- Not every signal agrees. In the last 28 days the product sold **6,753 units**, against 6,317 in the same period last year (+7%). Last year, the two weeks after this point sold 38% of the previous 28 days. Applied to this year, that gives about **2,550 units**, just above the target.

## Why this is a prediction
The window asked about is 2011-11-25 to 2011-12-08. The data ends on 2011-11-24, so these sales are not in the file yet.

## How sure
Not very. This was checked on only one earlier window, 28 Oct to 10 Nov 2011:
- The classifier correctly said "not above last year". Actual sales were 2,951 units against 3,095 the year before.
- The amount model **under-forecast** that window badly: 1,648 predicted against 2,951 actual. Its forecast now is probably also too low.

So the 7% is likely too confident. A fairer reading is that "No" is more likely, but there is a real chance of "Yes".

TabPFN was not available in this session, so the forecasts use scikit-learn gradient boosting instead.

## Method
- `spec.json`: StockCode entity, sum of Quantity, horizon 14 days, predict_from 2011-11-25, target `above_last_year`, entities `["22086"]`, backtest true.
- `python tools/frame.py spec.json --out frame` built about 90k training rows (all products, 28-day origins).
- `scripts/gb.py`: a HistGradientBoostingClassifier wrote `frame/preds.json` and `frame/bt_preds.json`. Then I ran `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 1`.
- `scripts/amt.py`: the same frame with an `amount` target, fitted with quantile gradient boosting (10/50/90%) as a cross-check.
