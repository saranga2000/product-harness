---
name: ph-run-all-stages
description: Run an initiative's stages one after another, as its playbook sets them out - start, discover, hypothesize, validate, PRD, review, handoff - picking up wherever the initiative is, and stopping at every decision the user must make and every point where something has to happen in the real world (talking to customers, running a test, a fix being built). Never decides for the user. Use when someone says "run it all", "take this as far as it can go", "do the next steps for me", "keep going", "run the pipeline", or wants to go from evidence to a spec without calling each command.
argument-hint: "<initiative slug or a one-line problem> [until <stage>]"
---

# ph-run-all-stages: Keep going until you're needed

Run the playbook's stages in order, **doing the work of each stage exactly as its own skill says**, and stop whenever a person is needed. This skill adds no shortcuts: it saves the user from typing the next command, not from making the decisions.

Read first: [shared conventions](references/conventions.md) and [playbooks/](references/playbooks/README.md).

## Workflow

### 1. Find where things stand
- No `product/product.md`: run ph-setup-product first (it's a conversation; that's a stop).
- No initiative and the user gave a problem in one line: run ph-start-initiative with it. No problem given: ask for it, or suggest ph-help.
- Otherwise read the initiative's `profile.md` (playbook, overrides), every stage file's front matter (version, status, staleness), and `decisions.md`. The **next stage** is the first one the playbook runs that is missing, stale, or waiting on a decision.
- `until <stage>`: stop after that stage even if nothing else would stop you.

### 2. Run one stage
- Run that stage's skill by name (`ph-discover-problems`, `ph-generate-hypotheses`, `ph-validate-hypotheses`, `ph-write-prd`, `ph-review-prd` or `ph-handoff-to-developers`; in Claude Code, `/product-harness:<name>`), and follow it fully, including its checks, its changelog line and its own questions. If the host can't run one skill from another, tell the user the exact command to run next and stop.
- Skip a stage only if the playbook or a logged override in `profile.md` says so; say that you skipped it and why.
- After the stage, show a **two-line summary** (what it produced, the most important finding) before moving on, so the user can follow along and interrupt.

### 3. Stop when a person is needed
Stop, say why, and say exactly what will happen when the user comes back:
| Stop | When | What the user does |
|---|---|---|
| **Decision** | A stage the playbook marks as a decision point finishes | Choose Proceed / Revise / Kill / Park (or Pivot). Record it, then continue unless it's Kill or Park |
| **Blocking check** | A ⛔ checklist item fails | Fix it, or accept it as an override (logged) |
| **Real world** | Tests need running (interviews, a fake door, an experiment), results are missing, or a build has to happen | Do it; come back with results and run this skill again (or the stage itself) |
| **Missing input** | A stage needs evidence or an answer only the user has | Provide it |
| **Act-now risk** | A safety, privacy or legal risk shows up | Raise it with ph-raise-issues before continuing |
A decision asked here is the user's: never answer it, never assume the recommended option, never batch several decisions into one question.

### 4. Continue or finish
- After a Proceed or a Revise (Revise = re-run the earlier stage with what was learned), go back to step 1.
- Finish when the playbook's stages are done (handoff written) or a stop is reached. End with: the stages run this time, the decisions taken (from `decisions.md`), where it stopped and why, and the one next thing to do.

## Rules
- **Where you are** (conventions §11): each stage refreshes `product/STATUS.md`; show the four-line footer at every stop and at the end, so the user always sees which stage the run reached.
- Each stage runs as its own skill says; no stage is shortened because it's part of a run.
- Every decision point is a full stop. The run never records a decision the user didn't make.
- Keep the user informed between stages; long silent runs make the outputs hard to trust.
- Hosts with token or time limits: say how many stages are left and offer to stop after the current one.
