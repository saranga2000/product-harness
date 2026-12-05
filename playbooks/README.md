# Playbooks

A playbook is a preset way of working. It sets **which stages run, how much evidence is enough, which gates apply, which documents get produced, and who reviews**. `ph-start-initiative` picks one from the initiative profile; every later stage reads `playbook:` from `profile.md` and follows it.

Users can override any setting in `profile.md` (e.g. "add a strategy doc", "skip validation, we already ran the test").

| Playbook | For | Status |
|---|---|---|
| [solo-0to1](solo-0to1.md) | A founder or solo builder exploring a new product or feature with few users and little data | **v1.0** |
| [scaling-feature](scaling-feature.md) | A PM improving or adding a feature in a product with real users, data and a team | **v1.0** |
| enterprise-major-bet | Large, hard-to-reverse investments needing a strategy doc, full review chain and leadership approval | planned v1.1 |
| fix-it-war-room | A key metric is bad; decompose it, find hotspots, run parallel fixes with exit criteria | planned v1.1 |
| internal-platform | Tools and platforms whose customers are other internal teams; adoption and self-service are central | planned |
| major-version | A new product version or new product line in an existing business | planned |
| sunset | Deprecating or removing a feature or product | planned |

## Choosing a playbook

`ph-start-initiative` maps the profile to a playbook:

| Profile | Suggested playbook |
|---|---|
| Org = solo / tiny startup, stage = 0→1 or pre-PMF | solo-0to1 |
| Stage = scaling or mature, type = feature | scaling-feature |
| Reversibility = one-way door **and** large investment | enterprise-major-bet (until v1.1: scaling-feature + strategy doc + extra review) |
| Type = fix-it / a metric is failing | fix-it-war-room (until v1.1: scaling-feature with funnel decomposition) |
| Audience = internal / platform | internal-platform (until available: scaling-feature + adoption metrics) |

When nothing fits well, use the closest playbook and record the overrides in `profile.md`.

## Gate kinds used by playbooks

- **Checklist**: yes/no questions the artifact must satisfy
- **Critique**: reviewer personas write, in plain language, what would make them say no
- **Rubric** (optional): 1–5 levels per dimension, each level described in words
- **Decision**: the user chooses Proceed / Revise / Kill / Park; recorded in `decisions.md`

Gates advise by default. A playbook may mark a checklist item as **blocking**: the next stage won't start until it passes or the user explicitly overrides it (overrides are logged).
