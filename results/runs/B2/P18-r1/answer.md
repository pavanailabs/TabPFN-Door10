# Next week's expected units for the top 100 products (25 Nov – 1 Dec 2011)

## Answer
Together, the 100 products that sold the most from 28 Oct to 24 Nov are forecast to sell about **55,800 units** next week. If each one simply keeps its last-28-day pace, the total is about **59,200**. Every product's forecast is in `frame/predictions.csv`, with its 80% range, description and recent sales.

| StockCode | Product | Forecast | 80% range | Last 28 days | Recent pace (per week) | Same week last year |
|---|---|---:|---|---:|---:|---:|
| 20971 | PINK BLUE FELT CRAFT TRINKET BOX | 2,856 | 628–4,721 | 1,296 | 324 | 597 |
| 84077 | WORLD WAR 2 GLIDERS ASSTD DESIGNS | 2,772 | 610–4,582 | 4,080 | 1,020 | 3,606 |
| 22492 | MINI PAINT SET VINTAGE | 2,224 | 489–3,676 | 3,282 | 820 | 654 |
| 16169E | WRAP 50'S CHRISTMAS | 1,372 | 301–2,267 | 1,625 | 406 | 0 |
| 85123A | WHITE HANGING HEART T-LIGHT HOLDER | 1,171 | 257–1,936 | 4,513 | 1,128 | 1,639 |
| 22086 | PAPER CHAIN KIT 50'S CHRISTMAS | 1,167 | 256–1,930 | 6,753 | 1,688 | 1,314 |
| 22197 | SMALL POPCORN HOLDER | 1,160 | 255–1,917 | 12,961 | 3,240 | 724 |
| 85099B | JUMBO BAG RED RETROSPOT | 1,136 | 249–1,878 | 5,597 | 1,399 | 1,778 |
| 22910 | PAPER CHAIN KIT VINTAGE CHRISTMAS | 1,123 | 247–1,856 | 3,383 | 846 | 727 |
| 84879 | ASSORTED COLOUR BIRD ORNAMENT | 1,085 | 238–1,794 | 5,077 | 1,269 | 1,155 |
| … | (90 more in `frame/predictions.csv`) | | | | | |

## Why this is a prediction
"Next week" means 25 Nov – 1 Dec 2011. The data ends on 24 Nov 2011, so those sales are not in the file yet and have to be forecast.

## How sure it is
The forecasts are rough.
- **Simple rule did better:** I checked the method on the last week I could test (28 Oct – 3 Nov). The model's forecasts were off by about 340 units per product on average. The simple "recent pace" rule (last 28 days ÷ 4) was off by about 310, so it did slightly better. Treat the recent-pace column as an equally good figure, especially where the two disagree a lot.
- **Two big disagreements:**
  - The model expects far less than recent pace for SMALL POPCORN HOLDER (22197) and RABBIT NIGHT LIGHT (23084). Both had very large recent sales (about 12,900 units each in 28 days).
  - It expects far more than recent pace for 20971 (felt trinket box).

  Big one-off wholesale orders make these products hard to call.
- **Order and ranges:** In the test week, the order of the forecasts matched the true order only weakly (rank correlation 0.31). The 80% ranges contained the actual figure for 80% of products, as intended.
- **Method:** TabPFN was not available in this session. I used a scikit-learn gradient boosting model instead (Poisson loss), trained on the same table.

## Spec and code
- `top100.py` picks the top 100 StockCodes by `Quantity` summed over 2011-10-28 to 2011-11-24, then writes `spec.json`:
  - `entity: StockCode`
  - `measure: sum Quantity`
  - `horizon_days: 7`, `predict_from: 2011-11-25`
  - `target: amount`
  - `entities`: those 100 codes
  - `distinct_cols`: CustomerID, Invoice, Country
  - `mean_cols`: Price
  - `backtest: true`
- Commands run:
  ```
  python top100.py
  python tools/frame.py spec.json --out frame
  python fit_gbm.py      # HistGradientBoostingRegressor(loss='poisson'), writes frame/preds.json and frame/bt_preds.json
  python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 100
  ```
