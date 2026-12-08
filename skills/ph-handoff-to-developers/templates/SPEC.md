---
initiative: <slug>
stage: handoff
version: 1
status: draft
playbook: <playbook>
inputs: [05-prd.md (v<N>), 06-reviews/review-v<N>.md, decisions.md]
updated: <YYYY-MM-DD>
---

# SPEC: <initiative name>

## How to start
<For the coding tool from product.md, the first message to send, e.g. for Claude Code, opened in the code repo:>
> Read <absolute path>/08-spec/SPEC.md, acceptance.feature and tasks.md. Work through tasks.md in order, one task at a time. Before writing code for a task, tell me your plan. Stop and ask about anything under "Ask before building". Don't build anything listed under "Not in scope". Put the task ID in every commit message and pull-request title (e.g. "T-03: …").

## Context
<3–4 sentences for a builder with no context: the product, the problem, who it's for, why now. Link to 05-prd.md for the full reasoning.>

## What to build
| ID | Requirement (behaviour to build) | Priority | Acceptance | Where in the code (pointers) |
|---|---|---|---|---|
| R1 | | P0 | `@R1` scenarios | <module / route / table, or "not checked"> |

## Constraints
- **Data and privacy:** <…>
- **Legal / contractual:** <…>
- **Performance and limits:** <…>
- **Rollout:** <feature flag, stages, who decides to widen>
- **Measurement:** <events to add, guardrail metrics and their thresholds>

## Not in scope
| Not doing | Why (from the PRD) |
|---|---|

## Ask before building
| Question | Why it matters | Who answers |
|---|---|---|

## Definition of done
- All `acceptance.feature` scenarios pass (automated where possible)
- All tasks in `tasks.md` meet their "Fixed when" checks
- <guardrail events live; flag off by default; docs updated>

## Handoff checklist
<✅ / ⚠️ / ❌ per item from the skill.>

## Terms used
| Term | Meaning |
|---|---|
