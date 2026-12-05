---
initiative: export-reliability
stage: discover
version: 1
status: in-review
playbook: scaling-feature
inputs: [profile.md, evidence/index.md]
updated: 2026-12-05
---

# Insights: Export reliability

## Summary
Bulk export is broken for anything above ~10k rows: nearly half of those exports time out, and every export above 100k rows fails [MET-01]. Enterprise customers absorb this with manual work and risky workarounds (day-by-day slicing, bots logging in with shared admin passwords) [INT-01, INT-02, TKT-02#T-4175]. A second, smaller but more severe problem is **uncontrolled access to exported data**: unmasked PII and no audit trail, which is blocking at least one $210k renewal [INT-03]. How much revenue is at risk overall is the biggest open question: the only estimate is second-hand and conflicts with usage data (C1).

**Evidence base:** 9 sources: 3 INT, 2 TKT (14 tickets + 5 chat messages), 2 MET, 1 DOC, 1 CMP · **Date range:** Feb 2026

## Problem insights (ranked)

### P1. Large exports fail, so customers can't get their own data out in bulk
- **Who:** enterprise and mid-market analysts and data engineers · **Sources:** 2 interviews, 4 tickets, 1 chat message, metrics (3 methods)
- **Evidence:** exports of 10k–50k rows time out 32.9% of the time, 50k–100k rows 84.4%, >100k rows 100%; small exports (<10k) succeed 99.6% [MET-01]. p95 duration sits at the 60-second gateway timeout [MET-01, MET-02]. About **400 large exports time out every week** (1,600 of 3,416 over 4 weeks) [MET-01].
  > "My team literally has to slice dates day-by-day and stitch 7 separate CSVs together in Python." [INT-01]
- **Severity:** high: a junior data engineer spends ~1.5 hours every Monday on manual exports before an exec meeting [INT-01]; browsers crash on 75k-row exports [INT-02, TKT-02#T-4126]; customers repeat complaints [TKT-02#T-4101, #T-4144]
- **Size:** ~854 large-export attempts per week across all workspaces [MET-01]. **Gap G1:** how many *accounts* (and how much ARR) this represents
- **Data check:** **supports**: metrics confirm the failure pattern customers describe
- **Requests attached:** S3 bucket / webhook, emailed download link, "click export, close laptop, get notified" [INT-01, INT-02]; background option [TKT-02#T-4126]
- **Confidence:** **High**: interviews, tickets and metrics agree, all Direct
- **Rank reason:** highest breadth (every segment, weekly) × high severity

### P2. Exported data isn't governed: anyone can export unmasked personal data, with no audit trail
- **Who:** compliance/security owners at enterprise accounts in regulated industries; analytics leads who share data externally · **Sources:** 2 interviews, 3 tickets (3 enterprise accounts, ~$510k combined ARR)
- **Evidence:** Viewer-role users can download full unmasked exports including patient metadata; the account is failing an audit requirement on data egress [INT-03, TKT-02#T-4112]. Customers spend ~30 minutes manually masking emails before sharing with agencies, and had a "minor compliance scare" [INT-01, TKT-02#T-4157]. No record of who exported what [TKT-02#T-4181].
  > "If this isn't resolved by Q3, our Chief Legal Officer will not sign off on the contract renewal." [INT-03]
- **Severity:** **very high**: a named $210k renewal is blocked by Q3 [INT-03]; regulatory exposure for customers
- **Size:** 3 accounts so far. **Gap G4:** how many accounts are in regulated industries or export personal data
- **Data check:** **can't test**: no data on export roles or PII columns
- **Requests attached:** role-based export permissions, automatic column masking, export audit log [INT-03]; masked emails [TKT-02#T-4157]
- **Confidence:** **High** that the problem is real and severe; **Medium** on how widespread it is
- **Rank reason:** low breadth but a hard renewal deadline; rarity is not a reason to drop it

### P3. Recurring data delivery depends on people (or bots) clicking export by hand
- **Who:** teams that need the same data every day/week in another system · **Sources:** 2 interviews, 3 tickets, 1 chat message
- **Evidence:** a customer runs a Puppeteer/Selenium script that logs in with a shared admin password to click download [INT-02]; another account's security team flagged the same pattern [TKT-02#T-4175]. Customers ask for scheduled exports and say they'd pay for them [INT-02, TKT-02#T-4150].
- **Severity:** high: shared-credential bots are a security incident waiting to happen, for the customer and for us
- **Size:** **Gap G3:** how many accounts automate exports today (bot-like sessions, repeated identical exports)
- **Data check:** **can't test** yet
- **Requests attached:** API for exports, daily 2 AM export to S3, Slack/email notification, 1-click Google Sheets export [INT-02, TKT-02#T-4150, #T-4175, TKT-02#T-4138, TKT-01]
- **Confidence:** **Medium**: clear and severe where seen, but only 2–3 accounts; willingness to pay is from one interview and one ticket
- **Rank reason:** high severity, medium breadth; partly overlaps P1 (same root: export is synchronous and manual)

### P4. CSV files break in Excel when text contains commas or quotes
- **Who:** mid-market analysts · **Sources:** 1 interview, 2 tickets
- **Evidence:** columns shift and formulas break when comments contain commas or quotes [INT-02, TKT-02#T-4107, #T-4169]
- **Severity:** medium: corrupts reports, but has a clear fix
- **Confidence:** **High** (reproducible description, 3 reports)
- **Note:** this is a **bug** (CSV escaping), not a product decision. Recommend routing it to the bug tracker now rather than waiting for this initiative.

## Conflicts
| # | What disagrees | Source A | Source B | Likely explanation | Affects |
|---|---|---|---|---|---|
| C1 | How many enterprise customers export | 18% of enterprise **workspaces** exported at least once in 30 days [MET-02] | "~40% of enterprise **accounts** export every week" [DOC-01] | Different units (workspaces vs accounts; one account can have many workspaces); Sales figure is a second-hand estimate; bot/API workarounds may not show up as exports | Sizing of P1 and P3 |
| C2 | How long a failing export takes | "spinner hangs for 90 seconds" [INT-01] | gateway timeout is 60 s; p95 = 60 s [MET-01, MET-02] | Customer's estimate includes page load and retries; not material | P1 (no change) |

## Personas / segments
| Persona | Context | Job to be done | Main pain | Differs from others by |
|---|---|---|---|---|
| Enterprise analytics lead | Large event volumes (~450k/week), weekly exec reporting [INT-01] | Get complete, trustworthy data into their own tools on a schedule | Timeouts, manual stitching, PII cleanup [INT-01, TKT-02#T-4101] | Cares about completeness and timeliness |
| Mid-market growth PM | Campaign exports of 50k–75k rows, Excel-based analysis [INT-02] | Get campaign data into Excel/Sheets without breakage | Crashes, broken CSVs, building bots [INT-02, TKT-02#T-4107] | Price-sensitive; would pay for automation |
| Compliance & security director | Regulated (health) data, audit obligations [INT-03] | Prove control over who takes data out, and what they take | Viewers export unmasked data; no audit log [INT-03, TKT-02#T-4112] | Wants *less* frictionless access, not more |

**Conflicting needs:** analysts want bulk data out with no friction (and automate it with bots), while compliance owners want exports restricted, masked and logged. A solution for P1/P3 that ignores P2 will make P2 worse.

## Rejected as noise
| Request / observation | Source | Reason |
|---|---|---|
| Weather data from a weather API in exports | TKT-01 (@todd_b), TKT-02#T-4162 | Solution with no identifiable problem; low-value segment; out of scope |
| Run Python scripts inside the export dialog | TKT-01 (@jason_g) | Solution without a problem; the underlying need (custom processing) is better served by delivering data to the customer's own tools (P3) |
| Custom Tableau connector / in-app SQL editor | INT-01 | Customer was "more interested in the sync than building charts"; attached intent to P1/P3 instead |
| Export button missing on Safari mobile | TKT-01 (@priya_m), TKT-02#T-4120 | Bug: route to bug tracker |

## Assumptions
- **Assumption:** tickets with the same ARR value come from the same account (used to count 5 distinct enterprise accounts in TKT-02).
- **Assumption:** the 60-second gateway timeout is the main cause of large-export failures (consistent with p95 = 60 s, but not confirmed by engineering).

## Evidence gaps (most decision-relevant first)
| # | What we don't know | Why it matters | Cheapest way to find out |
|---|---|---|---|
| G1 | How many accounts and how much ARR hit large-export failures | Sizes P1; decides priority vs other roadmap items | Query MET-01 data grouped by account and joined to plan/ARR |
| G2 | Which renewal calls cited export reliability, and their ARR (resolves C1) | DOC-01 claims 6 of 10 renewal calls; unverified | Ask Sales for the account list; check CRM notes |
| G3 | How many accounts automate exports (bots, repeated identical exports) | Sizes P3 and the security exposure | Query sessions with repeated identical export requests or headless user agents |
| G4 | How many accounts are regulated or export personal data | Sizes P2 | Count accounts by industry; scan export schemas for PII-typed columns |
| G5 | Is failure driven by row count, date range, or both | Shapes the fix (limits vs async) | Re-cut export failures by requested date range |
| G6 | Willingness to pay for scheduled exports beyond 2 accounts | Decides whether P3 is a paid add-on | Add one question to the next 5 customer calls, or a fake-door "Schedule export" button |

## Gate: scaling-feature discover checklist
- ✅ ⛔ Problems stated without naming solutions
- ✅ ⛔ Top problems sized with cited data, or sizing listed as a gap: P1 sized from MET-01; P2/P3 sizing gaps G3, G4
- ⚠️ Qualitative claims checked against metrics where available: done for P1; P2 and P3 have no metrics yet
- ✅ Noise explicitly rejected, with reasons
- ✅ Conflicts between sources recorded (C1, C2)
- ✅ Segments/personas distinguished, including conflicting needs

**Decision needed (playbook decision point):** Proceed to ph-hypothesize / Revise / Kill / Park, pending the user's choice.
