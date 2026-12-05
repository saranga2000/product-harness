---
initiative: export-reliability
stage: review
version: 1
status: approved
playbook: scaling-feature
inputs: [05-prd.md (v2), 06-reviews/review-v1.md, evidence/index.md]
updated: 2026-12-05
---

# Review of PRD v2: Export reliability

## Context
Re-review after the Revise decision on v1. Checks each v1 issue against the v2 Revision notes, then looks for anything new the changes introduced. Same six simulated reviewers.

## Verdict
**Ready.** The blocker is resolved in the design (admins can tag any column) and, for the $210k customer, turned into a dependency with an owner that must be met before stage 1. All five should-fix issues are addressed. One new point to consider: column tagging adds scope that the 9-week estimate didn't include.

## Earlier issues
| # from v1 | Addressed / declined / deferred | Still a problem? |
|---|---|---|
| 1 blocker: masking field list | Addressed (R5 + dependency) | No, provided the field list arrives before stage 1. Listed in Dependencies |
| 2 unsourced row limit | Addressed (limit set from data; Risks) | No |
| 3 metric vs baseline | Addressed | No: both now count finished exports |
| 4 preview crash as a requirement | Addressed (moved to issues) | No |
| 5 small stage-1 sample | Addressed (25%, pooled guardrail) | No; v2 notes it differs from the T4 kit (10%) |
| 6 masking not visible | Addressed (R5) | No |
| 7 10k-row line | Deferred to technical design | Acceptable |
| 8 R9 priority | Declined, with a counter-metric instead | Acceptable: the declined reason is stated and measured |
| 9 permission changes not logged | Addressed (R6) | No |
| 10 packaging | Deferred, owner and date | Acceptable |
| 11 written date | Addressed (Risks) | No |

## New issues
| # | Severity | Issue | PRD section | Raised by | Suggested change |
|---|---|---|---|---|---|
| 12 | consider | Letting admins tag any column (R5) is new work that the ~9-week estimate [DOC-04] didn't include | R5; Risks (estimate) | Engineering | Include tagging in the technical-design estimate due 2026-04-17 (already a Risks row) |

## Evidence check (changed claims only)
| PRD claim | Cited | What the evidence says | OK? |
|---|---|---|---|
| Stage 1 ≈ 15 accounts, ~430 large exports | MET-03#t3 | 25% of 59 accounts ≈ 15; 6,976 exports in 8 weeks → ~436 in 2 weeks at 25% | ✅ |
| Email, phone and name are already tagged | MET-03#g4 | G4 counted exports with columns "tagged as email, phone or name" | ✅ |
| Field list was asked in T5 but isn't in DOC-02 | review-checklist.md Q3, DOC-02 | Q3 asked; DOC-02 confirms requirements, lists no fields | ✅ |

## Checklist (scaling-feature, define)
- ✅ ⛔ Every P0 requirement cites evidence or a validated hypothesis
- ✅ Metrics with baselines; target and baseline defined the same way
- ✅ Impact and regression per requirement group
- ✅ Constraints before solutions
- ✅ Non-goals with reasons
- ✅ Risks each have an owner and a date

## Critiques (changes since v1 only)
- **Design:** masked exports are now labelled; satisfied.
- **Engineering:** see issue 12; otherwise satisfied.
- **Data:** satisfied; wants the R7 event owner named at handoff.
- **Go-to-market:** satisfied; packaging date noted.
- **Privacy & security:** satisfied, with the stage-1 dependency on the field list.
- **Legal:** satisfied.

## Take to real reviewers
Unchanged from v1: the customer's field list, the engineering estimate, data residency, packaging.

## Problems in the product itself
Unchanged from v1: the preview crash, the CSV comma bug and the Safari export button: raise with `ph-raise-issues`.
