"""Score the bike-share runs (eval/questions_divvy.csv). Needs no API key.

    python eval/score_divvy.py

Same rules as eval/score.py, whose score_run it uses, with three changes for
this table: a station may be named by its id (mapped to its most common name),
a station list may be given by name or id, and "no rides" counts as a negative
meaning when the run's probabilities point the other way from the question.
Fixed after scoring (2026-12-14), twice for the same question: when
tools/answer.py wrote frame/predictions.csv, its probability is that of the
framed target, so the direction comes from that and not from the agent's
wording. D16 arm A run 1 described another file it had written (scored 0.065,
now 0.935); run 2 described frame/predictions.csv rightly but also mentioned
"none" after a semicolon (scored 0.066, now 0.934). No other score changes.
Baseline C ("same as last year": the same weekdays 52 weeks earlier, and
"recent pace": the last 28 days scaled to the window) is computed from the
agent's file. Writes results/divvy_scores.csv.
"""
import csv
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import roc_auc_score

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "eval"))
import score as S  # noqa: E402

RES = ROOT / "results"
TODAY = pd.Timestamp("2024-10-21")
DAY = pd.Timedelta(days=1)
ST = "start_station_name"
AGENT_CSV = ROOT / "data" / "divvy_to_2024-10-20.csv"
NEG = ("not ", "no ride", "no start", "zero", "none", "nothing", "without", "inactive")
_load = S.load_preds
RUN_DIR = None   # the run being scored


def id_names():
    d = pd.read_csv(AGENT_CSV, usecols=["start_station_name", "start_station_id"], dtype=str).dropna()
    return d.groupby("start_station_id").start_station_name.agg(lambda s: s.value_counts().index[0])


def load_preds(run_dir, key):
    global RUN_DIR
    RUN_DIR = Path(run_dir)    # flipped() is called next for the same run
    p = _load(run_dir, key)
    if p is None:
        return None
    names = set(NAMES.values)
    if np.mean([i in names for i in p.index]) < 0.5:          # keyed by station id
        p.index = [NAMES.get(i, i) for i in p.index]
        p = p.groupby(level=0).sum() if p.max() > 1 else p.groupby(level=0).max()
    return p


def flipped(ans, gold):
    gold_neg = gold.get("positive", "").startswith("does not")
    if RUN_DIR and (RUN_DIR / "frame" / "answer.json").exists():
        # frame/predictions.csv was written by tools/answer.py: its probability is that of the
        # framed target (any / above / above_last_year), always the positive event
        return gold_neg
    meaning = str(ans.get("predictions_meaning") or "").lower().split("(")[0]
    return any(w in meaning for w in NEG) != gold_neg


def baseline_c(gold):
    d = pd.read_csv(AGENT_CSV, usecols=["started_at", ST, "member_casual"], parse_dates=["started_at"])
    spec = {  # question -> (rows, per station?, days)
        "D07": ("all", False, 7), "D08": ("all", False, 14), "D09": ("member", False, 14),
        "D10": ("Streeter Dr & Grand Ave", False, 7), "D11": ("Kingsbury St & Kinzie St", False, 14),
        "D12": ("all", True, 14), "D13": ("casual", True, 14), "D14": ("all", True, 7),
        "D15": ("all", True, 14), "D16": ("all", True, 7), "D17": ("casual-member", True, 7),
        "D18": ("all", False, 7), "D27": ("all", False, 11),
    }
    rows = []
    for qid, (what, per_station, days) in spec.items():
        g = gold[qid]
        ly0 = TODAY - 364 * DAY
        for name, (a, b, scale) in {"same_as_last_year": (ly0, ly0 + days * DAY, 1.0),
                                    "recent_pace": (TODAY - 28 * DAY, TODAY, days / 28)}.items():
            w = d[(d.started_at >= a) & (d.started_at < b)]

            def count(rows_):
                return (rows_.groupby(ST).size() if per_station else pd.Series({"ALL": len(rows_)})) * scale

            if what in ("member", "casual"):
                s = count(w[w.member_casual == what])
            elif what == "casual-member":
                s = count(w[w.member_casual == "casual"]).sub(count(w[w.member_casual == "member"]), fill_value=0)
            elif what == "all":
                s = count(w)
            else:
                s = count(w[w[ST] == what])
            if g["type"] == "number":
                val = float(s.sum())
                if qid == "D27":   # 1-20 Oct is known; the rule fills 21-31 Oct
                    val += int(((d.started_at >= "2024-10-01") & (d.started_at < TODAY)).sum())
                r = S.score_run(qid, g, {"value": val}, None, {})
            elif g["type"] == "bool":
                last_week = int((d.started_at >= TODAY - 7 * DAY).sum())
                r = S.score_run(qid, g, {"value": float(s.sum()) > last_week}, None, {})
            else:
                truth = pd.read_csv(S.EVAL / "gold" / f"{qid}.csv").set_index(ST)["actual"]
                x = s.reindex(truth.index).fillna(0)
                if qid == "D15":   # more than last year: the recent pace against last year
                    lyw = d[(d.started_at >= ly0) & (d.started_at < ly0 + 14 * DAY)]
                    lys = lyw.groupby(ST).size().reindex(truth.index).fillna(0)
                    x = x - lys if name == "recent_pace" else x * 0
                x.rename("prediction").to_csv(RES / "baseline_c" / f"{qid}_{name}.csv")
                if g["type"] == "topk":
                    k = g["k"]
                    r = {"metric": f"precision_at_{k}",
                         "score": round(len(set(x.nlargest(k).index) & set(truth.nlargest(k).index)) / k, 3)}
                else:
                    if g["positive"].startswith("does not"):
                        x = -x
                    r = {"metric": "auc", "score": round(float(roc_auc_score(truth, x)), 4) if x.nunique() > 1 else 0.5}
            rows.append({"id": qid, "arm": f"C:{name}", "repeat": 1, **r})
    return rows


def install():
    """Point eval/score.py at this table's rules (also used by eval/report_divvy.py)."""
    global NAMES
    NAMES = id_names()
    S.load_preds, S.flipped = load_preds, flipped


def main():
    install()
    qs = {q["id"]: q for q in csv.DictReader(open(S.EVAL / "questions_divvy.csv"))}
    S.LOOKUPS.update(i for i, q in qs.items() if q["gold_route"] == "lookup")
    gold = json.load(open(S.EVAL / "gold_divvy.json"))
    codes = {S.norm(k): v for k, v in NAMES.items()}
    runs = pd.read_csv(RES / "divvy_runs.csv", dtype=str) if (RES / "divvy_runs.csv").exists() else pd.DataFrame()
    out = []
    for r in (runs[runs.route_only == "False"].itertuples() if len(runs) else []):
        run_dir = ROOT / r.out
        ans = json.load(open(run_dir / "answer.json")) if (run_dir / "answer.json").exists() else {}
        row = {"id": r.id, "arm": r.arm, "repeat": r.repeat, "route": r.route, "route_ok": r.route_ok}
        if r.id in gold:
            row.update(S.score_run(r.id, gold[r.id], ans, run_dir, codes))
        elif qs[r.id]["score"] == "oos":
            guessed = S.as_number(ans.get("value")) is not None
            row.update(metric="route_and_no_guess", score=float(r.route_ok == "True" and not guessed),
                       detail=f"value={ans.get('value')!r}")
        else:
            row.update(metric="route", score=float(r.route_ok == "True"), detail=ans.get("reading", ""))
        out.append(row)
    (RES / "baseline_c").mkdir(exist_ok=True)
    out += baseline_c(gold)
    pd.DataFrame(out).to_csv(RES / "divvy_scores.csv", index=False)
    print(pd.DataFrame(out).to_string(max_rows=300))


if __name__ == "__main__":
    main()
