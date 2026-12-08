---
name: ph-validate-hypotheses
description: Test product hypotheses. First checks them against data that already exists (files, analytics, warehouse, tickets via connectors); for the rest, produces ready-to-run research kits (interview guide, survey, fake-door or pre-sale page, data queries, instrumentation request, review checklist) and a minimal MVP or prototype spec a coding agent can build. When results come back, scores them against the success and kill criteria set beforehand and asks for a Proceed / Pivot / Kill decision. Use after ph-generate-hypotheses, or when someone asks "how do I test this", "write me an interview guide", "is there data for this", "spec the smallest MVP", or comes back with interview notes or experiment results.
argument-hint: "<initiative slug> [results: paste or attach]"
---

# ph-validate-hypotheses: Test the bets

Find out cheaply whether the riskiest hypotheses hold, using **data we already have first**, then the smallest tests that can answer the rest. Results are judged against criteria set **before** the test.

Read first: [shared conventions](references/conventions.md). Then the initiative's `profile.md`, its playbook (sets depth, checklist, decision point), `02-hypotheses.md` and `decisions.md`.

## Two modes

- **Plan mode** (no results yet): run the data checks, write the kits, write the MVP spec if one is needed.
- **Results mode** (the user brings back notes, numbers or recordings): register them as evidence, score them, update the hypotheses, ask for a decision.

Detect the mode from what the user brings and what exists in `03-validation/`. A run can do both (some tests have results, others still need kits).

## Workflow: plan mode

### 1. Load
- Read `02-hypotheses.md`; check it isn't stale against `01-insights.md` and `evidence/index.md` (conventions §6).
- Take the test sequence and the test the user chose at the hypothesize decision (from `decisions.md`). Don't reorder it without saying why.

### 2. Check existing data first
For each hypothesis that existing data could speak to:
- Look in registered evidence, then connectors (`~~product analytics`, `~~data warehouse`, `~~user feedback`), then the user's repo (logs, eval outputs, usage exports).
- Run the check if you can (read the CSV, count the tickets, run the query). If you can't, write the exact query or steps in `03-validation/data-checks.md` for the user to run.
- Record each check as **supports / contradicts / can't test** with numbers, the time window and the definition used. Register new data as evidence (`MET-`/`TKT-` IDs).
- A data check can settle a hypothesis outright; if so, say so and drop its kit.

### 3. Write a kit for each remaining test
One file per test in `03-validation/`, each starting with: hypothesis tested, success/kill criteria (copied from `02-hypotheses.md`, unchanged), who, how many, effort, and how to report results back. Then the kit itself:

| Test type | File | Must contain |
|---|---|---|
| Conversations | `interview-guide.md` | Who to recruit and how (message to send); 5–8 open questions about **past behaviour**, not opinions or the idea ("tell me about the last time…"); what to listen for per hypothesis; questions to avoid (leading, "would you use…"); a one-page notes template per person |
| Survey | `survey.md` | Screener, ≤10 questions mapped to hypotheses, target n and channel, how answers map to the criteria |
| Fake door / pre-sale / waitlist | `fake-door.md` | Page copy (headline, 3 bullets, price if testing value, call to action), what action counts as a signal (sign-up, deposit, calendar booking), traffic source, how long to run; honest wording: say it's coming soon, never take money for something you can't deliver without a refund promise |
| Concierge / Wizard-of-Oz | `concierge.md` | What you'll do by hand, for whom, for how long, what you'll measure |
| Data query / instrumentation | `data-checks.md` / `instrumentation.md` | The query, or the event to add (name, properties, when it fires), and the baseline to compare against |
| Experiment (scaling) | `experiment.md` | Metric, population, split, duration, stop rule, guardrail metric |
| Quality re-run | `quality-check.md` | Which existing tests/evals to re-run, on what data, the pass bar, and how it maps to the hypothesis |
| Qualified review (legal, privacy, safety, security) | `review-checklist.md` | The questions a qualified person must answer, the facts they will need (what data, where it's stored, who sees it), and the decision it unblocks. Never answer the legal questions yourself |

### 4. MVP / prototype spec (only if a test needs something built)
Write `03-validation/mvp-spec.md` for a coding agent (Claude Code, Codex, Cursor):
- **Purpose:** the hypothesis it tests and the result that would kill it
- **Smallest scope:** what's in, and an explicit **not in** list (the playbook checklist demands the smallest thing that tests the hypothesis)
- **Users and flow:** who uses it and the 3–6 steps of the one flow that matters
- **What to measure:** events or observations, and where they're recorded
- **Constraints:** data handling, privacy, cost ceiling, time box
- **Done when:** acceptance checks a person can verify in minutes
- **Throwaway or keep:** say which, so the coding agent picks the right level of care
This is not the full SPEC; that comes from ph-handoff-to-developers after Define.

### 5. Write `03-validation/plan.md`
An index: each test, its status (`planned / running / done / dropped`), its kit file, the owner (usually the user), a target date, and what will happen on each outcome. Front matter `stage: validate`.

## Workflow: results mode

### 6. Register results as evidence
Save notes, transcripts, numbers into `evidence/` with new IDs (interviews `INT-`, survey `SRV-`, experiments `EXP-`, usage `USR-`). Summarise people by role and segment; leave out personal data (and any data about children).

### 7. Score against the pre-set criteria
In `03-validation/results.md`, for each test: the criteria (unchanged), what happened (cited), and the verdict **confirmed / killed / inconclusive**. If the evidence doesn't meet either criterion, it's inconclusive; don't round it up. If you think the criteria were wrong, say so separately and propose new ones **for a re-test**; never re-score the old test against new criteria.

Also record **surprises**: new problems, segments or objections the test surfaced. They may send the user back to ph-discover-problems.

### 8. Update hypotheses
Bump `02-hypotheses.md`: mark each tested hypothesis with its verdict and evidence, adjust confidence, and note which hypotheses are now the riskiest.

### 9. Gate and decision
- Run the playbook's **validate checklist** and evidence bar (✅ / ⚠️ / ❌).
- If it's a decision point, present: what was confirmed, what was killed, what's inconclusive, and the recommendation. Ask **Proceed / Pivot / Kill / Park** (Pivot = back to ph-generate-hypotheses with what we learned). "Inconclusive, proceeding with eyes open" is valid only when the user accepts it as a risk in `decisions.md`.
- Add a line to `changelog.md`.

### 10. Hand off
Chat summary. Plan mode: the data-check results, the kits written, what the user needs to do this week. Results mode: verdicts, recommendation, and next step (`ph-write-prd` on Proceed).

## Rules
- **Finish with where you are** (conventions §11): refresh `product/STATUS.md` (rebuilt from the files and any builder traces, plus one new log line for this run) and end your reply with its four-line footer.
- Data first, then talk to people, then build. Building to learn is the most expensive test.
- Criteria are frozen once set. Results are reported as they came out, including the disappointing ones.
- Interview questions ask about past behaviour, never "would you use / pay for".
- Kits must be usable as-is: no placeholders the user has to invent (a real recruiting message, real page copy).
- Anything involving people's data, children, money or regulated areas gets a qualified-review item before it reaches real users.
