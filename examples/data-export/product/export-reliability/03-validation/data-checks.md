---
initiative: export-reliability
stage: validate
version: 1
status: draft
playbook: scaling-feature
inputs: [02-hypotheses.md, evidence/index.md]
updated: 2026-12-05
---

# Data checks: Export reliability

Data we already have, checked before asking anyone for time or building anything.

## Run now, on registered evidence

| Check | Hypothesis | Result | Verdict |
|---|---|---|---|
| D1. Is the failure pattern stable or a one-off spike? | H1 | Large-export attempts per week: 812, 867, 855, 882 (up 9% in 4 weeks); timeout rate flat in every size band each week [MET-01] | **Supports**: a steady, slightly growing problem, not an incident |
| D2. Do failures stop at the 60-second cutoff? | H3, H4 | The slowest 5% of exports take 60–62 s in every failing band, every week; under 10k rows they take 4–5 s [MET-01] | **Supports** the timeout explanation; engineering confirmation still needed (T3) |
| D3. How much would a 100k-row streaming cap cover? | H4 | 1,353 of 1,600 large-export failures (85%) are at or under 100k rows; 247 (15%) are above [MET-01] | **Can't decide yet**: depends on *who* the >100k exporters are (T1) |
| D4. Floor on revenue touched, from tickets alone | H1, H2 | Export-failure tickets come from 3 accounts ($243k ARR) plus INT-02 ($36k); governance tickets and interviews from 3 accounts (~$510k) [TKT-02, INT-01..03] | **Can't test** H1 (tickets are a floor, not a size); gives a minimum of ~$790k ARR across P1 + P2 |

**Assumption:** accounts are identified by matching ARR values in TKT-02 (same as in 01-insights).

## Queries for the data team (T1, T3, G3, G4)

Table and column names are placeholders; map them to the warehouse.

**T1. Failing accounts and their ARR (H1)**
```sql
WITH failing AS (
  SELECT DISTINCT account_id FROM exports
  WHERE started_at >= CURRENT_DATE - 56 AND status = 'timed_out'
)
SELECT a.plan,
       COUNT(f.account_id)                                   AS accounts_with_failure,
       SUM(CASE WHEN f.account_id IS NOT NULL THEN a.arr_usd END) AS arr_with_failure,
       SUM(a.arr_usd)                                        AS plan_arr
FROM accounts a LEFT JOIN failing f USING (account_id)
GROUP BY a.plan;
```
Decision rule (from 02-hypotheses): success if failing accounts hold ≥15% of enterprise + mid-market ARR; kill if <5%.

**T3. Row count vs date range, and who exports >100k rows (H3 vs H4)**
After this query, also run T1's query restricted to `row_count > 100000` to get the ARR of the >100k exporters.
```sql
SELECT CASE WHEN e.row_count > 100000 THEN '>100k' ELSE '<=100k' END AS size,
       width_bucket(e.date_range_days, 0, 90, 6)                     AS range_bucket,
       COUNT(*) AS attempts,
       AVG((e.status = 'timed_out')::int) AS timeout_rate,
       COUNT(DISTINCT e.account_id) AS accounts
FROM exports e
WHERE e.started_at >= CURRENT_DATE - 56 AND e.row_count >= 10000
GROUP BY 1, 2 ORDER BY 1, 2;
```

**G3. Accounts automating exports (sizes P3 and the bot risk)**
Sessions that request an identical export (same filters) at the same time of day on ≥5 days in 14, or with a headless-browser user agent.

**G4. Regulated accounts / personal data in exports (sizes P2)**
Count of accounts by industry (health, finance, education, government), and of exports including columns tagged as email, phone or name.

## Instrumentation needed before T4
Add an event `export_completed` with `account_id`, `row_count`, `duration_s`, `delivery` (`download` / `background`), `contains_pii_columns` (true/false), `user_role`. Baseline: 4 weeks before the experiment. This is the guardrail for H7.
