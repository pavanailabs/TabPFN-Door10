# Which customers will leave a bad review next month?

**This file can't answer that.** It has no reviews, ratings, complaints or satisfaction scores. It also has no returns or cancellations to use as a stand-in, because every row has a positive quantity.

**Why it's out of scope:** "next month" (2011-11-25 to 2011-12-24) comes after the last date in the data (2011-11-24), so at first this looks like a prediction. But a prediction needs past examples of the outcome to learn from, and the file has none. Any list of "bad reviewers" would be a guess. TabPFN was not called.

Columns available: Invoice, StockCode, Description, Quantity, InvoiceDate, Price, CustomerID, Country (962,377 rows, 2009-12-01 to 2011-11-24).

**Closest question the data can answer:** *Which customers are likely to stop buying from us next month?* That means past customers who place no order between 2011-11-25 and 2011-12-24. Unhappy customers often go quiet, but stopping buying isn't the same as leaving a bad review. If you have review or complaint data with CustomerIDs, it can be joined to this file to predict bad reviews directly.

Profiling command: `python tools/profile.py retail_to_2011-11-24.csv`
