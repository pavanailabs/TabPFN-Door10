"""Describe a table so the agent can reason about it without reading it all.

    python tools/profile.py data.csv

Prints the row count, every column with its type, missing share, number of
distinct values and examples, the date range of any date column, and the
columns that look like ids, categories, measures or dates.
"""

import json
import sys

import pandas as pd


def kind(s):
    if pd.api.types.is_datetime64_any_dtype(s):
        return "date"
    if pd.api.types.is_numeric_dtype(s):
        return "id-like number" if s.nunique() > 0.5 * len(s) else "number"
    return "text" if s.nunique() > 0.5 * len(s) else "category"


def load(path):
    df = pd.read_csv(path, low_memory=False)
    for c in df.columns:
        if df[c].dtype == object and "date" in c.lower():
            df[c] = pd.to_datetime(df[c], errors="coerce")
    return df


def profile(df):
    cols = []
    for c in df.columns:
        s = df[c]
        info = {"column": c, "type": kind(s), "missing": round(float(s.isna().mean()), 3),
                "distinct": int(s.nunique())}
        if info["type"] == "date":
            info["range"] = [str(s.min()), str(s.max())]
        elif pd.api.types.is_numeric_dtype(s):
            q = s.quantile([0, 0.5, 0.99, 1]).round(2).tolist()
            info["min_median_p99_max"] = q
        else:
            info["top"] = s.value_counts().head(5).index.astype(str).tolist()
        cols.append(info)
    return {"rows": len(df), "columns": cols}


if __name__ == "__main__":
    print(json.dumps(profile(load(sys.argv[1])), indent=1, default=str))
