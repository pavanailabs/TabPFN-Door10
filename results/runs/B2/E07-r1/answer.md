# IVORY RETRO KITCHEN WALL CLOCK (23428): next two weeks

**Forecast: about 26 units** from 25 Nov to 8 Dec 2011. The 80% range is roughly **3 to 59 units**.

## Why this is a prediction
The data ends on 2011-11-24. The question asks about the 14 days after that, which are not in the file yet.

## How sure it is
- **This is a new product.** It first sold on 17 Nov 2011, only 8 days before the window. There are 9 orders so far, totalling 27 units: 16 units in the last 7 days, and orders are usually 2 units each. It has no sales from last year to compare against, so the range is wide.
- **Model:** TabPFN was not available in this session, so I used a scikit-learn gradient-boosting model (Poisson loss) instead. It was trained on two-week windows for every product since 2010.
- **Backtest:** I held out the last two-week window that can be checked (from 28 Oct 2011) and scored it across all 3,868 products. This clock did not exist yet, so it could not be checked on its own. The model ranked products well (Spearman correlation 0.88), but it was off by about 51 units per product on average. The 80% ranges contained the true figure 80% of the time.
- **Simple rules:** "Recent pace" (the last 28 days scaled to 14 days) was slightly better on average in the backtest, with an average error of 49 units against the model's 51. For this clock it gives **13.5 units**, but it is too low here: it spreads 8 days of sales over 28. At its real pace so far (27 units in 8 days), it would sell about 47 units in 14 days. "Same as last year" gives 0, because the clock was not sold last year.

## Spec
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": "StockCode",
 "measure": {"agg": "sum", "column": "Quantity"}, "horizon_days": 14, "predict_from": "2011-11-25",
 "target": {"type": "amount"}, "entities": ["23428"], "distinct_cols": ["CustomerID", "Invoice"],
 "mean_cols": ["Price"], "backtest": true}
```
The backtest tables come from the same spec without `entities`, in `frame_all/`. The model is in `gbm_fit.py`: `HistGradientBoostingRegressor(loss="poisson", max_iter=400, learning_rate=0.05)`. To score it: `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 1`.
