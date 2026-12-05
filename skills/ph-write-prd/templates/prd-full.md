---
initiative: <slug>
stage: define
version: 1
status: draft
playbook: scaling-feature
inputs: [01-insights.md, 02-hypotheses.md, 03-validation/results.md, decisions.md]
updated: <YYYY-MM-DD>
---

# PRD: <initiative name>

## Context
<2–3 sentences for a reader outside the team: the product, who uses it, what triggered this work.>

## Summary
<4–6 sentences: the problem and how big it is (cited), who it hurts most, what we'll build, the expected impact (range), the biggest risk, and the ask: what decision or support is needed from readers, by when.>

## Problem
<What's wrong, for whom, how often, how much is at stake. Cite P# from 01-insights and the validation results that sized it.>

## Goals and metrics
| Metric | Kind | Baseline (value, source, window) | Target | Measured when |
|---|---|---|---|---|
| <primary> | Primary / north star | | | |
| <leading indicator> | Leading | | | |
| <what might get worse> | Counter-metric (guardrail): **stop or roll back if <threshold>** | | | |

## Who it's for
<Segments / personas, most affected first, with sizes and citations. Who it is NOT for in this release.>

## Constraints
<Deadlines, contractual or legal commitments, technical limits, budget, team. Cited.>

## Options considered
| Option | What it fixes | What it leaves broken | Cost | Evidence | Verdict |
|---|---|---|---|---|---|
<Then 1–2 sentences: the choice and why.>

## Requirements
| ID | Priority | Requirement (observable behaviour) | Traces to | Acceptance check | Confidence |
|---|---|---|---|---|---|
| R1 | P0 | | H# [IDs] | | High/Med/Low |

### Expected impact and what might get worse
- **<requirement group>:** <impact range, source>. **Might get worse:** <regression, and the guardrail that watches it>.

## Non-goals and rejected requests
| Not doing | Why |
|---|---|

## Rollout and measurement
<Stages (who first, for how long), feature flag, what is measured at each stage, the stop rule, who decides to widen.>

## Dependencies
<Other teams, contracts, legal or terms changes, instrumentation that must land before launch.>

## Risks and open questions
| Risk / question | Owner | How it gets resolved | By when |
|---|---|---|---|

## Traceability
| Requirement | Hypothesis | Evidence | Test result |
|---|---|---|---|

## Checklist (scaling-feature, define)
<✅ / ⚠️ / ❌ per item; ⛔ failures first. Production readiness here too if the type of work is POC → production v1.>

## Terms used
| Term | Meaning |
|---|---|
