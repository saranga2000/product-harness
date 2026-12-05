# Example: Data export reliability (fictional)

A fictional B2B event-analytics company. Its enterprise customers are struggling to get data out.
Every name, company and number here is made up.

## Inputs (`inputs/`)
| File | What it is |
|---|---|
| `interviews.txt` | 3 customer discovery calls + unfiltered Slack/in-app feedback |
| `tickets.csv` | 14 support tickets (Feb 2026) with plan and account value |
| `export-metrics.csv` | Weekly export attempts, successes and timeouts by row count |
| `account-usage-note.md` | Analytics usage stats **and** a Sales claim that disagree (a deliberate conflict) |
| `competitor-notes.md` | Two competitors' export capabilities |

## Try it
In Claude Code or Cowork with the Product Harness plugin installed, from this folder:
```
/product-harness:ph-start Enterprise customers can't export data reliably (evidence in inputs/)
/product-harness:ph-discover
```

## Reference output
`product/export-reliability/` holds the harness's own output for this example, committed so you can see what each stage produces without running it.
