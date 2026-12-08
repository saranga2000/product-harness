---
name: ph-handoff-to-developers
description: Turn an approved PRD into a handoff a coding agent or developer can build from - 08-spec/SPEC.md (what to build, constraints, what not to build, what to ask instead of guessing), acceptance.feature (plain Given/When/Then tests for every must-have requirement) and tasks.md (small ordered tasks, each with a check), written for the coding tool chosen at setup (Claude Code, Codex, Cursor, GitHub Copilot, Gemini CLI). Can file the tasks in the project tracker. Never writes the product's code. Use after ph-review-prd says Proceed, or when someone says "hand this off", "write the spec", "make tickets for engineering", "give this to Claude Code / Cursor / Codex", or "break this into tasks".
argument-hint: "<initiative slug>"
---

# ph-handoff-to-developers: From PRD to something buildable

Give the builder (a person, or a coding agent in another session) everything they need **to build the right thing without the PM in the room**, and nothing that pretends to decide how. The spec carries the PRD's what and why, its constraints and its tests; the builder owns the how.

Read first: [shared conventions](references/conventions.md) (§9: the Product Harness doesn't build). Then `product/product.md` (who builds, which coding tool, where the code lives, tracker), `product/baseline.md` if it exists, the initiative's `profile.md`, its playbook (handoff depth), `05-prd.md`, the latest `06-reviews/`, and `decisions.md`.

## Workflow

### 1. Check readiness
- The PRD should be `approved` with a Proceed decision after review. If not, say so; continue only if the user says so, and log it as an override in `decisions.md`.
- If the PRD is stale against its inputs, or a review issue was deferred "to the spec" or "to technical design", carry it into the spec's open questions.
- A spec for a quick validation test (prototype, fake door) is `03-validation/mvp-spec.md` from ph-validate-hypotheses, not this skill.

### 2. Read the code, lightly (if it can be reached)
The builder will read the code properly; the spec only needs enough to point them at the right places and avoid contradicting what exists:
- From `baseline.md` and a quick look at the repo: the parts of the code each requirement touches (modules, routes, tables, config flags), existing tests, conventions files (`AGENTS.md`, `CLAUDE.md`, contributing guides).
- Name places as **pointers**, never as instructions about how to change them. If you can't reach the code, say so in the spec and leave pointers out.
- Read only; never edit, run or commit anything in the product's repo.

### 3. Write `08-spec/SPEC.md`
From [templates/SPEC.md](templates/SPEC.md). Rules:
- **Nothing new.** Every requirement is the PRD's (same IDs `R1`…), restated as behaviour the builder can test. If writing the spec exposes a gap (an undefined state, a missing error message), list it under **Ask before building**; don't invent the answer.
- **Constraints** come over complete: privacy and data rules, legal deadlines, performance limits, rollout and feature flags, the guardrail metrics and the events that measure them.
- **Not in scope**: copy the PRD's non-goals. Coding agents add helpful extras; this list is what stops them.
- **Ask before building**: open questions, deferred review issues, and anything where a wrong guess is expensive (data deletion, permissions, money, children's data). Tell the builder to stop and ask rather than choose.
- **For the coding tool** (from `product.md`): a short **How to start** section with the first message to send, written for that tool. It asks the builder to put the task ID in every commit message and pull-request title: that's how STATUS.md and ph-verify-fixes see the work, whether the builder is a coding agent or a team of developers. Point the agent at the three files by path. If the product folder is outside the code repo, use the absolute path. Don't put files into the product's repo; the user decides whether to copy the spec there.

### 4. Write `08-spec/acceptance.feature`
From [templates/acceptance.feature](templates/acceptance.feature): plain Given / When / Then scenarios, readable by a non-engineer.
- At least one scenario per P0 requirement, tagged with its ID (`@R1`); include the failure or edge case the PRD names (expired link, no permission, over the limit).
- Guardrails get scenarios too where they're testable in the product (e.g. small exports stay instant).
- Scenarios describe what a user or reviewer sees, not internal calls.

### 5. Write `08-spec/tasks.md`
From [templates/tasks.md](templates/tasks.md): an ordered list of small tasks (each about a day or less for one person or one agent session), in an order that keeps the product working after each one.
- Each task: ID (`T-01`…), the requirement IDs it serves, what's done when it's done, the **Fixed when** checks (the scenarios it makes pass, or a command), dependencies, and **Needs a person** where a human must act (legal sign-off, a customer's list, a decision).
- Put things that unblock measurement first (events, feature flags), and human dependencies early so they're not discovered late.
- Same shape as ph-raise-issues issues, so **ph-verify-fixes** can check tasks after the build.

### 6. Check
Handoff checklist (✅ / ⚠️ / ❌), written at the end of `SPEC.md`:
- [ ] Every P0 requirement has at least one acceptance scenario, and every scenario traces to a requirement
- [ ] Every task traces to a requirement or a constraint; no task adds scope beyond the PRD
- [ ] Non-goals copied into "Not in scope"
- [ ] Privacy, data and legal constraints carried over; anything touching personal or children's data is in "Ask before building" unless the PRD settles it
- [ ] Rollout, feature flags and guardrail measurement included (scaling-feature playbook)
- [ ] Open questions and deferred review issues listed, each with an owner

### 7. File tasks (optional) and hand off
- Ask whether to file the tasks in the tracker from `product.md` (same rules as ph-raise-issues: show the list and destination, ask once, label `product-harness`, keep privacy-sensitive detail out of public trackers). Record links in `tasks.md`.
- Add a line to `changelog.md`. Handoff is not a decision point.
- Chat summary: what's in the spec, how many scenarios and tasks, the "ask before building" items, the exact first message for the coding tool, and what comes next: build in the coding tool → `ph-verify-fixes` on the tasks → after launch, new evidence → `ph-discover-problems` (the next round).

## Rules
- **Finish with where you are** (conventions §11): refresh `product/STATUS.md` (rebuilt from the files and any builder traces, plus one new log line for this run) and end your reply with its four-line footer.
- The Product Harness never edits, runs or commits the product's code. It writes the handoff; the builder builds.
- Nothing in the spec that isn't in the PRD, its constraints or its review. Gaps become questions, not decisions.
- Write for a builder with no context: every term explained, every path absolute or relative to a stated root.
