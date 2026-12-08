---
name: ph-discover-problems
description: Turn raw product evidence (interview notes, call transcripts, support tickets, Slack feedback, survey verbatims, analytics exports, competitor notes) into evidence-traced insights. Separates real problems from feature requests and noise, sizes problems, triangulates with metrics, flags conflicting sources, and lists the evidence gaps to close next. Use when someone has a pile of customer feedback or research to make sense of, asks "what are customers really asking for", "synthesize these notes", "what problem should we solve", or after ph-start-initiative.
argument-hint: "<initiative slug, or paste/attach evidence>"
---

# ph-discover-problems: From evidence to insights

Find the **real problems** in the evidence, say how sure we are about each one and why, and list what we still need to find out.

Read first: [shared conventions](references/conventions.md). Then read the initiative's `profile.md` and its playbook in [playbooks/](references/playbooks/README.md); the playbook sets the depth and the checklist for this stage.

## Workflow

### 1. Load the initiative
- Find `product/<slug>/` (ask if there are several). If none exists, run the ph-start-initiative workflow first (briefly).
- Read `profile.md`, the playbook, and `evidence/index.md`.
- If `product/baseline.md` exists, use it for what the product does today and cite it (`[BAS#section]`) rather than re-reading the code and docs it covers.
- If `01-insights.md` already exists, this is a **revision**: read it, work out what's new in the evidence since its `updated` date, and update rather than rewrite.

### 2. Gather evidence
- Register anything new the user has pasted or attached (save to `evidence/`, assign IDs).
- If connectors are available, pull **only what this initiative needs**: tickets matching the topic in `~~user feedback`, the relevant funnel or usage metric in `~~product analytics` / `~~data warehouse`, recent call notes in `~~meeting transcription`, discussions in `~~chat`. Save excerpts and register them.
- If there's very little evidence (e.g. one source), say so plainly. Still do the analysis, but expect mostly `Low` confidence and a long gaps list.

### 3. Extract observations, source by source
For each source, note (with its ID):
- **Pains and frictions:** what fails, how often, what it costs them
- **Workarounds:** what people do today instead (strong signal: they care enough to hack around it). Dangerous workarounds (security, compliance, data loss) are high severity
- **Requests:** what they *asked for*, recorded as stated
- **Verbatim quotes** worth keeping
- **Context:** segment, role, size or value of the account, frequency of use
- **Metrics:** values with units, time window and definition

### 4. Turn requests into problems
For every request, ask **"what problem would this solve for them?"** and attach the request to that problem. Several different requests often point to one underlying problem (e.g. "S3 sync", "email me a link", "Slack notification" → *exports must finish without me waiting*). Keep the original requests listed under the problem; they are useful design input later.

### 5. Cluster into problem insights
Group observations into **problem insights**. For each one:
- **Statement:** one sentence, describing the problem, not a solution
- **Who:** which segments/personas, and how many sources
- **Evidence:** cited IDs, the best quote, the relevant numbers
- **Breadth:** how many independent sources and segments; across which methods (interviews, tickets, metrics)
- **Severity:** what it costs: time, money, risk, churn, blocked work. A single source can be high severity (e.g. a compliance blocker on a renewal)
- **Size** (depth per playbook): how many users/accounts and how much value is affected; cite data or mark the sizing as a gap
- **Confidence:** High / Medium / Low per conventions §4, with a one-line reason

Rank insights by **severity × breadth**, adjusted by confidence. Show the ranking logic in one line per insight; don't hide it in a score.

### 6. Check qualitative claims against data
Where metrics exist, test what people said against them ("users say exports time out above 7 days of data" vs the error rate by date range). Record whether the data **supports**, **contradicts** or **can't test** each top insight. Record contradictions in **Conflicts** (conventions §5); never smooth them over.

Also check **staleness and changed intent**:
- **Stale evidence:** a status table, metric or eval that is older than other sources contradicting it (e.g. a README saying "not started" for something shipped since) is a conflict. Record it, and prefer the newer, more direct source.
- **Changed intent:** when the user's current goals contradict the principles written in their own docs (e.g. "local-first" vs "now a web app"), record it as a conflict and note what the old principle was protecting, so it isn't silently lost.

**Legal, regulatory and safety implications** (children's data, health data, payments, privacy law): flag them as high severity, state them as `**Assumption:** … needs review by someone qualified`, and add a gap to get that review. Never present a legal conclusion as fact.

### 7. Reject noise, explicitly
List requests or observations you are **not** carrying forward, each with a reason:
- one-off with no pattern **and** low severity
- outside the target segment or the initiative's scope
- a solution with no identifiable problem behind it
- already solved, or a minor bug that belongs in the bug tracker

A bug that is **severe or widespread** stays as an insight, marked "route to bug tracker now": fixing it shouldn't wait for this initiative. Low frequency **is not** a reason by itself. A rare but severe issue (security, compliance, a blocked renewal) stays in.

### 8. Personas and jobs-to-be-done
Describe 2–4 personas or segments that actually appear in the evidence (not invented ones): role, context, the job they're trying to get done, their main pain, and how they differ from each other. Note where their needs **conflict**.

### 9. Evidence gaps
List what we **don't know but need to**, most decision-relevant first. For each gap, say why it matters and the **cheapest way to close it** (a query, 3 calls with a specific segment, a survey question, an instrumentation change). These feed ph-generate-hypotheses and ph-validate-hypotheses.

### 10. Write `01-insights.md` and run the gate
- Write the artifact from [the template](templates/insights.md) with front matter (conventions §6). Keep it as short as the playbook allows. Write for a reader outside the team (conventions §8): a **Context** paragraph first, plain wording, and a **Terms used** glossary at the end.
- Run this stage's **checklist from the playbook**. Show results as ✅ / ⚠️ / ❌ with one line each. Blocking (⛔) items that fail must be fixed or explicitly overridden by the user (log overrides in `decisions.md`).
- If the playbook marks discover as a **decision point**, ask the user Proceed / Revise / Kill / Park and record it in `decisions.md`.
- Add a line to `changelog.md`.

### 11. Hand off
Reply with a short summary in chat (the artifact has the detail):
- top 3 problems, each with its confidence
- the most important conflict or gap
- checklist result
- next step: `ph-generate-hypotheses`

## Rules
- **Finish with where you are** (conventions §11): refresh `product/STATUS.md` (rebuilt from the files and any builder traces, plus one new log line for this run) and end your reply with its four-line footer.
- Every claim cites evidence IDs or is labelled `**Assumption:**`.
- Don't propose solutions or features here, beyond recording what users asked for. That's ph-generate-hypotheses's job.
- Don't inflate confidence because the story is tidy. Many quotes from one segment is still one segment.
- Summarise people by role and segment; leave out personal data.

---
*The confidence levels and triangulation approach build on ideas from Anthropic's knowledge-work-plugins (Apache License 2.0). See [NOTICE](https://github.com/saranga2000/product-harness/blob/main/NOTICE).*
