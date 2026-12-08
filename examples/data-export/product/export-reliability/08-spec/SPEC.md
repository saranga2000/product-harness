---
initiative: export-reliability
stage: handoff
version: 1
status: draft
playbook: scaling-feature
inputs: [05-prd.md (v2), 06-reviews/review-v2.md, decisions.md]
updated: 2026-12-05
---

# SPEC: Export reliability

## How to start
This fictional example has no `product/product.md`, so no coding tool was chosen at setup; the message below is written for Claude Code, opened in the product's code repo. For Codex, Cursor or Copilot, send the same message.

> Read `product/export-reliability/08-spec/SPEC.md`, `acceptance.feature` and `tasks.md` (paths from the product folder). Work through `tasks.md` in order, one task at a time. Before writing code for a task, tell me your plan and which files you'll change. Stop and ask about anything under "Ask before building". Don't build anything listed under "Not in scope". Put the task ID in every commit message and pull-request title (e.g. "T-03: …"). When a task's "Fixed when" checks pass, say so and stop.

## Context
Customers of our analytics product export their data as CSV files. Exports of 10k rows or more succeed only 51% of the time, because they run inside the web request and are cut off at 60 seconds; the accounts affected hold 34% of Enterprise and Mid-Market revenue. Separately, nothing controls who exports personal data, and a $210k customer must have export controls in production by 2026-09-30 to pass an audit. This release does both, behind a feature flag, rolled out in stages. Full reasoning: [05-prd.md](../05-prd.md).

## What to build
| ID | Requirement (behaviour to build) | Priority | Acceptance | Where in the code |
|---|---|---|---|---|
| R1 | Exports of any size up to a limit (see Ask before building) run in the background; the user can leave the page and gets an in-product notice and an email with a link when the file is ready | P0 | `@R1` | not checked: no code repo in this example |
| R2 | Exports under 10k rows still download immediately, as today | P0 | `@R2` | not checked |
| R3 | Export links open only for the signed-in user who requested the export, and the account's admins; files are encrypted at rest and deleted 7 days after creation; an expired link says so and offers to run the export again | P0 | `@R3` | not checked |
| R4 | Customer admins choose which roles may export; a role without permission sees export disabled, with who to ask | P0 | `@R4` | not checked |
| R5 | Columns tagged as personal data are masked in exports unless the user's role has "export unmasked". Email, phone and name are tagged by default; admins can tag any column. A masked export says so in its file name and on the export screen, naming the masked columns and who can grant access | P0 | `@R5` | not checked |
| R6 | Every export, and every change to export permissions or personal-data tags, is recorded (who, when, what); kept 13 months; account admins can view and download the record; nobody can edit or delete entries | P0 | `@R6` | not checked |
| R7 | Event `export_completed` with: account, row count, duration, delivery (download / background), personal-data columns included (yes/no), role | P0 | `@R7` | not checked |
| R9 | A user can see their exports from the last 7 days with status: running, ready, failed, expired | P1 | `@R9` | not checked |

(R8 was removed from the PRD after review: the preview crash is a separate bug.)

## Constraints
- **Data and privacy:** stored export files encrypted, deleted after 7 days, reachable only when signed in. Notification emails contain a link only, never data. Masking applies to export files only, not product screens.
- **Legal / contractual:** export controls (R4–R6) in production for the $210k account by **2026-09-30**. The data-processing terms must cover stored export files **before stage 1** (Legal, not engineering).
- **Audit log:** kept 13 months; readable by the account's admins, and by our support only with the customer's permission; append-only.
- **Defaults at launch:** existing accounts keep today's behaviour (everyone who can export still can; nothing masked) until an admin turns controls on (**Assumption** in the PRD; see Ask before building).
- **Rollout:** per-account feature flag; off by default; switching an account back to today's export must take minutes. Stage 1 = 25% of accounts with large exports, chosen at random, plus the $210k account with its agreement; stage 2 = all Enterprise and Mid-Market; stage 3 = Growth. The PM decides when to widen.
- **Measurement:** R7 live **4 weeks before stage 1** (it's the guardrail baseline). Stop rollout if, in stage 1: large-export success < 80%, share of exports with personal-data columns up > 10%, or small-export success < 99.5%.

## Not in scope
| Not doing | Why (from the PRD) |
|---|---|
| Streaming exports capped at 100k rows | Leaves the largest accounts broken; as a stopgap it would ship easier bulk export without controls |
| Scheduled or recurring exports; delivery to S3 or a warehouse | Untested; a separate fake-door test decides a later release |
| Approval step before large unmasked exports | Not required by the auditor |
| Masking inside product screens | Not required by the customer's contract |
| Detecting or blocking bot logins | A terms-of-service matter for account managers |
| Slack notifications | Email and in-product notice cover the need |
| Export preview crash, CSV comma bug, Safari export button | Separate bugs, raised as issues |

## Ask before building
| Question | Why it matters | Who answers |
|---|---|---|
| What's the largest export R1 must support? | Sets the limit and the storage design | Data team (largest row count in the last 8 weeks), due 2026-04-17 |
| What does a user see when an export is above the limit? | The PRD doesn't say; no acceptance scenario until it does | PM + Design |
| Where are export files stored, and must they stay in the customer's region? | Health-data customers may require a region | Privacy counsel |
| Which fields does the $210k customer's auditor treat as identifiers? | Those columns must be tagged before stage 1 | PM, from the customer |
| What does a masked value look like in the file (blank, `***`, a fixed token)? | Analysts' formulas and scripts must not break silently | Design + PM |
| Should exports between 10k rows and the in-page limit try in-page first? | Moves exports that work today to email delivery | Engineering lead, at technical design (deferred from review) |
| Are audit-log entries deleted after 13 months, or kept longer? | The PRD says "kept 13 months" only | Privacy counsel |
| New accounts start with masking on: confirm | It's an assumption in the PRD | PM |

## Definition of done
- All scenarios in `acceptance.feature` pass, automated where possible
- All tasks in `tasks.md` meet their "Fixed when" checks
- Feature flag off by default; `export_completed` live; the stage-1 stop rule is visible on a dashboard
- Help-centre text for "where's my export?" and "why is this column masked?" drafted (Support)

## Handoff checklist
- ✅ Every P0 requirement has at least one acceptance scenario, and every scenario traces to a requirement (R1–R7, R9)
- ✅ Every task traces to a requirement or a constraint; none adds scope
- ✅ Non-goals copied into "Not in scope"
- ✅ Privacy, data and legal constraints carried over; open privacy points (region, masked format) in "Ask before building"
- ✅ Rollout, feature flag and guardrail measurement included
- ✅ Open questions and deferred review issues listed, each with an owner
- ⚠️ Code pointers not given: this example has no code repo

## Terms used
| Term | Meaning |
|---|---|
| Background export | The server builds the file on its own and sends a link when it's ready |
| Masking | Replacing personal values in the exported file with a placeholder |
| Audit log | An append-only record of who exported what, and who changed permissions or tags |
| Feature flag | A per-account switch that turns the new export on or off without a release |
| Guardrail | A number watched during rollout, with a threshold that stops it |
| Acceptance scenario | A plain Given / When / Then test in `acceptance.feature` |
