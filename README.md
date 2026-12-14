# Tinsel: a predictive agent that knows when to call TabPFN

Advent of TabPFN-4, door 10 (Best Predictive Agent).

Ask Tinsel a question about a table. It decides whether the answer is
already in the data (a lookup, answered with pandas) or not yet (a
prediction, handed to TabPFN-4 through the TabPFN MCP server), says why,
and answers. Predictions come with an 80% range and a backtest that shows how
well the same method did on the last window it could check.

```
$ ./tinsel ask data/retail_to_2011-11-24.csv "How many units of WHITE HANGING HEART T-LIGHT HOLDER did we sell in October 2011?"
-> lookup: the period is in the data. 1,698 units (pandas code shown)

$ ./tinsel ask data/retail_to_2011-11-24.csv "Which 10 products will sell the most units over the next two weeks?"
-> prediction: the data ends on 24 Nov 2011. Ranked list with 80% ranges,
   backtest scores, and the spec used
```

The same skill, unchanged, also answers questions about 10.9M Chicago
bike-share trips (see [A second table](#a-second-table-chicago-bike-share)).

## How it decides

Tinsel is a Claude Code skill (`.claude/skills/tinsel/SKILL.md`) plus three
small Python tools. Each question runs headless Claude Code in a fresh
folder that holds only the data file, `tools/` and the skill.

1. **Profile** (`tools/profile.py`): columns, types and the date range.
2. **Route**: lookup, prediction, ambiguous (state the reading, then answer)
   or out of scope (say what column is missing). The main cue is whether the
   period asked about comes after the last date in the file. "Today" is the
   day after the data ends.
3. **Lookup**: pandas, with the code shown.
4. **Prediction**: the agent writes a short task spec (what each prediction
   is about, what is counted, the window, regression or classification).
   `tools/frame.py` turns the event log into a training table with one row per
   entity per origin date: features from before each origin, the label from
   the window after it. It checks TabPFN-4's limits, refuses windows already in
   the data (those are lookups), and prints the token estimate. The agent then
   calls the TabPFN MCP server: upload, fit and predict, once for the question
   and once for a backtest that holds out the latest labelled window.
   `tools/answer.py` turns the raw predictions into the answer, with 80%
   ranges from the backtest errors.

The MCP server reports `billing_model_version: "v4"` in every prediction, so
the answers come from TabPFN-4. (Its docs page still says TabPFN-3.5-Plus.)

## Data

[Online Retail II](https://archive.ics.uci.edu/dataset/502/online+retail+ii)
(UCI, CC BY 4.0): every sales line of a UK online gift shop from 1 Dec 2009
to 9 Dec 2011. `src/data.py` downloads it, drops cancellations, returns and
non-product lines (postage, fees, vouchers), and writes the agent's file
`data/retail_to_2011-11-24.csv`. Tinsel sees sales up to 24 Nov 2011 and is
asked about the two weeks that follow, which are in the full data, so every
answer can be checked.

The data has no stock levels, so "which toys will run out?" is out of scope.
Tinsel says so instead of guessing.

## Run it

Needs Claude Code (logged in), [uv](https://docs.astral.sh/uv/), and a Prior
Labs API key from [platform.priorlabs.ai](https://platform.priorlabs.ai).

```
echo "TABPFN_TOKEN=..." > .env
make setup data
./tinsel ask data/retail_to_2011-11-24.csv "your question"
```

## Evaluation

73 questions (`eval/questions.csv`): 20 lookups, 22 predictions, 10 ambiguous,
8 out of scope, and 13 edge cases (a typo-ridden question, a product that does
not exist, a product launched last month, a hypothetical customer, a two-part
question, "yesterday", "next week vs last week"). Tinsel sees data to 24 Nov
2011; `eval/gold.py` computes every answer from the full data, so predictions
are scored on what actually happened from 25 Nov 2011. The full tables are in
[`results/report.md`](results/report.md).

**Routing.** Asked three times each, 217 of 219 runs took the right route. The
two misses are one question, "So far in 2011, what was the revenue on our
busiest day?", which Tinsel twice called ambiguous ("busiest" by orders or by
revenue?). In the full run every question got an acceptable route, 22 of 23
lookups were right, and none of the 10 out-of-scope questions got a made-up
number.

**A second router: Jev.** TypeSafe's [Jev](https://docs.typesafe.ai/) decision
model routed the same questions three times (`eval/jev_route.py`), given what
Tinsel's routing step sees: the question, the file profile and today's date,
with the four routes described in the skill's words. Jev was right in 210 of
219 runs, in 0.45 s per question and $0.012 for all of them, against Tinsel's
217 of 219 at about 16 s per question. Jev never answered "ambiguous", and it
sent three questions to prediction every time: "Is Germany growing?", "Which
customers have gone quiet?" and "Which toys will run out before the 24th?",
which has no stock data behind it. Its probabilities looked like a way to tell
when to trust it: 0.92 on average when right, 0.45 when wrong. On these questions, letting Jev
route when it is at least 70% sure and handing the rest to Tinsel got all 219
runs right. Since that threshold was picked after seeing the results, I wrote
30 fresh questions (`eval/questions_holdout.csv`), committed them with the
rule before running either router, and ran Jev three times and Tinsel once
(`eval/holdout.py`, `results/holdout.md`). Tinsel routed all 30 right; Jev
27 of 30 in its first run and 82 of 90 over three. The rule did not hold: it
got 29 of 30 (85 of 90 over Jev's three runs), because 5 of Jev's 8 wrong
routes came with a probability of 0.7 or more. Those confident errors were
all one kind, the kind the door's stock question is: a future-tense question
about something the file does not record, sent to prediction ("Which products
will customers return next week?", 0.81 to 0.85; "What will our competitors
charge for jumbo bags next month?", 0.68 to 0.74). Jev follows the dates in
the question; deciding whether the file holds the
thing being asked about needs the column check Tinsel does. Tinsel keeps
routing every question itself.

**Predictions.** The 29 prediction questions were also given to the same agent
without TabPFN: **LLM only** (no models, pandas allowed) and **LLM + sklearn**
(same tools and training tables, its own model instead of TabPFN), and to two
rules, **same as last year** and **recent pace** (last 28 days scaled to the
window). Each question counts once:

| Tinsel (TabPFN) against | Better | Tied | Worse |
|---|---|---|---|
| LLM only | 16 | 4 | 7 |
| LLM + sklearn | 17 | 3 | 7 |
| Recent pace | 14 | 5 | 8 |
| Same as last year | 22 | 3 | 2 |

| Question type (count) | Tinsel | LLM only | LLM + sklearn | Recent pace | Same as last year |
|---|---|---|---|---|---|
| Single numbers: median abs % error (11) | **0.077** | 0.167 | 0.221 | 0.102 | 0.169 |
| Yes/no per customer or product: median AUC (6) | **0.796** | 0.779 | 0.779 | 0.740 | 0.613 |

![Predictions by question](results/figures/predictions.png)

Where TabPFN clearly helps is per-entity questions with many rows: "which
customers will order in the next two weeks" (4,325 customers), "which products
will sell more than last year", "which will sell nothing", "which of last
month's customers will come back". On those four, Tinsel's AUC is above all
three other methods, with every paired-bootstrap 95% interval above zero
(+0.007 to +0.10). On small groups (50 and 92 customers) the intervals are
wide. It also did best on a product launched a month earlier (7% error in
run 1, 19% in run 2; LLM only 17%, recent pace 72%).

What did not work:

- **Whole-shop revenue, orders and units.** These come from about 90 weekly
  rows, and TabPFN does not extrapolate a December peak well. Recent pace
  beat Tinsel on all three: revenue for the fortnight (0.6% error against
  7.7%), orders next week (1.2% against 4.5%) and units for the fortnight
  (3.0% against 7.2%); the LLM on its own was within about 1% on revenue and
  units. Tinsel was better on the other whole-shop questions: customers in
  the fortnight (5.0% against 10.2%), orders for November (0.7% against
  1.4%) and units on one day (30% against 31%). Tinsel's answer says when a
  simple rule beat TabPFN in its own backtest.
- **"Will product X beat last year?"** Wrong in both runs (TabPFN gave 36%).
- One forecast was withheld in run 1: the agent saw the server report 22
  columns for a 16-column table and would not trust the result. The server
  counts text columns after encoding them (checked on every run: Country adds
  6, Description 30). The skill now says so; run 2 gave the forecast.

**Run to run.** Tinsel answered the 29 prediction questions a second time.
17 of 29 scores are identical, including four of the six AUCs, to four
decimals (the agent wrote the same spec and TabPFN runs with a fixed seed);
the other two moved by 0.002 and 0.001. Larger differences come from the
agent framing a question differently. Run 2 against LLM only, LLM + sklearn, recent pace, same as last
year: 13/4/10, 18/3/6, 13/5/9, 23/3/1. The baselines were run once, so their
own run-to-run spread is not measured.

**Cost per prediction question** (median): Tinsel 178 s, about 44k TabPFN
tokens (a forecast plus a backtest), $0.70 of Claude usage as reported by
Claude Code; LLM only 49 s, $0.26; LLM + sklearn 80 s, $0.34. Lookups make no
TabPFN calls. All runs on this table, development included, used 3.05M TabPFN tokens
(3.89M with the second table).

All tuning of the tools and the skill used a development cut at 10 Nov 2011,
scored on 11-24 Nov. One exception: the first end-to-end check of a product
question was scored on the evaluation fortnight, and it led to one change
(the 80% ranges moved to log-scale backtest errors).

Changed after seeing results, all recorded in the git history:
seven lookups were reworded from "in 2011" to "so far in 2011" because the
data ends in November and Tinsel rightly called them ambiguous (the original
runs are in `results/runs-superseded.csv`); four scorer fixes that change how
an answer is read, not what it says (a forecast with no value counts as a
miss; a probability's direction is read from the text before any note in
brackets; "2010-11" matches "November"; per-product forecasts given inside the
answer are scored when the agent wrote them to another folder); and the skill
note on the server's column count, between runs 1 and 2. One dataset, one
fortnight: these are counts, not a general claim.

Reproduce the tables without any API key from the saved runs:

```
make setup data gold score report
```

`make jev` reruns the Jev comparison and `make holdout` the fresh questions (both need
`TYPESAFE_API_KEY` in `.env`).
`make route eval eval2 baselines` reruns the agent (needs Claude Code and
`TABPFN_TOKEN`; about 3M TabPFN tokens for everything). Saved runs are in
`results/runs/`, transcripts gzipped, with signed upload URLs and home paths
removed by `eval/scrub.py`.

## A second table: Chicago bike share

To check that nothing in Tinsel was fitted to one shop's sales, I ran it,
unchanged, on a different event log: bike-share trips in Chicago from Divvy,
January 2023 to November 2024 (11.4M trips). `src/data_divvy.py` downloads
the operator's monthly files and writes the agent's file
`data/divvy_to_2024-10-20.csv` (10.9M trips, 1.1 GB); "today" is Monday 21
Oct 2024. The 27 questions (`eval/questions_divvy.csv`: 7 lookups, 13
predictions, 3 ambiguous, 4 out of scope), their gold answers and the scoring
were committed before any agent run. A pilot on an earlier cut (data to 22
Sep) needed no change to the skill or the tools. Full tables:
[`results/report_divvy.md`](results/report_divvy.md).

**Routing and answers.** All 81 routing runs were right, and every question
got the same route in all three repeats. In the full run all 7 lookups were
exact (rides from a station in a month, the members' share, the median ride
length, last week's busiest station), and none of the 4 out-of-scope
questions (bikes docked right now, rain on 15 October, fare revenue, which
riders will cancel their membership) got a made-up number. Jev got 72 of 81:
it called the median ride length out of scope every time (0.85 to 0.90; the
file has start and end times) and sent "How many bikes are docked right
now?" and "Which riders will cancel their membership next month?" to
prediction (0.71 to 0.78 on the second). The 0.7 rule, fixed before this
table existed, got 75 of 81.

**Predictions.** The same arms as before, each question counted once. Tinsel
answered the 13 prediction questions twice; the baselines once.

| Tinsel (TabPFN) against | Run 1: better / tied / worse | Run 2 |
|---|---|---|
| LLM only | 8 / 2 / 3 | 9 / 2 / 2 |
| LLM + sklearn | 6 / 3 / 4 | 6 / 3 / 4 |
| Recent pace | 10 / 3 / 0 | 10 / 3 / 0 |
| Same as last year | 12 / 0 / 1 | 12 / 0 / 1 |

Per-station AUC over the 1,755 stations used in the past year:

| Question | Tinsel, run 1 / 2 | LLM only | LLM + sklearn | Recent pace | Same as last year |
|---|---|---|---|---|---|
| More rides than the same fortnight last year | **0.888** / 0.880 | 0.684 | 0.869 | 0.866 | 0.500 |
| No rides at all next week | **0.935** / 0.934 | 0.752 | 0.933 | 0.928 | 0.817 |
| More casual riders than members next week | **0.887** / 0.879 | 0.870 | 0.874 | 0.800 | 0.643 |
| At least 100 rides next week | 0.9998 / 0.9998 | 0.9996 | 0.9998 | 0.9997 | 0.987 |

Against LLM + sklearn, the closest baseline, Tinsel's leads on the first and
third questions have paired-bootstrap 95% intervals above zero in both runs
(+0.005 to +0.019); on the other two they are level. Against the LLM alone
and the two rules the gaps are larger (+0.20 against the LLM alone on the
first).

Whole-system totals were not a weak spot against the rules this time:
ridership falls through late October, recent pace overshoots, and Tinsel beat
it on every number. The other agents did better on several of them: rides
from 21 Oct to 3 Nov (Tinsel 10.7% error in run 1 and 10.0% in run 2; LLM
only 3.5%; LLM + sklearn 1.7%), the October total (Tinsel 4.3% and 2.8%; LLM only
3.0%; LLM + sklearn 2.8%), rides next week (4.7%; LLM only 1.1%), next week's rides from
Streeter Dr & Grand Ave (8.5% and 6.2%; LLM + sklearn 0.1%), and the
fortnight's rides from Kingsbury St & Kinzie St (7.9% in both runs; LLM +
sklearn 6.9%). LLM + sklearn
got "more rides next week than last week?" wrong; Tinsel and the LLM alone
got it right. One week, one table: these are counts, not a general claim.

Cost of the 13 prediction questions: Tinsel 432k and 361k TabPFN tokens,
median 199 s and 191 s, $9.28 and $8.81 of Claude usage; LLM only 75 s,
$3.63; LLM + sklearn 99 s, $4.19.

Changed after seeing results, all in the git history: two scorer fixes for
the same question, Tinsel's "no rides at all next week". Both runs wrote
`frame/predictions.csv` with `tools/answer.py`, which gives the probability
of at least one ride. Run 1 described a different file of its own, and run 2
described this one rightly but mentioned "none" after a semicolon; the scorer
read both as the probability of no rides and scored 0.065 and 0.066. The
direction now comes from the frame spec when `tools/answer.py` wrote the
file (0.935 and 0.934); no other score changed. The report's bootstrap also
filled stations missing from a run's predictions after flipping them instead
of before, unlike the scorer; that changed no reported number on the first
table. The rule baselines were scored while the scorer was being written,
before any agent run. One run's audit flag ("repo path") is the agent caching
its own copy of the CSV as `/tmp/tinsel_divvy.parquet`; no run read another
run's files. `tools/profile.py` only parses text columns with "date" in the
name, so it listed `started_at` as text; Tinsel parsed it itself, and the
tool was left as it was.

```
make divvy-data divvy-gold divvy-score divvy-report   # about 410 MB of downloads, no API key
```

`make divvy-eval` reruns the agent and both baselines (about 800k TabPFN
tokens) and `make divvy-jev` the Jev comparison.

## Hardware

Prior Labs API (TabPFN MCP server) for TabPFN; Claude Code (Opus 5.5) for the
agent; client machine: MacBook Pro, Apple M5 Pro, 64 GB.

## Licence

Apache-2.0. The data is CC BY 4.0 (Chen, D. (2012). Online Retail II. UCI
Machine Learning Repository).

Bike-share data: Divvy trip data, owned by the City of Chicago and published
by Lyft Bikes and Scooters, LLC under the
[Divvy Data License Agreement](https://divvybikes.com/data-license-agreement).
It is downloaded by `src/data_divvy.py` and not included in this repo, which
holds per-station counts, the agents' answers and their transcripts (with the
few rows they printed while exploring). This project is not affiliated with
or endorsed by Lyft, Divvy or the City of Chicago.
