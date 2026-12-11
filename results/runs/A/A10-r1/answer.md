# Which customers have gone quiet?

**430 of 2,459 regular customers have gone quiet. Together they spent £1.36M with the business in the past.** Here, "quiet" means the customer has not ordered for at least 60 days, and the silence is at least 3 times longer than their usual gap between orders. The dates are as of 2011-11-25, the day after the data ends.

Top 20, ranked by lifetime revenue (£475k combined):

| CustomerID | Order days | Last order | Usual gap (days) | Days silent | Revenue £ |
|---|---|---|---|---|---|
| 16754 | 19 | 2010-12-02 | 11 | 358 | 65,500 |
| 13093 | 43 | 2011-03-09 | 11 | 261 | 54,144 |
| 17850 | 23 | 2010-12-02 | 1.5 | 358 | 51,209 |
| 13902 | 5 | 2010-03-17 | 26.5 | 618 | 34,023 |
| 18251 | 8 | 2011-09-13 | 24 | 73 | 26,279 |
| 13802 | 18 | 2011-07-24 | 21 | 124 | 26,259 |
| 12482 | 5 | 2010-05-12 | 17 | 562 | 21,942 |
| 15523 | 15 | 2011-09-16 | 23 | 70 | 17,259 |
| 13027 | 19 | 2011-08-18 | 27.5 | 99 | 17,239 |
| 15808 | 21 | 2011-02-06 | 21 | 292 | 17,180 |
| 16553 | 16 | 2011-06-29 | 27 | 149 | 16,584 |
| 16180 | 11 | 2011-08-31 | 24.5 | 86 | 16,250 |
| 12980 | 21 | 2011-07-05 | 27.5 | 143 | 16,246 |
| 13564 | 25 | 2010-12-20 | 15 | 340 | 15,880 |
| 15768 | 33 | 2011-08-16 | 7 | 101 | 15,309 |
| 17448 | 13 | 2010-06-28 | 4 | 515 | 14,449 |
| 18087 | 13 | 2011-02-22 | 27 | 276 | 13,909 |
| 13952 | 11 | 2011-05-06 | 44.5 | 203 | 12,823 |
| 14016 | 11 | 2011-07-01 | 47 | 147 | 11,303 |
| 14134 | 11 | 2010-11-22 | 27 | 368 | 11,123 |

**Recently lapsed customers to contact first:** 90 of the 430 went quiet within the last 6 months. These include 18251, 13802, 15523, 13027, 16553, 16180, 12980, 15768 and 14016, and they are the most likely to be won back. Another 147 have not ordered for over a year and are probably lost. The full list is in `quiet_customers.csv`.

## Why this route
The question is ambiguous. "Gone quiet" could mean "will stop ordering", which would be a churn forecast. I read it as "has already stopped ordering", which can be measured from the order history already in the file, so this is a **lookup** and no model was used. The thresholds are a judgement call: 4+ order days, 60+ days silent, and 3× the usual gap. Different thresholds will give a somewhat different list. Rows with no CustomerID (22% of rows) are excluded.

If you need the forecast instead ("which active customers are likely to stop ordering in the next N weeks?"), that would be a prediction task for TabPFN.

## Code
`python quiet.py retail_to_2011-11-24.csv`

```python
df = pd.read_csv(f, parse_dates=["InvoiceDate"]).dropna(subset=["CustomerID"])
df["rev"] = df.Quantity * df.Price
today = pd.Timestamp("2011-11-25")
inv = df.groupby(["CustomerID","Invoice"]).agg(d=("InvoiceDate","min"), rev=("rev","sum")).reset_index()
inv["day"] = inv.d.dt.normalize()
days = inv.drop_duplicates(["CustomerID","day"]).sort_values(["CustomerID","day"])
days["gap"] = days.groupby("CustomerID")["day"].diff().dt.days
g = days.groupby("CustomerID").agg(order_days=("day","count"), last=("day","max"), median_gap=("gap","median"))
g["revenue_total"] = inv.groupby("CustomerID")["rev"].sum()
g["days_silent"] = (today - g["last"]).dt.days
q = g[(g.order_days>=4) & (g.days_silent>=60) & (g.days_silent/g.median_gap>=3)].sort_values("revenue_total", ascending=False)
```
