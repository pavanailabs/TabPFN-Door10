# Top 10 products by units, 25 Nov – 8 Dec 2011 (forecast)

| # | StockCode | Product | Forecast units | 80% range | Same 2 weeks last year | Last 28 days |
|---|---|---|---|---|---|---|
| 1 | 22910 | Paper Chain Kit Vintage Christmas | 2,094 | 625–4,053 | 1,388 | 3,383 |
| 2 | 85123A | White Hanging Heart T-Light Holder | 2,048 | 611–3,965 | 2,781 | 4,513 |
| 3 | 22086 | Paper Chain Kit 50's Christmas | 2,011 | 600–3,892 | 2,354 | 6,753 |
| 4 | 84077 | World War 2 Gliders Asstd Designs | 1,965 | 586–3,803 | 4,101 | 4,080 |
| 5 | 84347 | Rotating Silver Angels T-Light Hldr | 1,916 | 571–3,709 | 1,570 | 2,741 |
| 6 | 22197 | Small Popcorn Holder | 1,902 | 567–3,681 | 1,740 | 12,961 |
| 7 | 85099B | Jumbo Bag Red Retrospot | 1,745 | 521–3,378 | 2,592 | 5,597 |
| 8 | 84879 | Assorted Colour Bird Ornament | 1,701 | 507–3,293 | 1,936 | 5,077 |
| 9 | 23355 | Hot Water Bottle Keep Calm | 1,573 | 469–3,044 | 0 (new) | 2,233 |
| 10 | 21137 | Black Record Cover Frame | 1,544 | 460–2,989 | 1,241 | 1,667 |

The forecasts are close together, so the order within the top 10 is loose. Full list: `frame/predictions.csv`.

## Why this is a prediction
The data ends on 2011-11-24. "Will ship over the next fortnight" means the 14 days from 25 Nov to 8 Dec 2011, which are not in the file yet.

## How sure it is
- **Model:** TabPFN wasn't available in this session. I used a scikit-learn gradient-boosting model (Poisson loss) on the same tables instead.
- **Backtest:** I tested the method on the last four weeks we can check (from 28 Oct 2011). It got 5 of the true top 10 and ranked products well overall (rank correlation 0.89). The 80% ranges caught the actual figure 80% of the time.
- **Simple rule did slightly better:** "Recent pace" means taking the last 28 days and halving them. Its average error per product was 49 units, against the model's 52, so it was a little closer. That rule would score some fast sellers much higher, for example Small Popcorn Holder at about 6,480 and Paper Chain Kit 50's at about 3,380. A few big wholesale orders could reshuffle the list.

## Spec and code
`spec.json`: entity StockCode, measure sum of Quantity, horizon 14 days, predict_from 2011-11-25, target amount, distinct CustomerID/Invoice/Country, mean Price, backtest on.
`python tools/frame.py spec.json --out frame` → `python -I scripts/fit.py poisson` (HistGradientBoostingRegressor, Poisson loss, Description dropped) → `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 10`.
