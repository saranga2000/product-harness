#!/usr/bin/env python3
"""Check a Product Harness product folder against the shared conventions.

No AI calls, standard library only. Use it on the example, on your own
product folder, or on the output of an eval run:

    python3 evals/check_product_folder.py <path to product/ or one initiative folder>

Prints FAIL / WARN / ok per check and exits 1 if anything FAILs.
"""
import re
import sys
from pathlib import Path

ID = re.compile(r"\b(INT|TKT|MET|SRV|CMP|DOC|EXP|USR|COD|SCR|BAS)-\d+\b")
FM_KEYS = ("initiative", "stage", "version", "status", "updated")
STAGE_FILES = ["01-insights.md", "02-hypotheses.md", "03-validation/plan.md", "03-validation/results.md",
               "05-prd.md", "08-spec/SPEC.md", "08-spec/tasks.md"]
# decision-point stage -> (file that proves the stage ran, file that proves the next stage started, word in decisions.md)
DECISIONS = {
    "ph-discover-problems": ("01-insights.md", "02-hypotheses.md", "discover"),
    "ph-generate-hypotheses": ("02-hypotheses.md", "03-validation", "hypothes"),
    "ph-validate-hypotheses": ("03-validation/results.md", "05-prd.md", "validate"),
    "ph-review-prd": ("06-reviews", "08-spec", "review"),
}

results = []


def report(level, where, msg):
    results.append((level, where, msg))


def front_matter(text):
    if not text.startswith("---"):
        return None
    end = text.find("\n---", 3)
    if end == -1:
        return None
    fm = {}
    for line in text[3:end].splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip()
    return fm


def table_rows(text, heading):
    """Rows (as cell lists) of the first table under a '## heading' section."""
    m = re.search(rf"^##\s+{re.escape(heading)}.*?$(.*?)(?=^##\s|\Z)", text, re.M | re.S)
    if not m:
        return []
    rows = [l for l in m.group(1).splitlines() if l.strip().startswith("|")]
    return [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows[2:]]


def check_initiative(d: Path):
    name = d.name
    profile = (d / "profile.md").read_text(encoding="utf-8") if (d / "profile.md").exists() else ""
    if not profile:
        report("FAIL", name, "profile.md missing")
    playbook = (front_matter(profile) or {}).get("playbook", "")

    # evidence register
    reg_path = d / "evidence" / "index.md"
    registered = set()
    if reg_path.exists():
        for line in reg_path.read_text(encoding="utf-8").splitlines():
            m = re.match(r"\|\s*([A-Z]{3}-\d+)\s*\|", line)
            if m:
                registered.add(m.group(1))
    else:
        report("FAIL", name, "evidence/index.md missing")

    docs = {}
    for rel in STAGE_FILES + [str(p.relative_to(d)) for p in sorted((d / "06-reviews").glob("*.md"))]:
        p = d / rel
        if p.exists():
            docs[rel] = p.read_text(encoding="utf-8")

    versions = {}
    for rel, text in docs.items():
        fm = front_matter(text)
        if fm is None:
            report("FAIL", f"{name}/{rel}", "no front matter")
            continue
        missing = [k for k in FM_KEYS if k not in fm]
        if missing:
            report("FAIL", f"{name}/{rel}", f"front matter missing: {', '.join(missing)}")
        versions[rel] = fm.get("version", "")
        # cited evidence exists
        cited = {m.group(0) for m in ID.finditer(text)}
        unknown = sorted(cited - registered)
        if unknown:
            report("FAIL", f"{name}/{rel}", f"cites evidence not in the register: {', '.join(unknown)}")
        # writing conventions
        if rel.endswith(".md") and not rel.startswith("08-spec/tasks") and "## Context" not in text:
            report("WARN", f"{name}/{rel}", "no Context section (conventions §8)")
        if re.search(r"harness folder", text, re.I):
            report("FAIL", f"{name}/{rel}", "says 'harness folder' (it's the product folder)")
        if re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", text):
            report("WARN", f"{name}/{rel}", "contains something that looks like an email address")

    # staleness: inputs written as 'file (vN)' against the file's current version
    for rel, text in docs.items():
        fm = front_matter(text) or {}
        for f, v in re.findall(r"([\w./-]+\.md) \(v(\d+)\)", fm.get("inputs", "")):
            key = f if f in versions else None
            if key and versions[key] and versions[key] != v and fm.get("status") != "superseded":
                report("WARN", f"{name}/{rel}", f"built on {f} v{v}, which is now v{versions[key]} (stale?)")

    # decisions at decision points
    decisions = (d / "decisions.md").read_text(encoding="utf-8").lower() if (d / "decisions.md").exists() else ""
    pb_file = Path(__file__).resolve().parent.parent / "playbooks" / f"{playbook}.md"
    if pb_file.exists():
        pb = pb_file.read_text(encoding="utf-8")
        for stage, (ran, nxt, word) in DECISIONS.items():
            row = re.search(rf"^\|\s*{stage}\s*\|.*$", pb, re.M)
            if row and "**yes" in row.group(0) and (d / ran).exists() and (d / nxt).exists():
                if not re.search(rf"^##.*{word}", decisions, re.M):
                    report("FAIL", name, f"{stage} is a decision point and the next stage exists, but decisions.md has no '{word}' decision")
    elif playbook:
        report("WARN", name, f"playbook '{playbook}' not found; decision checks skipped")

    # PRD requirements trace
    prd = docs.get("05-prd.md", "")
    p0 = set()
    all_r = set()
    for cells in table_rows(prd, "Requirements"):
        if len(cells) < 4 or not re.match(r"R\d+", cells[0]):
            continue
        all_r.add(cells[0])
        if cells[1].upper().startswith("P0"):
            p0.add(cells[0])
            traces = cells[3]
            if not (ID.search(traces) or re.search(r"\bH\d+|\bP\d+|\[", traces) or "assumption" in traces.lower()):
                report("FAIL", f"{name}/05-prd.md", f"{cells[0]} is P0 but traces to nothing")
            elif "assumption" in traces.lower() and not (ID.search(traces) or re.search(r"\bH\d+", traces)):
                report("WARN", f"{name}/05-prd.md", f"{cells[0]} is P0 and rests only on an assumption")
    if prd and not p0:
        report("WARN", f"{name}/05-prd.md", "no P0 requirements found in a '## Requirements' table")

    # acceptance tests cover every P0, and only real requirements
    feat = d / "08-spec" / "acceptance.feature"
    if feat.exists() and prd:
        tags = set(re.findall(r"@(R\d+)", feat.read_text(encoding="utf-8")))
        for r in sorted(p0 - tags, key=lambda s: int(s[1:])):
            report("FAIL", f"{name}/08-spec/acceptance.feature", f"no scenario for P0 requirement {r}")
        for r in sorted(tags - all_r, key=lambda s: int(s[1:])):
            report("FAIL", f"{name}/08-spec/acceptance.feature", f"scenario tagged {r}, which isn't in the PRD")
    tasks = docs.get("08-spec/tasks.md", "")
    if tasks and prd:
        for r in sorted(set(re.findall(r"\*\*Serves:\*\*[^\n·]*?(R\d+)", tasks)) - all_r):
            report("FAIL", f"{name}/08-spec/tasks.md", f"task serves {r}, which isn't in the PRD")
        for block in re.split(r"^## (?=T-\d+)", tasks, flags=re.M)[1:]:
            if "**Fixed when:**" not in block or "- [" not in block.split("**Fixed when:**", 1)[-1]:
                report("FAIL", f"{name}/08-spec/tasks.md", f"{block.split(':')[0]} has no 'Fixed when' checks")

    if not (d / "changelog.md").exists() or not (d / "changelog.md").read_text(encoding="utf-8").strip():
        report("WARN", name, "changelog.md missing or empty")


def check_status(root: Path, initiatives):
    st = root / "STATUS.md"
    if not st.exists():
        if (root / "product.md").exists() or initiatives:
            report("WARN", "STATUS.md", "missing (conventions §11; the next skill run creates it)")
        return
    text = st.read_text(encoding="utf-8")
    fm = front_matter(text) or {}
    for k in ("product", "updated", "checked"):
        if k not in fm:
            report("FAIL", "STATUS.md", f"front matter missing: {k}")
    for sec in ("Where you are", "Open work", "Initiatives", "Log"):
        if not re.search(rf"^##\s+{sec}\b", text, re.M):
            report("FAIL", "STATUS.md", f"no '## {sec}' section")
    m = re.search(r"^##\s+Where you are\s*$(.*?)(?=^##\s|\Z)", text, re.M | re.S)
    if m:
        lines = [l for l in m.group(1).splitlines() if l.strip()]
        if len(lines) != 4:
            report("FAIL", "STATUS.md", f"'Where you are' should be the 4 footer lines, found {len(lines)}")
        elif "[" not in lines[0]:
            report("FAIL", "STATUS.md", "first line doesn't mark the current place with [ ]")
    # every initiative appears; every unverified issue appears; nothing claimed done without a verify entry
    listed = {r[0] for r in table_rows(text, "Initiatives") if r}
    for d in initiatives:
        if d.name not in listed:
            report("FAIL", "STATUS.md", f"initiative {d.name} not listed")
    issues = root / "issues.md"
    if issues.exists():
        itext = issues.read_text(encoding="utf-8")
        for block in re.split(r"^## (?=ISS-\d+)", itext, flags=re.M)[1:]:
            iid = re.match(r"ISS-\d+", block).group(0)
            verified = re.search(r"(?im)status:\**\s*verified|^\s*-\s*\d{4}-\d{2}-\d{2}:?\s*verified", block)
            rows = [l for l in text.splitlines() if l.startswith("|") and iid in l]
            if not verified and not rows:
                report("FAIL", "STATUS.md", f"{iid} is not verified but isn't in Open work")
            if not verified and any(re.search(r"(?i)\|\s*(fixed|verified|done)\s*\|", r) for r in rows):
                report("FAIL", "STATUS.md", f"{iid} shown as done, but issues.md has no verified entry")


def check_product(root: Path):
    base = root / "baseline.md"
    if base.exists():
        text = base.read_text(encoding="utf-8")
        fm = front_matter(text)
        if fm is None:
            report("FAIL", "baseline.md", "no front matter")
        listed = set(re.findall(r"^\|\s*([A-Z]{3}-\d+)\s*\|", text, re.M))
        unknown = sorted({m.group(0) for m in ID.finditer(text)} - listed)
        if unknown:
            report("FAIL", "baseline.md", f"cites sources not in its Sources table: {', '.join(unknown)}")
    issues = root / "issues.md"
    if issues.exists():
        text = issues.read_text(encoding="utf-8")
        for block in re.split(r"^## (?=ISS-\d+)", text, flags=re.M)[1:]:
            iid = re.match(r"ISS-\d+", block).group(0)
            after = re.split(r"(?im)^(?:#+\s*|\*\*)fixed when\b.*$", block, maxsplit=1)
            if len(after) < 2 or not re.search(r"^\s*(?:- \[|[-*] |\d+\.)", after[1], re.M):
                report("FAIL", f"issues.md/{iid}", "no 'Fixed when' checks")


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    root = Path(sys.argv[1]).resolve()
    initiatives = [root] if (root / "profile.md").exists() else sorted(p.parent for p in root.glob("*/profile.md"))
    if not initiatives and not (root / "product.md").exists():
        print(f"No initiative (profile.md) or product.md found under {root}")
        return 2
    if (root / "product.md").exists() or (root / "issues.md").exists():
        check_product(root)
    for d in initiatives:
        check_initiative(d)
    if not (root / "profile.md").exists():
        check_status(root, initiatives)
    fails = [r for r in results if r[0] == "FAIL"]
    for level, where, msg in sorted(results, key=lambda r: (r[0] != "FAIL", r[1])):
        print(f"{level:4}  {where}: {msg}")
    print(f"\n{len(initiatives)} initiative(s) checked: {len(fails)} fail, {len(results) - len(fails)} warn")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
