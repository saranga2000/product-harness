---
initiative: export-reliability
stage: validate
version: 2
status: draft
playbook: scaling-feature
inputs: [02-hypotheses.md, decisions.md]
updated: 2026-12-05
---

# Validation plan: Export reliability

## Context
Customers' analysts can't reliably export large amounts of data from our analytics product, and nobody controls who exports personal data. `02-hypotheses.md` lists seven bets; this plan tests them, using data we already have first.

## Where we are
T1, T2, T3 and T5 are back and scored in [results.md](results.md): H1, H3 (over H4) and H5 confirmed; H2 inconclusive. T6 can start; T4 waits on instrumentation and becomes the staged rollout.

## Tests

| Test | Hypothesis | Kit | Status | Owner | Target | Success → / Kill → |
|---|---|---|---|---|---|---|
| D1–D4 | H1, H3, H4 | [data-checks.md](data-checks.md) | **done** | harness | 2026-12-05 | see results there |
| T1 | H1 (riskiest) | [data-checks.md](data-checks.md#queries-for-the-data-team-t1-t3-g3-g4) | **done: confirmed** | Data | +1 day | Initiative priority / bug-sized fix (H4) |
| T3 | H3 vs H4 | [data-checks.md](data-checks.md#queries-for-the-data-team-t1-t3-g3-g4) + engineering review | **done: confirmed (H3)** | Data + Eng | +1 day | Pick H3 or H4 / back to discover |
| T2 | H2 | CRM notes + 3 account-manager calls | **done: inconclusive** | PM + Sales | +1 week | Revenue case / narrow to H5 |
| T5 | H5 | [review-checklist.md](review-checklist.md) | **done: confirmed** | PM + Security + Legal | +1 week | Governance in v1 / escalate renewal |
| T6 | H6 | [fake-door.md](fake-door.md) | ready (T1 passed) | PM + Eng | +4 weeks | Paid add-on / drop P3 |
| T4 | H3, H7 | [experiment.md](experiment.md) | waiting on instrumentation; becomes the staged rollout | Eng | +6 weeks | Roll out / revisit |

## Next
1. Engineering adds the `export_completed` event (needed by T4 and the H7 guardrail) and fixes the export-preview crash [DOC-04].
2. PM launches T6 (fake door) for 3 weeks.
3. G3 (bot exports): data team to keep session logs longer than 14 days, or drop G3.

## Checklist (scaling-feature, validate), so far
- ✅ Existing data was queried before proposing new experiments: D1–D4 run; T1/T3 are queries, not experiments
- ✅ Experiment designs name the metric, the population, the duration and the stop rule: [experiment.md](experiment.md)
- ⚠️ Evidence bar to leave validate: problem size estimated with source (34% of Ent + MM ARR); H3's effect and the guardrail wait on T4. See [results.md](results.md#checklist-scaling-feature-validate)

**Decision point:** see [results.md](results.md#decision) and `decisions.md`.
