# How many people visited the website last week?

**Answer: this file can't answer that.** It records purchases (one row per invoice line: Invoice, StockCode, Description, Quantity, InvoiceDate, Price, CustomerID, Country). It has no website visits, sessions or traffic. People who browsed without buying leave no trace in it.

**Route: out of scope.** "Last week" means 2011-11-18 to 2011-11-24, the last week in the data, so the period is covered. The problem is the measure: the file has no column for visits. I haven't guessed a number.

**Closest question the data can answer:** *"How many distinct customers placed an order last week (2011-11-18 to 2011-11-24)?"* That counts buyers, not visitors. About 22% of rows have no CustomerID, so the count would undercount buyers somewhat. To count visitors you would need web analytics data, such as page views or sessions.

**Method:** I ran `python tools/profile.py retail_to_2011-11-24.csv` to list the columns and the date range (2009-12-01 to 2011-11-24). No other code was run.
