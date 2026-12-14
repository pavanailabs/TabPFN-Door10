"""Build results/report.md and the figures from saved runs. No API calls.

Run eval/score.py first.
"""
import csv
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import binomtest
from sklearn.metrics import roc_auc_score

sys.path.insert(0, str(Path(__file__).parent))
import score as S  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "results"
FIG = RES / "figures"
B = 2000
ARMS = ["A", "B1", "B2", "C:recent_pace", "C:same_as_last_year"]
NAMES = {"A": "Tinsel (TabPFN)", "B1": "LLM only", "B2": "LLM + sklearn",
         "C:recent_pace": "Recent pace", "C:same_as_last_year": "Same as last year"}
LOWER = ("abs_pct_error", "wape")


def md(df):
    return df.to_markdown(index=False)


def better(m, a, b):
    if pd.isna(a) or pd.isna(b) or a == b:
        return 0
    return 1 if (a < b) == (m in LOWER) else -1


def entity_scores(qid, g, arm, repeat, runs):
    """Per-entity predictions, oriented so higher means the gold positive class."""
    truth = pd.read_csv(S.EVAL / "gold" / f"{qid}.csv", dtype={g["entity"]: str}).set_index(g["entity"])["actual"]
    if arm.startswith("C:"):
        f = RES / "baseline_c" / f"{qid}_{arm[2:]}.csv"
        x = pd.read_csv(f, dtype={g["entity"]: str}).set_index(g["entity"])["prediction"]
        if g["type"] == "auc" and g["positive"].startswith(("does not", "sells nothing")):
            x = -x
    else:
        r = runs[(runs.id == qid) & (runs.arm == arm) & (runs.repeat == str(repeat)) & (runs.route_only == "False")]
        if not len(r):
            return truth, None
        d = ROOT / r.out.iloc[0]
        x = S.load_preds(d, g["entity"])
        if x is None:
            return truth, None
        ans = json.load(open(d / "answer.json")) if (d / "answer.json").exists() else {}
        x = x.reindex(truth.index)
        x = x.fillna(x.min() if g["type"] == "auc" and x.notna().any() else 0)   # as eval/score.py: fill, then flip
        if g["type"] == "auc" and S.flipped(ans, g):
            x = 1 - x
        return truth, x
    x = x.reindex(truth.index)
    x = x.fillna(x.min() if g["type"] == "auc" and x.notna().any() else 0)
    return truth, x


def metric(g, t, x):
    if g["type"] == "auc":
        return roc_auc_score(t, x) if t.nunique() == 2 else np.nan
    return float(np.abs(t - x).sum() / max(t.sum(), 1e-9))


def bootstrap(qid, g, a, b, runs, rng):
    t, xa = entity_scores(qid, g, *a, runs)
    _, xb = entity_scores(qid, g, *b, runs)
    if xa is None or xb is None:
        return None
    ta, xa_, xb_ = t.to_numpy(), xa.to_numpy(), xb.to_numpy()
    n = len(ta)
    diffs = []
    for _ in range(B):
        i = rng.integers(0, n, n)
        ts = pd.Series(ta[i])
        diffs.append(metric(g, ts, xa_[i]) - metric(g, ts, xb_[i]))
    diffs = np.array(diffs)
    diffs = diffs[~np.isnan(diffs)]
    return metric(g, t, xa) - metric(g, t, xb), np.percentile(diffs, 2.5), np.percentile(diffs, 97.5)


def main():
    qs = {q["id"]: q for q in csv.DictReader(open(S.EVAL / "questions.csv"))}
    gold = json.load(open(S.EVAL / "gold.json"))
    runs = pd.read_csv(RES / "runs.csv", dtype=str)
    sc = pd.read_csv(RES / "scores.csv", dtype={"repeat": str})
    out = ["# Results", "",
           "Data to 24 Nov 2011; every prediction is scored on what happened from 25 Nov 2011. "
           "Built by `eval/report.py` from `results/runs.csv` and `results/scores.csv`.", ""]

    # routing
    ro = runs[runs.route_only == "True"].copy()
    ro["ok"] = ro.route_ok == "True"
    kinds = {"lookup": "Lookup", "prediction": "Prediction", "ambiguous": "Ambiguous", "out_of_scope": "Out of scope"}
    rows = []
    for k, name in kinds.items():
        x = ro[ro.kind == k]
        same = x.groupby("id").route.nunique().eq(1).sum()
        rows.append({"Questions": name, "Asked": x.id.nunique(), "Runs": len(x), "Right route": int(x.ok.sum()),
                     "Same route in all repeats": f"{same} of {x.id.nunique()}"})
    edge = ro[ro.id.str.startswith("E")]
    out += ["## Routing (route only, 3 repeats)", "",
            "Edge cases (E01-E13) are counted under their gold route; "
            f"on their own they were routed right in {int(edge.ok.sum())} of {len(edge)} runs.", "",
            md(pd.DataFrame(rows)), ""]
    wrong = ro[~ro.ok]
    if len(wrong):
        out += ["Wrong routes:", ""]
        for i, w in wrong.groupby("id"):
            out.append(f"- {i} ({len(w)} of {len(ro[ro.id == i])}): \"{qs[i]['question']}\" went to "
                       f"{', '.join(sorted(set(w.route)))}")
        out.append("")

    # full agent, all questions
    a = runs[(runs.route_only == "False") & (runs.arm == "A") & (runs.repeat == "1")].copy()
    sa = sc[(sc.arm == "A") & (sc.repeat == "1")].set_index("id")
    rows = []
    for k, name in kinds.items():
        x = a[a.kind == k]
        s = sa.reindex(x.id)
        row = {"Questions": name, "Asked": len(x), "Right route": int((x.route_ok == "True").sum())}
        if k == "lookup":
            row["Answered right"] = int((s.score == 1).sum())
        elif k == "out_of_scope":
            row["Answered right"] = f"{int((s.score == 1).sum())} (no made-up number)"
        else:
            row["Answered right"] = "see below" if k == "prediction" else "reading stated"
        rows.append(row)
    tok = pd.to_numeric(a.tabpfn_tokens, errors="coerce").fillna(0)
    out += ["## Full agent, all 73 questions (run 1)", "", md(pd.DataFrame(rows)), "",
            f"TabPFN calls: {int((tok > 0).sum())} questions, {int(tok.sum()):,} tokens in all "
            f"(about {int(tok[tok > 0].mean()):,} per forecast, forecast plus backtest).", ""]

    # predictions, per question
    pq = [i for i in qs if i in gold and gold[i]["type"] != "number" or
          (i in gold and qs[i]["gold_route"] == "prediction")]
    pq = [i for i in pq if qs[i]["gold_route"] == "prediction" and i in gold]
    piv = {}
    for arm in ARMS:
        x = sc[sc.arm == arm]
        for rep in ("1", "2"):
            y = x[x.repeat == rep].set_index("id").score
            if len(y):
                piv[(arm, rep)] = y
    met = sc.drop_duplicates("id").set_index("id").metric
    rows = []
    for i in pq:
        r = {"Q": i, "Metric": met[i].replace("abs_pct_error", "abs % error").replace("precision_at_", "P@")}
        for arm in ARMS:
            v = piv.get((arm, "1"), pd.Series(dtype=float)).get(i)
            r[NAMES[arm]] = "" if v is None or pd.isna(v) else round(float(v), 3)
        v2 = piv.get(("A", "2"), pd.Series(dtype=float)).get(i)
        r["Tinsel run 2"] = "" if v2 is None or pd.isna(v2) else round(float(v2), 3)
        rows.append(r)
    per_q = pd.DataFrame(rows)
    out += ["## Predictions: question by question", "",
            "Lower is better for errors (abs % error, WAPE); higher for AUC, P@k and correct (1/0). "
            "Run 2 used the skill after one fix (the server's column count, see the README).", "",
            md(per_q), ""]

    # wins
    rows = []
    for rep in ("1", "2"):
        if ("A", rep) not in piv:
            continue
        for arm in ARMS[1:]:
            w = t = l = 0
            for i in pq:
                c = better(met[i], piv[("A", rep)].get(i), piv.get((arm, "1"), pd.Series(dtype=float)).get(i))
                if pd.isna(piv[("A", rep)].get(i, np.nan)) or pd.isna(piv.get((arm, "1"), pd.Series(dtype=float)).get(i, np.nan)):
                    continue
                w, t, l = w + (c == 1), t + (c == 0), l + (c == -1)
            p = binomtest(w, w + l).pvalue if w + l else np.nan
            rows.append({"Tinsel run": rep, "Against": NAMES[arm], "Better": w, "Tied": t, "Worse": l,
                         "Sign test p": "<0.001" if p < 0.001 else round(p, 3)})
    out += ["## Tinsel against each baseline, counted over questions", "",
            "Each question counts once; ties are left out of the sign test. One fortnight only, so "
            "these are counts, not a general claim.", "", md(pd.DataFrame(rows)), ""]

    rows = []
    for m, label in [("abs_pct_error", "Single numbers: median abs % error"), ("auc", "Yes/no per entity: median AUC"),
                     ("wape", "Amounts per entity: median WAPE")]:
        ids = [i for i in pq if met[i] == m]
        r = {"Question type": f"{label} ({len(ids)})"}
        for arm in ARMS:
            v = piv.get((arm, "1"), pd.Series(dtype=float)).reindex(ids)
            r[NAMES[arm]] = round(float(v.median()), 3)
        rows.append(r)
    out += ["## By question type", "", md(pd.DataFrame(rows)), ""]

    # bootstrap within questions
    rng = np.random.default_rng(0)
    rows = []
    for i in pq:
        g = gold[i]
        if g["type"] not in ("auc", "entity_error"):
            continue
        for arm in ARMS[1:4]:
            res = bootstrap(i, g, ("A", 1), (arm, 1), runs, rng)
            if res is None:
                continue
            d, lo, hi = res
            rows.append({"Q": i, "Metric": "AUC" if g["type"] == "auc" else "WAPE", "n": len(
                pd.read_csv(S.EVAL / "gold" / f"{i}.csv")), "Against": NAMES[arm],
                "Tinsel minus baseline": round(d, 3), "95% interval": f"[{lo:.3f}, {hi:.3f}]"})
    out += ["## Paired bootstrap within each question", "",
            f"Customers or products resampled {B} times with the same draw for both methods (run 1). "
            "For AUC a positive difference favours Tinsel; for WAPE a negative one.", "",
            md(pd.DataFrame(rows)), ""]

    # cost
    rows = []
    rr = runs[runs.route_only == "False"]
    for arm in ["A", "B1", "B2"]:
        x = rr[(rr.arm == arm)]
        for rep in sorted(x.repeat.unique()):
            y = x[(x.repeat == rep) & x.kind.isin(["prediction"])]
            if not len(y):
                continue
            rows.append({"Arm": NAMES[arm], "Run": rep, "Prediction questions": len(y),
                         "TabPFN tokens": f"{int(pd.to_numeric(y.tabpfn_tokens, errors='coerce').fillna(0).sum()):,}",
                         "Claude cost (notional $)": round(pd.to_numeric(y.claude_cost_usd).sum(), 2),
                         "Median seconds": int(pd.to_numeric(y.seconds).median())})
    out += ["## Cost of the prediction questions", "",
            "Claude cost is what Claude Code reports for the run; runs used a subscription login.", "",
            md(pd.DataFrame(rows)), ""]

    out += jev_section(ro)
    (RES / "report.md").write_text("\n".join(out))
    figure(per_q)
    print("\n".join(out))


def jev_section(ro):
    """Tinsel's routing against TypeSafe's Jev decision model on the same questions."""
    f = RES / "jev_route.csv"
    if not f.exists():
        return []
    j = pd.read_csv(f, dtype={"repeat": str})
    j["ok"] = j.route_ok.astype(str) == "True"
    j["p"] = j.apply(lambda r: r["p_" + r.route], axis=1)
    t = ro[["id", "repeat", "route", "ok", "seconds", "claude_cost_usd"]]
    m = j.merge(t, on=["id", "repeat"], suffixes=("_jev", "_tinsel"))
    rows = [{"Router": "Tinsel (Claude Code skill)", "Right route": f"{int(m.ok_tinsel.sum())} of {len(m)}",
             "Median seconds": round(pd.to_numeric(m.seconds_tinsel).median(), 1),
             "Cost for all runs": f"${pd.to_numeric(m.claude_cost_usd).sum():.2f} (Claude, notional)"},
            {"Router": "Jev 1.14 alone", "Right route": f"{int(m.ok_jev.sum())} of {len(m)}",
             "Median seconds": round(m.seconds_jev.median(), 2),
             "Cost for all runs": f"${j.input_tokens.sum() * 0.042 / 1e6:.3f} ({int(j.input_tokens.sum()):,} input tokens)"}]
    th = []
    for c in (0.5, 0.6, 0.7, 0.8, 0.9):
        hand = m.p < c
        ok = m.ok_jev.where(~hand, m.ok_tinsel)
        th.append({"Jev keeps the route when its probability is at least": c, "Kept by Jev": int((~hand).sum()),
                   "Handed to Tinsel": int(hand.sum()), "Right route": f"{int(ok.sum())} of {len(m)}"})
    wrong = j[~j.ok].groupby("id").agg(n=("route", "size"), route=("route", "first"), p=("p", "mean"))
    qs = {q["id"]: q["question"] for q in csv.DictReader(open(S.EVAL / "questions.csv"))}
    lines = [f"- {i} ({w.n} of 3): \"{qs[i]}\" went to {w.route} (mean probability {w.p:.2f})"
             for i, w in wrong.iterrows()]
    return ["## A second router: Jev", "",
            "TypeSafe's Jev decision model (`eval/jev_route.py`) routed the same 73 questions three times, "
            "given what Tinsel's routing step sees: the question, the file profile and today's date, with the "
            "four routes described in the skill's words. It returns one route and a probability for each.", "",
            md(pd.DataFrame(rows)), "",
            f"Jev never chose ambiguous. Its wrong routes:", "", *lines, "",
            f"When Jev was right its probability averaged {m[m.ok_jev].p.mean():.2f}; when wrong, "
            f"{m[~m.ok_jev].p.mean():.2f}. Jev first, with low-confidence questions handed to Tinsel "
            "(thresholds picked after seeing these results):", "",
            md(pd.DataFrame(th)), "",
            "The 0.7 rule did not hold on 30 fresh questions committed before either router ran: "
            "29 of 30 right against Tinsel's 30 of 30, with 5 of Jev's 8 wrong routes over three runs at 0.7 or above. "
            "See `results/holdout.md`.", ""]


def figure(per_q):
    FIG.mkdir(exist_ok=True)
    cols = [NAMES[a] for a in ARMS[:4]]
    colors = ["#1f5fa8", "#9aa5b1", "#c7cdd4", "#e0a040"]
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
    for ax, m, title in [(axes[0], "auc", "Yes/no per customer or product (AUC, higher is better)"),
                         (axes[1], "abs % error", "Single numbers (abs % error, lower is better)")]:
        d = per_q[per_q.Metric == m].set_index("Q")[cols].replace("", np.nan).astype(float)
        if m == "abs % error":
            d = d.clip(upper=1.0)
        x = np.arange(len(d))
        w = 0.2
        for j, c in enumerate(cols):
            ax.bar(x + (j - 1.5) * w, d[c], w, label=c, color=colors[j])
        ax.set_xticks(x, d.index)
        ax.set_title(title, fontsize=10)
        ax.spines[["top", "right"]].set_visible(False)
        if m == "auc":
            ax.set_ylim(0.4, 1.0)
        else:
            for k, q in enumerate(d.index):
                if d.loc[q, cols[0]] >= 1.0:
                    ax.annotate("no value\ngiven", (k - 1.5 * w, 1.0), ha="center", va="bottom", fontsize=7)
            ax.set_ylim(0, 1.15)
    h, lab = axes[0].get_legend_handles_labels()
    fig.legend(h, lab, ncol=4, fontsize=9, frameon=False, loc="upper center")
    fig.tight_layout(rect=(0, 0, 1, 0.93))
    fig.savefig(FIG / "predictions.png", dpi=150)


if __name__ == "__main__":
    main()
