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
0. INTAKE        /ph-start        initiative profile → picks the playbook (stages, evidence bar, docs, reviewers)
1. DISCOVER      /ph-discover     evidence → insights, personas, JTBD, noise rejected, EVIDENCE GAPS
2. HYPOTHESIZE   /ph-hypothesize  problem & solution hypotheses, riskiest assumption, cheapest test, kill criteria
3. VALIDATE      /ph-validate     (a) test hypotheses against existing data/connectors
                                  (b) for gaps: interview guide, survey, data queries, instrumentation ask,
                                      MVP/prototype spec (handed to a coding agent) → results come back → loop
4. DEFINE        /ph-define       strategy doc / RFC + PRD (only the documents the profile requires)
5. REVIEW        /ph-review       evidence check → cross-functional review (UX, Eng, Data, GTM, Legal...)
                 /ph-present      leadership deck for approval
                 /ph-feedback     pull Doc/Slides comments → revise → change log
6. DECIDE        (human)          Proceed / Revise / Kill, recorded in decisions.md
7. HANDOFF       /ph-handoff      SPEC.md, acceptance.feature, tasks.md for Claude Code / Codex / Cursor
   anytime       /ph-export       → .docx / .pptx / Google Docs / Google Slides (via the host's Drive connector)
   anytime       /ph-update       stakeholder status update from current artifacts
   orchestrator  /ph-run          runs the playbook end to end, pausing at each human decision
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

### Repo layout (target)
```
skills/          ph-start, ph-discover, ph-hypothesize, ph-validate, ph-define, ph-review,
                 ph-present, ph-feedback, ph-handoff, ph-export, ph-update, ph-run
playbooks/       preset initiative profiles → stages, gates, documents, reviewers
connectors/      CONNECTORS.md (tool categories), .mcp.json defaults
packaging/       skills/ → Claude plugin, Codex, ChatGPT, Gemini bundles
examples/        fictional end-to-end initiative, inputs AND outputs committed
evals/           cases run across Claude / GPT / Gemini
learn/           original "agents 101 for PMs" track (Module 00 moves here)
```
Borrowing from Anthropic's `knowledge-work-plugins`: only Apache-2.0 content, with attribution (NOTICE file).

### Artifact folder (in the user's project)
```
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
**Connectors:** files (always), Google Drive / Docs / Sheets (also export and comment collection), product analytics, tickets & chat. All through the host's existing connectors/MCP, with file fallback.

### v1.0: core (week 1)
- `/ph-start` intake with **2 playbooks: Solo 0→1 feature, Scaling feature**
- `/ph-discover`, `/ph-hypothesize`, `/ph-validate` (data checks + research plans + MVP spec)
- `/ph-define` → **PRD**
- `/ph-review` (evidence check + cross-functional review, all four gate kinds), human decision → `decisions.md`
- `/ph-handoff` → SPEC.md, acceptance.feature, tasks.md
- `/ph-export` → docx / pptx / Google Docs (via host connector)
- `/ph-run` orchestrator; Claude plugin packaging; fictional end-to-end example; private replay test

### v1.1: audiences (week 2)
- `/ph-define` → **strategy doc / RFC**; `/ph-present` → **leadership deck**; `/ph-update` → stakeholder update
- `/ph-feedback`: pull Google Doc/Slides comments → revise → changelog
- Playbooks: **Enterprise major bet**, **Fix-it war-room**
- ChatGPT / Codex / Gemini bundles (beta) + cross-model evals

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

## 5. v2: companies and non-technical PMs
- Web UI on the same skills, with an LLM picker (Claude, GPT, Gemini, Qwen via OpenRouter/Ollama)
- Org configuration: company templates, custom playbooks, gates and personas, house style
- Privacy: PII detection and masking before evidence reaches the LLM; audit trail
- Portfolio / roadmap engine: many initiatives, dependencies, gates across them
- Verified (not beta) ChatGPT and Gemini support; private plugin marketplaces

## 6. Testing data
- **Public example:** fictional initiative written from scratch (no proprietary content).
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
