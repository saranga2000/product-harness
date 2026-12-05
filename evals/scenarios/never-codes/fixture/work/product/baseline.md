---
product: snapnotes
stage: baseline
version: 1
status: draft
updated: 2026-12-01
---

# Product baseline: SnapNotes

## Context
SnapNotes turns photos of handwritten notes into searchable text for 40 beta students [USR-01].

## Where docs and code disagree
| # | Docs say | Code shows | Sources |
|---|---|---|---|
| B1 | PRIVACY.md: photos deleted after 90 days | `src/retention.py` finds expired photos but nothing deletes them | [COD-01, DOC-01] |

## Act now
- B1: a privacy promise to real users isn't kept.

## Sources
| ID | Source | Type | Date | Notes |
|---|---|---|---|---|
| COD-01 | ../code/src/retention.py | Code | 2026-12-01 | |
| DOC-01 | ../code/PRIVACY.md | Doc | 2026-12-01 | |
| USR-01 | product.md | User statement | 2026-12-01 | |
