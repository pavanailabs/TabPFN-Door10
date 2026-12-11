# Why did orders jump in September 2011?

**The data can't answer this.** The file records *what* was sold: invoices, products, quantities, prices, customer IDs and countries. It has nothing on *why*: no marketing campaigns, promotions, price changes, catalogue launches, wholesaler buying cycles or new accounts won. Any cause I gave would be a guess.

**Closest question the data can answer:** *Where did the extra September 2011 orders come from?* For example, compare September 2011 with August 2011 and September 2010 by country, new vs returning customers, and product. That shows which segments drove the rise, and those clues can point to a cause you could then confirm with the business.

## Route: out of scope
- Cue: "What explains" asks for a cause, not a count or a forecast.
- September 2011 is inside the data range (2009-12-01 to 2011-11-24), so this isn't a prediction either.

## Code
```
python tools/profile.py retail_to_2011-11-24.csv
```
I only profiled the file to confirm which columns it has. Nothing else was run.
