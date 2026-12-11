# What will December 2011 look like?

## Answer

**Expect about 840,000 in revenue for December 2011 (rough range 780k–950k).** That is a small rise on December 2010 (776k) and about half of November.

| | Revenue |
|---|---|
| Dec 2009 (actual) | 797,901 |
| Dec 2010 (actual) | 775,638 |
| **Dec 2011 (forecast)** | **≈ 838,000** |
| Nov 1–24 2011 (actual, for scale) | 1,206,317 |

How December is likely to play out, based on the two past Decembers in the data:
- **It falls sharply after November.** November is the peak month. December revenue is roughly half of it in both past years.
- **Trading stops around 23 December.** Both Dec 2009 and Dec 2010 have no sales after the 23rd, so expect about 20 trading days.
- **The busiest week is the second week of December.** In 2010 the weeks ran 181k, 301k, 209k, then 85k in the last week before the break.
- **Business is up slightly on last year.** Sep 1–Nov 24 revenue is +7% year on year (3.34M vs 3.12M), and Nov 1–24 is +4%. Applied to last December, that gives about 810k–830k, consistent with the forecast.

## Why this is a prediction (and what I assumed)

The data ends on **24 Nov 2011**, and all of December comes after that, so the answer isn't in the file. The question doesn't say which number to forecast, so I chose **total revenue (Quantity × Price) for the whole business**. That makes the route *ambiguous, answered as prediction*.

December starts 6 days after the data ends. Forecasting it directly would count 25–30 Nov as zero sales. So I forecast **25 Nov–31 Dec** (1,083,511) and **25–30 Nov** (245,058), and took the difference: **838,453**.

## How sure is it

- **Backtest:** on 8 recent 37-day windows we could check (Aug–Oct 2011), TabPFN was off by about 10% on average and **always forecast too low**. On the 6-day windows it was also off by about 11%.
- **A simpler rule did better:** "same as last year" beat TabPFN in both backtests (average miss 74k vs 138k on the 37-day windows). For December, "same as last year" is 776k, or about 810k–830k after adding this year's 4–7% growth. TabPFN's 838k is close to that.
- **Caveats:**
  - The training history contains only one Christmas season like this one, so the model has very few examples of the December drop.
  - TabPFN's point forecast for the 37-day window (1.08M) sits *below* its own 80% range (1.16M–1.24M). That is another sign it tends to forecast low.
  - The 780k–950k range is my rough estimate built from the backtest errors. It is not a calibrated interval.

## Spec used

`spec_37.json` (and `spec_6.json`, which is identical except `"horizon_days": 6`):

```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": null,
 "measure": {"agg": "sum", "expr": "Quantity * Price"}, "horizon_days": 37, "predict_from": "2011-11-25",
 "target": {"type": "amount"}, "distinct_cols": ["Invoice", "CustomerID"], "backtest": true}
```

```
python tools/frame.py spec_37.json --out frame
python tools/frame.py spec_6.json  --out frame6
# TabPFN regression: fit + predict for each (main and bt_), 4 runs
python tools/answer.py frame  frame/preds.json  --backtest frame/bt_preds.json  --top 1
python tools/answer.py frame6 frame6/preds.json --backtest frame6/bt_preds.json --top 1
# December = 1,083,511 - 245,058 = 838,453
```
