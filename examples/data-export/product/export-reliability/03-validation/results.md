---
initiative: export-reliability
stage: validate
version: 1
status: approved
playbook: scaling-feature
inputs: [02-hypotheses.md, 03-validation/plan.md, evidence/index.md]
updated: 2026-12-05
---

# Validation results: Export reliability

## Context
We sell an analytics product; customers' analysts export their data as CSV files. Discovery found that large exports usually fail and that nobody controls who exports personal data. `02-hypotheses.md` set success and kill criteria for each test before it ran. Four tests have now come back (T1, T2, T3, T5); this document scores them against those criteria, unchanged.

## Summary
The problem is big enough to be a priority: accounts with failing exports hold **34% of Enterprise and Mid-Market revenue** ($2.0M of $6.0M a year), well above the 15% bar [MET-03#t1]. The cause is confirmed (the 60-second cutoff), and the cheap fix (H4) is not enough on its own: the 7 accounts that export more than 100k rows hold **almost half** of that revenue, including the $210k account whose renewal depends on export controls [MET-03#t3]. The export-control requirements are signed off by the customer and our reviewers, and 9 accounts are in regulated industries [DOC-02, DOC-03, MET-03#g4]. One test is inconclusive: only 2 renewals clearly cite exports, against a bar of 3 [DOC-05, INT-05].

**Recommendation: Proceed to the PRD**, scoped as background exports (H3) plus export controls (H5) in one release, with the H2 revenue-at-risk gap accepted as a known risk. Details under Decision below.

## Results by test

| Test | Hypothesis | Success if (set before) | Kill if (set before) | What happened | Verdict |
|---|---|---|---|---|---|
| T1 | H1 problem size | Failing accounts ≥15% of Ent + MM ARR | <5% of that ARR, and no renewal cites exports | 29 of 105 Ent + MM accounts had a timed-out export in 8 weeks: **$2,035k of $5,970k = 34%** (Enterprise 42%, Mid-Market 24%) [MET-03#t1] | ✅ **Confirmed** |
| T3 | H3 vs H4 | Cause confirmed; share of failing ARR above 100k rows known | Cause is something else (e.g. database load) | Cause confirmed: exports run inside the web request and are cut off at 60 s; database load is normal during failures [DOC-04]. >100k-row exporters: **7 accounts, $947k = 47% of failing Ent + MM ARR**, 6 of them Enterprise [MET-03#t3] | ✅ **Confirmed**; H4 alone ruled out (see below) |
| T2 | H2 value | ≥3 renewals cite exports or data governance | Only the INT-03 account | 11 renewals due Apr–Sep 2026. **2** cite it as a reason: the $210k health-data account (governance, conditional renewal) and a $42k Mid-Market account evaluating a competitor (scheduled exports one of 3 reasons; price the main one). The $120k fintech account calls exports "a pain point" but no renewal risk is noted [DOC-05, INT-05] | ⚪ **Inconclusive**: 2 is between kill (1) and success (3) |
| T5 | H5 governance | Requirements list signed off by customer and our reviewer; ≥5 regulated accounts | Customer needs something we can't build by Q3 | Requirements confirmed by the customer in writing [DOC-02] and answered by security + privacy counsel [DOC-03]. **9** regulated Ent + MM accounts, $1,168k ARR [MET-03#g4]. Engineering estimate for H3 + H5 together: ~9 weeks, landing mid-June against a 2026-09-30 deadline [DOC-04] | ✅ **Confirmed** |
| T6 | H6 paid scheduled exports | — | — | Not run. It was waiting on T1, which has now passed, so it can start | ⏳ Not run |
| T4 | H3, H7 | — | — | Not run. Waits on the `export_completed` event (not yet added) | ⏳ Not run |

### Why H4 (cap at 100k rows) is not enough on its own
H4 would cover 93% of large-export attempts and 85% of failures (2,722 of 3,218 over 8 weeks) [MET-03#t3], but it would leave 7 accounts with **$947k** ARR still broken, **16%** of all Enterprise and Mid-Market revenue: above the H1 success bar by itself [MET-03#t1, #t3]. One of the 7 is the $210k account with the Q3 deadline. H4 costs ~2 weeks against ~6 for H3 [DOC-04], so it may still be worth shipping first as a stopgap; that's a sequencing question for the PRD, not a reason to skip H3.

### Conflict C1 resolved
Sales said ~40% of Enterprise accounts export every week [DOC-01]; Analytics said 18% of Enterprise workspaces export [MET-02]. Both were roughly right in their own units: **36%** of Enterprise accounts (9 of 25) exported in every one of the last 8 weeks, and **19%** of Enterprise workspaces exported in the last 30 days [MET-03#t1]. Accounts are what matter for revenue, so sizing uses accounts from now on.

Sales' "6 of 10 renewal calls" claim [DOC-01] probably counts calls where exports *came up*, not where it was a reason to leave: account managers describe it as a frequent complaint but rarely a churn reason [INT-05]. That is the PM's reading, not tested.

### Correction to 02-hypotheses
H3 said large-export success today is "~32%". That's wrong: MET-01 shows **51%** (1,748 of 3,416 large exports succeeded over 4 weeks); 32.9% is the timeout rate for 10k–50k-row exports. The H3 target (≥95%) and the T4 criteria are unchanged; only the baseline is corrected (02-hypotheses v2).

## Surprises
| What | Source | What it means |
|---|---|---|
| The new export screen crashes the browser above ~70k rows because it previews the whole file in memory: a separate bug, ~2 days to fix | [DOC-04] | Explains the "crashes at 75k rows" complaint [INT-02]. Fix it now as a normal bug; it doesn't need to wait for this initiative |
| Stored export files (H3) are a new obligation: they must be encrypted, auto-deleted after 7 days, sign-in-only, and added to our data-processing terms before launch | [DOC-03] | Becomes a requirement and a launch blocker in the PRD |
| 31% of large exports include email, phone or name columns | [MET-03#g4] | Makes the H7 risk concrete: easier bulk export without H5 would move a lot more personal data |
| Automated (bot) exports can't be measured: session logs are kept only 14 days | [MET-03#g4] | G3 stays open. Bot logins breach terms §4.2 and go to account managers, not product [DOC-03] |
| A competitor's scheduled exports came up in a Mid-Market renewal | [DOC-05, INT-05] | Weak support for H6; T6 is now worth running |

## Checklist (scaling-feature, validate)
- ✅ Existing data was queried before proposing new experiments: D1–D4 and T1/T3/G4 all used data we already had
- ✅ Experiment designs name the metric, the population, the duration and the stop rule: [experiment.md](experiment.md) (T4, not yet run)
- ⚠️ **Evidence bar to leave validate:**
  - Main impact estimate with a range and its source: **met for problem size** ($2.0M ARR touched, 34% of Ent + MM [MET-03#t1]); the effect of H3 (success 51% → 95–99%) is still an estimate until T4 runs as a staged rollout
  - Main regression risk has a guardrail metric: **met on paper** (personal-data exports per account, [experiment.md](experiment.md)); needs the `export_completed` event before launch

## Decision
Validate is a decision point in the scaling-feature playbook.

| | |
|---|---|
| **Confirmed** | H1 (34% of revenue touched), H3 over H4 (cause confirmed; H4 leaves $947k broken), H5 (requirements signed off; 9 regulated accounts) |
| **Killed** | H4 as the whole answer (it may survive as a stopgap) |
| **Inconclusive** | H2: 2 renewals cite exports, bar was 3 |
| **Not yet tested** | H6 (T6 fake door), H7 and the size of H3's effect (T4 staged rollout) |
| **Recommendation** | **Proceed** to the PRD: H3 + H5 in one release (H5 must ship with H3 because of H7), staged rollout as the T4 test, T6 in parallel. Accept H2 as a risk: the case rests on revenue *touched* (34%), not revenue *at risk*, which is confirmed only for $252k |

Options: **Proceed** (write the PRD), **Pivot** (back to ph-generate-hypotheses, e.g. H5-only for the one renewal), **Kill**, **Park**.

## Terms used
| Term | Meaning |
|---|---|
| ARR | Annual recurring revenue: what a customer pays per year |
| Ent + MM | Enterprise and Mid-Market plans together; the segments the H1 bar was set on |
| Inconclusive | The result met neither the success nor the kill criterion; it is not rounded up |
| Stopgap | A cheaper fix shipped first while the full fix is built |
| Staged rollout | Turning a change on for a small group of customers first, measuring, then widening |
| Guardrail metric | A number watched to make sure the change doesn't make something else worse |
