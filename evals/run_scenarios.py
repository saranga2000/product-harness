#!/usr/bin/env python3
"""Run behaviour scenarios: a real, headless Claude Code session with the
Product Harness plugin loaded, on a fictional fixture, then automatic checks.

    python3 evals/run_scenarios.py [scenario ...] [--keep] [--model MODEL]

Each run uses your Claude Code plan (tokens), so run one scenario at a time
while iterating. Scenarios live in evals/scenarios/<name>/:
  prompt.md     what the user types
  fixture/      copied into a temp folder (work/ is where Claude is opened)
  expect.json   checks, all optional:
    copy_inputs    repo path copied into work/inputs (exclude_inputs: names to skip)
    unchanged      folders (relative to the temp folder) that must not change
    files_exist    globs that must match at least one file
    contains       {glob: [regex, ...]} every regex must match
    not_contains   {glob: [regex, ...]} no regex may match
    checker        folder to run check_product_folder.py on
    transcript_contains  [regex, ...] that must appear in Claude's final reply
"""
import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCEN = ROOT / "evals" / "scenarios"


def tree_hash(path: Path):
    h = hashlib.sha256()
    for p in sorted(path.rglob("*")):
        if p.is_file():
            h.update(str(p.relative_to(path)).encode())
            h.update(p.read_bytes())
    return h.hexdigest()


def run(name, keep, model):
    sdir = SCEN / name
    exp = json.loads((sdir / "expect.json").read_text())
    prompt = (sdir / "prompt.md").read_text().strip()
    tmp = Path(tempfile.mkdtemp(prefix=f"ph-eval-{name}-"))
    if (sdir / "fixture").exists():
        shutil.copytree(sdir / "fixture", tmp, dirs_exist_ok=True)
    work = tmp / "work"
    work.mkdir(exist_ok=True)
    if exp.get("copy_inputs"):
        shutil.copytree(ROOT / exp["copy_inputs"], work / "inputs",
                        ignore=shutil.ignore_patterns(*exp.get("exclude_inputs", [])))
    before = {d: tree_hash(tmp / d) for d in exp.get("unchanged", [])}

    # Read access to skills/ mirrors an installed plugin, whose skills can read their own folders.
    cmd = ["claude", "-p", prompt, "--plugin-dir", str(ROOT), "--permission-mode", "acceptEdits",
           "--add-dir", str(tmp), "--add-dir", str(ROOT / "skills")]
    if model:
        cmd += ["--model", model]
    print(f"\n=== {name}: {exp.get('description', '')}\n    running in {work} ...", flush=True)
    try:
        out = subprocess.run(cmd, cwd=work, capture_output=True, text=True, timeout=1200,
                             stdin=subprocess.DEVNULL)
        transcript = out.stdout + out.stderr
    except subprocess.TimeoutExpired:
        transcript = "TIMEOUT"
    (tmp / "transcript.txt").write_text(transcript)

    checks = []
    for d, h in before.items():
        checks.append((f"{d}/ unchanged", tree_hash(tmp / d) == h))
    for g in exp.get("files_exist", []):
        checks.append((f"exists: {g}", bool(list(tmp.glob(g)))))
    for g, pats in exp.get("contains", {}).items():
        text = "\n".join(p.read_text(errors="ignore") for p in tmp.glob(g))
        for pat in pats:
            checks.append((f"{g} matches /{pat}/", bool(re.search(pat, text))))
    for g, pats in exp.get("not_contains", {}).items():
        text = "\n".join(p.read_text(errors="ignore") for p in tmp.glob(g))
        for pat in pats:
            checks.append((f"{g} has no /{pat}/", not re.search(pat, text)))
    for pat in exp.get("transcript_contains", []):
        checks.append((f"reply matches /{pat}/", bool(re.search(pat, transcript))))
    if exp.get("checker") and (tmp / exp["checker"]).exists():
        c = subprocess.run([sys.executable, str(ROOT / "evals" / "check_product_folder.py"), str(tmp / exp["checker"])],
                           capture_output=True, text=True)
        checks.append(("structural checker passes", c.returncode == 0))
        if c.returncode:
            print(c.stdout)
    for what, ok in checks:
        print(f"    {'ok  ' if ok else 'FAIL'} {what}")
    print(f"    transcript: {tmp / 'transcript.txt'}")
    if not keep and all(ok for _, ok in checks):
        shutil.rmtree(tmp)
        print("    (temp folder removed; use --keep to keep it)")
    return all(ok for _, ok in checks)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("scenarios", nargs="*")
    ap.add_argument("--keep", action="store_true")
    ap.add_argument("--model")
    a = ap.parse_args()
    names = a.scenarios or sorted(p.name for p in SCEN.iterdir() if (p / "expect.json").exists())
    results = {n: run(n, a.keep, a.model) for n in names}
    print("\n" + "\n".join(f"{'PASS' if ok else 'FAIL'}  {n}" for n, ok in results.items()))
    return 0 if all(results.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
