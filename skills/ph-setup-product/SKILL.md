---
name: ph-setup-product
description: Set up Product Harness for a product, once, in conversation. Asks whether the product is new or existing, who it is for, the organisation context, where its code lives (local folders or repos on GitHub, GitLab, Bitbucket or any git host), where its documents live (Google Drive, a local folder, or copied in), screens and live URLs, which data and feedback tools exist, where issues and tickets go (GitHub Issues, Jira, Linear, Azure DevOps, a custom web tool, or a local file) and their fields, privacy rules, and which coding tool will build it. Creates the product folder and product/product.md, then points to ph-baseline-product (existing product) or ph-start-initiative (new idea). Use the first time someone uses Product Harness on a product, says "set up product harness", "configure this for my product", "I just installed this, what now", or when product/product.md is missing.
argument-hint: "<product name or one-line description>"
---

# ph-setup-product: Set up a product

Capture, **once per product**, everything later stages would otherwise ask again: what the product is, where its code and documents live, and the house rules. Done in chat, in one or two rounds of questions.

Read first: [shared conventions](references/conventions.md) (§1 folder, §10 connectors) and [CONNECTORS.md](references/CONNECTORS.md).

## Workflow

### 1. Check what exists
- If `product/product.md` exists, show a short summary and ask what to change. Update it; don't start over.
- Look around before asking: is the current folder a git repo (remote URL, README, main language)? Are there `docs/`, PRD-like files, screenshots? Which connectors does this host have (Drive, analytics, tickets, chat)? Pre-fill your answers from what you find.

### 2. Ask, with best guesses pre-filled
One message, grouped, each with your guess so the user can say "yes" or correct it. Skip what you already know.

**The product**
- Name, and one sentence on what it does and for whom
- **New or existing?** idea only · built, not yet released · live with users
- **Who it's for:** external customers · internal tool · platform / developers
- **Organisation:** solo · startup · enterprise (team or company name optional)
- **Who decides** on what gets built ("me" is fine)

**Where things live** (any that apply; several of each is fine)
- **Code:** this folder, other local folders, or repo URLs (GitHub, GitLab, Bitbucket, Azure DevOps, any git host)
- **Documents:** PRDs, specs, roadmaps, slides: a Google Drive folder (via the host's Drive connector), a local folder, or "copy them into the product folder" (`product/sources/`)
- **Screens:** screenshots or mockups (to drop into `product/sources/screens/`), a design-tool link, a live or staging URL
- **Data and feedback:** analytics, dashboards, support tickets, chat channels, app-store reviews: name the tools, and whether they're connected here

**Issues and tickets** (where ph-raise-issues sends problems for the builder)
- **Tool:** GitHub Issues · GitLab Issues · Jira · Linear · Azure DevOps Boards · Asana · Shortcut · ClickUp · Trello · a Notion database or spreadsheet · a custom or in-house web tool · none (use `product/issues.md`). Guess from the code repo's host
- **Where:** repo, project key, team or board; the issue type to use (Bug, Task…)
- **How the harness reaches it:** a connector in this host (`~~project tracker`), a command-line tool already signed in (`gh`, `glab`, `az`, `jira`), the user's browser (Claude in Chrome or the host's browser) for web-only or custom tools, or "I'll paste them in myself"
- **Fields:** ask for **one existing ticket of the same kind** (a link, a screenshot or a paste). From it, record the field names, which are required, allowed values (priority scale, components, labels), the title style and the description layout. Record the **structure only**, never the example ticket's content. For a custom tool, ask for the "new ticket" page URL; if the host can open it in a browser, read the form's fields from the page
- **Visible to whom:** public or private. Public trackers get no security or privacy issues; those stay in `product/issues.md`
- **Filing:** show me the list and ask each time (default) · file without asking

**House rules**
- **Sensitive data:** anything that must never be copied into documents (customer names, children's data, health or payment data, secrets). Default: summarise people by role; never copy personal data or secrets
- **Keep `product/` in git?** commit it with the code (shared reasoning) · or add it to `.gitignore` (private evidence). Recommend `.gitignore` when sensitive data is likely
- **Who builds:** you or other developers, and with which coding tool (Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI, other). ph-handoff-to-developers writes the spec for that tool
- **Where documents get shared:** Google Docs, Word/PowerPoint, or markdown only

### 3. Decide where the product folder lives
- **Default:** `product/` at the root of the product's code repo, when it's on this machine. Product reasoning then travels with the code.
- **Otherwise** (code only on a remote host, many repos, or no code): a folder the user picks, e.g. `~/products/<name>/product/`. Tell the user to **open their AI tool in that folder's parent** for later sessions, because the harness writes relative to where it's opened.
- If the user chose `.gitignore`, add `product/` to the repo's `.gitignore` (show the line; it's their repo) and remind them to commit that change before anything else.

### 4. Write `product/product.md` and check access
- Create `product/` and `product/sources/` (only if they want copies), and write `product/product.md` from [the template](templates/product.md).
- **Check each source once:** can you read the code path, open the repo URL, list the Drive folder, reach the live URL? Mark each ✅ reachable / ⚠️ needs a connector or access / ❌ not found (for the tracker: can you list issues in the project? don't create a test issue), and say how to fix any that aren't reachable (connect Drive in the host's settings, clone the repo, export the slides to PDF). Never ask for passwords or tokens in chat.
- Add a first line to `product/changelog.md`.

### 5. Hand off
Reply with a short summary and **one** recommended next step:
- **Existing product** (built or live): `ph-baseline-product`, which uses the sources just listed
- **New idea:** `ph-start-initiative "<the idea or problem in one line>"`
- Mention `ph-help` ("what should I do next?") for anyone who prefers to be guided step by step.

## Rules
- **Finish with where you are** (conventions §11): create `product/STATUS.md` (Set up ✅; first log line) (rebuilt from the files and any builder traces, plus one new log line for this run) and end your reply with its four-line footer.
- One or two rounds of questions, never an interrogation. Defaults are fine and can be changed later by re-running ph-setup-product.
- Don't analyse the product here; that's ph-baseline-product. Only check that the sources can be reached.
- Never copy secrets or personal data into `product.md`. Store locations (paths, URLs, folder names), not contents.
- Initiative-level questions (the problem, reversibility, deadline) belong to ph-start-initiative, not here.
