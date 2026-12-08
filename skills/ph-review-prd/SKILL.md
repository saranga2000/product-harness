---
name: ph-review-prd
description: Review a PRD before engineering starts. Checks that every requirement and number traces to real evidence, runs the playbook's define checklist (and production readiness for a POC going to v1), has critique personas (design, engineering, data, go-to-market, plus privacy/security/legal when personal data, children, money or regulated areas are involved) say in plain words what would make them say no, optionally scores a rubric, consolidates the issues, and asks the user to decide Proceed / Revise / Kill / Park. Use after ph-write-prd, or when someone asks "review this PRD", "poke holes in this", "is this ready for engineering", "what would the eng lead say", or brings an existing PRD to check.
argument-hint: "<initiative slug> [rubric]"
---

# ph-review-prd: Would this survive the room?

Find what would make the people who must build, measure, sell or sign off on this say no, **before** they spend time on it. The review advises; the user decides.

Read first: [shared conventions](references/conventions.md). Then the initiative's `profile.md`, its playbook (review personas, define checklist, rubric, decision point), `05-prd.md`, and every file the PRD cites: `02-hypotheses.md`, `03-validation/results.md`, `evidence/index.md`, `decisions.md`.

An existing PRD the user brings (no initiative folder): review it the same way, but evidence checks can only test what the document itself cites; say so, and offer ph-start-initiative to register the evidence.

## Workflow

### 1. Load
- If the PRD is stale against its inputs (conventions §6), say so first.
- If `06-reviews/` has an earlier review, read it and the PRD's **Revision notes**: this review checks whether earlier issues were addressed, not only new ones.
- Output file: `06-reviews/review-v<PRD version>.md` from [templates/review.md](templates/review.md). When this is a re-review, set the earlier review's `status: superseded`.

### 2. Evidence check (mechanical; do this before any opinion)
For every requirement and every number in the PRD:
- Does it cite something? Does the cited ID exist in `evidence/index.md`?
- **Open the cited evidence** and check it says what the PRD claims (right number, unit, segment, time window). Spot-check at least every P0 and every metric baseline; all of them if the PRD is short.
- Inconclusive or killed hypotheses used as if confirmed; conflicts presented as settled; assumptions not labelled.
- Record each problem as an issue with the PRD section and the evidence ID. A wrong number in the PRD is a **blocker**.

### 3. Checklist
Run the playbook's **define** checklist (✅ / ⚠️ / ❌), plus the [production-readiness checklist](references/playbooks/README.md#production-readiness-poc--production-v1) if the type of work is POC → production v1. ⛔ items that fail are blockers.

### 4. Critique personas
Use the playbook's personas. **Add** a reviewer when the PRD touches:
- personal data, children's data, health or payment data → **Privacy & security**
- contracts, regulated customers, terms of service, money → **Legal / compliance**
- people with disabilities or a new UI flow → accessibility goes to **Design** explicitly

Write each persona **separately**, as that person would after reading the PRD alone: don't let one persona's points shape another's. Each persona writes, in plain words:
- **What would make me say no** (one or two sentences, or "nothing")
- **Concerns**, each tied to a PRD section, with severity: **blocker** (can't proceed until fixed), **should fix** (fix before handoff), **consider** (judgement call)
- **Questions** the author must answer
Concerns must be specific to this PRD and its evidence. Generic advice ("consider scalability") is not a concern; cut it.

These are simulations of reviewers, not a substitute for them. List the **questions to take to real people** (the actual eng lead, counsel, a customer) where a simulated answer isn't good enough.

### 5. Rubric (optional)
Only if the profile, the playbook or the user asks. Score each dimension with the level described in words and one line of reasoning. Never average into one number.

### 6. Consolidate
One **issues table**, deduplicated across the evidence check, checklist and personas: ID, severity, the issue, PRD section, raised by, suggested change. Blockers first. Then a short **verdict**: ready / ready with changes / not ready, and why, in two or three sentences.

Problems found in the **product itself** (not the PRD), e.g. a reviewer spots an existing bug, are not PRD issues: list them separately and offer `ph-raise-issues`.

### 7. Decision
Review is a decision point in v1 playbooks. Present the verdict, blockers and the recommendation, and ask **Proceed / Revise / Kill / Park**:
- **Proceed** with open blockers only if the user accepts each one as a risk; log them in `decisions.md`. Set the PRD's `status: approved`.
- **Revise**: ask which issues to address and which to decline (with a reason); then run `ph-write-prd` in revision mode, and review again.
- Record the decision in `decisions.md` and a line in `changelog.md`.

### 8. Hand off
Chat summary: verdict, blockers, decision. Next: `ph-handoff-to-developers` on Proceed; `ph-write-prd` (revise) on Revise.

## Rules
- **Finish with where you are** (conventions §11): refresh `product/STATUS.md` (rebuilt from the files and any builder traces, plus one new log line for this run) and end your reply with its four-line footer.
- Evidence before opinion: the mechanical check runs first and its findings outrank any persona's taste.
- Personas critique; they never rewrite the PRD. The author (ph-write-prd) revises.
- Severity in words (blocker / should fix / consider), not scores.
- Never record a decision the user didn't make.
