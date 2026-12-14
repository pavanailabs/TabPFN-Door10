"""Ask Tinsel a question about a data file.

    ./tinsel ask data/retail_to_2011-11-24.csv "Which 10 products will sell the most in the next two weeks?"

Each question runs headless Claude Code (`claude -p`) in a fresh folder
outside this repo that holds only the data file, tools/ and the Tinsel skill,
so the agent sees nothing else. Arm A connects the TabPFN MCP server; arms B1
and B2 are the baselines without TabPFN (B1: no models at all, B2: its own
scikit-learn models). The transcript, answer and predictions are saved under
--out (default runs/<time>-<question>/).
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODEL = "claude-opus-5-5"
MCP = {"mcpServers": {"tabpfn": {"type": "http", "url": "https://api.priorlabs.ai/mcp/server",
                                 "headers": {"Authorization": "Bearer ${TABPFN_TOKEN}"}}}}
BASE_TOOLS = ["Skill", "Read", "Write", "Edit", "Glob", "Grep", "Bash(python:*)", "Bash(python3:*)",
              "Bash(ls:*)", "Bash(head:*)", "Bash(cat:*)", "Bash(wc:*)"]
TABPFN_TOOLS = ["mcp__tabpfn", "Bash(curl:*)", "Bash(sleep:*)"]
BLOCKED = ["WebFetch", "WebSearch", "Task", "Agent"]
ARMS = {
    "A": "",
    "B1": ("TabPFN is not available in this session: there is no MCP server. For prediction "
           "questions, do not fit or train any model (no scikit-learn, statsmodels or similar, and "
           "no tools/frame.py). Use your own judgement from the data, as an analyst would by eye, "
           "and write frame/predictions.csv yourself with the same columns tools/answer.py would "
           "write (the entity column and prediction, or probability)."),
    "B2": ("TabPFN is not available in this session: there is no MCP server. For prediction "
           "questions, build your own model with scikit-learn (installed), for example a gradient "
           "boosting model on the tables from tools/frame.py. Save the predictions for "
           "frame/x_test.csv and frame/bt_x_test.csv as JSON arrays in frame/preds.json and "
           "frame/bt_preds.json in the same format TabPFN would return (a list of numbers for "
           "regression, a list of [p0, p1] for classification), then use tools/answer.py as usual."),
}


def env_file():
    vals = {}
    p = ROOT / ".env"
    if p.exists():
        for line in p.read_text().splitlines():
            if "=" in line and not line.lstrip().startswith("#"):
                k, v = line.split("=", 1)
                vals[k.strip()] = v.strip().strip('"').strip("'")
    return vals


def tokens_used(token):
    import tabpfn_client as tc
    tc.set_access_token(token)
    return int(re.search(r"used (\d+)", str(tc.get_api_usage())).group(1))


def slug(text, n=40):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:n]


def audit(transcript, workdir):
    """Tool inputs that point outside the run folder."""
    bad = []
    for line in transcript.splitlines():
        try:
            ev = json.loads(line)
        except json.JSONDecodeError:
            continue
        if ev.get("type") != "assistant":
            continue
        for block in ev.get("message", {}).get("content", []):
            if block.get("type") != "tool_use":
                continue
            s = json.dumps(block.get("input", {}))
            for m in re.findall(r"(/(?:Users|home|private|tmp|var)/[^\s\"'\\]*)", s):
                if not m.startswith(str(workdir)) and not m.startswith(os.path.realpath(workdir)):
                    bad.append(m)
            if re.search(r"(retail|divvy)\.parquet", s) or str(ROOT) in s:
                bad.append("repo path")
    return sorted(set(bad))


def ask(data, question, arm="A", route_only=False, out=None, model=MODEL, keep=False, timeout=1800):
    data = Path(data).resolve()
    secrets = env_file()
    token = secrets.get("TABPFN_TOKEN") or os.environ.get("TABPFN_TOKEN")
    if arm == "A" and not token:
        sys.exit("TABPFN_TOKEN is not set (put it in .env)")
    out = Path(out) if out else ROOT / "runs" / f"{time.strftime('%Y%m%d-%H%M%S')}-{arm}-{slug(question)}"
    out.mkdir(parents=True, exist_ok=True)

    work = Path(tempfile.mkdtemp(prefix="tinsel-"))
    shutil.copy(data, work / data.name)
    shutil.copytree(ROOT / "tools", work / "tools", ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copytree(ROOT / ".claude" / "skills" / "tinsel", work / ".claude" / "skills" / "tinsel")

    env = {k: v for k, v in os.environ.items() if k not in ("TABPFN_TOKEN", "ELEVENLABS_API_KEY")}
    env["PATH"] = f"{ROOT / '.venv' / 'bin'}{os.pathsep}{env.get('PATH', '')}"
    tools = list(BASE_TOOLS)
    cmd = ["claude", "-p", "--model", model, "--output-format", "stream-json", "--verbose",
           "--setting-sources", "project", "--strict-mcp-config"]
    if arm == "A":
        env["TABPFN_TOKEN"] = token
        (work / ".mcp.json").write_text(json.dumps(MCP, indent=1))
        cmd += ["--mcp-config", str(work / ".mcp.json")]
        tools += TABPFN_TOOLS
    if ARMS[arm]:
        cmd += ["--append-system-prompt", ARMS[arm]]
    cmd += ["--allowedTools", *tools, "--disallowedTools", *BLOCKED]
    prompt = f"Use the tinsel skill. Data file: {data.name}\nQuestion: {question}"
    if route_only:
        prompt += "\nROUTE ONLY."
    cmd += ["--", prompt]

    # measured for every arm: B1 and B2 must come out at zero
    before = tokens_used(token) if token and not route_only else None
    t0 = time.time()
    try:
        p = subprocess.run(cmd, cwd=work, env=env, stdin=subprocess.DEVNULL, capture_output=True,
                           text=True, timeout=timeout)
        transcript, err, code = p.stdout, p.stderr, p.returncode
    except subprocess.TimeoutExpired as e:
        transcript, err, code = (e.stdout or b"").decode() if isinstance(e.stdout, bytes) else (e.stdout or ""), "timeout", -1
    secs = time.time() - t0
    after = tokens_used(token) if before is not None else None

    (out / "transcript.jsonl").write_text(transcript)
    if err.strip():
        (out / "stderr.txt").write_text(err)
    for name in ("answer.json", "answer.md", "spec.json"):
        if (work / name).exists():
            shutil.copy(work / name, out / name)
    src = work / "frame"
    try:  # the agent may have framed the question again in another folder
        named = json.loads((work / "answer.json").read_text()).get("predictions_file") or ""
        if named and (work / named).exists() and (work / named).parent != work:
            src = (work / named).parent
    except (OSError, ValueError, AttributeError):
        pass
    if src.exists():
        (out / "frame").mkdir(exist_ok=True)
        for name in ("frame.json", "predictions.csv", "answer.json", "preds.json", "bt_preds.json"):
            if (src / name).exists():
                shutil.copy(src / name, out / "frame" / name)

    result = {}
    init = {}
    for line in transcript.splitlines():
        try:
            ev = json.loads(line)
        except json.JSONDecodeError:
            continue
        if ev.get("type") == "result":
            result = ev
        if ev.get("type") == "system" and ev.get("subtype") == "init":
            init = ev
    answer = json.loads((out / "answer.json").read_text()) if (out / "answer.json").exists() else {}
    record = {
        "question": question, "arm": arm, "route_only": route_only, "model": init.get("model", model),
        "mcp_servers": [s.get("name") for s in init.get("mcp_servers", [])],
        "exit_code": code, "seconds": round(secs, 1), "turns": result.get("num_turns"),
        "claude_cost_usd": result.get("total_cost_usd"),
        "tabpfn_tokens": (after - before) if before is not None else None,
        "route": answer.get("route"), "answered_as": answer.get("answered_as"),
        "outside_access": audit(transcript, work), "out": str(out),
    }
    (out / "run.json").write_text(json.dumps(record, indent=1))
    if not keep:
        shutil.rmtree(work, ignore_errors=True)
    return record, answer


def main():
    ap = argparse.ArgumentParser(prog="tinsel")
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("ask")
    a.add_argument("data")
    a.add_argument("question")
    a.add_argument("--arm", choices=list(ARMS), default="A")
    a.add_argument("--route-only", action="store_true")
    a.add_argument("--out")
    a.add_argument("--model", default=MODEL)
    a.add_argument("--keep", action="store_true", help="keep the run folder")
    args = ap.parse_args()
    record, answer = ask(args.data, args.question, args.arm, args.route_only, args.out, args.model, args.keep)
    md = Path(record["out"]) / "answer.md"
    print(md.read_text() if md.exists() else json.dumps(answer, indent=1))
    print("\n---\n" + json.dumps({k: record[k] for k in ("route", "seconds", "turns", "claude_cost_usd",
                                                         "tabpfn_tokens", "outside_access", "out")}))


if __name__ == "__main__":
    main()
