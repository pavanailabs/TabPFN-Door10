# Orders expected next week (25 Nov – 1 Dec 2011)

**About 665 orders** (likely range ~610–720).

## Why this is a prediction
The data ends on 24 Nov 2011. "Next week" (25 Nov – 1 Dec) is not in the file, so it has to be forecast.

## How sure
TabPFN was not available in this session, so this is a judgement forecast from the weekly history, with no model backtest.

| Week starting | Orders |
|---|---|
| 2011-10-28 | 505 |
| 2011-11-04 | 640 |
| 2011-11-11 | 668 |
| 2011-11-18 | 684 |
| **Same week last year (2010-11-26)** | **669** |
| Recent pace (last 28 days ÷ 4) | 624 |

- Orders went up sharply in early November and have held at about 640–685 a week. That is the pre-Christmas peak.
- Last year the peak week came in mid/late November (709). The week after it was slightly lower (669), and orders then fell through December.
- This year is running at about the same level as last year. The forecast is next to last week's figure, allowing for a small drop after the peak.
- Two simple rules give similar figures: "same as last year" = 669 and "recent pace" = 624. The range covers both.

## Code
```python
d = pd.read_csv('retail_to_2011-11-24.csv', usecols=['Invoice','InvoiceDate'], parse_dates=['InvoiceDate'])
end = pd.Timestamp('2011-11-25')
def w(s, e): return d.loc[(d.InvoiceDate>=s)&(d.InvoiceDate<e), 'Invoice'].nunique()
# weekly order counts for the last 12 weeks, and for the same weeks 364 days earlier
```
