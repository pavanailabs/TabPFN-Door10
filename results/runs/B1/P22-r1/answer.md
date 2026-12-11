# Customer 14911 spend, 25 Nov – 8 Dec 2011

**About £8,000.** A likely range is £4,000 to £13,000.

**Why this is a prediction:** the data ends on 2011-11-24, and the question asks about the 14 days after that.

**How sure:** moderately. I estimated this by reading the data. No model was fitted, because TabPFN was not available in this session, so there are no backtest scores. Customer 14911 (EIRE) is a steady, heavy buyer:
- Last 28 days: £19,258 over 30 invoices, which works out to about £9,600 per two weeks
- Last 6 months: about £7,050 per two weeks on average
- Recent two-week windows go back and forth between about £5,000 and £13,700. The latest one was £13,748.
- The same window last year was only £3,672. But spending in 2011 has been running well above late 2010, so last year is a weak guide.

I weighted recent pace most and pulled it toward the 6-month average, which gives about £8,000.

**Code used** (pandas):
```python
c = d[d.CustomerID==14911].copy(); c['rev'] = c.Quantity*c.Price
c.set_index('InvoiceDate').rev.resample('14D', origin='2011-11-25').sum()
# plus sums for the last 28 days, the last 6 months, and the same window in 2010
```
