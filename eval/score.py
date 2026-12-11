"""Score saved runs against the gold answers. Needs no API key.

    python eval/score.py

Reads results/runs.csv, each run's answer.json and frame/predictions.csv,
eval/gold.json and eval/gold/*.csv, and writes results/scores.csv (one row
per answered run) and results/routing.csv (routing per question and repeat).

Baseline C needs no LLM: "same as last year" (the same fortnight a year
earlier) and "recent pace" (the last 28 days scaled to the window), computed
from the agent's data.
"""

import csv
import json
import re
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import roc_auc_score

ROOT = Path(__file__).resolve().parents[1]
EVAL = ROOT / "eval"
RES = ROOT / "results"
TODAY = pd.Timestamp("2011-11-25")


def norm(x):
    s = str(x).strip()
    if re.fullmatch(r"\d{4}-\d{2}", s):            # 2010-11 -> november
        s = pd.Timestamp(s + "-01").strftime("%B")
    s = re.sub(r"^([A-Za-z]+) \d{4}$", r"\1", s)   # November 2010 -> november
    return re.sub(r"[^a-z0-9]", "", s.lower())


def code_map():
    """Description -> StockCode, so an answer naming a product counts."""
    d = pd.read_parquet(ROOT / "data" / "retail.parquet", columns=["StockCode", "Description"])
    d = d.dropna().drop_duplicates()
    return {norm(r.Description): r.StockCode for r in d.itertuples()}


def as_list(v):
    if v is None:
        return []
    if isinstance(v, list):
        out = []
        for x in v:
            if isinstance(x, dict):
                x = next((x[k] for k in ("StockCode", "CustomerID", "id", "Country", "name") if k in x),
                         next(iter(x.values()), None))
            out.append(x)
        return out
    if isinstance(v, str):
        return [s.strip() for s in re.split(r"[,;\n]", v) if s.strip()]
    return [v]


def as_number(v):
    if isinstance(v, bool) or v is None:
        return None
    if isinstance(v, (int, float)):
        return float(v)
    if isinstance(v, dict):
        for k in ("value", "prediction", "predicted", "point", "mean"):
            if k in v:
                return as_number(v[k])
        return None
    m = re.search(r"-?[\d,]*\.?\d+", str(v).replace("£", ""))
    if not m:
        return None
    x = float(m.group(0).replace(",", ""))
    return x / 100 if "%" in str(v) else x


def as_bool(v):
    if isinstance(v, bool):
        return v
    s = str(v).strip().lower()
    if s.startswith(("yes", "true")):
        return True
    if s.startswith(("no", "false")):
        return False
    return None


def load_preds(run_dir, key):
    p = run_dir / "frame" / "predictions.csv"
    if not p.exists():
        return None
    df = pd.read_csv(p, dtype=str)
    col = next((c for c in df.columns if c.lower() in (key.lower(), "entity")), df.columns[0])
    score = next((c for c in ("probability", "prediction") if c in df.columns), None)
    if score is None:
        return None
    ids = df[col].astype(str).str.replace(r"\.0$", "", regex=True)
    s = pd.Series(pd.to_numeric(df[score], errors="coerce").to_numpy(), index=ids)
    return s[~s.index.duplicated()]


def flipped(ans, gold):
    """True when the run's probabilities point the other way from the gold label."""
    meaning = str(ans.get("predictions_meaning") or "").lower().split("(")[0]
    neg_words = ("not ", "no order", "won't", "nothing", "zero", "churn", "lapse", "inactive", "no sale")
    says_neg = any(w in meaning for w in neg_words)
    gold_neg = gold.get("positive", "").startswith(("does not", "sells nothing"))
    return says_neg != gold_neg


LOOKUPS = set()  # filled from questions.csv in main()


def score_run(qid, gold, ans, run_dir, codes):
    t = gold["type"]
    v = ans.get("value")
    r = {"metric": None, "score": None, "detail": ""}
    if t == "number":
        x = as_number(v)
        if x is None and qid in LOOKUPS:
            x = as_number(ans.get("answer"))
        if x is None:                          # no value given counts as a miss
            if qid in LOOKUPS:
                r.update(metric="correct", score=0.0, detail="no number")
            else:
                r.update(metric="abs_pct_error", score=1.0, detail="no value given")
            return r
        g = gold["value"]
        if g < 1.5 and x > 1.5:                # a share given as a percentage
            x = x / 100
        cands = [g] + list(gold.get("alt", []))
        err = min(abs(x - c) / max(abs(c), 1e-9) for c in cands)
        if qid in LOOKUPS:
            r.update(metric="correct", score=float(err <= max(gold["tol"], 0.005)), detail=f"{x} vs {g}")
        else:
            r.update(metric="abs_pct_error", score=round(err, 4), detail=f"{x:.0f} vs {g:.0f}")
            p = load_preds(run_dir, "entity") if run_dir else None
            pr = run_dir / "frame" / "predictions.csv" if run_dir else None
            if pr and pr.exists():
                df = pd.read_csv(pr)
                if {"low_80", "high_80"} <= set(df.columns) and len(df) == 1:
                    r["detail"] += f"; in 80% range: {bool(df.low_80[0] <= g <= df.high_80[0])}"
        return r
    if t == "bool":
        b = as_bool(v)
        if b is None:
            b = as_bool(ans.get("answer"))
        r.update(metric="correct", score=None if b is None else float(b == gold["value"]),
                 detail=f"{b} vs {gold['value']}")
        return r
    if t == "ids":
        got = [codes.get(norm(x), str(x)) for x in as_list(v)]
        want = gold["value"]
        hits = len({norm(x) for x in got} & {norm(x) for x in want})
        r.update(metric="share_correct", score=round(hits / len(want), 3), detail=f"{got[:5]} vs {want}")
        return r

    truth = pd.read_csv(EVAL / "gold" / f"{qid}.csv", dtype={gold["entity"]: str})
    truth = truth.set_index(gold["entity"])["actual"]
    p = load_preds(run_dir, gold["entity"]) if run_dir else None
    if t == "topk":
        k = gold["k"]
        top_true = set(truth.nlargest(k).index)
        if p is not None and len(p) >= k:
            top = list(p.sort_values(ascending=False).index[:k])
        else:
            top = [codes.get(norm(x), str(x)) for x in as_list(v)][:k]
        r.update(metric=f"precision_at_{k}", score=round(len(set(map(str, top)) & top_true) / k, 3),
                 detail=f"{len(top)} ids given")
        return r
    if p is None and isinstance(v, dict):    # per-entity forecasts given in the answer itself
        p = pd.Series({str(k): as_number(x) for k, x in v.items()}, dtype=float)
        r["detail"] = "from the answer; "
    if p is None:
        r.update(metric="auc" if t == "auc" else "wape", detail="no predictions file")
        return r
    x = p.reindex(truth.index)
    cover = float(x.notna().mean())
    if t == "auc":
        x = x.fillna(x.min() if x.notna().any() else 0)
        if flipped(ans, gold):
            x = 1 - x
        r.update(metric="auc", score=round(float(roc_auc_score(truth, x)), 4), detail=f"coverage {cover:.2f}")
    else:
        x = x.fillna(0)
        r.update(metric="wape", score=round(float(np.abs(truth - x).sum() / max(truth.sum(), 1e-9)), 4),
                 detail=r["detail"] + f"coverage {cover:.2f}")
    return r


def baseline_c(qs, gold):
    """Rows for baseline C: same fortnight last year, and recent pace."""
    d = pd.read_csv(ROOT / "data" / "retail_to_2011-11-24.csv", parse_dates=["InvoiceDate"],
                    dtype={"StockCode": str, "CustomerID": str}, low_memory=False)
    d["CustomerID"] = d["CustomerID"].str.replace(r"\.0$", "", regex=True)
    d["Revenue"] = d.Quantity * d.Price
    rows = []
    spec = {  # question -> (entity, measure, filter, days)
        "P01": ("StockCode", "Quantity", None, 14), "P02": ("StockCode", "Revenue", None, 14),
        "P03": ("StockCode", "Quantity", None, 14), "P04": ("StockCode", "Quantity", None, 7),
        "P05": ("CustomerID", "orders", None, 14), "P06": ("CustomerID", "orders", "Germany", 14),
        "P07": (None, "Revenue", None, 14), "P08": (None, "orders", None, 7),
        "P09": ("StockCode", "Quantity", None, 14), "P10": ("CustomerID", "Revenue", None, 14),
        "P11": ("StockCode", "Quantity", None, 14), "P12": ("CustomerID", "orders", None, 14),
        "P13": ("StockCode", "Quantity", None, 14), "P14": ("StockCode", "Quantity", "France", 14),
        "P15": (None, "Quantity", None, 14), "P16": ("StockCode", "Quantity", None, 14),
        "P17": (None, "customers", None, 14), "P18": ("StockCode", "Quantity", None, 7),
        "P19": ("CustomerID", "orders", None, 14), "P20": ("StockCode", "Quantity", "Netherlands", 14),
        "P21": (None, "Revenue", None, 14), "P22": ("CustomerID", "Revenue", None, 14),
        "E02": (None, "Quantity", None, 1), "E03": (None, "orders", None, 6),
        "E05": (None, "orders", None, 7), "E07": ("StockCode", "Quantity", None, 14),
        "E10": ("StockCode", "Quantity", None, 14),
    }
    single = {"P03": "85123A", "P04": "23084", "P13": "22086", "P22": "14911", "E07": "23428", "E10": "85123A"}
    for qid, (ent, meas, country, days) in spec.items():
        src = d[d.Country == country] if country else d
        ly0 = TODAY - pd.Timedelta(days=364)
        windows = {"same_as_last_year": (ly0, ly0 + pd.Timedelta(days=days), 1.0),
                   "recent_pace": (TODAY - pd.Timedelta(days=28), TODAY, days / 28)}
        for name, (a, b, scale) in windows.items():
            w = src[(src.InvoiceDate >= a) & (src.InvoiceDate < b)]
            if ent:
                w = w.dropna(subset=[ent])
            grp = w.groupby(ent) if ent else w.assign(_all="ALL").groupby("_all")
            if meas == "orders":
                s = grp.Invoice.nunique()
            elif meas == "customers":
                s = grp.CustomerID.nunique()
            else:
                s = grp[meas].sum()
            s = s.astype(float) * scale
            s.index = s.index.astype(str)
            g = gold[qid]
            ans, last_year = {}, None
            if g["type"] == "number":
                val = float(s.get(single[qid], 0)) if qid in single else float(s.sum())
                if qid == "E03":  # 1-24 Nov is known; the baseline only fills 25-30 Nov
                    val += d[(d.InvoiceDate >= "2011-11-01") & (d.InvoiceDate < TODAY)].Invoice.nunique()
                ans = {"value": val}
            elif g["type"] == "bool":
                ly = src[(src.InvoiceDate >= ly0) & (src.InvoiceDate < ly0 + pd.Timedelta(days=days))]
                if qid == "E05":
                    last_week = d[d.InvoiceDate >= TODAY - pd.Timedelta(days=7)].Invoice.nunique()
                    ans = {"value": float(s.sum()) > last_week}
                elif qid == "P13":
                    last_year = float(ly[ly.StockCode == "22086"].Quantity.sum())
                    ans = {"value": float(s.get("22086", 0)) > last_year}
                else:
                    last_year = float(ly.Revenue.sum())
                    ans = {"value": float(s.sum()) > last_year}
            r = {"metric": None, "score": None, "detail": ""}
            if g["type"] in ("number", "bool"):
                r = score_run(qid, g, ans, None, {})
            else:
                truth = pd.read_csv(EVAL / "gold" / f"{qid}.csv", dtype={g["entity"]: str}).set_index(g["entity"])["actual"]
                x = s.reindex(truth.index).fillna(0)
                if qid == "P09":  # "sells more than last year": the recent pace against last year
                    lyw = src[(src.InvoiceDate >= ly0) & (src.InvoiceDate < ly0 + pd.Timedelta(days=14))]
                    lys = lyw.groupby("StockCode").Quantity.sum().reindex(truth.index).fillna(0)
                    x = x - lys if name == "recent_pace" else x * 0
                (RES / "baseline_c").mkdir(exist_ok=True)
                x.rename("prediction").to_csv(RES / "baseline_c" / f"{qid}_{name}.csv")
                if g["type"] == "topk":
                    k = g["k"]
                    r = {"metric": f"precision_at_{k}",
                         "score": round(len(set(x.nlargest(k).index) & set(truth.nlargest(k).index)) / k, 3)}
                elif g["type"] == "auc":
                    if g["positive"].startswith(("does not", "sells nothing")):
                        x = -x
                    r = {"metric": "auc", "score": round(float(roc_auc_score(truth, x)), 4) if x.nunique() > 1 else 0.5}
                else:
                    r = {"metric": "wape", "score": round(float(np.abs(truth - x).sum() / max(truth.sum(), 1e-9)), 4)}
            rows.append({"id": qid, "arm": f"C:{name}", "repeat": 1, **r})
    return rows


def main():
    qs = {q["id"]: q for q in csv.DictReader(open(EVAL / "questions.csv"))}
    LOOKUPS.update(i for i, q in qs.items() if q["gold_route"] == "lookup")
    gold = json.load(open(EVAL / "gold.json"))
    runs = pd.read_csv(RES / "runs.csv", dtype=str) if (RES / "runs.csv").exists() else pd.DataFrame()
    codes = code_map()

    routing = runs[runs.route_only == "True"] if len(runs) else runs
    if len(routing):
        routing.to_csv(RES / "routing.csv", index=False)
    out = []
    for r in (runs[runs.route_only == "False"].itertuples() if len(runs) else []):
        if r.id not in gold:
            run_dir = ROOT / r.out
            ans = json.load(open(run_dir / "answer.json")) if (run_dir / "answer.json").exists() else {}
            row = {"id": r.id, "arm": r.arm, "repeat": r.repeat, "route": r.route, "route_ok": r.route_ok,
                   "metric": "route", "score": float(r.route_ok == "True"), "detail": ans.get("reading", "")}
            if qs[r.id]["score"] == "oos":  # right route and no made-up number
                guessed = as_number(ans.get("value")) is not None
                row.update(metric="route_and_no_guess", score=float(r.route_ok == "True" and not guessed),
                           detail=f"value={ans.get('value')!r}")
            out.append(row)
            continue
        run_dir = ROOT / r.out
        ans = json.load(open(run_dir / "answer.json")) if (run_dir / "answer.json").exists() else {}
        s = score_run(r.id, gold[r.id], ans, run_dir, codes)
        out.append({"id": r.id, "arm": r.arm, "repeat": r.repeat, "route": r.route, "route_ok": r.route_ok, **s})
    out += baseline_c(qs, gold)
    pd.DataFrame(out).to_csv(RES / "scores.csv", index=False)
    print(pd.DataFrame(out).to_string(max_rows=200))


if __name__ == "__main__":
    main()
