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
| Type = POC → production v1 | solo-0to1 (solo / startup, few users) or scaling-feature (existing users, a team), **plus the production-readiness checklist below** |
| Type = fix-it / a metric is failing | fix-it-war-room (until v1.1: scaling-feature with funnel decomposition) |
| Audience = internal / platform | internal-platform (until available: scaling-feature + adoption metrics) |

When nothing fits well, use the closest playbook and record the overrides in `profile.md`.

## Gate kinds used by playbooks

- **Checklist**: yes/no questions the artifact must satisfy
- **Critique**: reviewer personas write, in plain language, what would make them say no
- **Rubric** (optional): 1–5 levels per dimension, each level described in words
- **Decision**: the user chooses Proceed / Revise / Kill / Park; recorded in `decisions.md`

Gates advise by default. A playbook may mark a checklist item as **blocking**: the next stage won't start until it passes or the user explicitly overrides it (overrides are logged).

## Production readiness (POC → production v1)

Added to any playbook when the type of work is *POC → production v1*. ph-generate-hypotheses turns the uncertain items into viability bets; ph-write-prd includes the checklist as requirements; ph-review-prd checks it. ⛔ items block launch unless the user explicitly accepts the risk in `decisions.md`.

- [ ] ⛔ **Who v1 is for and what's out of scope**, in one paragraph
- [ ] ⛔ **Quality bar measured, not assumed**: for AI features, accuracy on recent real inputs and what happens when it's wrong (who sees the mistake first)
- [ ] ⛔ **Accounts and access**: who can sign in, and each user's data kept separate from everyone else's
- [ ] ⛔ **Privacy and data**: what is collected, where it's stored, how long, how it's deleted (promises in the policy are actually implemented); qualified review when personal, children's, health or payment data is involved
- [ ] ⛔ **Security basics**: no secrets in the code, dependencies kept updated, abuse and cost limits on anything that calls paid APIs
- [ ] **Reliability**: backups, what users see when a provider (e.g. the AI model) fails or is slow
- [ ] **Monitoring**: errors and key usage are visible to you without users having to report them
- [ ] **Cost**: cost per active user per month and a budget ceiling
- [ ] **Support**: how users report a problem and how fast you'll answer
- [ ] **Rollback**: a way to switch a feature off or roll back a release quickly
- [ ] **Terms and privacy notice** users see before they sign up (if charging or storing personal data)

