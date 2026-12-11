# Top 10 products for French customers, 25 Nov to 8 Dec 2011 (forecast)

| # | StockCode | Product | Predicted units | 80% range | Same 2 weeks last year | Last 28 days |
|---|---|---|---|---|---|---|
| 1 | 23084 | Rabbit Night Light | 515 | 46 to 2,944 | 0 | 2,080 |
| 2 | 22492 | Mini Paint Set Vintage | 107 | 9 to 614 | 72 | 432 |
| 3 | 21731 | Red Toadstool LED Night Light | 91 | 7 to 524 | 168 | 235 |
| 4 | 84879 | Assorted Colour Bird Ornament | 84 | 7 to 485 | 0 | 224 |
| 5 | 21212 | Pack of 72 Retrospot Cake Cases | 73 | 6 to 419 | 24 | 168 |
| 6 | 22554 | Plasters in Tin Woodland Animals | 69 | 5 to 401 | 48 | 180 |
| 7 | 21086 | Set/6 Red Spotty Paper Cups | 68 | 5 to 392 | 12 | 216 |
| 8 | 21080 | Set/20 Red Retrospot Paper Napkins | 65 | 5 to 374 | 12 | 204 |
| 9 | 21094 | Set/6 Red Spotty Paper Plates | 63 | 5 to 366 | 12 | 180 |
| 10 | 22556 | Plasters in Tin Circus Parade | 61 | 5 to 353 | 48 | 156 |

Rabbit Night Light is the clear #1. Positions 2 to 10 are close together, so treat their order as rough.

## Why this is a prediction
The data ends on 24 Nov 2011, and the question asks what French customers "will" buy in the next two weeks (25 Nov to 8 Dec). None of that period is in the file, so I forecast it with TabPFN.

## How sure it is
- **Backtest:** I re-ran the method from 28 Oct 2011 and compared it with what actually happened in the next two weeks. 6 of its top 10 were in the real top 10.
- **Compared with simple rules:** TabPFN's average error was 7.5 units per product. "Same as last year" missed by 7.9 and "recent pace" (the last 28 days scaled to two weeks) missed by 7.9. TabPFN did best of the three.
- **Ranges:** the 80% ranges are wide because French orders come in large, irregular batches. In the backtest, 80% of actual results fell inside the ranges.
- **Forecasts are lower than recent sales:** the forecasts are below the recent pace (for example, Rabbit Night Light is forecast at 515 against a recent pace of 1,040). The model pulls very large recent numbers back toward the usual level, so the units forecast for the top products may be too low. The ranking is more reliable than the exact numbers.

## Spec used (`spec.json`)
```json
{
  "data": "retail_to_2011-11-24.csv",
  "time_col": "InvoiceDate",
  "entity": "StockCode",
  "measure": {"agg": "sum", "column": "Quantity"},
  "horizon_days": 14,
  "predict_from": "2011-11-25",
  "target": {"type": "amount"},
  "filter": "Country == 'France'",
  "distinct_cols": ["CustomerID", "Invoice"],
  "mean_cols": ["Price"],
  "static_cols": ["Description"],
  "backtest": true
}
```
Commands: `python tools/frame.py spec.json --out frame` → TabPFN regression (forecast plus backtest) → `python tools/answer.py frame frame/preds.json --backtest frame/bt_preds.json --top 10`. The forecast for all 1,510 products is in `frame/predictions.csv`.
