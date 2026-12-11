# A new German customer ordering again within two weeks

**About 5%, or roughly 1 in 20.** TabPFN gives 4.9%. Here is what actually happened with past first-time customers:

| Group | First-time customers | Ordered again within 14 days |
|---|---|---|
| Germany, all of 2010-11 | 92 | 7 (7.6%) |
| Germany, first order in Oct-Nov | 13 | 1 (7.7%) |
| All countries | 4,768 | 6.5% |
| All countries, first order in Oct-Nov | 1,008 | 9.0% |

A realistic range is **about 4% to 9%**. Whichever way you slice the history, most new customers do not come back within two weeks.

## Why this is a prediction
"Tomorrow" means 2011-11-25, the day after the data ends. The customer is hypothetical, so the outcome isn't in the file yet. I built a table with one row per past first-time customer: country, month, weekday and day of year of the first order. The label says whether that customer placed another order within the next 14 days. TabPFN learned from that table and then scored the row "Germany, Fri 2011-11-25".

## How sure
- **Weak signal.** I trained the model on first orders before August 2011 and tested it on the 602 new customers from Aug-Nov 2011. Its average forecast was 7.6%, and 7.8% actually reordered, so the overall level was right. It was only slightly better than chance at telling which customers would return, and only marginally better than using the plain historical rate.
- **Small German sample.** Only 92 German first-time customers have a full two weeks of follow-up, with 7 repeats. That small sample is why the German-only rate (7.6%) and the model (4.9%) differ.
- The model knows nothing about the order itself, such as its size or what was bought, because that order hasn't happened yet.
- Same-day extra invoices don't count as ordering again. Customers whose first order fell in December 2009 are left out, because the data starts then and they may not have been new.

## Method
- Frame: `first_orders.py`. It uses rows that have a CustomerID and follows each customer for 14 days after their first order. That gives 4,768 training rows with 4 features: country, month, dow, doy.
- TabPFN classification, run twice: once for the real question (1 test row) and once for the backtest (4,166 training rows, 602 test rows).
- Files: `frame/x_train.csv`, `frame/y_train.csv`, `frame/x_test.csv`, `frame/bt_*`, `frame/preds.json`, `frame/bt_preds.json`
