# T4: Background export, staged rollout (H3, guardrail H7)

- **Tests:** H3: background exports lift large-export success from ~51% to ≥95% (baseline corrected from 32%, see results.md); H7 guardrail: personal-data exports per account don't rise more than 10%
- **Runs only if** T1–T3 choose H3 over H4, and after the `export_completed` event is live with 4 weeks of baseline (data-checks.md)
- **Report back:** the dashboard below, exported weekly → EXP-02

| Item | Design |
|---|---|
| Population | Accounts with ≥1 export over 10k rows in the last 4 weeks |
| Split | 10% of those accounts get background export for exports over 10k rows; the rest keep today's download. Split by account, not by user, so a team sees one behaviour |
| Excluded | Accounts in G4's regulated list until T5 confirms the controls (masking, audit log) are in place |
| Primary metric | Share of exports over 10k rows that finish and are downloaded within 24 h |
| Success | ≥95% in the test group for 2 consecutive weeks |
| Kill | <80% after 2 weeks → stop, back to T3 root cause |
| Guardrail (H7) | Exports with personal-data columns per account per week; stop if test group rises >10% vs its own baseline |
| Other things to watch | Support tickets mentioning "link" or "expired"; storage cost per 1,000 exports |
| Duration | 2 weeks minimum, 4 weeks maximum |
| Stop early if | Any data leaves the product through a link to someone outside the account (security incident path) |

**MVP scope for engineering** (smallest thing that tests H3): background job for exports over 10k rows; email with a download link valid for 24 hours, only to the requesting user, after sign-in; no scheduling, no Sheets/S3 delivery, no new permissions UI. **Not in:** scheduled exports (T6 decides), masking/audit (T5 decides), CSV escaping fix (P4, routed to bug tracker).
