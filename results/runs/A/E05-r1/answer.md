# Will next week beat last week's orders?

**Probably not.** Last week (Nov 18–24, 2011) had **684 orders**. The forecast for next week (Nov 25 – Dec 1) is **about 647 orders**, with an 80% range of **570–685**. 684 is at the very top of that range, so the chance of beating last week is only about **10%**.

| | Orders |
|---|---|
| Last week (Nov 18–24) | 684 |
| Week before (Nov 11–17) | 668 |
| Same week last year (Nov 26 – Dec 2, 2010) | 669 |
| Pace of the last 28 days, per week | 624 |
| **Forecast for next week** | **647 (570–685)** |

## Why this is a prediction
The question asks about "next week" (Nov 25 – Dec 1), which starts after the last date in the data (Nov 24, 2011). Last week's number is already in the data, so I looked it up directly (684).

## How sure
- **Backtest:** I tested the method on the last 8 weeks that already have results. Its forecasts were off by about 39 orders a week on average (about 7%). The last one checked (Nov 18–24) came out at 680 vs 684 actual.
- It did better than the two simple rules: "same as last year" was off by about 45, and "recent pace" by about 74.
- The 80% range contained the real number in 6 of those 8 weeks.
- Last week was the busiest week in nearly two years of data. Only 1 earlier week topped 684. Beating it would need yet another record, which is possible in late November but not likely.

## Method
I counted orders as distinct `Invoice` numbers. First I tried a yes/no model ("above 684"), but with only 1 earlier week above 684 it had too little to learn from. So I forecast the weekly order count with TabPFN instead and compared it with 684.

Last week's number:
```python
d = pd.read_csv('retail_to_2011-11-24.csv', parse_dates=['InvoiceDate'])
d[(d.InvoiceDate >= '2011-11-18') & (d.InvoiceDate < '2011-11-25')].Invoice.nunique()  # 684
```

`spec.json`:
```json
{"data": "retail_to_2011-11-24.csv", "time_col": "InvoiceDate", "entity": null,
 "measure": {"agg": "nunique", "column": "Invoice"}, "horizon_days": 7,
 "predict_from": "2011-11-25", "target": {"type": "amount"},
 "distinct_cols": ["CustomerID", "StockCode", "Country"], "backtest": true}
```
