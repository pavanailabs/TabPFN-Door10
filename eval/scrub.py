"""Clean saved runs before they are published: signed upload and download URLs
(whole or split into parts), home-folder paths, and Claude account messages.

Compresses transcripts, rewrites files under results/runs and the logs and
run tables in results/ in place, then fails if anything is left.
"""
import gzip
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RUNS = ROOT / "results" / "runs"
HOME = os.path.expanduser("~")
USER = Path(HOME).name
TEXT = (".jsonl", ".json", ".md", ".csv", ".txt", ".py", ".gz")

RULES = [
    (re.compile(r"https://p2or-datasets-prod\.storage\.googleapis\.com/[^\s\"'\\<>`)]*"), "<signed URL removed>"),
    (re.compile(r"X-Goog-(?:Algorithm|Credential|Date|Expires|SignedHeaders|Signature)=[^&\s\"'\\]*"),
     "<signed part removed>"),
    (re.compile(re.escape(HOME)), "~"),
    (re.compile(re.escape(USER)), "user"),
]
CHECKS = ("X-Goog-Signature", "X-Goog-Credential", USER, "googleapis.com/", "spend limit", "usage_limit",
          "claude.ai/admin")


def read(f):
    return gzip.decompress(f.read_bytes()).decode(errors="ignore") if f.suffix == ".gz" else f.read_text(errors="ignore")


def write(f, s):
    if f.suffix == ".gz":
        f.write_bytes(gzip.compress(s.encode(), compresslevel=9, mtime=0))
    else:
        f.write_text(s)


def main():
    for f in list(RUNS.rglob("transcript.jsonl")):
        f.with_suffix(".jsonl.gz").write_bytes(gzip.compress(f.read_bytes(), compresslevel=9, mtime=0))
        f.unlink()
    files = [f for f in RUNS.rglob("*") if f.is_file() and f.suffix in TEXT]
    files += [f for f in RUNS.parent.glob("*") if f.suffix in (".log", ".csv")]
    changed = 0
    for f in files:
        s = read(f)
        new = s
        for rx, rep in RULES:
            new = rx.sub(rep, new)
        if new != s:
            write(f, new)
            changed += 1
    token = next((l.split("=", 1)[1].strip() for l in open(ROOT / ".env") if l.startswith("TABPFN_TOKEN=")), "")
    left = [f for f in files if any(x in read(f) for x in CHECKS + ((token,) if token else ()))]
    print(f"rewrote {changed} files; left: {len(left)}")
    for f in left[:10]:
        print("  ", f.relative_to(ROOT))
    raise SystemExit(1 if left else 0)


if __name__ == "__main__":
    main()
