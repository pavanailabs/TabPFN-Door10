# WHITE HANGING HEART T-LIGHT HOLDER (85123A): next two weeks

**Forecast: about 2,600 units** between 25 Nov and 8 Dec 2011. Rough range: 1,700 to 3,800.

**Why this is a prediction:** the data ends on 24 Nov 2011, so the next two weeks aren't in it yet.

**How sure:** This is a judgement made from the data. No model was fitted, because TabPFN wasn't available in this session, so there's no backtest score. These are the figures it's based on:

| Window | Units |
|---|---|
| Last 14 days (11–24 Nov 2011) | 2,197 |
| Last 28 days (28 Oct–24 Nov 2011) | 4,513 (one bulk order of 992 on 3 Nov) |
| Same 14 days last year (25 Nov–8 Dec 2010) | 3,482 |
| The 14 days before that last year (11–24 Nov 2010) | 2,384 |

- **Seasonal lift:** last year, sales in early December were about 1.46 times the late-November level. Applying that to this year's 2,197 gives about 3,200.
- **Recent pace:** the last 28 days, cut to two weeks, give about 2,250. Leaving out the one-off bulk order of 992, it's about 1,760.
- **This year compared with last:** this year is running about 8% below last year (2,197 against 2,384).
- **The forecast:** 2,600 sits between the seasonal-lift figure and the recent-pace figure. The range is wide because single bulk orders of 300 to 1,000 units can move the total a lot.

**Code:**
```python
d = pd.read_csv('retail_to_2011-11-24.csv', parse_dates=['InvoiceDate'])
s = d[d.Description == 'WHITE HANGING HEART T-LIGHT HOLDER'].set_index('InvoiceDate').Quantity
s.resample('W-THU').sum()              # weekly history
s['2010-11-25':'2010-12-08'].sum()     # 3482, same window last year
s['2011-11-11':'2011-11-24'].sum()     # 2197, last 14 days
```
