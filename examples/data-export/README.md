# Example: Data export reliability (fictional)

Every company, person and number here is made up.

## The scenario
**The company** sells a B2B analytics product: it records what people do in its customers' apps and websites (clicks, sign-ups, purchases) and shows dashboards about it. It has three pricing plans: **Enterprise** (large companies, $90k–$210k a year), **Mid-Market** ($25k–$45k) and **Growth** (small teams, under $10k).

**The feature in question is export.** Customers' analysts download their raw data as CSV files (spreadsheets) to use in Excel, Python or their own reporting tools: for Monday exec reports, marketing analysis, or sharing with outside agencies.

**What happened:** in February 2026, complaints about exports piled up. The product manager:
- ran three customer interviews: a VP of Analytics at a fintech company, a growth PM at an e-commerce company, and a compliance director at a health-data company
- pulled the month's export-related support tickets and in-app feedback
- got export success and failure statistics from the analytics team
- received an email from Sales leadership claiming export problems come up in most renewal conversations
- looked at how two competitors handle export

The PM now has a messy pile of evidence: real problems, loud one-off requests, a couple of bugs, and two sources that disagree. **The question for the harness:** what is actually going on, how big is it, and what do we still need to find out before deciding what to build?

## Inputs (`inputs/`)
| File | What it is |
|---|---|
| `interviews.txt` | Notes from the 3 customer interviews + unfiltered Slack / in-app feedback |
| `tickets.csv` | 14 support tickets (Feb 2026) with each customer's plan and annual value |
| `export-metrics.csv` | Weekly export attempts, successes and timeouts, grouped by export size |
| `account-usage-note.md` | Usage statistics from Analytics **and** a Sales claim that contradicts them |
| `competitor-notes.md` | How two competitors handle export |

## What to look for in the output
The harness's output for each stage is in `product/export-reliability/`:

| File | Stage | What it shows |
|---|---|---|
| `profile.md` | ph-start-initiative | The initiative framed as a problem (not a feature), and the playbook chosen (*scaling-feature*) with the reason |
| `evidence/index.md` | ph-start-initiative | Every source registered with an ID (`INT-01` = interview 1, `MET-01` = metrics file …) and a reliability rating |
| `01-insights.md` | ph-discover-problems | The analysis: see below |
| `02-hypotheses.md` | ph-generate-hypotheses | Seven testable bets, the riskiest one (how much revenue is affected), and a test for each with success and kill criteria fixed in advance |
| `03-validation/` | ph-validate-hypotheses | `plan.md` (status of every test), `data-checks.md` (checks already run on the metrics, plus queries for the data team), and ready-to-use kits: customer review call, fake-door button, staged experiment |
| `03-validation/results.md` | ph-validate-hypotheses (results) | Results from fictional query outputs, an engineering note, a renewal check and a customer call (`inputs/results/`), scored against criteria fixed beforehand: 3 confirmed, 1 inconclusive |
| `05-prd.md` | ph-write-prd | Full PRD (v2): background exports plus export controls in one release, metrics with baselines and guardrails, rejected options with reasons, revision notes |
| `06-reviews/` | ph-review-prd | `review-v1.md` (evidence check, checklist, six reviewers, 1 blocker → Revise) and `review-v2.md` (re-review → Ready) |
| `08-spec/` | ph-handoff-to-developers | `SPEC.md` (what to build, constraints, not in scope, questions to ask before building), `acceptance.feature` (11 plain-language tests), `tasks.md` (10 ordered tasks, each with a check) |
| `exports/` | ph-export-documents | The PRD as a Word reader copy (sources table, working notes in an appendix) and the spec as a draft |
| `../STATUS.md` (in `product/`) | every skill | Where things stand: the current phase, whose turn it is, open work and a dated log of every stage |
| `decisions.md` | all | Decisions only the user can make: Discover, Validate, two PRD reviews |
| `changelog.md` | all | What changed in which document, and why |

**In `01-insights.md`, notice how the harness:**
1. **Turns requests into problems.** "Send it to S3", "email me a link" and "notify me on Slack" become one problem: *large exports fail, so customers can't get their data out* (P1).
2. **Checks what people say against data.** Customers say exports time out; the metrics confirm it and show exactly where: above ~10k rows.
3. **Keeps a rare but serious problem.** Only 3 customers raised data-governance issues (P2), but one has a $210k renewal blocked on it, so it stays near the top.
4. **Flags the conflict instead of picking a side.** Analytics says 18% of enterprise *workspaces* export; Sales says ~40% of enterprise *accounts* export weekly (C1). The harness explains why they may differ and how to resolve it.
5. **Rejects noise, with reasons.** Weather data in exports and running Python inside the export dialog are dropped, each with a one-line reason.
6. **Names the gaps** that matter for the decision, each with the cheapest way to close it.
7. **Cites everything.** Every claim carries evidence IDs in [brackets]; anything without evidence is labelled an assumption.

**In `02-hypotheses.md` and `03-validation/`, notice how the harness:**
1. **Picks the riskiest bet, not the most exciting one.** Revenue affected (H1) goes first because Sales and analytics disagree by more than 2×, and the answer decides whether this is a priority at all.
2. **Puts a cheap option next to the expensive one.** Streaming exports capped at 100k rows (H4) would fix 85% of failures; background exports (H3) must earn their extra cost.
3. **Names what might get worse.** Making bulk export easier could make uncontrolled export of personal data easier (H7), so it gets a guardrail metric.
4. **Uses existing data before asking for anything.** Four checks run on the metrics file first; one of them already confirms the 60-second cutoff.
5. **Writes kits you can use as-is:** a real message to the customer, real button copy with honesty rules, an experiment with a stop rule.

## Try it yourself
In Claude Code or Cowork with the Product Harness plugin installed, from this folder:
```
/product-harness:ph-start-initiative Enterprise customers can't export data reliably (evidence in inputs/)
/product-harness:ph-discover-problems
/product-harness:ph-generate-hypotheses
/product-harness:ph-validate-hypotheses
```
Then compare your output with `product/export-reliability/`.
