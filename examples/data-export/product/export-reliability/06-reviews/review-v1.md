---
initiative: export-reliability
stage: review
version: 1
status: superseded
playbook: scaling-feature
inputs: [05-prd.md (v1), evidence/index.md, 03-validation/results.md, 02-hypotheses.md (v2)]
updated: 2026-12-05
---

# Review of PRD v1: Export reliability

## Context
The PRD proposes background exports for large data sets plus export permissions, personal-data masking and an audit log, in one release, by 2026-09-30. Reviewed by a mechanical evidence check, the scaling-feature define checklist, and six simulated reviewers: the playbook's four (Design, Engineering, Data, Go-to-market) plus Privacy & security and Legal, added because the PRD handles personal data for regulated customers under a contract deadline.

## Verdict
**Ready with changes.** The scope, the choice of option and the evidence behind it hold up. There is one blocker: masking covers only email, phone and name, but the $210k customer's auditor asked about *identifiers* in patient-linked data, and nobody has checked which fields that means. Five should-fix issues are wording or definition fixes; none changes the scope.

## Issues
| # | Severity | Issue | PRD section | Raised by | Suggested change |
|---|---|---|---|---|---|
| 1 | **blocker** | Masking (R5) covers only email, phone and name, but the auditor's requirement is about identifiers in patient-linked data [INT-04]. Health customers likely have others (patient ID, date of birth, address). If the list is wrong, the renewal fails anyway | Requirements R5; Dependencies (field tagging) | Privacy & security, Legal | Ask the customer for the auditor's field list (it was asked in T5, Q3, but isn't in DOC-02); make "admins can tag any column as personal" part of R5 |
| 2 | should fix | "Up to 2 million rows" in R1 has no source: it's an unlabelled assumption in a P0 requirement | R1 | Evidence check, Engineering | Get the largest export requested in the last 8 weeks from the data team and set the limit from it, or label it **Assumption** |
| 3 | should fix | The primary metric's target counts exports that "finish **and are downloaded**", but its 51% baseline counts exports that finished [MET-01]. Background exports can finish without anyone opening the link, so the two aren't comparable | Goals and metrics | Data | Measure "finished" against the 51% baseline; track "link opened within 7 days" as a separate leading indicator |
| 4 | should fix | R8 (preview crash) is in this release as P1, but validation recommended fixing it now as a normal bug, not waiting [results.md] | R8; Non-goals | Evidence check, Engineering | Move R8 out of the PRD and raise it as an issue now, with P4 and the Safari bug |
| 5 | should fix | Stage 1 is "10% of accounts with large exports": about 6 accounts and ~170 large exports in 2 weeks [MET-03#t3]. Enough to tell 95% from 80%, but a "per account" guardrail on 6 accounts will swing on one account's behaviour | Rollout stage 1 | Data | State the expected numbers; measure the guardrail on all stage-1 exports together, or use 25% of accounts |
| 6 | should fix | Analysts may not notice their export is masked and draw wrong conclusions; the PRD doesn't say how masking is shown | R5 | Design | Masked exports say so (in the file name and the export screen), with which columns and who can grant access |
| 7 | consider | Exports of 10k–100k rows that work today (about 58% [MET-03#t3]) will move from instant to "we'll email you". The PRD doesn't say where the 10k line came from or what the user sees | R1, R2 | Design | Try in-page first and switch to background only if the export isn't done in ~20 seconds; or justify 10k |
| 8 | consider | R9 (list of my exports) is P1 on an assumption, but once exports leave the page, users need somewhere to find them | R9 | Design, Support | Make R9 P0, or say the email and notice are enough for stage 1 and measure "can't find my export" tickets |
| 9 | consider | Changes to export permissions aren't themselves logged; an auditor may ask who granted "export unmasked" | R6 | Privacy & security | Log permission changes in the same audit log |
| 10 | consider | Are controls included in every plan or part of Enterprise pricing? Sales will be asked on day one | Summary; Who it's for | Go-to-market | State the packaging decision, or name an owner and a date for it |
| 11 | consider | The 30 September date should not be promised to the customer in writing until the technical design confirms the estimate | Risks | Legal, Go-to-market | Add "no written date to the customer before 2026-04-17" to Risks |

## Evidence check
| PRD claim | Cited | What the evidence says | OK? |
|---|---|---|---|
| Failing accounts hold 34% of Ent + MM revenue, $2.0M of $6.0M | MET-03#t1 | $2,035k of $5,970k | ✅ |
| Large-export success 51% (1,748 of 3,416) | MET-01 | Sum of succeeded / attempts, 10k+ rows, 4 weeks | ✅ (definition mismatch with target: issue 3) |
| ~400 large exports fail a week | MET-01 | 1,600 timeouts in 4 weeks | ✅ |
| 31% of large exports carry personal-data columns | MET-03#g4 | 31% of attempts | ✅ |
| 9 regulated accounts, $1,168k | MET-03#g4 | 4 + 4 + 1 accounts; $610k + $520k + $38k | ✅ |
| H4 leaves 7 accounts, $947k broken | MET-03#t3 | $905k + $42k | ✅ |
| Deadline 2026-09-30; 13-month log; 7-day files | DOC-02, DOC-03, INT-04 | As stated | ✅ |
| ~9 weeks for H3 + H5 | DOC-04 | "About 9 weeks", a rough estimate | ✅ (labelled Inferred) |
| Up to 2 million rows | none | — | ❌ issue 2 |
| Small exports succeed 99.6% | MET-01 | 33,798 of 33,925 under 10k rows | ✅ |
| R9 needed | none | — | ✅ labelled Assumption |
| H2 inconclusive, revenue at risk $252k | DOC-05, INT-05, decisions.md | Accepted risk on 2026-12-05 | ✅ |

## Checklist (scaling-feature, define)
- ⚠️ ⛔ Every P0 requirement cites evidence or a validated hypothesis: all do, but R1 contains an unsourced limit (issue 2)
- ⚠️ Primary metric, leading indicators and counter-metrics defined, with baselines: yes, but the primary metric's definition doesn't match its baseline (issue 3)
- ✅ Each requirement group lists expected impact and expected regression
- ✅ Constraints stated before solutions
- ✅ Non-goals and rejected requests listed with reasons
- ✅ Open risks and unknowns each have an owner or a validation task

## Critiques
### Design / UX lead
- **What would make me say no:** nothing; I'd ask for issues 6 and 7 before design starts.
- **Concerns:** should fix: users won't know an export is masked (R5). Consider: the 10k line moves exports that work today to email delivery (R1, R2). Consider: no place to find a running export except the email (R9).
- **Questions:** What does a masked value look like in the file? What does a user whose role can't export see, and who do they ask?

### Engineering lead
- **What would make me say no:** committing to 9 weeks before the technical design.
- **Concerns:** should fix: the 2-million-row limit isn't from data (R1). Should fix: the preview crash is a 2-day fix and shouldn't wait for this release (R8). Consider: where finished files are stored and in which region (ties to Privacy question).
- **Questions:** Is the controls-first fallback (R4–R6 before R1) real, given the shared audit-log work [DOC-04]?

### Data / analytics
- **What would make me say no:** shipping without the R7 baseline, because the guardrail can't work without it.
- **Concerns:** should fix: primary metric definition doesn't match its baseline (issue 3). Should fix: the stage-1 sample is small for a per-account guardrail (issue 5).
- **Questions:** Who owns the R7 event and the dashboard, and when does it go live (needs ~4 weeks before stage 1, so by early May)?

### Go-to-market / support
- **What would make me say no:** nothing.
- **Concerns:** consider: packaging of controls is undecided (issue 10). Consider: support needs answers for "where's my export?" and "why is this column masked?" before stage 2.
- **Questions:** Who tells the $210k account the plan and when? Which of the other 8 regulated accounts hear about it first?

### Privacy & security
- **What would make me say no:** masking a fixed list of three field types for a health-data customer without checking their auditor's list (issue 1).
- **Concerns:** blocker: masking scope (R5). Consider: permission changes aren't logged (issue 9). Consider: data residency of stored export files.
- **Questions:** Must stored files stay in the customer's region? Can admins delete audit-log entries (they shouldn't be able to)?

### Legal / compliance
- **What would make me say no:** a written delivery date to the customer before the design confirms it.
- **Concerns:** blocker (shared with Privacy): the field list (issue 1). Consider: no written date before 2026-04-17 (issue 11). The terms update is correctly a launch dependency.
- **Questions:** Does the customer need a written statement that R4–R6 meet the auditor's list, and who signs it on our side?

## Rubric
Not requested in the profile; skipped.

## Take to real reviewers
- **The customer's compliance director:** the exact list of fields their auditor treats as identifiers (issue 1). A simulated answer is not good enough here.
- **Our engineering lead:** the 9-week estimate after technical design; the largest export we must support (issue 2).
- **Privacy counsel:** data residency for stored files; whether admins may delete audit-log entries.
- **Head of Sales:** packaging of controls (issue 10).

## Problems in the product itself
These are bugs, not PRD issues. Raise them now with `ph-raise-issues`:
- Export preview crashes the browser above ~70k rows [DOC-04, INT-02]
- CSV columns shift in Excel when text has commas or quotes (P4) [01-insights]
- Export button missing on Safari mobile [TKT-02#T-4120]

## Terms used
| Term | Meaning |
|---|---|
| Blocker / should fix / consider | Can't proceed until fixed / fix before handoff to developers / a judgement call for the author |
| Evidence check | Opening each cited source to confirm the PRD says what the source says |
| Data residency | Which country or region data is physically stored in; some customers' contracts require a specific one |
| Packaging | Which pricing plans include a feature |
