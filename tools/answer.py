"""Turn TabPFN predictions for a framed task into an answer.

    python tools/answer.py frame/ preds.json [--backtest bt_preds.json] [--top 20]

preds.json is the JSON array TabPFN returned for x_test.csv (one entry per
row: a regression mean or a list of class probabilities). With --backtest,
the predictions for bt_x_test.csv are scored against the held-out window,
and the backtest errors give each new prediction an 80% range.

Writes frame/predictions.csv (one row per entity) and frame/answer.json, and
prints a summary for the agent to explain.
"""

import argparse
import json
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import brier_score_loss, mean_absolute_error, roc_auc_score
from scipy.stats import spearmanr

warnings.filterwarnings("ignore")


def as_scores(raw, task):
    a = np.asarray(raw, dtype=float)
    if task == "classification":
        return a[:, -1] if a.ndim == 2 else a
    return a.reshape(-1)


def ranges(bt_pred, bt_actual, pred, bins=5):
    """80% range per prediction from backtest residuals on a log scale, binned by
    predicted size, so the range grows with the prediction."""
    lp, ly, ln = np.log1p(np.maximum(bt_pred, 0)), np.log1p(np.maximum(bt_actual, 0)), np.log1p(np.maximum(pred, 0))
    edges = np.unique(np.quantile(lp, np.linspace(0, 1, bins + 1)))
    if bins < 2 or len(edges) < 3:
        lo, hi = np.quantile(ly - lp, [0.1, 0.9])
        return np.expm1(ln + lo), np.expm1(ln + hi)
    b_bt = np.clip(np.searchsorted(edges, lp, side="right") - 1, 0, len(edges) - 2)
    b_new = np.clip(np.searchsorted(edges, ln, side="right") - 1, 0, len(edges) - 2)
    lo = np.zeros_like(ln)
    hi = np.zeros_like(ln)
    for b in range(len(edges) - 1):
        r = (ly - lp)[b_bt == b]
        if len(r):
            lo[b_new == b], hi[b_new == b] = np.quantile(r, [0.1, 0.9])
    return np.maximum(np.expm1(ln + lo), 0), np.expm1(ln + hi)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("frame")
    ap.add_argument("preds")
    ap.add_argument("--backtest")
    ap.add_argument("--top", type=int, default=20)
    a = ap.parse_args()
    d = Path(a.frame)
    meta = json.load(open(d / "frame.json"))
    fr, spec = meta["frame"], meta["spec"]
    task = fr["task"]
    keys = pd.read_csv(d / "test_keys.csv", dtype=str)
    key = keys.columns[0]
    x = pd.read_csv(d / "x_test.csv")
    p = as_scores(json.load(open(a.preds)), task)
    if len(p) != len(keys):
        raise SystemExit(f"{len(p)} predictions for {len(keys)} rows: wrong predictions file?")
    if "base" in keys:  # the model predicted a multiple of the recent pace
        p = p * keys.pop("base").astype(float).to_numpy()

    out = keys.copy()
    col = "probability" if task == "classification" else "prediction"
    out[col] = p
    for c in ("sum_same_window_last_year", "sum_last_28d"):
        if c in x:
            out[c] = x[c].to_numpy()
    days = (pd.Timestamp(fr["predict_window"][1]) - pd.Timestamp(fr["predict_window"][0])).days + 1
    if task == "regression" and "sum_last_28d" in x:
        out["recent_pace"] = x["sum_last_28d"].fillna(0).to_numpy() * days / 28

    result = {"task": task, "entity": key, "scale": fr.get("scale", "none"), "predict_window": fr["predict_window"],
              "target": spec.get("target"), "rows_predicted": len(out)}
    if a.backtest:
        bk = pd.read_csv(d / "bt_keys.csv", dtype={key: str})
        bp = as_scores(json.load(open(a.backtest)), task)
        if "base" in bk:
            bp = bp * bk["base"].astype(float).to_numpy()
        y = bk["actual"].astype(float).to_numpy()
        bt = {"origins": fr["backtest"]["origins"], "rows": len(y)}
        if task == "classification":
            bt["auc"] = round(float(roc_auc_score(y, bp)), 4) if len(set(y)) > 1 and len(y) >= 20 else None
            bt["accuracy_at_0.5"] = round(float(((bp >= 0.5) == (y == 1)).mean()), 3)
            bt["brier"] = round(float(brier_score_loss(y, bp)), 4)
            bt["predicted_positives"] = round(float(bp.sum()), 1)
            bt["actual_positives"] = int(y.sum())
        else:
            bt["mae"] = round(float(mean_absolute_error(y, bp)), 2)
            bt["wape"] = round(float(np.abs(y - bp).sum() / max(np.abs(y).sum(), 1e-9)), 4)
            if len(y) >= 20:
                bt["spearman"] = round(float(spearmanr(y, bp).statistic), 4)
                k = min(a.top, len(y))
                top_pred = set(np.argsort(-bp)[:k])
                top_true = set(np.argsort(-y)[:k])
                bt[f"precision_at_{k}"] = round(len(top_pred & top_true) / k, 3)
            else:
                bt["per_origin"] = [{"origin": o, "actual": round(float(t), 1), "predicted": round(float(q), 1)}
                                    for o, t, q in zip(bk["origin"], y, bp)]
            lo, hi = ranges(bp, y, p, bins=5 if len(y) >= 50 else 1)
            out["low_80"], out["high_80"] = lo, hi
            blo, bhi = ranges(bp, y, bp, bins=5 if len(y) >= 50 else 1)
            bt["range_coverage_in_backtest"] = round(float(((y >= blo) & (y <= bhi)).mean()), 3)
            bx = pd.read_csv(d / "bt_x_test.csv")
            simple = {}
            if "sum_same_window_last_year" in bx:
                simple["same_as_last_year"] = bx["sum_same_window_last_year"].fillna(0).to_numpy()
            if "sum_last_28d" in bx:
                simple["recent_pace"] = bx["sum_last_28d"].fillna(0).to_numpy() * days / 28
            for name, q in simple.items():
                bt[f"mae_if_{name}"] = round(float(mean_absolute_error(y, q)), 2)
            best = min([("tabpfn", bt["mae"])] + [(n, bt[f"mae_if_{n}"]) for n in simple], key=lambda t: t[1])
            bt["best_in_backtest"] = best[0]
        result["backtest"] = bt

    out = out.sort_values(col, ascending=False)
    out.to_csv(d / "predictions.csv", index=False)
    if task == "classification":
        result["expected_positives"] = round(float(out[col].sum()), 1)
    else:
        result["predicted_total"] = round(float(out[col].sum()), 1)
    result["top"] = json.loads(out.head(a.top).round(3).to_json(orient="records"))
    result["predictions_file"] = str(d / "predictions.csv")
    json.dump(result, open(d / "answer.json", "w"), indent=1)
    print(json.dumps(result, indent=1))


if __name__ == "__main__":
    main()
