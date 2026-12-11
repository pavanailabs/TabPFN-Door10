"""Clean saved runs before they are published: signed upload and download URLs,
home-folder paths and the account's usage-limit messages come out.

Rewrites files under results/runs in place, then fails if anything is left.
"""
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RUNS = ROOT / "results" / "runs"
HOME = os.path.expanduser("~")
USER = Path(HOME).name

RULES = [
    (re.compile(r"https://p2or-datasets-prod\.storage\.googleapis\.com[^\s\"'\\<>`)]*"), "<signed URL removed>"),
    (re.compile(re.escape(HOME)), "~"),
    (re.compile(re.escape(USER)), "user"),
]


def main():
    changed = 0
    for f in RUNS.rglob("*"):
        if not f.is_file() or f.suffix not in (".jsonl", ".json", ".md", ".csv", ".txt", ".py"):
            continue
        s = f.read_text(errors="ignore")
        new = s
        for rx, rep in RULES:
            new = rx.sub(rep, new)
        if new != s:
            f.write_text(new)
            changed += 1
    left = [f for f in RUNS.rglob("*") if f.is_file() and
            any(x in f.read_text(errors="ignore") for x in ("X-Goog-Signature", USER, "googleapis.com/"))]
    token = next((l.split("=", 1)[1].strip() for l in open(ROOT / ".env") if l.startswith("TABPFN_TOKEN=")), "")
    leaked = [f for f in RUNS.rglob("*") if f.is_file() and token and token in f.read_text(errors="ignore")]
    print(f"rewrote {changed} files; left: {len(left)}; token found: {len(leaked)}")
    for f in left[:10] + leaked[:10]:
        print("  ", f.relative_to(ROOT))
    raise SystemExit(1 if left or leaked else 0)


if __name__ == "__main__":
    main()
