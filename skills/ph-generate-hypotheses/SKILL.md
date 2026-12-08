---
name: ph-generate-hypotheses
description: Turn evidence-traced insights into testable bets. Writes problem, value and solution hypotheses, each with what would prove it wrong, finds the riskiest assumption, picks the cheapest test that could change the decision, and sets success and kill criteria before any test runs. Use after ph-discover-problems, or when someone asks "what should we bet on", "what's our riskiest assumption", "how do we test this idea", "is this worth building", or has an idea they want to pressure-test before building it.
argument-hint: "<initiative slug>"
---

# ph-generate-hypotheses: From insights to testable bets

Say **what we believe, what would prove us wrong, and the cheapest way to find out**, riskiest belief first.

Read first: [shared conventions](references/conventions.md). Then the initiative's `profile.md`, its playbook in [playbooks/](references/playbooks/README.md) (sets depth, checklist and whether this stage is a decision point), and `01-insights.md`.

## Workflow

### 1. Load the initiative
- Find `product/<slug>/`. If `01-insights.md` is missing, say so and offer to run ph-discover-problems first. If the user only has an idea and no evidence, you may proceed, but every hypothesis will be `Low` confidence and validation must start with talking to people.
- Check staleness (conventions §6): if `evidence/index.md` or `profile.md` changed after `01-insights.md` was written, warn before relying on it.
- Read `decisions.md`: respect what the user decided at the discover gate (scope cuts, accepted risks, overrides).
- If `02-hypotheses.md` exists, this is a **revision**: update it, bump `version`, keep killed hypotheses visible with their result.
- **Backfill mode** (the product is already built, but its bets were never written down or tested; `product/baseline.md` exists): every built feature and design choice is an **untested bet** that someone needs it and it works for them. Extract these from the baseline (cite `[BAS#…]`), state them as hypotheses with `Confidence today` based on real outside evidence only (usage by the builder's own household or team counts as one source), and mark which ones further engineering depends on. Tests in backfill mode should need **no new code** where possible: conversations, surveys, fake doors, looking at existing usage. Say plainly how much has been built on untested bets; that's useful, not a criticism.

### 2. Draft hypotheses in layers
Work through the layers in order; a later layer is pointless if an earlier one is false.

| Layer | Question | Form |
|---|---|---|
| **Problem** | Is the problem real and painful for *this* segment? | "We believe <segment> experiences <problem> at least <frequency/cost>." |
| **Value** | Would solving it be worth something to them (time, money, switching)? | "We believe <segment> would <pay / switch / change behaviour> to get <outcome>." |
| **Solution** | Would *this* approach deliver that outcome? | "We believe <approach> will <measurable outcome> for <segment>." |
| **Viability** (playbook-dependent) | Can we reach, deliver, and sustain it? Channel, cost, legal, effort. For **POC → production v1**, include production-readiness bets from the [playbook catalog checklist](references/playbooks/README.md#production-readiness-poc--production-v1) (e.g. "users will trust AI results without a human check", "we can run it for <$X> per user per month") | "We believe we can <reach/deliver> at <cost/effort>." |

For each hypothesis:
- **Statement** in the form above, specific enough to be wrong
- **Built on:** the insight(s) and evidence IDs it rests on, or `**Assumption:**` if none
- **Proves it wrong:** the observable result that would kill it, stated now, before any test
- **Confidence today:** High / Medium / Low with one line why (conventions §4)
- **Impact if wrong:** what breaks downstream (e.g. "no paid product at all" vs "a different onboarding")

Scaling-feature playbook: also state **expected impact with a range** and **what might get worse** (regression/guardrail) for each solution hypothesis.

Generate **at least two solution options** for the top problem, including a non-software or manual option (concierge, a spreadsheet, a process change) where plausible. Don't pick a favourite yet; options that survive validation get compared in ph-write-prd.

### 3. Find the riskiest assumption
Score each hypothesis on two plain axes, and show the reasoning, not a number:
- **How unsure are we?** (confidence today)
- **How bad if we're wrong?** (impact if wrong)

The **riskiest assumption** is the most unsure × most damaging one. It is usually a problem or value hypothesis, not a solution one. Say why it beats the runner-up in one line. Leap-of-faith assumptions hidden in the user's plan (e.g. "parents will pay", "IT will allow a new vendor") count; surface them even if the user didn't state them.

### 4. Pick the cheapest test that could change the decision
For each hypothesis, pick the cheapest test whose result would actually change what we do. Prefer, roughly in this order:
1. **Data we already have** (existing metrics, warehouse, tickets): minutes to hours
2. **Conversations** with the target segment (problem interviews, 3–5 people per segment)
3. **Fake door / pre-sale / waitlist:** measures intent with a real action, not an opinion
4. **Concierge or Wizard-of-Oz:** deliver the outcome by hand to a few users
5. **Prototype / MVP / experiment:** only when the cheaper tests can't answer it

Each test gets: **method**, **who/what** (segment, sample size or data range), **success criterion**, **kill criterion**, **effort** (hours/days), and **what we'll do** on each outcome. Criteria are fixed now; ph-validate-hypotheses scores results against them and must not move them.

### 5. Order the tests
Produce a short **test sequence**: riskiest first, cheap before expensive, and tests that can run in parallel grouped. Note dependencies ("don't build the fake door until H1 interviews confirm the problem").

### 6. Write `02-hypotheses.md` and run the gate
- Write from [the template](templates/hypotheses.md) with front matter (`stage: hypothesize`, `inputs: [01-insights.md, decisions.md]`). Context paragraph first and a Terms used section at the end (conventions §8).
- Run the playbook's **hypothesize checklist**; show ✅ / ⚠️ / ❌ with one line each.
- If the playbook marks hypothesize as a **decision point**, ask the user: which hypothesis to test first (recommend the riskiest), whether the criteria look right, and Proceed / Revise / Kill / Park. Record in `decisions.md`. Never record a decision the user did not make.
- Add a line to `changelog.md`.

### 7. Hand off
Short chat summary: the riskiest assumption and why, the first 2–3 tests with their kill criteria, checklist result, and next step `ph-validate-hypotheses`.

## Rules
- **Finish with where you are** (conventions §11): refresh `product/STATUS.md` (rebuilt from the files and any builder traces, plus one new log line for this run) and end your reply with its four-line footer.
- A hypothesis that can't be proven wrong is not a hypothesis; rewrite it or drop it.
- Kill criteria are set **before** testing and are concrete (a number, a count of people, a behaviour), never "if it doesn't feel right".
- Don't design the product here. Solution hypotheses name an approach and an outcome, not a feature list.
- Legal, privacy and safety hypotheses (children's data, payments, health) are tested by **review from someone qualified**, never by the agent's reading of the law.
- Keep it short: a solo playbook rarely needs more than 5–7 hypotheses.
