# PAPER CHAIN KIT 50'S CHRISTMAS (22086): next two weeks vs last year

**Answer: likely yes, about 75%.** This is my estimate from reading the data, not the output of a fitted model.

**Why this is a prediction:** the data ends on 2011-11-24. The window asked about, 2011-11-25 to 2011-12-08, comes after that, so its sales aren't in the file yet.

**What it's compared against:** the same 14 days last year (2010-11-25 to 2010-12-08) sold **2,407 units**. That's about 170 a day, with no order bigger than 91 units.

**Why I think it will beat that:**
- **Last 28 days:** 6,753 units this year, against 6,317 in the same 28 days last year (+7%).
- **Sep 1 to Nov 24:** 12,065 units this year, against 10,322 last year (+17%).
- **Big orders removed:** three large orders (1,020, 688 and 478 units) make up part of this year's recent total. Without them, daily sales over the last 10 days are still about 250–450 units on most days. Sustained, that would clear 2,407 in two weeks.
- **Seasonal drop-off:** last year, the window sold about 38% as much as the 28 days before it. The same ratio applied to this year gives about 2,570 units, still above 2,407.

**How sure:** moderately. The margin depends on how fast sales fall away in early December. Last year they dropped sharply after mid-November. This year's recent figures are partly lifted by a few one-off bulk orders. No model was fitted and there is no backtest; this is judgement only.

**Code (pandas):**
```python
p = d[d.StockCode.astype(str)=='22086'].set_index('InvoiceDate')
p.loc['2010-11-25':'2010-12-08'].Quantity.sum()   # 2407
p.loc['2011-10-28':'2011-11-24'].Quantity.sum()   # 6753
p.loc['2010-10-28':'2010-11-24'].Quantity.sum()   # 6317
```
