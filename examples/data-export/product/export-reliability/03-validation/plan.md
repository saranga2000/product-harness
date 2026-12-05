---
initiative: export-reliability
stage: validate
version: 1
status: draft
playbook: scaling-feature
inputs: [02-hypotheses.md, decisions.md]
updated: 2026-12-05
---

# Validation plan: Export reliability

## Context
Customers' analysts can't reliably export large amounts of data from our analytics product, and nobody controls who exports personal data. `02-hypotheses.md` lists seven bets; this plan tests them, using data we already have first.

## Where we are
Existing data already **supports** two bets: large-export failures are steady and growing slightly, and they stop at the server's 60-second cutoff (D1, D2 in [data-checks.md](data-checks.md)). It **can't yet decide** the riskiest one, H1 (how much revenue is affected): that needs one warehouse query (T1). Nothing should be built until T1–T3 are back.

## Tests

| Test | Hypothesis | Kit | Status | Owner | Target | Success → / Kill → |
|---|---|---|---|---|---|---|
| D1–D4 | H1, H3, H4 | [data-checks.md](data-checks.md) | **done** | harness | 2026-12-05 | see results there |
| T1 | H1 (riskiest) | [data-checks.md](data-checks.md#queries-for-the-data-team-t1-t3-g3-g4) | planned | Data | +1 day | Initiative priority / bug-sized fix (H4) |
| T3 | H3 vs H4 | [data-checks.md](data-checks.md#queries-for-the-data-team-t1-t3-g3-g4) + engineering review | planned | Data + Eng | +1 day | Pick H3 or H4 / back to discover |
| T2 | H2 | CRM notes + 3 account-manager calls | planned | PM + Sales | +1 week | Revenue case / narrow to H5 |
| T5 | H5 | [review-checklist.md](review-checklist.md) | planned | PM + Security + Legal | +1 week | Governance in v1 / escalate renewal |
| T6 | H6 | [fake-door.md](fake-door.md) | waiting on T1 | PM + Eng | +4 weeks | Paid add-on / drop P3 |
| T4 | H3, H7 | [experiment.md](experiment.md) | waiting on T1–T3 + instrumentation | Eng | +6 weeks | Roll out / revisit |

## This week
1. Data team runs T1 and T3 queries.
2. PM books the T5 call with the INT-03 customer and the internal review.
3. PM asks Sales for the renewal list (T2).
4. Engineering adds the `export_completed` event (needed by T4 and the H7 guardrail).

## Checklist (scaling-feature, validate), so far
- ✅ Existing data was queried before proposing new experiments: D1–D4 run; T1/T3 are queries, not experiments
- ✅ Experiment designs name the metric, the population, the duration and the stop rule: [experiment.md](experiment.md)
- ⏳ Evidence bar to leave validate (impact estimate with range and source; guardrail metric for the main regression risk): guardrail defined; impact estimate waits on T1 + T4

**Decision point:** validate is a decision point in this playbook. It will be asked (Proceed / Pivot / Kill / Park) when results come back; nothing is decided yet.
