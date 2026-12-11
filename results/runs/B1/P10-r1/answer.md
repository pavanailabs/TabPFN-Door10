# Top 10 customers by spend, 25 Nov – 8 Dec 2011

| # | CustomerID | Country | Last 14 days | Last 28 days | Last 90 days | Last 12 months | Rough estimate for the window |
|---|---|---|---|---|---|---|---|
| 1 | 18102 | UK | £0 | £15,045 | £117,348 | £247,886 | ~£13.8k |
| 2 | 14646 | Netherlands | £10,945 | £25,225 | £91,627 | £277,920 | ~£12.5k |
| 3 | 17450 | UK | £9,980 | £21,089 | £98,398 | £184,008 | ~£10.2k |
| 4 | 14911 | EIRE | £13,748 | £19,258 | £57,015 | £126,003 | ~£7.8k |
| 5 | 14096 | UK | £12,592 | £20,082 | £39,341 | £39,341 | ~£6.1k |
| 6 | 12415 | Australia | £5,355 | £6,355 | £25,768 | £141,119 | ~£5.8k |
| 7 | 16684 | UK | £0 | £6,994 | £26,175 | £75,129 | ~£5.3k |
| 8 | 17511 | UK | £3,957 | £13,522 | £27,508 | £83,683 | ~£5.0k |
| 9 | 14088 | UK | £10,813 | £14,776 | £22,908 | £48,416 | ~£4.3k |
| 10 | 14156 | EIRE | £5,545 | £5,892 | £31,172 | £116,549 | ~£4.1k |

Next in line: 17389, 15061, 13777, 13694, 12748.

**Why this is a prediction:** the question says "will" and "next two weeks". That window (25 Nov – 8 Dec 2011) starts after the last date in the data (24 Nov 2011).

**How sure:** this is a moderately confident ranking, not a model forecast. TabPFN wasn't available in this session, so nothing was fitted and there is no backtest. I ranked customers with a simple weighted blend of their recent pace (last 28 and 90 days), their 12-month run rate and what they spent in the same two weeks last year. Then I made one judgment call: I put 14156 at #10 ahead of 17389. 14156 buys often and spends about £117k a year, while 17389's recent total comes mostly from one burst.

The top 3 (18102, 14646, 17450) are by far the largest buyers, so they are the safest picks. Places 5–15 are close together, so one large wholesale order could reorder them. The £ estimates are rough. Individual customers' two-week spend swings a lot.

**Method:**
```python
d = pd.read_csv('retail_to_2011-11-24.csv', parse_dates=['InvoiceDate']).dropna(subset=['CustomerID'])
d['rev'] = d.Quantity * d.Price
def w(a, b): return d[(d.InvoiceDate >= a) & (d.InvoiceDate < b)].groupby('CustomerID').rev.sum()
last28 = w('2011-10-28','2011-11-25'); last90 = w('2011-08-27','2011-11-25')
last365 = w('2010-11-25','2011-11-25'); ly_window = w('2010-11-25','2010-12-09')
est = 0.4*last28/2 + 0.3*last90/90*14 + 0.15*last365/365*14 + 0.15*ly_window
```
Estimates for the top 25 customers are in `frame/predictions.csv`.
