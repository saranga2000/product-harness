---
initiative: export-reliability
stage: start
version: 1
status: approved
playbook: scaling-feature
parent: none
updated: 2026-12-05
---

# Export reliability

## Problem (one sentence, no solution)
Enterprise and mid-market customers can't reliably get their data out of the product in bulk, which costs them hours of manual work each week, creates security and compliance risk, and puts renewals at risk.

## Profile
| Dimension | Value | Source |
|---|---|---|
| Audience | external customers | inferred (customer calls, tickets) |
| Product stage | scaling | inferred (paying enterprise base, usage analytics exist) |
| Type of work | feature (improve existing export) | inferred |
| Org context | startup (has Sales, Analytics, Support teams) | inferred |
| Reversibility | two-way door | default |
| Decision-maker | Head of Product | default |
| Deadline / forcing event | Q3 renewal of a $210k account blocked on export controls [INT-03] | evidence |

## Playbook
**scaling-feature**, chosen because this is an in-market product with real users, metrics and a team, improving an existing feature.

Overrides:
- none

## Stages ahead
ph-discover-problems → `01-insights.md` · ph-generate-hypotheses → `02-hypotheses.md` · ph-validate-hypotheses → `03-validation/` · ph-write-prd → `05-prd.md` · ph-review-prd → `06-reviews/` (UX, Eng, Data, GTM) · ph-handoff-to-developers → `08-spec/`

## Evidence so far
3 × INT, 2 × TKT, 2 × MET, 1 × DOC, 1 × CMP; see `evidence/index.md`.

Most useful next evidence:
- List of enterprise accounts renewing in the next 2 quarters with export complaints (from CRM / Sales)
- Export failures broken down by date range and by account, not only row count
