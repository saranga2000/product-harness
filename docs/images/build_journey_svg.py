"""Generates docs/images/user-journey.svg. Edit ROWS, then run: python3 docs/images/build_journey_svg.py"""
from pathlib import Path
from xml.sax.saxutils import escape as esc

MONO = "SFMono-Regular, Menlo, Consolas, monospace"
W, ROW_H, PHASE_H, TOP = 960, 78, 34, 122

# (phase, number, title, subtitle, command lines, box style, file, file note, decision lines, coming)
PHASES = [
    ("GET THE HARNESS · once", [
        ("0", "Install in your AI tool", "Claude Code, Cowork, VS Code…", ["/plugin marketplace add …", "/plugin install product-harness"], "dark", "nothing in your project yet", "the ph-* skills appear in your tool", None, False),
    ]),
    ("SET UP YOUR PRODUCT · once per product, in chat", [
        ("1", "Set up the product", "new or existing, where code lives", ["/ph-setup-product"], "dark", "product/product.md", "product folder created, sources listed", None, False),
        ("2", "Baseline", "existing products: understand it first", ["/ph-baseline-product"], "dark", "product/baseline.md", "what it does today; docs vs code gaps", None, False),
    ]),
    ("DECIDE WHAT TO BUILD · per initiative", [
        ("3", "Start an initiative", "add notes, tickets, metrics, docs", ['/ph-start-initiative', '"my idea or problem"'], "dark", "product/<initiative>/", "profile.md, evidence/ with source IDs", None, False),
        ("4", "Discover", "what the evidence really says", ["/ph-discover-problems"], "dark", "01-insights.md", "real problems, confidence, conflicts, gaps", ["Proceed / Revise", "Kill / Park"], False),
        ("5", "Hypothesize", "what we're betting on", ["/ph-generate-hypotheses"], "dark", "02-hypotheses.md", "testable bets, riskiest first", ["Which bet to", "test first"], False),
        ("6", "Validate", "you run the tests, then report back", ["/ph-validate-hypotheses"], "dark", "03-validation/", "interview guide, fake door, results", ["Proceed / Pivot", "Kill"], False),
        ("7", "Define and review", "PRD, critiques from each function", ["/ph-write-prd", "/ph-review-prd"], "dark", "05-prd.md  06-reviews/", "every requirement traced to evidence", ["Proceed / Revise", "Kill / Park"], False),
    ]),
    ("BUILD · you or your developers, in any coding tool", [
        ("8", "Hand off and build", "Claude Code, Codex, Copilot, Cursor…", ["/ph-handoff-to-developers"], "dashed", "08-spec/", "spec, acceptance tests, task list", None, True),
    ]),
    ("LAUNCH AND LEARN · repeat", [
        ("9", "Ship, then feed back", "user feedback, updated metrics", ['"here is last month\'s data"', "/ph-discover-problems"], "light", "01-insights.md (v2)", "what changed; next iteration starts", ["Next", "iteration"], False),
    ]),
]


def text(x, y, s, size=12, fill="#64748b", weight=None, family=None, anchor=None):
    a = f' font-weight="{weight}"' if weight else ""
    a += f' font-family="{family}"' if family else ""
    a += f' text-anchor="{anchor}"' if anchor else ""
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}"{a}>{esc(s)}</text>'


def row(y, r):
    num, title, sub, cmds, style, file, note, decision, coming = r
    out = []
    if coming:
        out.append(f'<circle cx="60" cy="{y+38}" r="17" fill="#fff" stroke="#0f766e" stroke-width="2" stroke-dasharray="4 3"/>')
        out.append(text(60, y + 43, num, 14, "#0f766e", 700, anchor="middle"))
    else:
        out.append(f'<circle cx="60" cy="{y+38}" r="17" fill="#0f766e"/>')
        out.append(text(60, y + 43, num, 14, "#fff", 700, anchor="middle"))
    out.append(text(96, y + 34, title, 15, "#0f172a", 700))
    out.append(text(96, y + 53, "coming in v1" if coming else sub, 11.5, "#b45309" if coming else "#64748b", 600 if coming else None))
    fill, stroke, tcol = {"dark": ("#0f172a", "none", "#e2e8f0"), "light": ("#f1f5f9", "#cbd5e1", "#334155"), "dashed": ("#fff", "#0f172a", "#0f172a")}[style]
    dash = ' stroke-dasharray="5 4"' if style == "dashed" else ""
    out.append(f'<rect x="318" y="{y+12}" width="230" height="52" rx="8" fill="{fill}" stroke="{stroke}"{dash}/>')
    fam = None if style == "light" else MONO
    if len(cmds) == 1:
        out.append(text(330, y + 43, cmds[0], 12.5, tcol, family=fam))
    else:
        out.append(text(330, y + 34, cmds[0], 11.5, tcol, family=fam if cmds[0].startswith("/") else None))
        out.append(text(330, y + 53, cmds[1], 11.5, tcol, family=fam if cmds[1].startswith("/") else None))
    out.append(text(566, y + 34, file, 12.5, "#0f766e", family=MONO))
    out.append(text(566, y + 53, note, 11.5))
    if decision:
        out.append(f'<rect x="806" y="{y+18}" width="124" height="40" rx="20" fill="#fef3c7" stroke="#f59e0b"/>')
        out.append(text(868, y + 34, decision[0], 11, "#92400e", 600, anchor="middle"))
        out.append(text(868, y + 49, decision[1], 11, "#92400e", 600, anchor="middle"))
    return out


body, y, centers = [], TOP + 8, {}
for phase, rows in PHASES:
    body.append(f'<rect x="40" y="{y+6}" width="880" height="24" rx="6" fill="#f0fdfa"/>')
    body.append(text(52, y + 23, phase, 11, "#115e59", 700))
    y += PHASE_H
    for r in rows:
        centers[r[0]] = y + 38
        body += row(y, r)
        y += ROW_H
H = y + 70

# timeline and the learn loop (9 → 4)
lines = [f'<line x1="60" y1="{centers["0"]}" x2="60" y2="{centers["9"]}" stroke="#99f6e4" stroke-width="3"/>',
         f'<path d="M43,{centers["9"]} H24 V{centers["4"]} H38" fill="none" stroke="#f59e0b" stroke-width="2" stroke-dasharray="5 4" marker-end="url(#a)"/>']

head = [
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', Helvetica, Arial, sans-serif">',
    '<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#f59e0b"/></marker></defs>',
    f'<rect width="{W}" height="{H}" rx="16" fill="#fff"/><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="16" fill="none" stroke="#e2e8f0"/>',
    text(40, 46, "Using Product Harness, start to finish", 24, "#0f172a", 700),
    text(40, 72, "You talk to your AI tool. It writes product documents into your project and stops whenever a decision is yours.", 14, "#475569"),
]
cols = [(96, "STEP"), (318, "YOU TYPE"), (566, "YOU GET (IN YOUR PROJECT)"), (806, "YOU DECIDE")]
head += [text(x, 110, t, 11.5, "#64748b", 700) for x, t in cols]
foot = [f'<rect x="40" y="{H-52}" width="880" height="34" rx="8" fill="#f8fafc" stroke="#e2e8f0"/>',
        text(480, H - 30, "Anytime: /ph-help (what next?) · /ph-upgrade-product-harness (new skills) · coming: /ph-run-all-stages, /ph-export-documents", 12.5, "#334155", anchor="middle")]

svg = "\n".join(head + lines + body + foot + ["</svg>"]) + "\n"
Path(__file__).with_name("user-journey.svg").write_text(svg)
print("wrote user-journey.svg", W, "x", H)
