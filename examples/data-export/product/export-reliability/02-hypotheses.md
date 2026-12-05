---
initiative: export-reliability
stage: hypothesize
version: 2
status: draft
playbook: scaling-feature
inputs: [01-insights.md, decisions.md, 03-validation/results.md]
updated: 2026-12-05
---

# Hypotheses: Export reliability

## Context
We sell an analytics product; customers' analysts export their data as CSV files to use in their own tools. Discovery found that large exports fail almost every time above 50,000 rows (P1), that nobody controls who exports personal data (P2, blocking a $210k renewal), and that customers automate exports with risky bots (P3). This document states what we are betting on and how we will test each bet before writing a PRD.

## Summary
We are betting that fixing large exports matters to a meaningful share of revenue, that moving exports into the background (instead of making people wait on a page) fixes them, and that export controls must ship **with** the fix, not after it, because making bulk export easier also makes uncontrolled export easier. The riskiest assumption is **how much revenue large-export failures actually touch (H1)**: our usage data and Sales disagree by more than 2× (C1), and the answer decides whether this is a roadmap priority or a bug fix. It is also the cheapest to test: one query on data we already have.

## Hypotheses

| ID | Layer | We believe… | Built on | Confidence today | Impact if wrong |
|---|---|---|---|---|---|
| H1 | Problem size | Accounts hitting large-export failures hold ≥15% of enterprise + mid-market ARR | P1 [MET-01, MET-02, DOC-01] | Low: units conflict (C1), no account-level data | Priority is wrong in either direction |
| H2 | Value | Export reliability is a stated reason in ≥3 at-risk renewals in the next two quarters | P1, P2 [INT-03, DOC-01] | Low: one confirmed renewal; "6 of 10 calls" is second-hand | Business case shrinks to one account |
| H3 | Solution A | Background exports (job runs on the server, user gets a link when done) lift large-export success from ~51% to ≥95% | P1 [MET-01, MET-02], CMP-01 | Medium: failures stop at the 60 s cutoff, but that cause is an **Assumption** | Engineering effort wasted; failures persist |
| H4 | Solution B | Streaming exports capped at 100k rows (no background job) fix most failures at a fraction of H3's cost: 1,353 of 1,600 large-export failures (85%) are at or under 100k rows | P1 [MET-01], CMP-01 | Medium: the count is solid [MET-01]; whether the >100k exporters are the high-value accounts is unknown | We under-build and the largest customers stay broken |
| H5 | Solution (governance) | Export permission by role, PII masking and an audit log are required by every regulated account and unblock the $210k renewal | P2 [INT-03, TKT-02#T-4112, #T-4181] | Medium for the one account; Low for breadth (G4) | Renewal lost; or we build compliance features few need |
| H6 | Value (paid add-on) | ≥10% of mid-market and enterprise accounts shown a "Schedule export" option try to use it, and ≥3 agree to pay | P3 [INT-02, TKT-02#T-4150] | Low: two accounts | Scheduled exports built as a free feature, or not needed |
| H7 | Guardrail | Making bulk export easier increases exports of unmasked personal data unless H5 ships alongside | P2 + persona conflict in 01-insights | Medium: follows from the conflicting needs; untested | A fix to P1 creates a compliance incident |

### Expected impact and what might get worse (solution hypotheses)
- **H3:** large-export success 51% → 95–99% (v1 said 32%: corrected, see results.md); ~400 failed exports a week → under 40 [MET-01]. **Might get worse:** storage cost for finished files; volume of personal data leaving the product (H7); "my link expired" support tickets.
- **H4:** fixes exports up to 100k rows: 93% of large attempts and 85% of failures [MET-01]. **Might get worse:** customers above 100k rows (likely the largest accounts) are told "no"; browser memory crashes on 75k-row downloads persist [INT-02].
- **H5:** unblocks one $210k renewal [INT-03]; possibly two more enterprise accounts that mask data by hand, ~$300k combined [INT-01, TKT-02#T-4157]. **Might get worse:** analysts in governed accounts get more friction (P1 persona); support load for permission questions.

## Status after validation (v2)
Results from T1, T2, T3 and T5 are scored in [03-validation/results.md](03-validation/results.md). Criteria were not changed.

| ID | Verdict | Evidence | Confidence now |
|---|---|---|---|
| H1 | ✅ Confirmed: failing accounts hold 34% of Ent + MM ARR ($2,035k of $5,970k) | [MET-03#t1] | High |
| H2 | ⚪ Inconclusive: 2 renewals cite exports (bar 3) | [DOC-05, INT-05] | Low |
| H3 | ✅ Chosen over H4: cause confirmed; size of effect untested until T4 | [DOC-04, MET-03#t3] | Medium |
| H4 | ❌ Not enough alone: leaves 7 accounts / $947k broken; possible stopgap | [MET-03#t3, DOC-04] | — |
| H5 | ✅ Confirmed: requirements signed off; 9 regulated accounts | [DOC-02, DOC-03, MET-03#g4] | High |
| H6 | ⏳ Not tested (T6 now unblocked) | weak support [DOC-05] | Low |
| H7 | ⏳ Not tested; 31% of large exports carry personal-data columns | [MET-03#g4] | Medium |

**Riskiest now:** H3's effect size and H7 (both tested by T4 as a staged rollout), then H2 (revenue at risk vs touched).

**Correction:** v1 gave today's large-export success as ~32%. MET-01 shows 51% (1,748 of 3,416); 32.9% was the 10k–50k timeout rate.

## Riskiest assumption
**H1 (problem size)**, because it is the most unsure (two sources disagree by more than 2×, and neither counts accounts) and being wrong flips the priority of the whole initiative. Runner-up: **H5**, because a fixed Q3 deadline makes being wrong expensive, but the problem itself is confirmed by the customer directly.

H3 vs H4 is a real trade-off, not a formality: H4 is much cheaper and covers 93% of failing attempts, so H3 must earn its extra cost through H1 (are the >100k-row exporters the high-ARR accounts?).

## Tests

| Test | For | Method | Who / what | Success if | Kill if | Effort | If success → / If kill → |
|---|---|---|---|---|---|---|---|
| T1 | H1, H4 | Existing data: export failures grouped by account, joined to plan and ARR | Export logs, last 8 weeks | Failing accounts ≥15% of ent + mid-market ARR | <5% of that ARR, and no T2 renewal cites exports | 0.5 day (Data) | Keep P1 as initiative priority / Route P1 to engineering as a bug-sized fix (H4 path) |
| T2 | H2 | CRM check of renewal notes; 3 calls with account managers | Renewals due in next 2 quarters | ≥3 renewals cite exports or data governance | Only the INT-03 account | 1 day (PM + Sales) | Revenue case for the PRD / Narrow scope to H5 for one account |
| T3 | H3 vs H4 | Existing data: failures by requested date range and row count; engineering confirms the 60 s cause | Export logs; engineering review | Cause confirmed; share of failing ARR above 100k rows known | Cause is something else (e.g. database load) | 0.5 day | Choose H3 or H4 on the T1 + T3 numbers / Back to discover on root cause |
| T4 | H3, H7 | Experiment: background export for a staged group of accounts | 10% of accounts with large exports, 2 weeks | Large-export success ≥95%; personal-data exports per account not up >10% | Success <80% | 1–2 sprints (Eng) | Roll out / Revisit approach |
| T5 | H5 | Requirements review with the INT-03 compliance director and our own security/legal reviewer | 1 customer + internal reviewer; plus G4 count of regulated accounts | Named requirements list signed off; ≥5 regulated accounts | Customer needs something we can't build by Q3 | 1 week elapsed | Governance in v1 scope / Escalate the renewal to leadership now |
| T6 | H6 | Fake door: "Schedule export" button with a short form ("tell us where to send it") | All mid-market + enterprise users who open export, 3 weeks | ≥10% of accounts that see it click, ≥3 agree to a paid pilot | <3% click | 2 days (Eng + PM) | Scheduled exports as paid add-on / Drop P3 from this initiative; address bots under H5 |

## Test sequence
1. **T1 + T3 in parallel** (data only, one day together). They settle H1 and choose between H3 and H4.
2. **T2 and T5 in parallel** (people, this week). T5 runs regardless of T1 because of the Q3 deadline.
3. **T6** only if T1 succeeds; it is cheap but touches the product UI.
4. **T4** only after T1–T3 pick H3; its guardrail metric (personal-data exports) must be instrumented first.

## Checklist (scaling-feature, hypothesize)
- ✅ Each hypothesis states expected impact (with a range) and what might get worse: done for solution hypotheses H3–H5; H7 is the guardrail
- ✅ Each has a test and a decision rule set before the test (T1–T6, success and kill criteria above)

Hypothesize is not a decision point in the scaling-feature playbook; next step is `ph-validate-hypotheses`.

## Terms used
| Term | Meaning |
|---|---|
| Background (asynchronous) export | The server prepares the file on its own and notifies the user when it's ready, instead of the user waiting on the page until it times out |
| Streaming export | The file is sent piece by piece as it's produced, so the 60-second cutoff doesn't apply, but the user still waits |
| Fake door | A button or page for a feature that doesn't exist yet, used to measure real interest; people who click are told it's coming |
| Guardrail metric | A number we watch to make sure a change doesn't make something else worse |
| Staged rollout | Turning a change on for a small group of customers first |
| ARR, PII, audit log, renewal | See `01-insights.md` Terms used |
