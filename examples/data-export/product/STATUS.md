---
product: data-export example (fictional analytics product)
updated: 2026-12-07 10:00 by ph-help
checked: "not checked: this fictional example has no code repo or tracker"
---

# Status: data-export example

## Where you are
 Set up (skipped in this example) → Decide ✅ → [ Build: handoff written ] → Launch & learn ⬜
 Now: export-reliability: 10 tasks waiting on the builder (no activity seen), 6 "needs a person" items, 0 decisions pending
 Builder's turn: work through 08-spec/tasks.md from T-01, naming the task ID in each commit · you, in parallel: the 6 "needs a person" items
 Then: ph-verify-fixes on the tasks → stage-1 rollout (25% of accounts) → results → Launch & learn

## Open work
| Item | State | Waiting on | Since | Last trace |
|---|---|---|---|---|
| T-01 to T-10 (export-reliability tasks) | open | builder | 2026-12-05 | not checked: no code repo |
| Data-processing terms cover stored export files | open | Legal | 2026-12-05 | — |
| Auditor's identifier field list, in writing | open | PM, from the customer | 2026-12-05 | — |
| Largest export to support (R1 limit) | open | Data | 2026-12-05 | — |
| Region rules for stored files | open | Privacy counsel | 2026-12-05 | — |
| Masked-value format | open | Design + PM | 2026-12-05 | — |
| The $210k account agrees to join stage 1 | open | PM / account manager | 2026-12-05 | — |
| T6 fake door ("Schedule export") | ready to run | the world (3 weeks) | 2026-12-05 | — |

## Initiatives
| Initiative | Phase / stage | Status | Waiting on | Next |
|---|---|---|---|---|
| export-reliability | Build: handoff written | PRD v2 approved; 08-spec v1 | builder | tasks T-01… → ph-verify-fixes |

## Log
- 2026-12-05 ph-export-documents: PRD v2 exported to Word (reader copy) and Google Docs; SPEC draft to Word
- 2026-12-05 ph-handoff-to-developers: 08-spec written: 11 acceptance scenarios, 10 tasks, 8 questions to ask before building
- 2026-12-05 ph-review-prd: review of PRD v2: ready; **decision: Proceed** (PRD approved)
- 2026-12-05 ph-write-prd: PRD v2 (blocker and 5 should-fix issues addressed)
- 2026-12-05 ph-review-prd: review of PRD v1: 1 blocker; **decision: Revise**
- 2026-12-05 ph-write-prd: PRD v1 written: background exports + export controls in one release
- 2026-12-05 ph-validate-hypotheses: results scored: H1, H3, H5 confirmed, H2 inconclusive; **decision: Proceed**
- 2026-12-05 ph-validate-hypotheses: data checks run; kits written for T1–T6
- 2026-12-05 ph-generate-hypotheses: 7 hypotheses; riskiest H1 (revenue touched)
- 2026-12-05 ph-discover-problems: 4 problems, 2 conflicts, 6 gaps; **decision: Proceed**
- 2026-12-05 ph-start-initiative: export-reliability started (scaling-feature playbook)
