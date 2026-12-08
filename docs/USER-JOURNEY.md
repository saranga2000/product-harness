# The Product Harness user journey

**From "I have a product (or an idea), some notes and a hunch" to "a coding agent is building the right thing, and real usage tells us what to do next". Every step is backed by evidence, and every big call is yours.**

Product Harness is a set of skills you add to the AI tool you already use. You talk to it in plain language; it writes product documents **into your own project** and stops at each decision point so you can decide. Ready to try it? Follow the [quickstart](QUICKSTART.md).

![Using Product Harness, start to finish](images/user-journey.svg)

## Phase 1: Get the harness (once)

Install it into your AI tool of choice. Claude tools work today; the others get packages in v1.1.

| Your AI tool | How the harness gets in | Status |
|---|---|---|
| **Claude Code**: terminal, VS Code or JetBrains extension | Plugin: `/plugin marketplace add saranga2000/product-harness`, then `/plugin install product-harness@product-harness` | ✅ v1.0 |
| **Claude Desktop / Cowork** | Same plugin | v1.0 (being verified) |
| **OpenAI Codex** (CLI, IDE) | Skills folder | v1.1 beta |
| **GitHub Copilot** in VS Code | Skills folder | v1.1 beta |
| **Gemini CLI / Gemini Code Assist** | Extension | v1.1 beta |
| **Cursor** | Skills / rules | v1.1 beta |
| **ChatGPT, Gemini, Microsoft Copilot** chat apps | Uploaded as a project / custom instructions; fewer automatic steps | v1.1 beta |
| Company agent platforms from OpenAI, Google, Microsoft | Org-wide deployment | Later (v2) |

All of them use the same skills, so the documents look the same whichever tool you use. To update later, type `/ph-upgrade-product-harness`: new skills come with it.

## Phase 2: Set up your product (once per product, in chat)

Open your AI tool **in your product's folder** (your app's repo, or a new folder if you only have an idea) and type `/ph-setup-product`. It asks, in one or two rounds, with its best guesses pre-filled:

- **The product:** new idea, built but unreleased, or live? For external customers, an internal tool or developers? Solo, startup or enterprise? Who decides?
- **Where things live:** code (this folder, other folders, or repos on GitHub, GitLab, Bitbucket…), documents (a Google Drive folder, a local folder, or copies brought into `product/sources/`), screenshots, mockups, a live URL, analytics and feedback tools
- **House rules:** what must never be copied (customer names, children's data, secrets), whether `product/` is committed or kept private, which coding tool will build it, how documents get shared

It creates `product/product.md`, checks it can reach each source, and tells you how to fix any it can't. For an **existing product** it then suggests `/ph-baseline-product`: it reads the code, docs, slides and screens and writes `product/baseline.md`, covering what the product does today, what data it handles, what can be measured, and where the docs and the code disagree. Every initiative after this starts from those facts.

## Phase 3: Decide what to build (per initiative)

| Step | You type | You see in chat | Files written |
|---|---|---|---|
| Start | `/ph-start-initiative <problem or idea in one line>` | The idea restated as a problem, a few questions (how reversible, any deadline), the playbook it picked | `product/<initiative>/profile.md`, `evidence/` |
| Add evidence | Paste notes, attach files, or "pull this month's tickets about exports" | Each source gets an ID (`INT-01`, `TKT-03`, `MET-02`…) | `evidence/` |
| Discover | `/ph-discover-problems` | Top problems with confidence, conflicts between sources, gaps, a ✅/⚠️/❌ checklist, then **Proceed / Revise / Kill / Park?** | `01-insights.md` |
| Hypothesize | `/ph-generate-hypotheses` | Testable bets, the riskiest one, the cheapest test for each and what result would kill it; **which bet first?** | `02-hypotheses.md` |
| Validate | `/ph-validate-hypotheses` | Data checks it ran; ready-to-use kits: interview guide, survey, fake-door page, MVP spec | `03-validation/` |
| Report back | "Talked to 4 parents, here are my notes" + `/ph-validate-hypotheses` | Results scored against the criteria set *before* the test; **Proceed / Pivot / Kill?** | `03-validation/results.md` |
| Problems found along the way | `/ph-raise-issues`, later `/ph-verify-fixes` | Bugs and risks written up as issues for whoever builds the product (your tracker or `product/issues.md`), each with a "fixed when" check; later, a check that they really are fixed. The Product Harness never edits your code | `product/issues.md` |
| Define and review | `/ph-write-prd`, `/ph-review-prd` | A PRD with every requirement traced to evidence, then an evidence check and critiques from each function's point of view (design, engineering, data, legal…); **Proceed / Revise / Kill / Park?** (Revise → the PRD is revised and reviewed again) | `05-prd.md`, `06-reviews/` |

**Always know where you are.** Every command ends with four lines like these, and keeps the same picture in `product/STATUS.md` (open it any time; it also keeps a dated log you can turn into a weekly update):

```
── Where you are ──────────────────────────────────────────
 Set up ✅ → Baseline ✅ → [ Act-now issues ] → Decide ⬜ → Build ⬜ → Launch & learn ⬜
 Now: 4 act-now issues · 2 wait on your decision · 2 wait on the builder
 Your turn: decide ISS-002 and ISS-004 (here, in this session)
 Then: coding session fixes them → ph-verify-fixes → choose your first initiative
───────────────────────────────────────────────────────────
```

It works out whose turn it is (**you**, the **builder**, or **the world**, e.g. a test that's running) from the files and from traces the builder leaves: commits and pull requests that name the issue or task ID, and the tracker. It never marks anything done until `ph-verify-fixes` has checked it.

Not sure what's next? Type `/ph-help`. It reads the product folder, shows where things stand and anything that needs fixing now, asks **"what's on your mind?"** and recommends one next step. You can also just tell it what you want, for example *"this is a POC, help me take it to v1 in production"*: it asks who v1 is for and what production means to you, then walks you through the bets that must hold and a production-readiness checklist before any engineering. For a product that was built before anyone validated it, it suggests **backfilling**: write down the bets the product already makes, find the riskiest, and test them with real users before spending more engineering time. `/ph-run-all-stages` runs the stages one after another for you, stopping at every decision.

## Phase 4: Build (you or your developers, any coding tool)

`/ph-handoff-to-developers` turns the approved PRD into `08-spec/`: a spec, acceptance tests and a task list, written for whichever coding tool you chose at setup (Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI). The same person can build it, or a developer on another machine with another tool: the spec is plain files in the repo.

## Phase 5: Launch and learn (repeat)

After it ships, bring back what happened: user feedback, support tickets, updated metrics, experiment results. Run `/ph-discover-problems` again: it updates the insights (version 2), shows what changed since last time, and the next round of hypothesize → validate → build begins. `decisions.md` and `changelog.md` keep the history of what was decided and why.

## Two places, never mixed

![Two places, never mixed: the harness is the method, your project holds the documents](images/where-files-go.svg)

- **The harness** (this repository) is the *method*: skills, playbooks and conventions. It's installed once into your AI tool and updated like any plugin. It never stores your data.
- **Your project** gets a `product/` folder: `product.md` and `baseline.md` for the product, plus one sub-folder per initiative (for example `product/beyond-our-household/`). It's yours: commit it next to your code so the reasoning travels with the product, or keep it out of git if the evidence is private.

## Why it feels different from asking a chatbot

- **It remembers between sessions.** State lives in files, not chat history. Close the laptop, come back next week, carry on.
- **Every claim points to a source.** `[INT-03]` means interview 3; anything without a source is labelled an assumption.
- **It disagrees with itself out loud.** If the sales note says 40% and the metrics say 18%, you get a conflict to resolve, not a blended number.
- **You make the calls.** At every decision point it stops and asks; `decisions.md` records who decided what and why.
- **The rigour fits the work.** A solo founder's weekend bet gets a light playbook; a change for thousands of enterprise customers gets a heavier one.

## See it on a real example

[examples/data-export/](../examples/data-export/README.md) is a fictional B2B team going through discover, hypothesize and validate, with the inputs they started from and every file the harness wrote.
