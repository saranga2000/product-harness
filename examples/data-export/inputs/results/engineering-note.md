# Engineering note: why large exports fail (T3)

From the engineering lead, 2026-03-04, after reading the export service logs for two weeks.

**Root cause confirmed.** Exports run inside the web request. The database query for a 50k-row export takes 20–35 seconds; turning the rows into a CSV file takes most of the rest. Anything that isn't finished at 60 seconds is cut off by the gateway (the server in front of our app), which returns error 504. Database load is normal during failures, so it isn't that.

**Second, separate issue.** In the new export screen, the browser builds a preview of the whole file in memory. Above roughly 70k rows that crashes the browser tab on laptops with 8 GB of memory. This explains the "browser crashes at 75k rows" complaint. Fix: preview the first 100 rows only. About 2 days, independent of the rest.

**Rough effort (one team):**
- Streaming export with a 100k-row cap (H4): about 2 weeks. Fixes the timeout for everything up to 100k rows. Above 100k we'd have to show an error.
- Background export (H3): about 6 weeks. The job runs on its own, writes the file to storage, emails a sign-in link when done. Needs a decision on how long files are kept and who can open the link.
- Export permissions by role, personal-data masking and an audit log (H5): about 5 weeks, mostly shared with H3 if built together (the audit log and permissions check sit in the same job).
- H3 and H5 together, one team: about 9 weeks. That lands mid-June if we start 2026-04-06.

**Risk:** background exports produce files that sit in storage; that's new for us and needs the security review's answer on retention and encryption.
