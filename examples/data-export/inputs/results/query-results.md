# Query results from the data team (T1, T3, G4)

Sent by the data team on 2026-03-04. Window: 8 weeks, 2026-01-05 to 2026-03-01. "Account" = the customer company (one account can own several workspaces). ARR = annual contract value on 2026-03-01.

## T1. Accounts with at least one timed-out export, by plan

| plan | accounts | accounts_with_failure | arr_with_failure_usd | plan_arr_usd |
|---|---|---|---|---|
| Enterprise | 25 | 10 | 1,380,000 | 3,250,000 |
| Mid-Market | 80 | 19 | 655,000 | 2,720,000 |
| Growth | 310 | 12 | 58,000 | 1,640,000 |

Extra cut the PM asked for (to settle the 18% vs 40% question):
- Enterprise accounts with at least one export in **every** one of the 8 weeks: 9 of 25 (36%).
- Enterprise **workspaces** with at least one export in the last 30 days: 43 of 231 (19%).

## T3. Large exports (10k+ rows) by size

| size | attempts | timeout_rate | accounts | median_date_range_days |
|---|---|---|---|---|
| <=100k rows | 6,480 | 0.42 | 52 | 21 |
| >100k rows | 496 | 1.00 | 7 | 74 |

T1 re-run for >100k-row exporters only:

| plan | accounts_with_failure | arr_with_failure_usd |
|---|---|---|
| Enterprise | 6 | 905,000 |
| Mid-Market | 1 | 42,000 |

Note from the analyst: all 7 accounts that export >100k rows also have failures at ≤100k rows, so they are counted in both rows above. The $210k health-data account is one of the 6 enterprise accounts.

## G4. Regulated accounts and personal data in exports

| industry | accounts (Enterprise + Mid-Market) | arr_usd |
|---|---|---|
| Health | 4 | 610,000 |
| Finance | 4 | 520,000 |
| Education | 1 | 38,000 |
| Government | 0 | 0 |

- Large exports (10k+ rows) that include at least one column tagged as email, phone or name: 31% of attempts.
- G3 (automated/bot exports) was not run this round; the data team needs the session logs, which are kept only 14 days.
