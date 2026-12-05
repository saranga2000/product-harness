---
initiative: export-reliability
stage: handoff
version: 1
status: draft
inputs: [08-spec/SPEC.md, 08-spec/acceptance.feature]
updated: 2026-12-05
---

# Tasks: Export reliability

Work top to bottom; the product keeps working after each task, because everything new sits behind the feature flag (T-02). Measurement comes first, because the guardrail needs 4 weeks of data before stage 1. Export controls come before background exports, so they're ready for the 30 September deadline even if the rest slips (PRD Risks). Each task is checked by `ph-verify-fixes` against its "Fixed when" list.

## Needs a person (start now, in parallel)
| What | Who | Needed before |
|---|---|---|
| Data-processing terms cover stored export files | Legal | Stage 1 |
| Auditor's identifier field list from the $210k customer, in writing | PM | T-05 done; stage 1 |
| Largest export to support (sets R1's limit) | Data | T-06 |
| Region rules for stored files | Privacy counsel | T-06 |
| Masked-value format | Design + PM | T-05 |
| The $210k account agrees to join stage 1 | PM / account manager | Stage 1 |

## T-01: Measure every finished export
- **Serves:** R7 · **Depends on:** — · **Tracker:** not filed
- **Done means:** today's export sends `export_completed` with all six properties; a dashboard shows large-export success, small-export success and the share of exports with personal-data columns, per week.
- **Fixed when:**
  - [ ] Scenario "Every finished export is measured" passes for the current (download) export
  - [ ] The dashboard shows last week's numbers
- **Needs a person:** none
- **Status:** open

## T-02: Per-account feature flag for the new export
- **Serves:** rollout constraint · **Depends on:** — · **Tracker:** not filed
- **Done means:** a flag, off by default, switches an account between today's export and the new one; switching takes minutes and needs no release.
- **Fixed when:**
  - [ ] With the flag off, exports behave exactly as today (existing tests pass)
  - [ ] Turning the flag on and off for a test account works without a deploy
- **Needs a person:** none
- **Status:** open

## T-03: Audit log
- **Serves:** R6 · **Depends on:** T-02 · **Tracker:** not filed
- **Done means:** an append-only record of exports and of permission and tag changes, kept 13 months, viewable and downloadable by account admins.
- **Fixed when:**
  - [ ] Scenario "Exports and permission changes are recorded and can't be changed" passes
  - [ ] Entries are kept for at least 13 months (retention setting checked)
- **Needs a person:** none
- **Status:** open

## T-04: Export permission by role
- **Serves:** R4, R6 · **Depends on:** T-03 · **Tracker:** not filed
- **Done means:** admins choose which roles may export and which may "export unmasked"; changes are logged; existing roles keep export on at launch.
- **Fixed when:**
  - [ ] Scenario "A role without export permission can't export" passes
  - [ ] Existing accounts' roles can still export after the change (no default changed)
- **Needs a person:** none
- **Status:** open

## T-05: Personal-data tags and masking
- **Serves:** R5, R6 · **Depends on:** T-03, T-04; masked-value format · **Tracker:** not filed
- **Done means:** email, phone and name are tagged by default; admins can tag any column (logged); tagged columns are masked for roles without "export unmasked"; masked files say so.
- **Fixed when:**
  - [ ] Scenarios "Tagged columns are masked…", "Admins can tag any column…" and "Roles with export unmasked…" pass
- **Needs a person:** the auditor's field list, tagged in the $210k account before stage 1
- **Status:** open

## T-06: Background export, storage and expiry
- **Serves:** R1, R3 · **Depends on:** T-02; export limit; storage region · **Tracker:** not filed
- **Done means:** exports of 10k rows or more run as a background job up to the limit; files are encrypted, reachable only by the requester and admins when signed in, and deleted after 7 days.
- **Fixed when:**
  - [ ] Scenario "A large export finishes after the user leaves the page" passes (file part)
  - [ ] Scenarios "A link only works when signed in…" and "Files expire after 7 days" pass
- **Needs a person:** none beyond the limit and region answers
- **Status:** open

## T-07: Ready notice and email
- **Serves:** R1 · **Depends on:** T-06 · **Tracker:** not filed
- **Done means:** when a background export is ready, the user gets an in-product notice and an email containing only a link.
- **Fixed when:**
  - [ ] Scenario "A large export finishes after the user leaves the page" passes in full
  - [ ] The email contains no data from the export
- **Needs a person:** none
- **Status:** open

## T-08: Keep small exports instant
- **Serves:** R2 · **Depends on:** T-06 · **Tracker:** not filed
- **Done means:** exports under 10k rows still download in the page, as today, with the flag on.
- **Fixed when:**
  - [ ] Scenario "Small exports still download straight away" passes with the flag on
- **Needs a person:** Engineering lead decides whether 10k rows to the in-page limit try in-page first (deferred from review)
- **Status:** open

## T-09: My exports list
- **Serves:** R9 (P1) · **Depends on:** T-06 · **Tracker:** not filed
- **Done means:** a list of the user's exports from the last 7 days with status.
- **Fixed when:**
  - [ ] Scenario "Users can find their recent exports" passes
- **Needs a person:** none
- **Status:** open

## T-10: Stage-1 readiness check
- **Serves:** rollout and measurement constraints · **Depends on:** T-01 to T-08; all "Needs a person" items · **Tracker:** not filed
- **Done means:** everything stage 1 needs is in place; the PM can turn the flag on for the stage-1 accounts.
- **Fixed when:**
  - [ ] T-01 dashboard has 4 weeks of data
  - [ ] Legal has confirmed the terms update; the $210k account has agreed and its fields are tagged
  - [ ] The stop rule thresholds are on the dashboard
- **Needs a person:** PM, Legal
- **Status:** open
