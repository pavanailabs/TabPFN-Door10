# Which toys will run out before the 24th?

**This file can't answer it.** It records what was sold (invoice, product, quantity, price, date, customer, country) but not how much stock is on hand or due in. "Running out" depends on those numbers, so the data can't show it, either in the past or for the future.

Also, the file has no product-category column. "Toys" could only be guessed from the product descriptions.

## Why this route
- The data runs to **2011-11-24**, so "before the 24th" means 25 Nov to 24 Dec 2011. That is in the future, which would normally make this a prediction.
- But the thing being predicted, stock reaching zero, needs an inventory column. The file has none, so the route is **out of scope**. I made no forecast and gave no numbers.

## The closest question this data can answer
> "Which toy products (matched by description, e.g. containing TOY, DOLL, GAME, PUZZLE...) will sell the most units between 25 Nov and 24 Dec 2011?"

This gives forecast demand for each product. Compare it with your current stock counts to see which toys are likely to sell out. Ask for it and I'll run it as a prediction.

## What was checked
`python tools/profile.py retail_to_2011-11-24.csv`. The columns are Invoice, StockCode, Description, Quantity, InvoiceDate, Price, CustomerID and Country, with dates from 2009-12-01 to 2011-11-24. There is no stock or inventory field.
