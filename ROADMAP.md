# Product Harness Roadmap (DRAFT v2, under discussion)

> Status: draft, 2026-12-04. Revised after first review. Open questions at the bottom.

## 1. What Product Harness is

**A harness, not a toolbox.** Coding harnesses (Claude Code, Codex, Cursor) turn clear specs into working software because checks tell the agent whether its work is good. Product Harness brings that discipline to deciding *what to build and why*: evidence goes in, hypotheses are tested, documents are reviewed by the right people, and a decision is recorded.

**How it differs from existing PM plugins** (e.g. Anthropic's `product-management` Cowork plugin, a set of separate commands such as `/write-spec` and `/synthesize-research`):
1. **One pipeline with saved state.** Every stage builds on the previous stage's artifacts.
2. **Evidence-first.** Every insight and requirement links to a quote, ticket or metric. Where evidence is missing, the harness produces a plan to get it.
3. **Hypotheses and validation.** Bets are stated, tested cheaply (data, survey, MVP, dogfood) and only then specified.
4. **Adapts to the work.** A solo 0→1 feature and an enterprise platform bet get different processes.
5. **Reviews and gates with a human in charge.** Reviews are advisory by default and people decide.
6. **A document for each audience.** Strategy doc, PRD, leadership deck, stakeholder update and coding-agent spec all come from the same evidence.
7. **Works with any vendor.** One set of skills packaged for Claude, OpenAI and Google hosts. Open source, Apache 2.0.

## 2. The pipeline

```
   SETUP         /ph-setup-product              once per product, in chat: new/existing, audience, org, where code/docs/screens/data live, house rules → product/product.md
   BASELINE      /ph-baseline-product           existing product → product/baseline.md (code repo, PRDs, docs, slides, screenshots/live UI); once per product, refresh anytime
0. INTAKE        /ph-start-initiative           initiative profile → picks the playbook (stages, evidence bar, docs, reviewers)
1. DISCOVER      /ph-discover-problems          evidence → insights, personas, JTBD, noise rejected, EVIDENCE GAPS
2. HYPOTHESIZE   /ph-generate-hypotheses           problem & solution hypotheses, riskiest assumption, cheapest test, kill criteria
3. VALIDATE      /ph-validate-hypotheses        (a) test hypotheses against existing data/connectors
                                                (b) for gaps: interview guide, survey, data queries, instrumentation ask,
                                                MVP/prototype spec (handed to a coding agent) → results come back → loop
4. DEFINE        /ph-write-prd                  strategy doc / RFC + PRD (only the documents the profile requires)
5. REVIEW        /ph-review-prd                 evidence check → cross-functional review (UX, Eng, Data, GTM, Legal...)
                 /ph-make-leadership-deck       leadership deck for approval
                 /ph-apply-doc-comments         pull Doc/Slides comments → revise → change log
6. DECIDE        (human)                        Proceed / Revise / Kill, recorded in decisions.md
7. HANDOFF       /ph-handoff-to-developers      SPEC.md, acceptance.feature, tasks.md for the coding tool chosen at setup (Claude Code / Codex / Copilot / Cursor / Gemini CLI)
8. LEARN         (loop)                         after launch: feedback + updated metrics → /ph-discover-problems revision → next iteration
   anytime       /ph-export-documents           → .docx / .pptx / Google Docs / Google Slides (via the host's Drive connector)
   anytime       /ph-update-stakeholders        stakeholder status update from current artifacts
   anytime       /ph-help                       interactive guide: where things stand, "what's on your mind?", recommends the next step (incl. backfilling hypotheses for products built before validation)
   anytime       /ph-upgrade-product-harness    update the harness itself (all skills, new ones included); fixes install-scope problems
   orchestrator  /ph-run-all-stages             runs the playbook end to end, pausing at each human decision
```

### Intake: initiative profile
| Dimension | Values |
|---|---|
| Audience | external customers · internal tool · platform / developers |
| Product stage | 0→1 new · pre-PMF v1 · scaling · mature / optimising |
| Type of work | feature · major version / new product · platform / infra · fix-it war-room · sunset |
| Org context | solo · startup · enterprise (sets the approval chain) |
| Reversibility | two-way door (easy to undo) · one-way door (hard to undo) |

v1 ships a few **preset playbooks** (e.g. *Solo 0→1 feature*, *Scaling feature*, *Enterprise major bet*, *Fix-it war-room*, *Internal platform*), and users can override any setting.

### Gates: four kinds, human-decided by default
- **Checklist:** yes/no questions ("Problem stated without naming a solution?" "Every P0 cites evidence?" "Counter metric defined?")
- **Qualitative critique:** reviewer personas write what would make them say no, in plain language
- **Scored rubric** (optional): each level is described in words (e.g. Evidence strength 1 = opinions only … 5 = several sources that agree, quantified, with a baseline)
- **Human decision:** Proceed / Revise / Kill with reasoning, written to `decisions.md`. Gates can block automatically only if the playbook says so.

### Quality bar for documents (from strong real-world RFCs)
Every initiative lists **expected impact *and* expected regression** on counter metrics. Constraints are stated before solutions. Problems are broken into causes, each with how many users it affects. Telemetry and instrumentation gaps are named explicitly.

## 3. Architecture

```
SURFACE   Claude Cowork / Code · ChatGPT / Codex · Gemini app / CLI / Enterprise · (v2: web UI)
ENGINE    skills/ (SKILL.md per stage: instructions, templates, gates, personas, playbooks)
          connectors: MCP where the host supports it; file upload/paste fallback always
BRAIN     whichever LLM the host provides: Claude, GPT, Gemini, Qwen...
```

### Repository map
There are **two different places** to keep apart:
1. **This repo**: the harness itself (instructions, templates, playbooks). People install it.
2. **The user's own project folder**: where the harness writes their work (`product/<initiative>/`). It is never part of this repo, except as examples.

**This repo:**
| Folder / file | What it is | Who reads it | Status |
|---|---|---|---|
| `.claude-plugin/` | Manifests that make the repo installable as a Claude plugin and marketplace | Claude Code / Cowork | ✅ Day 1 |
| `skills/` | **The product.** One folder per stage (`ph-start-initiative`, `ph-discover-problems`, …): a `SKILL.md` with step-by-step instructions, plus `templates/` for the documents that stage writes | The AI host, when the user runs a stage | 2 of 10 done |
| `shared/` | Rules every skill follows: folder layout, evidence IDs, citations, confidence, conflicts, decisions (`conventions.md`) | Every skill, at the start of each stage | ✅ Day 1 |
| `playbooks/` | Presets for **how much process** a kind of work needs: which stages run, the evidence bar, checklists (⛔ = blocking), rubric, reviewer personas, documents produced | Every skill, via `playbook:` in the initiative's `profile.md` | 2 of 7 done |
| `CONNECTORS.md` | Tool categories (`~~product analytics`, `~~documents` …) the skills refer to instead of naming products | Skills, when pulling evidence | ✅ Day 1 |
| `examples/` | Fictional, public demos. Each has `inputs/` (raw evidence: interviews, tickets, metrics) and `product/` (what the harness produced from them, committed as a reference). Also used as test fixtures | New users (to see what it does); evals | 1 example, stages 1–2 |
| `evals/` | Test cases and graders run with `claude plugin eval` (later also against GPT / Gemini) | Us, before each release | Day 5 |
| `packaging/` | Script that turns `skills/` + `shared/` + `playbooks/` into bundles for ChatGPT, Codex and Gemini | Us, at release | Day 11 |
| `learn/` | The original "AI agents 101 for PMs" Python track (Module 00) | Learners | moved Day 1 |
| `private/` | **Gitignored, never published.** Catalog of real past PM documents, private replay tests | Only us, locally | Day 1 |
| `ROADMAP.md`, `README.md`, `LICENSE`, `NOTICE` | Plan, intro, Apache 2.0 licence, attributions | Everyone | README rewrite Day 7 |

Borrowing from Anthropic's `knowledge-work-plugins`: only Apache-2.0 content, with attribution (NOTICE file).

### Artifact folder (in the user's project)
```
product/baseline.md        (ph-baseline-product: one per product, shared by all initiatives)
product/<initiative>/
  profile.md  evidence/  01-insights.md  02-hypotheses.md  03-validation/ (plans + results)
  04-strategy.md  05-prd.md  06-reviews/  07-deck.md  decisions.md  changelog.md
  08-spec/ (SPEC.md, acceptance.feature, tasks.md)  exports/
```
Each file has front matter (`stage`, `status`, `sources`, `gate`) so the pipeline can tell what is done and what is out of date.
Initiatives can nest: `profile.md` may name a `parent:` initiative (e.g. a war-room whose biggest funnel step becomes its own initiative). Child initiatives inherit the parent's evidence and metrics; the full portfolio view comes in v2.

**Evidence conflicts:** when sources disagree (same metric, different values, definitions or dates), the harness flags the conflict in the insights and asks which to trust. It never quietly picks one.

## 4. Releases

**Verified host:** Claude Cowork + Claude Code. ChatGPT and Gemini bundles ship marked **beta**.

**AI tools (hosts), by release.** v1.0: Claude Code (terminal, VS Code, JetBrains), Claude Desktop / Cowork. v1.1 beta: OpenAI Codex, GitHub Copilot in VS Code, Gemini CLI / Code Assist, Cursor (all read Agent Skills-style skill folders), and ChatGPT / Gemini / Microsoft Copilot chat apps (uploaded instructions, fewer automatic steps). v2: company agent platforms (OpenAI, Google, Microsoft). The user journey ([docs/USER-JOURNEY.md](docs/USER-JOURNEY.md)) starts at installing into one of these.
**Connectors:** files (always), Google Drive / Docs / Sheets (also export and comment collection), product analytics, tickets & chat. All through the host's existing connectors/MCP, with file fallback.

### v1.0: core (week 1)
- `/ph-help` (interactive next-step guide) and `/ph-upgrade-product-harness` (update the harness)
- `/ph-setup-product`: product set-up in chat (new/existing, audience, org, code/doc/screen/data locations, house rules, coding tool) → `product/product.md`
- `/ph-baseline-product`: understand an existing product (code in any git host, PRDs, docs, slides, screenshots, mocks or the live UI) before starting initiatives
- `/ph-start-initiative` intake with **2 playbooks: Solo 0→1 feature, Scaling feature**
- `/ph-discover-problems`, `/ph-generate-hypotheses`, `/ph-validate-hypotheses` (data checks + research plans + MVP spec)
- `/ph-write-prd` → **PRD**
- `/ph-review-prd` (evidence check + cross-functional review, all four gate kinds), human decision → `decisions.md`
- `/ph-handoff-to-developers` → SPEC.md, acceptance.feature, tasks.md
- `/ph-export-documents` → docx / pptx / Google Docs (via host connector)
- `/ph-run-all-stages` orchestrator; Claude plugin packaging; fictional end-to-end example; private replay test

### v1.1: audiences (week 2)
- `/ph-write-prd` → **strategy doc / RFC**; `/ph-make-leadership-deck` → **leadership deck**; `/ph-update-stakeholders` → stakeholder update
- `/ph-apply-doc-comments`: pull Google Doc/Slides comments → revise → changelog
- Playbooks: **Enterprise major bet**, **Fix-it war-room**
- ChatGPT / Codex / Gemini bundles (beta) + cross-model evals
- **Second opinion from another model** in `/ph-review-prd` (optional): a different model (e.g. Gemini or GPT, via its CLI or API if the user has one) critiques the PRD independently; the harness lists where the two reviews agree and disagree, and the user decides. Catches blind spots one model shares with itself; costs one extra review, not a doubled pipeline

### Later (v1.2+)
- Playbooks: **Internal platform**, **Major version / new product**, **Sunset / deprecation**
- More document types seen in real PM work: pricing proposal, competitive battle card, prioritisation framework, customer-facing "gold deck"

**Not before v2:** web UI, org-wide custom templates, PII redaction, multi-user collaboration, portfolio / roadmap engine.

### How we build (token budget)
Built in focused sessions on a Claude Pro plan, one stage per session (≈1–3 hrs of active work/day, not continuous). To stay within usage limits:
- Start each day in a **fresh session**; context carries over through this file, memory and the repo, not chat history.
- Read reference documents **selectively**, 2–4 per stage, never whole folders.
- No subagent fan-out or wide research unless needed.
- Cross-model evals need API keys (paid, separate from Pro; Gemini has a free tier) or manual runs in the ChatGPT/Gemini apps.

### Build plan, day by day
Each day ends with a commit on a `feat/` branch (Claude commits, the user pushes) and, where possible, the example run one stage further.

| Day | Release | Build | Roadmap features delivered | Test / proof | You (user) | Status |
|---|---|---|---|---|---|---|
| 1 | v1.0 | Plugin manifests, `shared/conventions.md`, `CONNECTORS.md`, playbook catalog + **solo-0to1** + **scaling-feature**, **ph-start-initiative**, **ph-discover-problems**, fictional example inputs, Module 00 → `learn/` | Intake + playbooks; evidence-first insights; conflict flagging; nested initiatives (convention) | Smoke test: example through start + discover | Review `01-insights.md` quality | ✅ done |
| 2 | v1.0 | Dogfood: run **ph-start-initiative** + **ph-discover-problems** on the K-12 app. Then **ph-generate-hypotheses**, **ph-validate-hypotheses** (check against existing data; research plans for gaps: interview guide, survey, queries, instrumentation; MVP/prototype spec for a coding agent) | Hypotheses + validation loop; grounding in data; "no evidence → plan to get it" | Both examples through hypothesize + validate | Pick the K-12 initiative; decide its gates | ✅ skills + export example done; K-12 run moves to a product-builder session |
| 3 | v1.0 | **ph-help** (interactive guide; backfill mode in ph-generate-hypotheses), **ph-upgrade-product-harness** (self-update), **ph-setup-product** (product set-up in chat → `product/product.md`; ph-start-initiative inherits it) + **ph-baseline-product** (existing product → `product/baseline.md`: feature inventory from code + docs, users, data handled, metrics available, docs vs code disagreements, open questions; screenshots/live UI where the host can see them) | Works for existing products, not only new ideas (the PM-joins-a-company case) | K-12 TA run fresh **in its own session, by the product builder** (installed per QUICKSTART): baseline → start → discover → hypothesize → validate; private test on another unreleased app | Run the K-12 session as the product builder; report friction | ✅ done (K-12 baseline + act-now issues run by the user) |
| 4 | v1.0 | **ph-write-prd** (PRD: lean for solo, full for scaling; impact *and* regression; counter-metrics), **ph-review-prd** (checklist, critique personas, optional rubric, human decision → `decisions.md`) | PRD; cross-functional review; four gate kinds; human-decided gates | Example through define + review | Play decision-maker at the review gate | ✅ done; added **ph-raise-issues** + **ph-verify-fixes** (the Product Harness never edits product code) and tracker set-up in ph-setup-product, from K-12 friction |
| 5 | v1.0 | **ph-handoff-to-developers** (SPEC.md, acceptance.feature, tasks.md, written for the coding tool chosen at setup), **ph-export-documents** (docx / pptx locally; Google Docs via host connector), **ph-run-all-stages** (orchestrator) | Coding-agent handoff; one-command export; end-to-end run | Example complete end to end; export to Word and Google Docs | Open the exported docs | ✅ skills + example handoff + Word export; Google Docs export needs the user's Drive (tested with permission) |
| 6 | v1.0 | Install and run in real hosts; first eval cases (`evals/`, `claude plugin eval`); private replay test 1 (war-room → drill-down) under scaling-feature | Verified Claude Code + Cowork support; evals | Plugin runs for you, not just for me | Run it in Claude Code **and** Cowork; judge replay output vs what your team concluded | ✅ evals (`claude plugin eval` is early access, so: structural checker + headless scenarios); self-contained skills; Cowork run and private replay test are with the user |
| 7 | v1.0 | Fixes from Day 6; private replay test 3 (internal platform options) and a light pass of the live test | Quality hardening; parent/child initiatives exercised | Replay comparisons written up (privately) | Fill evidence gaps for the live test | |
| 8 | v1.0 | README rewrite (tool-first), install guide, CHANGELOG, `claude plugin tag` → **v1.0.0**, PR to `main` | Release | Fresh install from GitHub works | Merge the PR | |
| 9 | v1.1 | ph-write-prd → **strategy doc / RFC**; **enterprise-major-bet** playbook | Strategy doc; enterprise playbook | Example variant run as an enterprise bet | | |
| 10 | v1.1 | **ph-make-leadership-deck** (leadership deck → pptx / Google Slides), **ph-update-stakeholders** (stakeholder update) | Leadership deck; stakeholder updates | Deck exported and readable | Review the deck | |
| 11 | v1.1 | **ph-apply-doc-comments** (read Doc/Slides comments → revise → changelog); **fix-it-war-room** playbook | Feedback loop; war-room playbook | Replay test 1 becomes the war-room acceptance test | Leave comments on an exported doc | |
| 12 | v1.1 | `packaging/`: bundles for ChatGPT, Codex, Gemini (shared files copied into each skill) | Works with any vendor (beta) | Bundles install in each app | Try them in ChatGPT and Gemini apps | |
| 13 | v1.1 | Cross-model evals (Claude / GPT / Gemini); private replay test 2 (0→1 enterprise platform) | Cross-model quality check | Eval report | Provide API keys or run apps by hand | |
| 14–15 | v1.1 | Fixes, docs → **v1.1.0** | Release | | Merge | |
| later | v1.2+ | internal-platform (acceptance: replay test 3), major-version, sunset playbooks; pricing proposal, battle card, prioritisation framework, gold deck | | | | |
| later | v2 | Web UI, org configuration, PII masking, portfolio engine | see §5 | | | |

## 5. v2: companies and non-technical PMs
- Web UI on the same skills, with an LLM picker (Claude, GPT, Gemini, Qwen via OpenRouter/Ollama)
- Org configuration: company templates, custom playbooks, gates and personas, house style
- Privacy: PII detection and masking before evidence reaches the LLM; audit trail
- Portfolio / roadmap engine: many initiatives, dependencies, gates across them
- Verified (not beta) ChatGPT and Gemini support; private plugin marketplaces

## 6. Testing data
- **Public example:** fictional initiative written from scratch (no proprietary content): *data export reliability* (scaling-feature).
- **Dogfood (solo 0→1):** the harness is used for real on [agentic-k12-teaching-assistant](https://github.com/saranga2000/agentic-k12-teaching-assistant), a solo-built homework-evaluation app for parents. Output lives in that repo's `product/` folder (gitignored there by default, because the project involves children's data); reviewed, privacy-safe excerpts may later become the public solo 0→1 example.
- **Private reference library** (`private/`, gitignored, never published): real PM documents from past roles (strategy docs, PRDs, RFCs, decks, pricing proposals, battle cards, backlogs, narratives). They set the quality bar for templates; no text is copied into the public repo.
- **Private replay tests:** rebuild the raw facts from 2–3 past real initiatives, run the harness, compare its output with what the real team concluded.

## 7. Decisions so far
- Tool first; curriculum moves to `learn/`
- Multi-vendor via the open Agent Skills format; Claude is the reference host
- Solo builders first, companies in v2
- Command prefix `/ph-*`
- Google export and comments through the host's existing Drive connector
- Project license: **Apache 2.0** (LICENSE + NOTICE); borrow only Apache-2.0 content, with attribution in NOTICE
- v1.0 core in week 1, v1.1 in week 2 (section 4)
- v1 playbooks: Solo 0→1 feature, Scaling feature; others tracked in v1.1 / Later
- Past-role documents: OK to use as private reference and private replay tests; never published

- Private replay tests chosen (details tracked privately): (1) a cross-team war-room plus a drill-down into its largest component (parent + child initiative), (2) a 0→1 multi-domain enterprise platform (prioritisation + pricing), (3) an internal platform's strategic options review
- The replay tests mostly match v1.1 / Later playbooks. In v1.0 they run under the Scaling playbook as stress tests; later they become the acceptance tests for their own playbooks.
