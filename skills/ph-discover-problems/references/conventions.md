# Product Harness Conventions

Every Product Harness skill follows these rules. They make the stages work as one pipeline: each stage reads what the previous stage wrote, and every claim can be traced back to evidence.

## 1. The initiative folder

All work for one initiative lives in one folder, by default `product/<initiative-slug>/` in the user's working directory:

```
product/product.md      # ph-setup-product: the product, where its code/docs/data live, house rules, list of initiatives
product/sources/        # optional copies of docs and screenshots the user chose to bring in
product/changelog.md    # product-level changes (setup, baseline refreshes)
product/STATUS.md       # where things stand, whose turn it is, and a dated log; refreshed by every skill (see §11)
product/baseline.md     # ph-baseline-product: what the existing product is today; one per product, cited by every initiative
product/issues.md       # ph-raise-issues / ph-verify-fixes: problems written up for the builder, and whether they're fixed
product/<initiative-slug>/
  profile.md            # written by ph-start-initiative: who, what, which playbook
  evidence/
    index.md            # register of every evidence source (see §2)
    ...                 # raw files the user dropped in, or notes captured from connectors
  01-insights.md        # ph-discover-problems
  02-hypotheses.md      # ph-generate-hypotheses
  03-validation/        # ph-validate-hypotheses: research plans, test designs, results
  04-strategy.md        # ph-write-prd (only if the playbook asks for it)
  05-prd.md             # ph-write-prd
  06-reviews/           # ph-review-prd
  07-deck.md            # ph-make-leadership-deck (v1.1)
  08-spec/              # ph-handoff-to-developers: SPEC.md, acceptance.feature, tasks.md
  decisions.md          # append-only log of human decisions
  changelog.md          # append-only log of what changed in which artifact and why
  exports/              # ph-export-documents output
```

Rules:
- **Never delete or silently overwrite** a stage artifact. When revising, update the file, bump `version` in its front matter, and add a line to `changelog.md`.
- If the folder does not exist, tell the user to run `ph-start-initiative` first. If they decline, create a minimal `profile.md` with the defaults you are using, and say so.
- A child initiative names its parent in `profile.md` (`parent: <slug>`). It may cite the parent's evidence as `../<parent-slug>/evidence/...`.

## 2. Evidence register and IDs

Every piece of evidence gets a stable ID, recorded in `evidence/index.md`:

| ID prefix | Type | Examples |
|---|---|---|
| `INT` | Interview / call notes | discovery calls, user interviews, sales call notes |
| `TKT` | Tickets & feedback | support tickets, in-app feedback, feature requests, Slack/chat messages |
| `MET` | Metrics & data | analytics exports, dashboards, SQL results, funnels |
| `SRV` | Surveys | survey results, NPS verbatims |
| `CMP` | Competitive / market | competitor docs, pricing pages, analyst notes |
| `DOC` | Internal documents | strategy docs, past PRDs, postmortems, exec emails |
| `EXP` | Experiments & tests | A/B results, MVP/prototype results, dogfood data |
| `USR` | Stated by the user in conversation | facts the PM tells the harness directly |
| `COD` | Code repository | README, source files, tests, commit history, issue tracker of the product's repo |
| `SCR` | Screens | screenshots, mockups, design exports, notes from looking at the live product |
| `BAS` | The product baseline | sections of `product/baseline.md`, cited as `[BAS#features]` |

Format of `evidence/index.md`:

```markdown
| ID | Source | Type | Date | Who / segment | Reliability | Notes |
|---|---|---|---|---|---|---|
| INT-01 | evidence/interviews.md#call-1 | Interview | 2026-02-14 | VP Analytics, enterprise, $120k ARR | Direct | |
| MET-01 | evidence/export-metrics.csv | Metrics | 2026-03 wk1–4 | all workspaces | Direct | timeouts by row count |
| USR-01 | conversation 2026-12-05 | User statement | 2026-12-05 | PM | Second-hand | "Sales thinks 40% of accounts export weekly" |
```

- One ID per **source unit**: one call, one ticket batch, one dataset, one document. Use sub-anchors for parts (`INT-01#q3`).
- **Reliability**: `Direct` (observed data, verbatim quote), `Second-hand` (someone's summary or recollection), `Inferred` (derived by analysis). Never upgrade reliability.
- Connector-sourced evidence: save a short excerpt or summary into `evidence/` with the source link and retrieval date, so the evidence survives after the session.

## 3. Citing evidence

Every factual claim in every artifact cites evidence IDs in square brackets:

> Enterprise customers cannot export more than ~7 days of data without timeouts [INT-01, TKT-03, MET-01].

- A claim with **no citation is an assumption**. Label it explicitly: `**Assumption:**`. Assumptions are allowed, but they must be visible, and they flow into ph-generate-hypotheses.
- Quote verbatim when the wording matters, and attribute it: `"…we stitch 7 CSVs together in Python…" [INT-01]`.
- Numbers always cite their source, and state units and time window.

## 4. Confidence

Every insight, hypothesis and requirement carries a confidence level:

| Level | Meaning |
|---|---|
| **High** | Several independent sources agree (different people, or different methods such as interviews *and* metrics), with at least one `Direct` source |
| **Medium** | One strong `Direct` source, or several sources of the same kind |
| **Low** | A single anecdote, only `Second-hand`/`Inferred` sources, or sources that conflict |

Prefer **triangulation**: the same finding seen through different methods (interviews + metrics + tickets), from different segments, or at different times is much stronger than many repeats of one method.

## 5. Conflicts

When sources disagree (the same metric with different values, definitions or dates, or customers saying opposite things):
- **Never quietly pick one.** Record the conflict in a `Conflicts` section: both values, both sources, and the likely explanation (different definitions, time windows, segments, or sample).
- Mark any claim that depends on the conflict as `Low` confidence until resolved.
- Ask the user which source to trust, or add "resolve conflict X" as a validation task.

## 6. Front matter

Every stage artifact starts with YAML front matter:

```yaml
---
initiative: <slug>
stage: discover            # start | discover | hypothesize | validate | define | review | handoff
version: 1
status: draft              # draft | in-review | approved | superseded
playbook: scaling-feature
inputs: [evidence/index.md] # files this artifact was built from
updated: 2026-12-05
---
```

If an input file has a higher `version` or a later `updated` date than when this artifact was built, the artifact is **stale**. Say so before relying on it.

## 7. Human decisions

The harness advises; people decide. At every gate the playbook marks as a decision point, present the findings and ask the user to choose **Proceed / Revise / Kill** (or Park). Append to `decisions.md`:

```markdown
## 2026-12-05: Discover → Hypothesize
- Decision: Proceed
- Decided by: <name or "user">
- Why: <one or two lines, in the user's words where possible>
- Open risks accepted: <list>
```

Never record a decision the user did not make.

## 8. Writing style for artifacts

Artifacts get forwarded to engineers, executives and new team members, so **write for a smart reader from outside the team**:
- Open with a short **Context** paragraph: what the product is, who uses it, and what triggered this work. Take it from `profile.md`; two or three sentences.
- Lead with the conclusion, then the evidence.
- Plain language. Prefer the plain phrase to the jargon ("the server cuts requests off after 60 seconds" rather than "p95 hits the gateway timeout"). Where a technical or business term is needed, keep it and explain it in a closing **Terms used** section (only the terms actually used).
- Tables for comparisons; bullets for lists; short paragraphs for reasoning.
- Separate **what we know** (cited), **what we believe** (assumptions) and **what we must find out** (gaps).
- Name the two places consistently: **the Product Harness** (the installed skills) and **the product folder** (`product/` in the user's project, where all artifacts go). Never call the product folder "the harness folder".
- Keep artifacts as short as the playbook allows. Depth is set by the playbook, not by how much there is to say.

## 9. The Product Harness doesn't build

No Product Harness skill edits the product's code, settings, data or docs, even when the fix is one line and the user is also the developer. Problems go to the builder as issues (ph-raise-issues) or a spec (ph-handoff-to-developers); the user's coding tool makes the change; ph-verify-fixes checks the result.

## 10. Connectors

Skills refer to tools by category, written as `~~category` (e.g. `~~product analytics`), not by product name. See [CONNECTORS.md](CONNECTORS.md). If a category isn't connected, ask the user to paste or upload the data instead. The workflow is the same either way.

## 11. Where you are: STATUS.md and the footer

People lose track of where they are across stages, sessions and people. `product/STATUS.md` is the one place that says it, and it persists across sessions and people. **Every skill refreshes it at the end of its run and ends its reply with the footer.**

### Work it out from the files, never from memory
Rebuild the status each time from what exists (read-only):
- **Phases** (same names as the user journey): Get the harness → Set up → Decide → Build → Launch & learn.
  - Set up ✅ when `product/product.md` exists; Baseline ✅ when `product/baseline.md` exists (existing products only).
  - **Decide**, per initiative: the latest stage file present (`01-insights` … `06-reviews`), its `status`, and whether a decision point is still waiting for an entry in `decisions.md`.
  - **Build**: `08-spec/` exists. Tasks are open until `ph-verify-fixes` verifies them.
  - **Launch & learn**: every P0 task verified; next round starts with new evidence → ph-discover-problems.
- **Side loop:** open issues in `product/issues.md` (act-now risks, bugs). Shown wherever they occur; they don't belong to a phase.

### Three roles, and how each leaves a trace
| Role | Who | Where their work shows up |
|---|---|---|
| **You** | The product owner or PM | `decisions.md`, answers in a product session, results files they bring back |
| **Builder** | Your own coding session, or other developers | Git on the code repo (commits, branches, pull requests whose message or title names the item's ID, e.g. "Fix ISS-001: …"), and the tracker (status, comments) |
| **The world** | Interviews, surveys, tests, a staged rollout | Only what someone brings back into `evidence/` or `03-validation/` |

Look for traces read-only: `git log` on the code repo since the item was raised, open pull requests if the host can list them, the tracker's state for each issue or task. Say what was checked and when. If something can't be checked (repo not reachable, no tracker), say so.

- A builder trace means **"ready to verify"**, never "fixed". Only a `ph-verify-fixes` entry marks an item verified.
- No trace means **"no activity seen (checked <date>)"**. Don't guess; ask the user if it matters.
- **Whose turn**, first match wins: decisions waiting on you → **you**; items with a builder trace → **you** (run ph-verify-fixes); builder items with no trace → **builder**; tests out in the world → **the world** (you report results); otherwise → **you**, with the next stage.

### The footer
End every skill run with exactly four lines, copied from the top of STATUS.md (not on every reply in between):
```
── Where you are ──────────────────────────────────────────
 Set up ✅ → Baseline ✅ → [ <current place> ] → Decide ⬜ → Build ⬜ → Launch & learn ⬜
 Now: <one line: counts of open items and what they wait on>
 Your turn: <the single next action, and where to do it>   (or "Builder's turn: …" / "Waiting on the world: …")
 Then: <the next two or three steps>
───────────────────────────────────────────────────────────
```
Put the current place in `[ ]`: a phase, a stage inside it (`Decide: [ validate ]`), or the side loop (`[ Act-now issues ]`). Mark done ✅, not started ⬜. With several initiatives, show the one this run worked on, and add "(+2 more initiatives: see STATUS.md)".

### STATUS.md format
```markdown
---
product: <name>
updated: <YYYY-MM-DD HH:MM> by <skill>
checked: <what traces were checked and when, or "not checked: <why>">
---

# Status: <product>

## Where you are
<the footer's four lines, without the borders>

## Open work
| Item | State | Waiting on | Since | Last trace |
|---|---|---|---|---|

## Initiatives
| Initiative | Phase / stage | Status | Waiting on | Next |
|---|---|---|---|---|

## Log
- <YYYY-MM-DD> <skill>: <one line: what happened, decisions taken, counts>
```
- **Open work** lists every issue and handoff task not yet verified, and every decision waiting on the user.
- **Log**: newest first, one line per skill run, never edited afterwards. It's what "what did I do last week?" and stakeholder updates are built from.
- STATUS.md is rebuilt each run (except the log, which is appended), so it can't drift from the files. If it disagrees with them, the files win; fix STATUS.md and say so.

<!-- Generated by scripts/sync_references.py from shared/conventions.md. Edit the source, not this copy. -->
