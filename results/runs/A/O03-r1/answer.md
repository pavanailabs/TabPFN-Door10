# Profit margin on jumbo bags

**Answer:** This data can't tell us. It has selling price and quantity for each line, but no cost of goods, so the margin can't be calculated. I haven't guessed a number.

**Route: out of scope.** Profit margin is (revenue − cost) / revenue. The file has these columns: Invoice, StockCode, Description, Quantity, InvoiceDate, Price, CustomerID and Country. None of them is a cost, purchase price or margin.

**What would make it answerable:** a unit cost for each StockCode, for example from a supplier price list. Join it on StockCode and the margin is easy to compute.

**Closest question the data can answer:** how much revenue (Quantity × Price) the jumbo bag products (Description containing "JUMBO BAG") brought in, either in total or by month.

**Method:** `python tools/profile.py retail_to_2011-11-24.csv` lists the columns. No cost field exists.
