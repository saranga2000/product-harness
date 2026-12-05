---
initiative: export-reliability
stage: define
version: 2
status: approved
playbook: scaling-feature
inputs: [01-insights.md, 02-hypotheses.md (v2), 03-validation/results.md, 06-reviews/review-v1.md, decisions.md, evidence/index.md]
updated: 2026-12-05
---

# PRD: Export reliability

## Revision notes (v2, after review v1)
| Review issue | What changed |
|---|---|
| 1 (blocker) masking covers only 3 field types | **Addressed:** R5 now masks every column an admin tags as personal data; email, phone and name are tagged by default. Getting the auditor's field list is a dependency before stage 1 (owner: PM) |
| 2 unsourced 2-million-row limit | **Addressed:** limit removed from R1; Engineering sets it from the largest export of the last 8 weeks (open question, owner: Data) |
| 3 metric definition vs baseline | **Addressed:** primary metric is "finished", as in the baseline; "link opened within 7 days" added as a leading indicator |
| 4 preview crash in the PRD | **Addressed:** R8 removed; raised as a bug with P4 and the Safari bug (Non-goals) |
| 5 small stage-1 sample | **Addressed:** stage 1 is 25% of accounts with large exports; guardrail measured on all stage-1 exports together |
| 6 masking not visible | **Addressed:** R5 acceptance check: masked exports say so |
| 9 permission changes not logged | **Addressed:** added to R6 |
| 11 written date to the customer | **Addressed:** added to Risks |
| 7 10k-row line | **Deferred** to technical design: Engineering may try in-page first; R2's check stays |
| 8 R9 priority | **Declined** for now: email and in-app notice suffice for stage 1; "can't find my export" tickets measured as a counter-metric |
| 10 packaging of controls | **Deferred:** owner Head of Sales, by 2026-05-01 (Risks) |

## Context
We sell an analytics product to companies; their analysts export raw data as CSV files for reports in Excel, Python and their own tools. Large exports usually fail, and nobody on the customer's side can control who exports personal data. A $210k customer's renewal depends on fixing the second problem by 30 September 2026 [INT-03, DOC-02].

## Summary
Accounts that hit failed exports hold **34% of our Enterprise and Mid-Market revenue** ($2.0M of $6.0M a year), and today only **51%** of large exports succeed [MET-03#t1, MET-01]. We will make exports of any size finish in the background and arrive as a sign-in link, and in the same release give customer admins **export permissions by role, personal-data masking and an audit log**, because making bulk export easier without controls would move more personal data out unchecked (31% of large exports carry email, phone or name columns) [MET-03#g4]. Expected impact: large-export success from 51% to 95–99%, and the $210k renewal unblocked. The biggest risk: the effect of background exports is still an estimate until the first rollout stage measures it.

**The ask:** approve this scope so one engineering team can start on 2026-04-06 (about 9 weeks, landing mid-June); Legal to update the data-processing terms before launch; Data to add one tracking event before rollout.

## Problem
- **Large exports fail (P1).** Exports of 10k rows or more succeed 51% of the time (1,748 of 3,416 over 4 weeks in Feb 2026); above 100k rows they never succeed; about 400 fail every week [MET-01]. The cause is confirmed: exports run inside the web request and are cut off at 60 seconds [DOC-04]. 29 of 105 Enterprise and Mid-Market accounts had a failure in 8 weeks [MET-03#t1]. Customers work around it by splitting exports by hand and stitching files together [INT-01].
- **Exports aren't governed (P2).** Anyone with access can export unmasked personal data and nothing records it. One customer failed an audit on this; its renewal is conditional on a fix by 2026-09-30 [INT-03, DOC-02, DOC-05]. 9 Enterprise and Mid-Market accounts ($1.17M) are in regulated industries [MET-03#g4].
- The two are linked: fixing P1 alone makes uncontrolled bulk export easier (H7) [02-hypotheses].

## Goals and metrics
| Metric | Kind | Baseline (value, source, window) | Target | Measured when |
|---|---|---|---|---|
| Large-export success rate (exports of 10k+ rows that finish) | Primary | 51%: 1,748 of 3,416 [MET-01], 4 weeks from 2026-02-02 | ≥95% in rollout stage 1; 95–99% at full rollout | End of each rollout stage |
| Finished large exports whose link is opened within 7 days | Leading | none (new) | ≥90% | Weekly from stage 1 |
| Failed large exports per week | Leading | ~400 [MET-01] | <40 | Weekly from stage 1 |
| Enterprise + Mid-Market accounts with a failed export in 8 weeks | Leading | 29 accounts, $2,035k ARR [MET-03#t1] | ≤3 | 8 weeks after full rollout |
| Export controls live for the $210k account | Business | not available [DOC-02] | In production and confirmed by the customer by 2026-09-30 | Before 2026-09-30 |
| Share of exports containing personal-data columns, across all exports in the rollout group | Counter-metric: **pause rollout if up >10%** vs the same accounts in the 4 weeks before | No baseline yet: needs the `export_completed` event (R7) | ≤ +10% | Weekly during rollout |
| Small-export success rate (<10k rows) | Counter-metric: **roll back if <99.5%** | 99.6% [MET-01] | ≥99.5% | Daily during rollout |
| Tickets about expired, missing or can't-find exports | Counter-metric: **investigate if >10 a week** | 0 (new failure type) | <10 a week | Weekly |
| Storage cost of finished export files | Counter-metric | none (new cost) | **Assumption:** a monthly cap set by Engineering before stage 1 | Monthly |

## Who it's for
| Who | Size | Gets |
|---|---|---|
| Analysts in Enterprise and Mid-Market accounts who export large data sets | 29 accounts with failures, $2,035k ARR [MET-03#t1] | Exports that finish |
| Admins and compliance owners in regulated accounts | 9 accounts, $1,168k ARR [MET-03#g4]; 3 have raised it [INT-01, INT-03, TKT-02] | Control over who exports what, and a record of it |
| Growth-plan accounts | 12 accounts with failures, $58k ARR [MET-03#t1] | Same fix in the last rollout stage; not a target of this release |

## Constraints
- **Deadline:** export controls in production by **2026-09-30**; the customer's auditor re-checks in October [DOC-02, INT-04].
- **Stored files** must be encrypted, deleted automatically after 7 days, reachable only by signing in, and covered by our data-processing terms **before launch** [DOC-03].
- **Audit log** kept 13 months; readable only by the customer's admins, and by our support with the customer's permission [DOC-02, DOC-03].
- Masking applies to **exports only**; masking inside product screens is not required [DOC-03].
- **Team:** one engineering team; estimate ~9 weeks for background exports and controls together [DOC-04] (a rough estimate, Inferred).

## Options considered
| Option | What it fixes | What it leaves broken | Cost | Evidence | Verdict |
|---|---|---|---|---|---|
| A. Background exports + controls (H3 + H5) | All sizes; P2 | Nothing known in P1/P2 | ~9 weeks | [DOC-04, MET-03] | **Chosen** |
| B. Streaming, capped at 100k rows (H4) | 85% of failures | 7 accounts, $947k ARR, incl. the $210k account [MET-03#t3] | ~2 weeks | [DOC-04, MET-03#t3] | Rejected as the answer |
| C. B as a stopgap first, then A | Early relief for 22 accounts | Ships easier bulk export with **no controls** for ~11 weeks; delays A by 2 weeks | ~11 weeks total | H7, [MET-03#g4] | Rejected: the H7 risk, while A still lands well before the deadline |
| D. Controls only (H5) | P2 for regulated accounts | P1 for all 29 accounts | ~5 weeks | [DOC-04] | Rejected: leaves 34% of revenue with failing exports |

## Requirements
| ID | Priority | Requirement (observable behaviour) | Traces to | Acceptance check | Confidence |
|---|---|---|---|---|---|
| R1 | P0 | An export of any size up to the limit Engineering sets (from the largest export of the last 8 weeks) finishes in the background; the user can leave the page and is notified in the product and by email with a link when the file is ready | H3, P1 [MET-01, MET-03#t3, DOC-04] | A 500k-row export started and the tab closed: email and in-app notice arrive, file opens with the right row count | Medium (effect untested until stage 1) |
| R2 | P0 | Exports under 10k rows still download immediately, as today | counter-metric [MET-01] | 5k-row export downloads in under 10 s | High |
| R3 | P0 | Export links work only for the signed-in user who requested the export (and admins); files are encrypted and deleted after 7 days; an expired link says so and offers to re-run | [DOC-03] | Link opened signed out → sign-in page; day-8 link → "expired, run again" | High |
| R4 | P0 | Customer admins can choose which roles may export | H5 [DOC-02, INT-04] | A role without permission sees export disabled, with who to ask | High |
| R5 | P0 | Every column tagged as personal data is masked in exports unless the user's role has "export unmasked". Admins can tag any column; email, phone and name are tagged by default. A masked export says so in its file name and on the export screen, naming the masked columns and who can grant access | H5, H7 [DOC-02, INT-04, MET-03#g4] | An admin tags a custom column; an export by a role without the permission shows it masked, and the file name and screen say it's masked | Medium: the auditor's field list isn't confirmed yet |
| R6 | P0 | Every export, and every change to export permissions or personal-data tags, is recorded: who, when, what; kept 13 months; customer admins can view and download the record; nobody can edit or delete entries | H5 [DOC-02, DOC-03] | Admin downloads the log; it contains the test export and a permission change | High |
| R7 | P0 | A tracking event `export_completed` (account, row count, duration, delivery, personal-data columns yes/no, role) is live 4 weeks before rollout stage 1 | H7 guardrail [data-checks, experiment.md] | The event appears in analytics for both delivery types | High |
| R9 | P1 | A user can see their exports from the last 7 days and their status (running, ready, failed, expired) | **Assumption:** needed once exports leave the page | List shows a running and a finished export | Low |

**Assumption (rollout of controls):** existing accounts keep today's behaviour at launch (everyone who can export still can; nothing masked) until an admin turns controls on; new accounts start with masking on. Changing existing accounts' defaults would break analysts' workflows without warning.

### Expected impact and what might get worse
- **R1–R3 (background exports):** large-export success 51% → 95–99%; failed large exports ~400 → <40 a week [MET-01, H3]. **Might get worse:** storage cost; tickets about expired links; more personal data leaving the product (watched by the R7 guardrail).
- **R4–R6 (controls):** unblocks the $210k renewal [DOC-02]; possibly 8 more regulated accounts ($958k) can meet their own rules [MET-03#g4]. **Might get worse:** friction for analysts in governed accounts when an admin restricts them; support questions about permissions.

## Non-goals and rejected requests
| Not doing | Why |
|---|---|
| Streaming exports capped at 100k rows, now or as a stopgap | Leaves $947k ARR broken; a stopgap would ship easier bulk export without controls (Options B, C) |
| Scheduled / recurring exports, delivery to S3 or a warehouse | H6 untested; the fake door (T6) runs in parallel and decides a later release |
| Approval step before large unmasked exports | "Nice to have, not required by the auditor" [INT-04] |
| Masking inside product screens | Not required by the customer's contract [DOC-03] |
| Detecting or blocking bot logins | Breach of terms §4.2; handled by account managers [DOC-03] |
| Slack notifications | Email and in-app notice cover R1; no evidence Slack is needed beyond one request [TKT-01] |
| Export preview crashing above ~70k rows; CSV columns shifting in Excel (P4); export button missing on Safari mobile | Bugs, not product decisions: raised as issues for engineering now with ph-raise-issues [DOC-04, 01-insights] |
| Weather data in exports, Python inside the export dialog, Tableau connector | Rejected as noise in discovery [01-insights] |

## Rollout and measurement
1. **Before stage 1:** R7 live for 4 weeks (the guardrail baseline); data-processing terms updated (Legal).
2. **Stage 1 (2 weeks):** background exports for 25% of accounts with large exports, chosen at random (about 15 accounts and ~430 large exports [MET-03#t3]), plus the $210k account (with its agreement) for controls. This is test T4 [experiment.md], widened from 10% to 25% after review v1. **Stop if** large-export success <80%, personal-data exports up >10% across all stage-1 exports, or small-export success <99.5%.
3. **Stage 2:** all Enterprise and Mid-Market accounts. **Stage 3:** Growth.
4. Behind a feature flag per account, so any account can be switched back to today's export in minutes. The PM decides when to widen, from the stage-1 numbers.

## Dependencies
- Legal: data-processing terms cover stored export files, before stage 1 [DOC-03]
- Data: `export_completed` event (R7), 4 weeks before stage 1
- Customer: the $210k account agrees to join stage 1 and confirms the controls meet its auditor's list [DOC-02]
- Customer: the auditor's list of fields that count as identifiers, confirmed in writing, and tagged in the customer's account before stage 1 (owner: PM; asked in T5 but not in DOC-02)
- Field tagging: email, phone and name are already tagged [MET-03#g4]; R5 lets admins tag the rest

## Risks and open questions
| Risk / question | Owner | How it gets resolved | By when |
|---|---|---|---|
| Background exports may not reach 95% (effect untested) | Eng lead | Stage 1 = T4 measures it | Stage 1 end |
| Revenue at risk is confirmed only for $252k (2 renewals); the case rests on revenue touched (H2 inconclusive, accepted) | PM | Re-check renewal notes next quarter | 2026-07-01 |
| The 9-week estimate is rough; a slip eats the buffer to the 30 Sep deadline | Eng lead | Estimate after technical design; controls (R4–R6) first if it slips | 2026-04-17 |
| Largest export we must support (sets R1's limit) | Data | Largest row count requested in the last 8 weeks | 2026-04-17 |
| No written delivery date to the customer before the technical design confirms the estimate | PM, Legal | Date shared after 2026-04-17 | 2026-04-17 |
| Are controls in every plan or Enterprise-only? | Head of Sales | Packaging decision | 2026-05-01 |
| Storage cost unknown | Eng lead | Cap set before stage 1 | Before stage 1 |
| Bot exports unmeasured (G3): session logs kept only 14 days | Data | Keep logs longer, or drop G3 | 2026-05-01 |
| Do other regulated accounts need more than the $210k customer's list? | PM | Share R4–R6 with 2 more regulated accounts before stage 2 | Before stage 2 |

## Traceability
| Requirement | Hypothesis | Evidence | Test result |
|---|---|---|---|
| R1, R2 | H3 (chosen over H4) | MET-01, MET-03#t3, DOC-04 | T3 confirmed cause; effect tested in stage 1 (T4) |
| R3 | — (constraint) | DOC-03 | T5 internal review |
| R4, R5, R6 | H5 | DOC-02, DOC-03, INT-04, MET-03#g4 | T5 confirmed |
| R5, R7 | H7 (guardrail) | MET-03#g4 | Not tested; R7 enables it |
| R9 | — | none | **Assumption** |

## Checklist (scaling-feature, define)
- ✅ ⛔ Every P0 requirement cites evidence or a validated hypothesis (R1–R7; R1's effect size and R5's field list are open, marked Medium)
- ✅ Primary metric, leading indicators and counter-metrics defined, with baselines; the primary metric now matches its baseline's definition; one counter-metric (personal-data exports) has no baseline yet, and R7 creates it
- ✅ Each requirement group lists expected impact **and** expected regression
- ✅ Constraints stated before solutions
- ✅ Non-goals and rejected requests listed with reasons
- ✅ Open risks and unknowns each have an owner or a validation task

## Terms used
| Term | Meaning |
|---|---|
| ARR | Annual recurring revenue: what a customer pays per year |
| Background export | The server builds the file on its own and sends a link when it's ready, instead of the user waiting on the page |
| Masking | Replacing personal values (e.g. an email address) with a placeholder in the exported file |
| Audit log | A permanent record of who exported what, and when |
| Counter-metric (guardrail) | A number watched to make sure the change doesn't make something else worse, with a threshold that pauses or rolls back the release |
| Feature flag | A switch that turns a feature on or off per account without a new release |
| Stage 1, 2, 3 | Rollout steps: a small group first, then wider |
| Data-processing terms | The contract terms that say how we handle customers' data |
