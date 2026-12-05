---
playbook: solo-0to1
version: 1
---

# Playbook: Solo 0→1

**For:** a founder, indie hacker or solo builder exploring a new product or feature. There are few or no users, little data, and no approval chain: the main risk is building something nobody wants.

**Philosophy:** speed over ceremony. Learn cheaply, kill bad ideas early, and only write the spec once a hypothesis has survived contact with real people.

## Stages

| Stage | Runs? | Depth | Gate | Decision point? |
|---|---|---|---|---|
| ph-start-initiative | yes | 5 questions max | none | no |
| ph-discover-problems | yes | light: themes, personas, top problems, gaps | checklist | no |
| ph-generate-hypotheses | yes | **heavy**: problem *and* solution hypotheses, riskiest assumption first | checklist | **yes** |
| ph-validate-hypotheses | yes | **heavy**: cheapest tests (conversations, fake door, concierge, prototype) and an MVP spec for a coding agent | checklist | **yes**: Proceed / Pivot / Kill |
| ph-write-prd | yes | **lean PRD** (1–2 pages); no strategy doc | checklist | no |
| ph-review-prd | yes | self-review: 2 critique personas | checklist + critique | **yes** |
| ph-handoff-to-developers | yes | full: SPEC.md, acceptance criteria, tasks | checklist | no |

## Evidence bar

- To leave **discover**: at least one problem stated in the user's words from **≥3 real people** (interviews, DMs, posts, support emails), or the gap recorded as the first validation task.
- To leave **validate**: the riskiest hypothesis has a result: confirmed, killed, or "inconclusive, proceeding with eyes open" (logged as an accepted risk).
- `Low` confidence is acceptable for a **two-way door** (easy to reverse) if kill criteria are written down. One-way doors need `Medium` or better.

## Checklists

**discover**
- [ ] Problem stated without naming a solution
- [ ] Who has the problem is specific (not "everyone")
- [ ] Each insight cites evidence or is marked as an assumption
- [ ] Evidence gaps listed

**hypothesize** (blocking)
- [ ] Each hypothesis is falsifiable: it says what result would prove it wrong
- [ ] The riskiest assumption is identified and tested first
- [ ] Every test is the cheapest one that could change the decision

**validate**
- [ ] Results recorded against the pre-set success/kill criteria (not reinterpreted afterwards)
- [ ] MVP scope is the smallest thing that tests the hypothesis

**define**
- [ ] Every P0 requirement traces to a validated hypothesis or cited evidence
- [ ] Explicit non-goals
- [ ] One success metric and one counter-metric

## Review personas

- **Skeptical target customer:** "Would I switch to this / pay for this? What would I keep using instead?"
- **Pragmatic builder:** "What's the smallest version that ships this week? What will be hard to undo?"

## Documents produced

`01-insights.md`, `02-hypotheses.md`, `03-validation/`, `05-prd.md` (lean), `06-reviews/`, `08-spec/`, `decisions.md`

## Defaults

- Audience: external customers · Stage: 0→1 · Type: feature or new product · Org: solo · Reversibility: two-way door
