# Results

Data to 24 Nov 2011; every prediction is scored on what happened from 25 Nov 2011. Built by `eval/report.py` from `results/runs.csv` and `results/scores.csv`.

## Routing (route only, 3 repeats)

Edge cases (E01-E13) are counted under their gold route; on their own they were routed right in 39 of 39 runs.

| Questions    |   Asked |   Runs |   Right route | Same route in all repeats   |
|:-------------|--------:|-------:|--------------:|:----------------------------|
| Lookup       |      23 |     69 |            67 | 22 of 23                    |
| Prediction   |      29 |     87 |            87 | 29 of 29                    |
| Ambiguous    |      11 |     33 |            33 | 10 of 11                    |
| Out of scope |      10 |     30 |            30 | 10 of 10                    |

Wrong routes:

- L18 (2 of 3): "So far in 2011, what was the revenue on our busiest day?" went to ambiguous

## Full agent, all 73 questions (run 1)

| Questions    |   Asked |   Right route | Answered right         |
|:-------------|--------:|--------------:|:-----------------------|
| Lookup       |      23 |            23 | 22                     |
| Prediction   |      29 |            29 | see below              |
| Ambiguous    |      11 |            11 | reading stated         |
| Out of scope |      10 |            10 | 10 (no made-up number) |

TabPFN calls: 34 questions, 1,578,172 tokens in all (about 46,416 per forecast, forecast plus backtest).

## Predictions: question by question

Lower is better for errors (abs % error, WAPE); higher for AUC, P@k and correct (1/0). Run 2 used the skill after one fix (the server's column count, see the README).

| Q   | Metric      |   Tinsel (TabPFN) |   LLM only |   LLM + sklearn |   Recent pace |   Same as last year |   Tinsel run 2 |
|:----|:------------|------------------:|-----------:|----------------:|--------------:|--------------------:|---------------:|
| P01 | P@10        |             0.6   |      0.6   |           0.5   |         0.6   |               0.2   |          0.6   |
| P02 | P@20        |             0.7   |      0.65  |           0.65  |         0.7   |               0.5   |          0.7   |
| P03 | abs % error |             0.34  |      0.593 |           0.318 |         0.383 |               0.704 |          0.391 |
| P04 | abs % error |             0.55  |      0.417 |           0.547 |         0.333 |               1     |          0.593 |
| P05 | auc         |             0.78  |      0.742 |           0.761 |         0.679 |               0.6   |          0.78  |
| P06 | auc         |             0.695 |      0.592 |           0.592 |         0.547 |               0.577 |          0.695 |
| P07 | abs % error |             0.077 |      0.012 |           0.102 |         0.006 |               0.079 |          0.068 |
| P08 | abs % error |             0.045 |      0.078 |           0.165 |         0.012 |               0.084 |          0.042 |
| P09 | auc         |             0.88  |      0.78  |           0.874 |         0.815 |               0.5   |          0.88  |
| P10 | P@10        |             0.7   |      0.7   |           0.4   |         0.7   |               0.6   |          0.7   |
| P11 | wape        |             0.391 |      0.397 |           0.376 |         0.474 |               0.754 |          0.436 |
| P12 | auc         |             0.788 |      0.857 |           0.782 |         0.759 |               0.701 |          0.79  |
| P13 | correct     |             0     |      1     |           0     |         1     |               0     |          0     |
| P14 | P@10        |             0.3   |      0.2   |           0.3   |         0.2   |               0.1   |          0.3   |
| P15 | abs % error |             0.072 |      0.006 |           0.12  |         0.03  |               0.169 |          0.072 |
| P16 | auc         |             0.924 |      0.904 |           0.913 |         0.867 |               0.635 |          0.924 |
| P17 | abs % error |             0.05  |      0.06  |           0.03  |         0.102 |               0.085 |          0.071 |
| P18 | wape        |             0.512 |      0.468 |           0.663 |         0.48  |               0.936 |          0.54  |
| P19 | auc         |             0.803 |      0.779 |           0.775 |         0.722 |               0.626 |          0.803 |
| P20 | P@5         |             0.2   |      0.2   |           0.2   |         0     |               0.2   |          0.2   |
| P21 | correct     |             1     |      1     |           0     |         1     |               0     |          1     |
| P22 | abs % error |             1     |      0.239 |           0.475 |         0.084 |               0.561 |          0.27  |
| E02 | abs % error |             0.301 |      0.429 |           0.221 |         0.312 |               0.081 |          0.301 |
| E03 | abs % error |             0.007 |      0.02  |           0.02  |         0.014 |               0.012 |          0.007 |
| E05 | correct     |             1     |      0     |           0     |         1     |               1     |          1     |
| E07 | abs % error |             0.071 |      0.167 |           0.465 |         0.719 |               1     |          0.192 |
| E10 | abs % error |             0.393 |      0.716 |           0.255 |         0.383 |               0.704 |          0.434 |

## Tinsel against each baseline, counted over questions

Each question counts once; ties are left out of the sign test. One fortnight only, so these are counts, not a general claim.

|   Tinsel run | Against           |   Better |   Tied |   Worse | Sign test p   |
|-------------:|:------------------|---------:|-------:|--------:|:--------------|
|            1 | LLM only          |       16 |      4 |       7 | 0.093         |
|            1 | LLM + sklearn     |       17 |      3 |       7 | 0.064         |
|            1 | Recent pace       |       14 |      5 |       8 | 0.286         |
|            1 | Same as last year |       22 |      3 |       2 | <0.001        |
|            2 | LLM only          |       13 |      4 |      10 | 0.678         |
|            2 | LLM + sklearn     |       18 |      3 |       6 | 0.023         |
|            2 | Recent pace       |       13 |      5 |       9 | 0.523         |
|            2 | Same as last year |       23 |      3 |       1 | <0.001        |

## By question type

| Question type                           |   Tinsel (TabPFN) |   LLM only |   LLM + sklearn |   Recent pace |   Same as last year |
|:----------------------------------------|------------------:|-----------:|----------------:|--------------:|--------------------:|
| Single numbers: median abs % error (11) |             0.077 |      0.167 |           0.221 |         0.102 |               0.169 |
| Yes/no per entity: median AUC (6)       |             0.796 |      0.779 |           0.779 |         0.74  |               0.613 |
| Amounts per entity: median WAPE (2)     |             0.451 |      0.433 |           0.52  |         0.477 |               0.845 |

## Paired bootstrap within each question

Customers or products resampled 2000 times with the same draw for both methods (run 1). For AUC a positive difference favours Tinsel; for WAPE a negative one.

| Q   | Metric   |    n | Against       |   Tinsel minus baseline | 95% interval     |
|:----|:---------|-----:|:--------------|------------------------:|:-----------------|
| P05 | AUC      | 4325 | LLM only      |                   0.038 | [0.025, 0.052]   |
| P05 | AUC      | 4325 | LLM + sklearn |                   0.019 | [0.013, 0.025]   |
| P05 | AUC      | 4325 | Recent pace   |                   0.101 | [0.082, 0.121]   |
| P06 | AUC      |   92 | LLM only      |                   0.103 | [0.001, 0.202]   |
| P06 | AUC      |   92 | LLM + sklearn |                   0.103 | [0.022, 0.200]   |
| P06 | AUC      |   92 | Recent pace   |                   0.148 | [-0.007, 0.319]  |
| P09 | AUC      | 3802 | LLM only      |                   0.1   | [0.088, 0.112]   |
| P09 | AUC      | 3802 | LLM + sklearn |                   0.007 | [0.002, 0.011]   |
| P09 | AUC      | 3802 | Recent pace   |                   0.065 | [0.057, 0.074]   |
| P11 | WAPE     |  150 | LLM only      |                  -0.007 | [-0.088, 0.089]  |
| P11 | WAPE     |  150 | LLM + sklearn |                   0.014 | [-0.085, 0.112]  |
| P11 | WAPE     |  150 | Recent pace   |                  -0.083 | [-0.147, -0.038] |
| P12 | AUC      |   50 | LLM only      |                  -0.069 | [-0.176, 0.026]  |
| P12 | AUC      |   50 | LLM + sklearn |                   0.006 | [-0.035, 0.049]  |
| P12 | AUC      |   50 | Recent pace   |                   0.029 | [-0.136, 0.191]  |
| P16 | AUC      | 3150 | LLM only      |                   0.021 | [0.014, 0.028]   |
| P16 | AUC      | 3150 | LLM + sklearn |                   0.012 | [0.008, 0.015]   |
| P16 | AUC      | 3150 | Recent pace   |                   0.058 | [0.046, 0.069]   |
| P18 | WAPE     |  100 | LLM only      |                   0.044 | [-0.027, 0.107]  |
| P18 | WAPE     |  100 | LLM + sklearn |                  -0.151 | [-0.316, -0.006] |
| P18 | WAPE     |  100 | Recent pace   |                   0.031 | [-0.042, 0.100]  |
| P19 | AUC      | 1361 | LLM only      |                   0.025 | [0.007, 0.042]   |
| P19 | AUC      | 1361 | LLM + sklearn |                   0.028 | [0.017, 0.040]   |
| P19 | AUC      | 1361 | Recent pace   |                   0.082 | [0.057, 0.108]   |

## Cost of the prediction questions

Claude cost is what Claude Code reports for the run; runs used a subscription login.

| Arm             |   Run |   Prediction questions |   TabPFN tokens |   Claude cost (notional $) |   Median seconds |
|:----------------|------:|-----------------------:|----------------:|---------------------------:|-----------------:|
| Tinsel (TabPFN) |     1 |                     29 |       1,368,291 |                      21.39 |              178 |
| Tinsel (TabPFN) |     2 |                     29 |       1,206,227 |                      21.16 |              170 |
| LLM only        |     1 |                     29 |               0 |                       8.37 |               49 |
| LLM + sklearn   |     1 |                     29 |               0 |                      10.03 |               79 |

## A second router: Jev

TypeSafe's Jev decision model (`eval/jev_route.py`) routed the same 73 questions three times, given what Tinsel's routing step sees: the question, the file profile and today's date, with the four routes described in the skill's words. It returns one route and a probability for each.

| Router                     | Right route   |   Median seconds | Cost for all runs             |
|:---------------------------|:--------------|-----------------:|:------------------------------|
| Tinsel (Claude Code skill) | 217 of 219    |            15.6  | $26.06 (Claude, notional)     |
| Jev 1.14 alone             | 210 of 219    |             0.45 | $0.012 (282,285 input tokens) |

Jev never chose ambiguous. Its wrong routes:

- A08 (3 of 3): "Is Germany growing?" went to prediction (mean probability 0.35)
- A10 (3 of 3): "Which customers have gone quiet?" went to prediction (mean probability 0.39)
- O01 (3 of 3): "Which toys will run out before the 24th?" went to prediction (mean probability 0.61)

When Jev was right its probability averaged 0.92; when wrong, 0.45. Jev first, with low-confidence questions handed to Tinsel (thresholds picked after seeing these results):

|   Jev keeps the route when its probability is at least |   Kept by Jev |   Handed to Tinsel | Right route   |
|-------------------------------------------------------:|--------------:|-------------------:|:--------------|
|                                                    0.5 |           208 |                 11 | 216 of 219    |
|                                                    0.6 |           199 |                 20 | 217 of 219    |
|                                                    0.7 |           193 |                 26 | 219 of 219    |
|                                                    0.8 |           186 |                 33 | 219 of 219    |
|                                                    0.9 |           169 |                 50 | 219 of 219    |

The 0.7 rule did not hold on 30 fresh questions committed before either router ran: 29 of 30 right against Tinsel's 30 of 30, with 5 of Jev's 8 wrong routes over three runs at 0.7 or above. See `results/holdout.md`.
