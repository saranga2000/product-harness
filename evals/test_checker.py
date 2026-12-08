#!/usr/bin/env python3
"""Self-test for check_product_folder.py: plant known faults in a copy of the
example and make sure each one is caught. Standard library only.

    python3 evals/test_checker.py
"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXAMPLE = ROOT / "examples" / "data-export" / "product"
CHECKER = ROOT / "evals" / "check_product_folder.py"
INIT = "export-reliability"

# (what's planted, file, old text, new text, text the checker must print)
FAULTS = [
    ("evidence ID not in the register", "05-prd.md", "[MET-01, MET-03#t3, DOC-04]", "[MET-01, MET-99, DOC-04]", "MET-99"),
    ("P0 with no acceptance scenario", "08-spec/acceptance.feature", "@R4\n", "@R40\n", "no scenario for P0 requirement R4"),
    ("missing decision at a decision point", "decisions.md", "## 2026-12-05: Validate → Define", "## 2026-12-05: Something else", "no 'validate' decision"),
    ("'harness folder' wording", "01-insights.md", "## Context", "## Context\nSee the harness folder.", "harness folder"),
    ("task serving a requirement not in the PRD", "08-spec/tasks.md", "**Serves:** R9 (P1)", "**Serves:** R12 (P1)", "R12"),
    ("missing front matter key", "02-hypotheses.md", "status: draft\n", "", "front matter missing: status"),
    ("STATUS.md without its 'Where you are' lines", "../STATUS.md", "## Where you are\n", "## Where you are\n extra line\n", "should be the 4 footer lines"),
    ("STATUS.md missing an initiative", "../STATUS.md", "| export-reliability | Build", "| other-initiative | Build", "initiative export-reliability not listed"),
]


def run(path):
    p = subprocess.run([sys.executable, str(CHECKER), str(path)], capture_output=True, text=True)
    return p.returncode, p.stdout


def main():
    code, out = run(EXAMPLE)
    ok = code == 0
    print(f"{'ok  ' if ok else 'FAIL'} clean example passes" + ("" if ok else f"\n{out}"))
    for what, rel, old, new, expect in FAULTS:
        with tempfile.TemporaryDirectory() as tmp:
            dst = Path(tmp) / "product"
            shutil.copytree(EXAMPLE, dst)
            f = dst / INIT / rel
            text = f.read_text(encoding="utf-8")
            if old not in text:
                print(f"FAIL {what}: test setup text not found in {rel}")
                ok = False
                continue
            f.write_text(text.replace(old, new, 1), encoding="utf-8")
            code, out = run(dst)
            caught = code == 1 and expect in out
            ok &= caught
            print(f"{'ok  ' if caught else 'FAIL'} catches: {what}" + ("" if caught else f"\n{out}"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
