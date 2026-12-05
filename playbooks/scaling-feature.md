---
playbook: scaling-feature
version: 1
---

# Playbook: Scaling Feature

**For:** a PM in a product with real users, real data and a team: adding, improving or fixing a feature. The main risks are solving a loud-but-small problem, hurting something else (regressions), and misalignment across functions.

**Philosophy:** ground everything in data, size the impact, name the trade-offs, and get the right people to critique it before engineering starts.

## Stages

| Stage | Runs? | Depth | Gate | Decision point? |
|---|---|---|---|---|
| ph-start-initiative | yes | full profile | none | no |
| ph-discover-problems | yes | **full**: triangulate qualitative evidence with metrics; size each problem; flag conflicts | checklist | **yes** |
| ph-generate-hypotheses | yes | medium: problem-size and solution-impact hypotheses, with expected impact *and* expected regression | checklist | no |
| ph-validate-hypotheses | yes | **data-first**: query existing analytics/warehouse; then experiment designs (A/B, dogfood, staged rollout) | checklist | **yes** |
| ph-write-prd | yes | **full PRD**; strategy doc only if overridden | checklist + rubric (optional) | no |
| ph-review-prd | yes | **cross-functional**: 4 critique personas | checklist + critique | **yes**: Proceed / Revise / Kill |
| ph-handoff-to-developers | yes | full + rollout plan, feature flags, guardrail monitoring | checklist | no |

## Evidence bar

- To leave **discover**: each top problem is sized (how many users/accounts, how often, how much revenue/time is at stake) from a `Direct` source, or the sizing is the first validation task. Qualitative findings are checked against metrics where metrics exist.
- To leave **validate**: the main impact hypothesis has an estimate with a range and its source (existing data, experiment, or a benchmark), and the main regression risk has a guardrail metric.
- Every number in the PRD cites its source and time window. Conflicting numbers are resolved or flagged.

## Checklists

**discover** (blocking items marked ⛔)
- [ ] ⛔ Problems stated without naming solutions
- [ ] ⛔ Top problems sized with cited data, or sizing listed as a gap
- [ ] Qualitative claims checked against metrics where available
- [ ] Noise explicitly rejected, with reasons (loud one-off requests, out-of-scope asks)
- [ ] Conflicts between sources recorded, not hidden
- [ ] Segments/personas distinguished: who is affected most

**hypothesize**
- [ ] Each hypothesis states expected impact (with a range) **and** what might get worse
- [ ] Each has a test and a decision rule set *before* the test

**validate**
- [ ] Existing data was queried before proposing new experiments
- [ ] Experiment designs name the metric, the population, the duration and the stop rule

**define**
- [ ] ⛔ Every P0 requirement cites evidence or a validated hypothesis
- [ ] North-star metric, leading indicators and **counter-metrics/guardrails** defined, with baselines
- [ ] Each initiative/requirement lists expected impact **and** expected regression
- [ ] Constraints stated before solutions
- [ ] Non-goals and rejected requests listed with reasons
- [ ] Open risks and unknowns each have an owner or a validation task

## Rubric (optional, for teams that want consistency)

| Dimension | 1 | 3 | 5 |
|---|---|---|---|
| Evidence strength | Opinions only | A few quotes plus one metric | Several sources agree, quantified, with baseline |
| Problem sizing | Not sized | Sized from one source or estimate | Sized from direct data, by segment |
| Trade-offs | None named | Regressions named but not measured | Regressions named with guardrail metrics and thresholds |
| Clarity | Needs the author to explain it | Understandable with effort | A new team member could act on it |

## Review personas

- **Design / UX lead:** usability, workflows, accessibility, what users will misunderstand
- **Engineering lead:** feasibility, hidden complexity, performance, what's hard to undo
- **Data / analytics:** are the metrics measurable today, are the baselines real, what instrumentation is missing
- **Go-to-market / support:** how it's explained, priced, supported and rolled out; what customers will ask

## Documents produced

`01-insights.md`, `02-hypotheses.md`, `03-validation/`, `05-prd.md`, `06-reviews/`, `08-spec/`, `decisions.md`, `changelog.md`

## Defaults

- Audience: external customers · Stage: scaling · Type: feature · Org: startup or enterprise · Reversibility: two-way door
