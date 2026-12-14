"""Build results/report_divvy.md from the saved bike-share runs. No API calls.

Run eval/score_divvy.py first. Needs data/divvy_to_2024-10-20.csv (src/data_divvy.py)
to map station ids to names.
"""
import csv
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import binomtest

sys.path.insert(0, str(Path(__file__).parent))
import report as R  # noqa: E402
import score as S  # noqa: E402
import score_divvy as D  # noqa: E402

RES = R.RES
md, NAMES, ARMS = R.md, R.NAMES, R.ARMS
THRESHOLD = 0.7


def main():
    D.install()
    qs = {q["id"]: q for q in csv.DictReader(open(S.EVAL / "questions_divvy.csv"))}
    gold = json.load(open(S.EVAL / "gold_divvy.json"))
    runs = pd.read_csv(RES / "divvy_runs.csv", dtype=str)
    sc = pd.read_csv(RES / "divvy_scores.csv", dtype={"repeat": str})
    out = ["# Results: second table (Chicago bike share)", "",
           "Divvy trips to 20 Oct 2024; every prediction is scored on what happened from 21 Oct 2024. "
           "Built by `eval/report_divvy.py` from `results/divvy_runs.csv` and `results/divvy_scores.csv`. "
           "Skill and tools as for the first table: nothing changed after the pilot on the earlier cut.", ""]

    kinds = {"lookup": "Lookup", "prediction": "Prediction", "ambiguous": "Ambiguous", "out_of_scope": "Out of scope"}
    ro = runs[runs.route_only == "True"].copy()
    ro["ok"] = ro.route_ok == "True"
    a = runs[(runs.route_only == "False") & (runs.arm == "A") & (runs.repeat == "1")]
    sa = sc[(sc.arm == "A") & (sc.repeat == "1")].set_index("id")
    rows = []
    for k, name in kinds.items():
        x, y = ro[ro.kind == k], a[a.kind == k]
        row = {"Questions": name, "Asked": y.id.nunique(),
               "Routing, 3 repeats": f"{int(x.ok.sum())} of {len(x)}",
               "Same route in all repeats": f"{x.groupby('id').route.nunique().eq(1).sum()} of {x.id.nunique()}",
               "Full agent: right route": int((y.route_ok == "True").sum())}
        s = sa.reindex(y.id)
        if k == "lookup":
            row["Answered right"] = int((s.score == 1).sum())
        elif k == "out_of_scope":
            row["Answered right"] = f"{int((s.score == 1).sum())} (no made-up number)"
        else:
            row["Answered right"] = "see below" if k == "prediction" else "reading stated"
        rows.append(row)
    tok = pd.to_numeric(a.tabpfn_tokens, errors="coerce").fillna(0)
    out += ["## Routing and the full agent", "", md(pd.DataFrame(rows)), "",
            f"TabPFN calls: {int((tok > 0).sum())} questions, {int(tok.sum()):,} tokens in all. "
            f"Full agent: {pd.to_numeric(a.seconds).sum() / 3600:.1f} hours, "
            f"${pd.to_numeric(a.claude_cost_usd).sum():.2f} notional Claude cost.", ""]

    # Jev on the same questions
    j = pd.read_csv(RES / "divvy_jev.csv", dtype={"repeat": str})
    j["ok"] = j.route_ok.astype(str) == "True"
    j["p"] = j.apply(lambda r: r["p_" + r.route], axis=1)
    m = j.merge(ro[["id", "repeat", "ok"]], on=["id", "repeat"], suffixes=("_jev", "_tinsel"))
    assert len(m) == len(j) == len(ro), (len(m), len(j), len(ro))
    rule = m.ok_jev.where(m.p >= THRESHOLD, m.ok_tinsel)
    wrong = j[~j.ok].groupby("id").agg(n=("route", "size"), route=("route", "first"),
                                       lo=("p", "min"), hi=("p", "max"))
    out += ["## Against Jev", "",
            f"Jev 1.14 (`eval/jev_route.py`, same inputs as for the first table): {int(m.ok_jev.sum())} of {len(m)} "
            f"against Tinsel's {int(m.ok_tinsel.sum())} of {len(m)}. The rule from the fresh questions "
            f"(Jev at {THRESHOLD} or above, else Tinsel), fixed before this table existed: "
            f"{int(rule.sum())} of {len(m)}, with {int((m.p < THRESHOLD).sum())} runs handed to Tinsel. "
            f"Jev's input tokens: {int(j.input_tokens.sum()):,} (${j.input_tokens.sum() * 0.042 / 1e6:.4f}). "
            "Jev's wrong routes:", ""]
    out += [f"- {i} ({w.n} of 3): \"{qs[i]['question']}\" went to {w.route} (probability {w.lo:.2f} to {w.hi:.2f})"
            for i, w in wrong.iterrows()] + [""]

    # predictions
    pq = [i for i in qs if qs[i]["gold_route"] == "prediction" and i in gold]
    piv = {arm: sc[(sc.arm == arm) & (sc.repeat == "1")].set_index("id").score for arm in ARMS}
    run2 = sc[(sc.arm == "A") & (sc.repeat == "2")].set_index("id").score
    met = sc.drop_duplicates("id").set_index("id").metric
    rows = []
    for i in pq:
        r = {"Q": i, "Question": qs[i]["question"],
             "Metric": met[i].replace("abs_pct_error", "abs % error").replace("precision_at_", "P@")}
        for arm in ARMS:
            v = piv[arm].get(i)
            r[NAMES[arm]] = "" if v is None or pd.isna(v) else round(float(v), 4 if met[i] == "auc" else 3)
        if len(run2):
            v = run2.get(i)
            r["Tinsel run 2"] = "" if v is None or pd.isna(v) else round(float(v), 4 if met[i] == "auc" else 3)
        rows.append(r)
    out += ["## Predictions: question by question", "",
            "Run 1 for every arm; Tinsel's prediction questions were run a second time with nothing changed.", "",
            "Lower is better for abs % error; higher for AUC, P@k and correct (1/0).", "",
            md(pd.DataFrame(rows)), ""]

    rows = []
    for rep, ours in [("1", piv["A"]), ("2", run2)]:
        if not len(ours):
            continue
        for arm in ARMS[1:]:
            w = t = l = 0
            for i in pq:
                c = R.better(met[i], ours.get(i), piv[arm].get(i))
                w, t, l = w + (c == 1), t + (c == 0), l + (c == -1)
            p = binomtest(w, w + l).pvalue if w + l else np.nan
            rows.append({"Tinsel run": rep, "Against": NAMES[arm], "Better": w, "Tied": t, "Worse": l,
                         "Sign test p": "<0.001" if p < 0.001 else round(p, 3)})
    out += ["## Tinsel against each baseline, counted over questions", "",
            "Each question counts once; ties (equal scores) are left out of the sign test.", "",
            md(pd.DataFrame(rows)), ""]

    rng = np.random.default_rng(0)
    rows = []
    for i in pq:
        g = gold[i]
        if g["type"] != "auc":
            continue
        checks = [(arm, 1, piv[arm][i]) for arm in ARMS] + ([("A", 2, run2[i])] if i in run2 else [])
        for arm, rep, want in checks:   # the bootstrap must see the same predictions as the scorer
            t, x = R.entity_scores(i, g, arm, rep, runs)
            assert abs(R.metric(g, t, x) - want) < 1e-3, (i, arm, rep, R.metric(g, t, x), want)
        pairs = [(1, arm) for arm in ARMS[1:]] + ([(2, "B2"), (2, "C:recent_pace")] if i in run2 else [])
        for rep, arm in pairs:
            d, lo, hi = R.bootstrap(i, g, ("A", rep), (arm, 1), runs, rng)
            rows.append({"Q": i, "Tinsel run": rep, "Against": NAMES[arm], "Tinsel minus baseline": round(d, 4),
                         "95% interval": f"[{lo:.4f}, {hi:.4f}]"})
    out += ["## Paired bootstrap within each AUC question", "",
            f"All 1,755 stations with a ride start in the 365 days before 21 Oct, resampled {R.B} times with the same draw "
            "for both methods. "
            "A positive difference favours Tinsel.", "", md(pd.DataFrame(rows)), ""]

    rows = []
    rr = runs[(runs.route_only == "False") & (runs.kind == "prediction")]
    for arm, rep in [("A", "1"), ("A", "2"), ("B1", "1"), ("B2", "1")]:
        y = rr[(rr.arm == arm) & (rr.repeat == rep)]
        if not len(y):
            continue
        rows.append({"Arm": NAMES[arm], "Run": rep, "Prediction questions": len(y),
                     "TabPFN tokens": f"{int(pd.to_numeric(y.tabpfn_tokens, errors='coerce').fillna(0).sum()):,}",
                     "Claude cost (notional $)": round(pd.to_numeric(y.claude_cost_usd).sum(), 2),
                     "Median seconds": int(pd.to_numeric(y.seconds).median())})
    out += ["## Cost of the prediction questions", "", md(pd.DataFrame(rows)), ""]

    (RES / "report_divvy.md").write_text("\n".join(out))
    print("\n".join(out))


if __name__ == "__main__":
    main()
