# Which stations are growing?

## Answer

The system as a whole is flat: 4.21M → 4.19M ride starts year to date (−0.4%). It is up 4.3% over the last 12 weeks. Of 469 established stations, **155 grew in both windows**. These are the largest gains in ride starts:

| Station | YTD 2023 | YTD 2024 | Change | Last 12 wks YoY |
|---|---:|---:|---:|---:|
| Clinton St & Madison St | 22,010 | 27,820 | +5,810 (+26%) | +35% |
| Canal St & Madison St | 16,126 | 21,382 | +5,256 (+33%) | +79% |
| Kingsbury St & Kinzie St | 29,412 | 33,321 | +3,909 (+13%) | +30% |
| DuSable Lake Shore Dr & Monroe St | 37,253 | 41,019 | +3,766 (+10%) | +16% |
| Dusable Harbor | 19,720 | 23,459 | +3,739 (+19%) | +14% |
| DuSable Lake Shore Dr & North Blvd | 34,171 | 37,752 | +3,581 (+10%) | +15% |
| Clinton St & Jackson Blvd | 18,999 | 22,403 | +3,404 (+18%) | +33% |
| Morgan St & Lake St* | 7,034 | 10,361 | +3,327 (+47%) | +48% |
| Dearborn St & Erie St | 20,798 | 24,070 | +3,272 (+16%) | +25% |
| Green St & Randolph St* | 4,857 | 8,116 | +3,259 (+67%) | +25% |

These stations grew fastest in percentage terms: Wilton Ave & Diversey Pkwy* (+140%), Green St & Randolph St* (+67%), Morgan St & Lake St* (+47%), Clinton St & Tilden St (+35%) and Canal St & Madison St (+33%).

Pattern: the strongest growth is around the West Loop / Union Station commuter stations (Clinton and Canal at Madison, Clinton & Jackson) and Fulton Market (Morgan & Lake, Green & Randolph). The lakefront stations are also gaining.

Full list: `growing_stations.csv`.

**Excluded as false growth:**
- **Stations that opened mid-2023.** The UChicago stations (Woodlawn & 58th, Blackstone & 59th, University & 59th) opened in September 2023, so their year-over-year "growth" is just them existing for the full year.
- **Buckingham Fountain.** It ran under the name "Buckingham Fountain (Temp)" in summer 2023, which makes the main name look like it grew 349%.

## Why a lookup

The question says "are growing", not "will grow", and names no future date. The growth that has already happened is in the data, which runs from 2023-01-01 to 2024-10-20. The question is ambiguous because it gives no period. I read it as 2024 year to date compared with the same dates in 2023, with the last 12 weeks year over year as a check that the growth is recent. Comparing the same dates a year apart removes the strong seasonal swing.

## Code

`growth.py`, run on the `started_at` and `start_station_name` columns:

```python
d = pd.read_parquet(...).dropna(subset=['start_station_name'])
def win(a, b): return d[(d.t >= a) & (d.t < b)].groupby('start_station_name').size()
ytd24 = win('2024-01-01', '2024-10-21'); ytd23 = win('2023-01-01', '2023-10-21')
r12_24 = win('2024-07-29', '2024-10-21'); r12_23 = win('2023-07-31', '2023-10-23')  # weekday-aligned
# established = >=1000 trips YTD 2023 and trips in every month Jan-Oct 2023
# growing = YTD change > 0 and last-12-weeks change > 0; ranked by YTD change
```
