# Evidence register: export-reliability

Raw files live in `../../../inputs/` (this example references them rather than copying).

| ID | Source | Type | Date | Who / segment | Reliability | Notes |
|---|---|---|---|---|---|---|
| INT-01 | inputs/interviews.txt#call-1 | Interview | 2026-02-14 | VP Analytics, enterprise, $120k ARR | Direct | timeouts, manual stitching, PII cleanup |
| INT-02 | inputs/interviews.txt#call-2 | Interview | 2026-02-16 | Lead Growth PM, mid-market, $36k ARR | Direct | CSV bugs, bot workaround, would pay for schedules |
| INT-03 | inputs/interviews.txt#call-3 | Interview | 2026-02-19 | Compliance & Security Director, enterprise, $210k ARR | Direct | audit failure, renewal at risk |
| TKT-01 | inputs/interviews.txt#slack | Chat / in-app feedback | Feb 2026 | 5 users, plan unknown | Direct | unfiltered requests |
| TKT-02 | inputs/tickets.csv | Support tickets (14) | 2026-02-02 – 02-27 | 7 enterprise, 4 mid-market, 3 growth | Direct | cite rows as TKT-02#T-xxxx |
| MET-01 | inputs/export-metrics.csv | Metrics | 4 weeks from 2026-02-02 | all workspaces | Direct | attempts / successes / timeouts by row count |
| MET-02 | inputs/account-usage-note.md#analytics | Metrics (dashboard summary) | 30 days to 2026-02-28 | by plan | Direct | % workspaces exporting; 60s gateway timeout |
| DOC-01 | inputs/account-usage-note.md#sales | Sales leadership email | 2026-02-20 | enterprise accounts | Second-hand | "~40% export weekly"; "6 of 10 renewal calls" |
| CMP-01 | inputs/competitor-notes.md | Competitive | Feb 2026 | 2 competitors | Direct (public docs) | |
