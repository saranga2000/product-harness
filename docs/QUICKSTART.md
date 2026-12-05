# Quickstart

Ten minutes from install to your first evidence-backed insights. If you'd rather see the whole journey first, look at the [user journey](USER-JOURNEY.md).

![Using Product Harness, start to finish](images/user-journey.svg)

## What you need
- **Claude Code**, either in the terminal or as the VS Code extension. (Claude Cowork, ChatGPT and Gemini packages are coming; see the [roadmap](../ROADMAP.md).)
- A folder for your product: your app's repo, or an empty folder if you only have an idea.
- Some evidence, if you have it: interview notes, support tickets, a metrics export, docs. You can also start with nothing but an idea.

## Step 0: Install (once)

In Claude Code, type:

```
/plugin marketplace add saranga2000/product-harness
/plugin install product-harness@product-harness
```

**Trying a version that isn't released yet**, or working on the harness itself? Clone this repo and point Claude Code at your local copy instead:

```
git clone https://github.com/saranga2000/product-harness.git
git -C product-harness checkout <branch>        # optional
```
```
/plugin marketplace add /full/path/to/product-harness
/plugin install product-harness@product-harness
```

After pulling new changes, run `/plugin marketplace update product-harness` to pick them up.

## Step 1 (existing products): Build a baseline

If the product already exists (you've joined a team, inherited it, or built it yourself), open **your product's folder** in Claude Code and run:

```
/product-harness:ph-baseline
```

Point it at what you have: the code (this folder, or a repo URL on GitHub, GitLab, Bitbucket or any git host), PRDs, docs and slides, screenshots or mockups, a live URL. It writes `product/baseline.md`: what the product does today, for whom, what data it handles, what can be measured, and where the docs and the code disagree. Every initiative after this cites it. Brand-new idea? Skip this step.

## Step 2: Start an initiative

Open **your product's folder** (not the harness folder) in Claude Code, if you haven't already, then type:

```
/product-harness:ph-start Parents can't keep track of homework across school and tutoring
```

Describe the idea or problem in one line. The harness restates it as a problem, asks about five short questions (who it's for, how early it is, how easy it is to undo), and picks a playbook. It creates `product/<initiative>/` in your folder.

## Step 3: Add evidence

Any of these works:
- paste notes straight into the chat
- attach or drop files into `product/<initiative>/evidence/`
- ask for data from a connected tool: "pull this month's tickets about exports"

Each source gets an ID (`INT-01` for an interview, `TKT-01` for tickets, `MET-01` for metrics) so every later claim can point back to it.

## Step 4: Run the stages, one at a time

```
/product-harness:ph-discover       → 01-insights.md
/product-harness:ph-hypothesize    → 02-hypotheses.md
/product-harness:ph-validate       → 03-validation/
```

After each one, read the file it wrote. When the harness stops and asks **Proceed / Revise / Kill / Park**, that's your call; it records your answer in `decisions.md`.

You don't have to finish in one sitting. Everything is saved in files, so you can close the session and come back next week; the harness picks up from what's in the folder. You can also just say what you want ("let's work out what to test first") instead of typing the command.

## Step 5: Run the tests, then report back

`ph-validate` gives you ready-to-use kits: an interview guide with the message to send, a fake-door page, data queries, an MVP spec for a coding agent. Do the tests, then paste or attach the results and run `/product-harness:ph-validate` again. It scores them against the criteria you agreed **before** testing and asks for the next decision.

## Step 6: Decide what to keep in git

![Two places, never mixed](images/where-files-go.svg)

`product/` is yours. Commit it next to your code so the reasoning travels with the product, or add `product/` to `.gitignore` if the evidence is private (customer names, children's data, internal metrics).

## Try it on the example first

The [data-export example](../examples/data-export/README.md) is a fictional company with interviews, tickets and metrics already in place. Open that folder in Claude Code and run the commands in its "Try it yourself" section, then compare your output with ours.

## If something goes wrong
- **"Unknown command"**: check the install with `/plugin` and make sure the plugin is enabled. Commands are namespaced: `/product-harness:ph-start`, not `/ph-start`.
- **It wrote files in the wrong place**: the harness writes to `product/` in the folder Claude Code was opened in. Reopen Claude Code in your project folder.
- **It asks for things you already gave it**: check the files are inside `product/<initiative>/evidence/` and listed in `evidence/index.md`.
