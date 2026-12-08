---
name: ph-write-prd
description: Write the PRD (product requirements document) for an initiative from its validated hypotheses and evidence. Lean 1–2 page PRD for solo builders, full PRD for teams; every requirement traced to evidence or a validated hypothesis, with success metrics, counter-metrics and baselines, expected impact and what might get worse, non-goals with reasons, rollout and, for a POC going to production, the production-readiness checklist. Also revises a PRD after review. Use after ph-validate-hypotheses, or when someone asks "write the PRD", "write up requirements", "spec what we're building" (for people, not yet for a coding agent), "turn this into a PRD", or "update the PRD with the review comments".
argument-hint: "<initiative slug> [revise]"
---

# ph-write-prd: Define what we're building and why

Write the document a team (or a future you) can build from and argue with: **what problem, for whom, what we'll build, how we'll know it worked, and what might get worse**. Nothing in it is new: every requirement comes from evidence or a hypothesis that survived validation.

Read first: [shared conventions](references/conventions.md). Then the initiative's `profile.md`, its playbook in [playbooks/](references/playbooks/README.md) (sets lean vs full, the define checklist, and whether a strategy doc is needed), `01-insights.md`, `02-hypotheses.md`, `03-validation/` (especially `results.md` and `mvp-spec.md` if present), `decisions.md`, and `product/baseline.md` if it exists.

## Workflow

### 1. Load and check readiness
- If the validate decision in `decisions.md` isn't **Proceed**, say so. If the user wants the PRD anyway (e.g. they already ran the tests elsewhere), record it as an override in `decisions.md` with what's untested, and mark every requirement that depends on an untested hypothesis `Low` confidence.
- Check staleness (conventions §6) of `02-hypotheses.md` and `03-validation/results.md` against the evidence register.
- If `05-prd.md` exists, this is a **revision** (see step 8).

### 2. Pick the shape
| Playbook / profile | Template | Length |
|---|---|---|
| solo-0to1 | [prd-lean.md](templates/prd-lean.md) | 1–2 pages |
| scaling-feature (and its stand-ins) | [prd-full.md](templates/prd-full.md) | as short as it can be; typically 3–5 pages |
| Profile says a strategy doc is required | Ask whether to write `04-strategy.md` first. Until v1.1 adds the strategy-doc template, write the PRD and note the gap | |
| Type of work = POC → production v1 | either template **plus** the production-readiness section, from the checklist in [playbooks/README.md](references/playbooks/README.md#production-readiness-poc--production-v1) | |

### 3. Ask only what the documents don't say
Before writing, check that you have these. Ask the user for anything missing, in one short message (at most 4 questions), and record answers as `USR-` evidence:
- The deadline or time box, and who builds it (team size, or "just me")
- Hard constraints: budget, platform, legal or contractual commitments
- For a revision of scope: which options from validation they've ruled out

### 4. Build the requirements from what survived
- **Start from validated hypotheses.** Confirmed ones become requirements. Inconclusive ones can become requirements only if the user accepted the risk in `decisions.md`; mark them `Low` confidence and point to the open test. Killed ones go to **Non-goals** with the result that killed them.
- **Constraints before solutions:** write deadlines, legal and technical limits first; they decide which options are possible.
- **Options:** if validation left more than one solution option standing, compare them in a short table (cost, what it fixes, what it leaves broken, evidence) and state the choice and why. If an option was ruled out by data, say by which result.
- **Requirements describe behaviour a user or reviewer can observe**, not implementation ("an export of 500k rows finishes and the user gets a link", not "use a job queue"). Leave the how to engineering unless a constraint forces it.
- **Priority:** P0 = the release fails its purpose without it; P1 = expected, can slip one release; P2 = nice to have. Keep P0 small.
- Each requirement has: ID (`R1`…), priority, the requirement, **traces to** (`H#`, `P#`, evidence IDs), an acceptance check a person can verify, and confidence.
- **Every P0 must trace** to cited evidence or a validated hypothesis. A P0 resting only on an assumption is a ⛔ blocking item in scaling-feature: flag it, don't hide it.

### 5. Metrics, impact and what might get worse
- **Success metric(s):** the primary metric (a north-star metric for full PRDs), each with **baseline (value, source, time window)**, target, and when it's measured. A metric with no baseline gets one of: the query to get it, or an instrumentation requirement.
- **Leading indicators** (full PRD): early numbers that move first.
- **Counter-metrics / guardrails:** what might get worse, with a threshold that stops or rolls back the release. Take them from the hypotheses' "might get worse" lines and the validation guardrails.
- **Expected impact and expected regression** per requirement group, with ranges and sources. Ranges, not single numbers, unless measured.

### 6. Fill the rest
- **Non-goals and rejected requests:** everything that was asked for but isn't in scope, each with a one-line reason (killed hypothesis, noise from discover, later release).
- **Rollout and measurement:** staged rollout, feature flags, who gets it first, the stop rule (full PRD; for lean, one paragraph). A test that hasn't run yet (e.g. an experiment) can become the first stage of rollout; say so.
- **Risks, open questions, unknowns:** each has an owner or a validation task. Include accepted risks from `decisions.md`.
- **Dependencies:** other teams, contracts, legal steps (e.g. terms updates) that must land before launch.
- **Production readiness** (POC → v1 only): each checklist item as a requirement or an explicit, logged acceptance of risk. ⛔ items block launch.
- **Traceability table** at the end: requirement → hypothesis → evidence → test result. This is what ph-review-prd checks.
- **Context, Summary and Terms used** per conventions §8. The summary states the ask: what decision or support is needed from readers.

### 7. Check and save
- **Self-check before the checklist:** (1) every number in the requirements and metrics (limits, thresholds, sizes) has a citation or an **Assumption** label; (2) each metric's target is defined the same way as its baseline; (3) bugs that validation or discovery said to fix now are **not** requirements: list them under Non-goals as "raise with ph-raise-issues".
- Run the playbook's **define checklist** (✅ / ⚠️ / ❌), plus production readiness if it applies. Put the results at the end of the PRD. Blocking (⛔) failures are listed first.
- If the playbook offers a rubric and the profile or user wants it, add it, levels in words, no averaged score.
- Save `05-prd.md` with front matter `stage: define`, `status: draft`. Add a line to `changelog.md`. Define is not a decision point in v1 playbooks; review is.

### 8. Revision mode (after ph-review-prd, or new evidence)
- Read the latest `06-reviews/review-v<N>.md` and the user's choices on each issue.
- Change the PRD; bump `version`; add a **Revision notes** section at the top listing each review issue as **addressed** (how), **declined** (why, in the user's words) or **deferred** (to where).
- Never drop a requirement silently: move it to Non-goals or Later with a reason.
- The earlier review is now stale; say that ph-review-prd should run again on the new version.

### 9. Hand off
Chat summary: the scope in two lines, P0 count, metrics with baselines, the biggest risk, checklist failures. Next step: `ph-review-prd`.

## Rules
- **Finish with where you are** (conventions §11): refresh `product/STATUS.md` (rebuilt from the files and any builder traces, plus one new log line for this run) and end your reply with its four-line footer.
- Nothing new in the PRD: a fact without a citation is an **Assumption** and labelled as one.
- Numbers carry source and time window. Conflicting numbers are resolved (cite the resolution) or flagged.
- Write for a smart reader outside the team; a new engineer should be able to act on it without the author in the room.
- The PRD says *what* and *why*; *how* belongs to engineering and the SPEC (ph-handoff-to-developers).
- Shorter is better. Cut anything a reader wouldn't miss.
