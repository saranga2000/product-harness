---
name: ph-baseline-product
description: Build a baseline of an existing product before working on what to change. Reads the code repository (local or on GitHub, GitLab, Bitbucket or any git host), existing PRDs, specs, docs and slides, screenshots or mockups, and the live product where the host can open it, then writes product/baseline.md - what the product does today, for whom, how it works in plain words, what data it handles, what can be measured, where docs and code disagree, and open questions. Use when someone joins a team or inherits a product, says "help me understand this product", "get up to speed on this codebase/product", "what does our product actually do", points at a repo or a folder of PRDs, or before ph-start-initiative on a product that already exists.
argument-hint: "<repo path or URL, doc folder, screenshots, live URL...>"
---

# ph-baseline-product: Understand the product as it is today

Write down **what the product is today**, from what it is actually built from, so every initiative starts from the same facts instead of each one rediscovering them.

Read first: [shared conventions](references/conventions.md) (§1 folder, §2 evidence IDs incl. `COD`, `SCR`, `BAS`, §8 writing style).

The baseline is **per product**, not per initiative: `product/baseline.md` in the user's project, plus raw materials in `product/baseline-files/`. Initiatives cite it (`[BAS#features]`) instead of re-reading everything.

## Workflow

### 1. Scope the product and the sources
Start from `product/product.md` (written by ph-setup-product): it lists the code, documents, screens and data sources and the house rules. If it's missing, offer ph-setup-product, or ask the questions below and record the answers in a minimal `product/product.md`.

Ask once, in a single message, for whatever the user hasn't already given:
- **The product** in one line, and who the user is to it (new PM, founder, inherited it, builder)
- **Code:** a local path, or a repo URL on any git host. Clone read-only into a temp location if it's remote and the host allows it; otherwise ask the user to clone it. Private repos need the user's own access; never ask for credentials in chat.
- **Documents:** PRDs, specs, roadmaps, strategy docs, slides, wikis: files, folders, or connected `~~knowledge base` / `~~cloud storage` (e.g. Google Drive)
- **Screens:** screenshots or mockup exports (attach or drop into `product/baseline-files/`), a design-tool link, or a live URL
- **Data:** what analytics or dashboards exist (`~~product analytics`), even if not connected
- **Sensitive data rules:** anything that must not be copied into the baseline (customer names, children's data, secrets). Default: summarise, never copy personal data or secrets.

If `product/baseline.md` exists, this is a **refresh**: read it, look only at what changed since its `updated` date (new commits, newer docs), and update it.

### 2. Register sources
List each source in the baseline's **Sources** table with an ID: `COD-` for code, `DOC-` for documents, `SCR-` for screens, `MET-` for data, `USR-` for what the user tells you. Record dates (last commit, doc last edited) because staleness matters here.

### 3. Read selectively
Read in this order and stop when you can answer the baseline questions; never read a whole repo or drive:
1. **Code repo:** README, top-level folder structure, dependency/config files (package.json, pyproject, Dockerfile, CI), routes/screens/entry points, data models or database schema, test names, the last ~30 commit messages, open issues if available. Skim source files only to settle a specific question.
2. **Docs:** the newest PRD/spec/roadmap first, then older ones only to explain history. Note each doc's date and status.
3. **Screens:** for each screenshot or screen, note what the user can do there and which feature it belongs to. If the host has a browser tool and the user gave a live URL, walk the main flows; don't sign up, buy, submit forms or change anything without asking.

### 4. Write the baseline
Use [the template](templates/baseline.md). Every statement cites its sources; mark guesses as `**Assumption:**`. Sections:
- **What it is:** one paragraph a stranger would understand
- **Who it's for:** users and buyers *as the docs claim*, and as the product actually supports (e.g. "docs say teachers; the code has only parent and child roles")
- **What it does today (feature inventory):** a table of capabilities, each with status **built / partly built / planned only**, where it lives (code path or screen), and sources. Status comes from code and screens, not from docs alone
- **How it works, in plain words:** main parts, where it runs, outside services and AI models it depends on, how data flows. One small diagram in text if it helps
- **Data it handles:** what is stored, where, and anything sensitive (personal, children's, health, payment data). Legal or compliance implications are flagged as assumptions needing qualified review, never concluded
- **What can be measured:** analytics, logs, evals or tests that exist, and the obvious gaps
- **Stated principles and constraints:** from the docs (e.g. "local-first", "no accounts"), with the date they were written
- **Where docs and code disagree:** stale status tables, features documented but not built, built but undocumented. Record each as a conflict (conventions §5) and prefer the newer, more direct source
- **Health signals:** activity (commit frequency, last release), test coverage if visible, known bugs or open issues by theme. Facts, not grades
- **Open questions:** what the baseline couldn't answer, and who or what could

### 5. Check and hand off
- Run a short self-check, shown as ✅ / ⚠️ / ❌: every feature row has a source; every status comes from code or screens, not docs alone; doc/code disagreements recorded; no personal data or secrets copied; open questions listed.
- Front matter: `stage: baseline`, `version`, `updated`, `inputs` (sources).
- Reply in chat with: the product in two sentences, the 3 most surprising findings (usually doc/code disagreements or missing pieces), the open questions, and the next step: `ph-help` to choose what to work on (or `ph-start-initiative "<question>"` if the user already knows), which will cite this baseline. List any **act-now** risks (safety, privacy, data loss affecting real users today) separately at the top.

## Rules
- **Finish with where you are** (conventions §11): refresh `product/STATUS.md` (rebuilt from the files and any builder traces, plus one new log line for this run) and end your reply with its four-line footer.
- Describe what is there; don't judge or propose changes. Opinions belong in ph-discover-problems and later stages.
- Code and screens beat documents for "what exists"; documents beat code for "what was intended". Say which one each statement relies on.
- Never copy secrets (keys, tokens, passwords, connection strings) or personal data into the baseline, even if they're in the repo. If you see a committed secret, tell the user privately in chat that it should be rotated, without repeating it.
- Keep it to what a newcomer needs in their first week: usually 2–4 pages.
