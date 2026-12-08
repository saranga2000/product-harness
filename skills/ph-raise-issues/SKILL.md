---
name: ph-raise-issues
description: Turn problems the Product Harness found (act-now risks from ph-help, gaps between docs and code in the baseline, review findings, bugs surfaced during validation) into clear issues for whoever builds the product. Each issue says what's wrong, the evidence, why it matters, and a check a person can run to confirm it's fixed. Files them in the user's project tracker (GitHub Issues, Jira, Linear…) or in product/issues.md for a coding agent to read. Never fixes anything itself. Use when someone says "raise issues", "file bugs", "create tickets for these", "log these for the developers", after ph-help lists act-now items, or after ph-baseline-product finds docs and code disagreeing. Also use, instead of editing code, whenever someone in a product folder (one with product/product.md) asks to "fix", "resolve" or "handle" act-now items, baseline gaps (B1, B2…), review findings or anything listed in product/ files: the Product Harness raises the issue; the user's coding session fixes it.
argument-hint: "[what to raise: act-now items | baseline gaps | review findings | free text]"
---

# ph-raise-issues: Write it up for the builders

The Product Harness says **what is wrong and how to know it's fixed**. The person or coding agent who builds the product decides how to fix it. This skill never edits the product's code, settings or data, even when the fix looks like one line and the user is also the developer.

Read first: [shared conventions](references/conventions.md). Then `product/product.md` (house rules, where code lives, which tracker, what must never be copied), and the source of the items: `product/baseline.md`, the ph-help act-now list in the conversation, `06-reviews/`, or `03-validation/results.md`.

## Workflow

### 1. Collect the items
- Take the items the user pointed at. If they said "the act-now items" or "the baseline gaps", list them back in one line each and ask which to raise (default: all act-now items).
- **The act-now list isn't in this conversation** (ph-help ran in another session): rebuild it from `product/baseline.md` and initiative files with ph-help's act-now rule (safety, privacy, legal or data-loss risks affecting real users today), then check `product/changelog.md` and the code repo for anything already handled. Show the rebuilt list and ask before writing anything.
- Skip anything already raised: check `product/issues.md` and, if connected, search the `~~project tracker` for the same title or ID.
- Each item that is really a **product decision** (e.g. "build the deletion or change the policy") is still raised, but as a decision issue for the owner, with the options; say so in the title ("Decide: …").

### 2. Write each issue
Use [templates/issue.md](templates/issue.md). Every issue has:
- **Title**: the problem, not the fix ("Photos are kept past the 90 days the data policy promises").
- **What's wrong**, with evidence cited (`[BAS#…]`, `[COD-…]`, file paths and line numbers where known).
- **Why it matters**: who is affected and how badly. Label act-now items **Priority: urgent**.
- **Fixed when**: one to three checks a person or a script can run in minutes (a command, a test, a screen to look at, a doc line that must match the code). This is what `ph-verify-fixes` will run later, so make it concrete.
- **Out of scope / don't**: things the fixer must not do (e.g. "don't delete eval fixtures without checking with the owner").
- **Options** (decision issues only): each option with its cost and consequence. No recommendation unless the user asks.
- Leave out **how** to implement unless a constraint forces it.

### 3. Protect what must not leave
Before filing, check every issue against the house rules in `product.md`:
- Never put personal data, children's data, answers, grades, secrets or tokens in an issue. Refer to them by location ("the label files in `evals/fixtures/`"), never by content.
- If the tracker or repo is **public**, say so and ask before filing anything that describes a security or privacy weakness; offer a private tracker, a private note, or `product/issues.md` instead.

### 4. File them
- **Where:** read the **Issue tracker** section of `product/product.md`. If it's missing, ask the tracker questions from ph-setup-product (tool, where, how it's reached, an example ticket for the fields, public or private) in one message, and save the answers to `product.md`.
- **Ask once, before filing,** unless `product.md` says "file without asking": show the titles and the destination for each (tracker, or `product/issues.md` only for anything kept off a public tracker). Then file them all. Don't finish the run with "should I also file these?"
- **Fill the tracker's own fields** from the field table in `product.md` (issue type, priority scale, components, title style); put the template's sections into the description. Add the label `product-harness` so the issues can be found later.
- **How to file**, by what `product.md` says: the host's connector; a signed-in command-line tool (`gh issue create`, `glab issue create`, `az boards work-item create`, `jira issue create`); or, for web-only and custom tools, the user's browser: open the new-ticket page, fill the fields, and **let the user press submit** (never submit a form in someone's browser without them seeing it). If none works, write paste-ready text per issue.
- **No tracker** (`none`): `product/issues.md` is the destination. A coding agent can be pointed at this file.
- Either way, record each issue in `product/issues.md` with its tracker link and status `open`, so `ph-verify-fixes` can find them.
- Add a line to `product/changelog.md` (or the initiative's `changelog.md` if the items came from an initiative).

### 5. Hand off
Chat summary: the issues raised (ID, title, where), and how to get them fixed: open the coding tool on the code repo and ask it to fix the issues (e.g. "fix ISS-001 to ISS-003 from <path>/product/issues.md; put each ID in its commit message" or "fix the GitHub issues labelled product-harness"). The ID in commit messages is how STATUS.md and ph-verify-fixes see the builder's work, whoever the builder is. When the builder says they're done, run `ph-verify-fixes`.

## Rules
- **Finish with where you are** (conventions §11): refresh `product/STATUS.md` (rebuilt from the files and any builder traces, plus one new log line for this run) and end your reply with its four-line footer.
- Never edit the product's code, settings, data or docs. Raising the issue is the job.
- One problem per issue. A check that can't be verified isn't a "fixed when".
- Cite evidence for every claim; label guesses as **Assumption**.
- No personal data, children's data or secrets in issues, ever.
