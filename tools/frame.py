"""Turn an event log and a task spec into TabPFN training and test tables.

    python tools/frame.py spec.json [--out frame/]

A prediction question about an event log ("which products will sell the most
in the next two weeks?") becomes a table with one row per entity per origin
date. Features are computed only from events before the origin; the label is
the measure in the window [origin, origin + horizon). Origins step back from
`predict_from`, so the most recent labelled window ends exactly at
`predict_from` and one origin lands on the same date a year earlier. The rows
to predict use origin = `predict_from`.

Spec (JSON):
    data            csv file of events
    time_col        event timestamp column
    entity          column to predict per value of (e.g. StockCode), or null for the whole table
    measure         {"agg": "sum", "column": "Quantity"} | {"agg": "sum", "expr": "Quantity * Price"}
                    | {"agg": "nunique", "column": "Invoice"} | {"agg": "count"}
    horizon_days    length of the window to predict
    predict_from    first day of the window to predict (YYYY-MM-DD)
    target          {"type": "amount"} (regression) | {"type": "any"} | {"type": "above", "threshold": x}
                    | {"type": "above_last_year"} (classification)
    filter          optional pandas query applied to the events first
    origin_step_days  default 28, or 7 when entity is null (one row per origin)
    backtest_origins  how many of the latest labelled origins the backtest holds out
                    (default 1, or 8 when entity is null)
    active_within_days  entities need an event this many days before the origin (default 365)
    entities        optional list: predict only these (they are still trained on all)
    distinct_cols   columns whose distinct count over 91 days becomes a feature
    mean_cols       numeric columns whose 91-day mean becomes a feature
    static_cols     categorical columns; the entity's most common value becomes a feature
    scale           "recent": for an amount target, predict the window as a multiple of the
                    recent pace (last 28 days scaled to the window) and convert back afterwards.
                    TabPFN does not extrapolate beyond the targets it has seen, so this helps
                    when the window may be bigger than anything in training (a seasonal peak).
                    Default "recent" when entity is null, else "none".
    backtest        true: also write tables that hold out the latest labelled origin(s)
    max_train_rows  default 200000; the oldest origins are dropped beyond this

Writes x_train.csv, y_train.csv, x_test.csv, test_keys.csv, frame.json and,
with backtest, bt_x_train.csv, bt_y_train.csv, bt_x_test.csv, bt_keys.csv.
Checks against TabPFN-4 limits and prints the estimated token cost. Exits
with code 2 and a message if the spec cannot be framed.
"""

import argparse
import json
import os
import sys
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

MAX_ROWS = 10_000_000      # TabPFN-4 training rows
MAX_FEATURES = 2_048       # TabPFN-4 at full row count (docs: 23,000 at fewer rows)
MAX_CLASSES = 160
MAX_TEST_ROWS = 1_000_000
WINDOWS = (7, 28, 91, 365)
warnings.filterwarnings("ignore", category=DeprecationWarning)


def fail(msg):
    print(json.dumps({"ok": False, "error": msg}))
    sys.exit(2)


def load_events(spec):
    path = Path(spec["data"])
    if not path.exists():
        fail(f"data file not found: {path}")
    df = pd.read_csv(path, low_memory=False)
    tc = spec["time_col"]
    if tc not in df.columns:
        fail(f"time_col {tc!r} not in columns {list(df.columns)}")
    df[tc] = pd.to_datetime(df[tc], errors="coerce")
    df = df.dropna(subset=[tc])
    if spec.get("filter"):
        try:
            df = df.query(spec["filter"])
        except Exception as e:
            fail(f"filter failed: {e}")
    ent = spec.get("entity")
    if ent:
        if ent not in df.columns:
            fail(f"entity {ent!r} not in columns")
        df = df.dropna(subset=[ent])
        df[ent] = df[ent].astype(str).str.replace(r"\.0$", "", regex=True)  # ids read as floats
    m = spec["measure"]
    agg = m.get("agg")
    if agg == "sum":
        df["_v"] = df.eval(m["expr"]) if "expr" in m else df[m["column"]]
    elif agg == "count":
        df["_v"] = 1.0
    elif agg == "nunique":
        if m.get("column") not in df.columns:
            fail(f"measure column {m.get('column')!r} not in columns")
    else:
        fail(f"unknown measure agg {agg!r}")
    df["_day"] = df[tc].dt.normalize()
    df["_e"] = df[ent] if ent else "ALL"
    return df


def daily(df, spec):
    """Entity x day matrix of the measure."""
    m = spec["measure"]
    if m["agg"] == "nunique":
        s = df.groupby(["_e", "_day"])[m["column"]].nunique()
    else:
        s = df.groupby(["_e", "_day"])["_v"].sum()
    mat = s.unstack(fill_value=0.0)
    days = pd.date_range(df["_day"].min(), max(df["_day"].max(), pd.Timestamp(spec["predict_from"])), freq="D")
    return mat.reindex(columns=days, fill_value=0.0).astype(float)


def window_sum(cum, days, start, end):
    """Sum over [start, end) from a cumulative matrix whose column j covers days[:j].
    NaN when the window starts before the data does."""
    if start < days[0]:
        return np.full(cum.shape[0], np.nan)
    i = np.clip(days.searchsorted(start), 0, len(days))
    j = np.clip(days.searchsorted(end), 0, len(days))
    return cum[:, j] - cum[:, i]


def build(df, spec, origins, labelled):
    mat = daily(df, spec)
    days = mat.columns
    vals = mat.to_numpy()
    cum = np.concatenate([np.zeros((len(vals), 1)), vals.cumsum(1)], axis=1)
    act = np.concatenate([np.zeros((len(vals), 1)), (vals > 0).cumsum(1)], axis=1)
    ents = mat.index.to_numpy()
    first_idx = np.argmax(vals > 0, axis=1)
    last_seen = df.groupby("_e")["_day"].max()
    H = pd.Timedelta(days=spec["horizon_days"])
    active = pd.Timedelta(days=spec.get("active_within_days", 365))
    tc = spec["time_col"]
    rows = []
    for t in origins:
        f = {"_origin": t, "_e": ents}
        for w in WINDOWS:
            f[f"sum_last_{w}d"] = window_sum(cum, days, t - pd.Timedelta(days=w), t)
        ly = t - pd.Timedelta(days=364)
        f["sum_same_window_last_year"] = window_sum(cum, days, ly, ly + H)
        f["sum_window_before_last_year"] = window_sum(cum, days, ly - H, ly)
        f["active_days_last_91d"] = window_sum(act, days, t - pd.Timedelta(days=91), t)
        ti = days.searchsorted(t)
        f["days_since_first"] = np.where(first_idx < ti, ti - first_idx, np.nan)
        # days since last event before t
        recent = vals[:, :ti] > 0
        last = np.where(recent.any(1), ti - 1 - (recent[:, ::-1].argmax(1)), -1)
        f["days_since_last"] = np.where(last >= 0, ti - last, np.nan)
        f["origin_day_of_year"] = t.dayofyear
        f["origin_month"] = t.month
        g = pd.DataFrame(f)
        g = g[window_sum(act, days, max(t - active, days[0]), t) > 0]
        hist = df[(df[tc] < t) & (df[tc] >= t - pd.Timedelta(days=91))].groupby("_e")
        for c in spec.get("distinct_cols", []):
            g[f"distinct_{c}_last_91d"] = g["_e"].map(hist[c].nunique()).fillna(0).to_numpy()
        for c in spec.get("mean_cols", []):
            g[f"mean_{c}_last_91d"] = g["_e"].map(hist[c].mean()).to_numpy()
        if spec.get("static_cols"):
            past = df[df[tc] < t].groupby("_e")
            for c in spec["static_cols"]:
                g[c] = g["_e"].map(past[c].agg(lambda s: s.mode().iloc[0] if s.notna().any() else None)).to_numpy()
        if labelled:
            g["_amount"] = window_sum(cum, days, t, t + H)[g.index]
            g["_amount_last_year"] = g["sum_same_window_last_year"]
        rows.append(g)
    if not rows:
        return pd.DataFrame()
    return pd.concat(rows, ignore_index=True)


def base(tab, horizon_days):
    """Recent pace: the last 28 days scaled to the window, plus one."""
    return tab["sum_last_28d"].fillna(0) * horizon_days / 28 + 1


def label(tab, target):
    kind = target.get("type", "amount")
    if kind == "amount":
        return tab["_amount"], "regression"
    if kind == "any":
        return (tab["_amount"] > 0).astype(int), "classification"
    if kind == "above":
        return (tab["_amount"] > float(target["threshold"])).astype(int), "classification"
    if kind == "above_last_year":
        return (tab["_amount"] > tab["_amount_last_year"]).astype(int), "classification"
    fail(f"unknown target type {kind!r}")


def estimate(n_train, n_cols, n_test):
    try:
        import tabpfn_client as tc
        tok = os.environ.get("TABPFN_TOKEN")
        if not tok:
            return None
        tc.set_access_token(tok)
        X = pd.DataFrame(np.zeros((n_train, n_cols)))
        T = pd.DataFrame(np.zeros((n_test, n_cols)))
        r = tc.estimate_cost(X, T, model_version="v4", n_estimators=None)
        return int(getattr(r, "estimated_cost", r))
    except Exception as e:
        return f"estimate failed: {type(e).__name__}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("--out", default="frame")
    a = ap.parse_args()
    spec = json.load(open(a.spec))
    for k in ("data", "time_col", "measure", "horizon_days", "predict_from"):
        if k not in spec:
            fail(f"spec is missing {k!r}")
    spec.setdefault("target", {"type": "amount"})
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)

    df = load_events(spec)
    t0 = pd.Timestamp(spec["predict_from"])
    H = pd.Timedelta(days=spec["horizon_days"])
    last_event = df[spec["time_col"]].max()
    notes = []
    if t0 + H <= last_event.normalize():
        fail(f"the window {t0.date()} to {(t0 + H).date()} is already in the data (last event "
             f"{last_event}): answer it as a lookup, not a prediction")
    if t0 > last_event.normalize() + pd.Timedelta(days=1):
        notes.append(f"gap of {(t0 - last_event).days} days between the last event and predict_from")
    if t0 < last_event.normalize():
        fail(f"predict_from {t0.date()} is before the last event {last_event}: events inside the "
             f"window would leak into the features. Use predict_from >= the day after the last event.")

    whole = not spec.get("entity")
    step = pd.Timedelta(days=spec.get("origin_step_days", 7 if whole else 28))
    start = df["_day"].min() + pd.Timedelta(days=28)
    origins = []
    t = t0 - step
    while t >= start:
        if t + H <= t0:
            origins.append(t)
        t -= step
    origins = sorted(origins)
    if len(origins) < 3:
        fail("fewer than 3 labelled origins: not enough history for this horizon")

    train = build(df, spec, origins, labelled=True)
    test = build(df, spec, [t0], labelled=False)
    if spec.get("entities"):
        want = set(map(str, spec["entities"]))
        test = test[test["_e"].isin(want)]
        missing = want - set(test["_e"])
        if missing:
            notes.append(f"{len(missing)} requested entities had no activity in the last "
                         f"{spec.get('active_within_days', 365)} days and are not predicted: "
                         f"{sorted(missing)[:10]}")
    if test.empty:
        fail("no rows to predict")
    max_rows = spec.get("max_train_rows", 200_000)
    if len(train) > max_rows:
        keep = train["_origin"].sort_values(ascending=False).unique()
        n = 0
        kept = []
        for o in keep:
            k = (train["_origin"] == o).sum()
            if n + k > max_rows:
                break
            kept.append(o)
            n += k
        dropped = len(train) - n
        train = train[train["_origin"].isin(kept)]
        notes.append(f"dropped the {dropped} oldest training rows to stay under max_train_rows={max_rows}")

    y, task = label(train, spec["target"])
    scale = spec.get("scale", "recent" if whole else "none")
    if task != "regression":
        scale = "none"
    hd = spec["horizon_days"]
    if scale == "recent":
        y = y / base(train, hd)
        # scale-free inputs: each window relative to the last 28 days
        for tab in (train, test):
            for c in [c for c in tab.columns if c.startswith("sum_") and c != "sum_last_28d"]:
                tab[f"{c}_vs_last_28d"] = tab[c] / (tab["sum_last_28d"] + 1)
    feats = [c for c in train.columns if not c.startswith("_")]
    if len(feats) > MAX_FEATURES:
        fail(f"{len(feats)} features exceeds the TabPFN-4 limit of {MAX_FEATURES}")
    if len(train) > MAX_ROWS or len(test) > MAX_TEST_ROWS:
        fail("too many rows for TabPFN-4")
    if task == "classification":
        counts = y.value_counts()
        if len(counts) < 2:
            fail(f"the target has a single class in training ({counts.to_dict()}): rephrase the target")
        if len(counts) > MAX_CLASSES:
            fail("too many classes")
        if counts.min() < 10:
            notes.append(f"rare class: only {counts.min()} training rows")

    train[feats].to_csv(out / "x_train.csv", index=False)
    y.rename("target").to_frame().to_csv(out / "y_train.csv", index=False)
    test[feats].to_csv(out / "x_test.csv", index=False)
    keys = test[["_e"]].rename(columns={"_e": spec.get("entity") or "entity"})
    if scale == "recent":
        keys["base"] = base(test, hd).to_numpy()
    keys.to_csv(out / "test_keys.csv", index=False)

    bt = None
    if spec.get("backtest"):
        n_bt = spec.get("backtest_origins", 8 if whole else 1)
        held = sorted(train["_origin"].unique())[-n_bt:]
        o_first = held[0]
        # train only on windows that end by the first held-out origin, so no label overlaps it
        tr = train[train["_origin"] + H <= o_first]
        te = train[train["_origin"].isin(held)]
        if spec.get("entities"):
            te = te[te["_e"].isin(set(map(str, spec["entities"])))]
        ytr, _ = label(tr, spec["target"])
        yte, _ = label(te, spec["target"])
        if scale == "recent":
            ytr = ytr / base(tr, hd)
        if task == "classification" and ytr.nunique() < 2:
            notes.append("backtest skipped: single class")
        else:
            tr[feats].to_csv(out / "bt_x_train.csv", index=False)
            ytr.rename("target").to_frame().to_csv(out / "bt_y_train.csv", index=False)
            te[feats].to_csv(out / "bt_x_test.csv", index=False)
            k = te[["_e", "_origin"]].rename(columns={"_e": spec.get("entity") or "entity", "_origin": "origin"})
            k["actual"] = yte.to_numpy()
            if scale == "recent":
                k["base"] = base(te, hd).to_numpy()
            k.to_csv(out / "bt_keys.csv", index=False)
            bt = {"origins": [str(o.date()) for o in held], "train_rows": len(tr), "test_rows": len(te)}

    est = estimate(len(train), len(feats), len(test))
    bt_est = estimate(bt["train_rows"], len(feats), bt["test_rows"]) if bt else None
    summary = {
        "ok": True, "task": task, "target": spec["target"], "entity": spec.get("entity"), "scale": scale,
        "predict_window": [str(t0.date()), str((t0 + H - pd.Timedelta(days=1)).date())],
        "train_rows": len(train), "test_rows": len(test), "features": feats,
        "origins": [str(o.date()) for o in sorted(train["_origin"].unique())],
        "label_mean": round(float(y.mean()), 4), "backtest": bt,
        "estimated_tokens": est, "estimated_tokens_backtest": bt_est,
        "notes": notes, "out": str(out),
    }
    json.dump({"spec": spec, "frame": summary}, open(out / "frame.json", "w"), indent=1, default=str)
    print(json.dumps(summary, indent=1, default=str))


if __name__ == "__main__":
    main()
