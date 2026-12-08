# Quickstart

From install to your first evidence-backed insights in about fifteen minutes. The picture below is the whole journey; the [user journey](USER-JOURNEY.md) explains each phase.

![Using Product Harness, start to finish](images/user-journey.svg)

## What you need
- **An AI tool.** Today: **Claude Code** (terminal, or the VS Code / JetBrains extension) or Claude Desktop / Cowork. Codex, GitHub Copilot, Gemini CLI, Cursor and the ChatGPT / Gemini apps get packages in v1.1; see [which tools](USER-JOURNEY.md#phase-1-get-the-harness-once).
- **Your product's folder:** your app's repo, or an empty folder if you only have an idea.
- **Whatever you already have:** PRDs, slides, notes, tickets, a metrics export, screenshots. Nothing is fine too.

## 1. Install the harness (once)

In Claude Code, type:

```
/plugin marketplace add saranga2000/product-harness
/plugin install product-harness@product-harness
```

When asked where to install, choose **for you (user scope)**, so the skills work in every folder, including a separate product folder. From a terminal the same is `claude plugin install product-harness@product-harness --scope user`.

**Lost at any point?** Type `/product-harness:ph-help`. It looks at where things stand, asks what's on your mind and suggests the next step.

**Updates:** type `/product-harness:ph-upgrade-product-harness` (or run `claude plugin marketplace update product-harness` then `claude plugin update product-harness@product-harness`), then restart Claude Code. New skills arrive with the update.

<details><summary>Installing from a local copy (unreleased versions, or working on the harness itself)</summary>

```
git clone https://github.com/saranga2000/product-harness.git
```
then in Claude Code:
```
/plugin marketplace add /full/path/to/product-harness
/plugin install product-harness@product-harness
```
</details>

## 2. Set up your product (once per product)

Open Claude Code **in your product's folder** (not the harness folder) and type:

```
/product-harness:ph-setup-product
```

Answer its questions in the chat. Its guesses are pre-filled, so mostly you just confirm:
- new idea, built but unreleased, or live; who it's for; solo, startup or enterprise
- where the **code** is (this folder, other folders, a GitHub / GitLab / Bitbucket URL)
- where the **documents** are (a Google Drive folder, a local folder, or copy them into `product/sources/`), plus screenshots or a live URL
- what must never be copied (customer names, children's data, secrets), and whether to keep `product/` out of git

You get `product/product.md` and a check that each source can be reached.

## 3. Existing product? Build a baseline

```
/product-harness:ph-baseline-product
```

It reads the code, docs, slides and screens from setup and writes `product/baseline.md`: what the product does today, for whom, what data it handles, what can be measured, and where the docs and the code disagree. Read its "surprising findings" first, and fix any **act-now** items it lists (safety, privacy, data loss) directly. Not sure which initiative to pick next? Run `/product-harness:ph-help`. New idea? Skip this step.

## 4. Start an initiative and add evidence

```
/product-harness:ph-start-initiative Parents can't keep track of homework across school and tutoring
```

Describe the problem or idea in one line. It restates it as a problem, asks a few questions about this piece of work (how reversible, any deadline), picks a playbook and creates `product/<initiative>/`.

Then add evidence: paste notes into the chat, drop files into `product/<initiative>/evidence/`, or ask for data from a connected tool ("pull this month's tickets about exports"). Each source gets an ID such as `INT-01` (interview) or `MET-01` (metrics) so every claim can point back to it.

## 5. Work through the stages

```
/product-harness:ph-discover-problems       → 01-insights.md
/product-harness:ph-generate-hypotheses    → 02-hypotheses.md
/product-harness:ph-validate-hypotheses       → 03-validation/
```

Read each file it writes. When it asks **Proceed / Revise / Kill / Park**, that's your call; your answer goes in `decisions.md`. You don't have to finish in one sitting: everything is in files, so you can come back next week. You can also just say what you want ("what should we test first?") instead of typing commands.

## 6. Run the tests, then report back

`ph-validate-hypotheses` gives you ready-to-use kits: an interview guide with the message to send, a fake-door page, data queries, an MVP spec for a coding agent. Do the tests, paste or attach the results, and run `/product-harness:ph-validate-hypotheses` again. It scores them against the criteria agreed **before** testing and asks for the next decision.

## 7. Define and review

- `/ph-write-prd`: the PRD, lean (solo) or full (team), every requirement traced to evidence
- `/ph-review-prd`: an evidence check, then critiques from design, engineering, data, go-to-market (and privacy or legal when needed); you choose **Proceed / Revise / Kill / Park**
- `/ph-raise-issues` and `/ph-verify-fixes`: anytime the Product Harness finds a bug or risk, it writes it up for whoever builds the product, and later checks it's fixed. It never edits your code itself

## 8. Build, share and learn

- `/ph-handoff-to-developers`: a spec, plain-language acceptance tests and a task list, for the coding tool you or your developers use. Open that tool in your code repo and point it at the files; when it's done, `/ph-verify-fixes` checks each task
- `/ph-export-documents`: Word or Google Docs copies for people who don't read markdown, with a table of the sources cited (PowerPoint arrives with the leadership deck in v1.1)
- `/ph-run-all-stages`: runs the next stages for you and stops at every decision
- after launch: add feedback and new metrics, run `/ph-discover-problems` again, and the next round begins

## Where you are, at any moment

Every command ends with a short **Where you are** block: the phases, the current one in `[ ]`, and whose turn it is. The same picture, plus a dated log, is in `product/STATUS.md`. `/ph-help` shows the full map; ask it "what did I do last week?" for a summary.

## Where your files go

![Two places, never mixed](images/where-files-go.svg)

`product/` is yours. Commit it next to your code so the reasoning travels with the product, or keep it in `.gitignore` if the evidence is private.

## Try it on the example first

The [data-export example](../examples/data-export/README.md) is a fictional company with interviews, tickets and metrics already in place. Open that folder in Claude Code, run the commands in its "Try it yourself" section, and compare your output with ours.

## If something goes wrong
- **"Unknown command" or "the skill wasn't available in this session"**: the plugin was probably installed for one project only, or installed after the session started. Install it for you (user scope, see step 1) and restart Claude Code. `/plugin` shows what's installed and where. Commands are namespaced: `/product-harness:ph-setup-product`, not `/ph-setup-product`.
- **Files appear in the wrong place**: the harness writes to `product/` in the folder your AI tool was opened in. Reopen it in your product's folder.
- **It can't read your Drive or repo**: connect Google Drive in your tool's settings, or clone the repo locally, then re-run `/product-harness:ph-setup-product` to re-check.
- **It asks for things you already gave it**: check the files are inside `product/` and listed in `product/product.md` or the initiative's `evidence/index.md`.
