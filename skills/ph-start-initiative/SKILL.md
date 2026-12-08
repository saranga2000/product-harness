---
name: ph-start-initiative
description: Start a new product initiative with Product Harness. Captures a short initiative profile (audience, product stage, type of work, org context, reversibility), picks the right playbook, and creates the initiative folder and evidence register. Use when someone wants to explore, define or build a new product, feature, fix or bet, says "new initiative", "help me figure out what to build", "I have customer notes / feedback / an idea", or before any other ph-* skill when no initiative folder exists yet.
argument-hint: "<initiative name or one-line idea>"
---

# ph-start-initiative: Start an initiative

Set up an initiative so every later stage knows **what kind of work this is** and **how much rigour it needs**.

Read first: [shared conventions](references/conventions.md) (folder layout, evidence IDs, front matter) and the [playbook catalog](references/playbooks/README.md).

**Product set up?** Read `product/product.md` (written by ph-setup-product) and take the audience, organisation, product stage, decision-maker and house rules from it; don't ask them again. If it's missing, ask those few product questions inside step 2 below and write a minimal `product/product.md`, or offer ph-setup-product if the user wants the full setup.

**Existing product?** If `product/baseline.md` exists, read it and register it in the new initiative's `evidence/index.md` as `BAS` (source `../baseline.md`). If the product already exists but has no baseline, offer to run ph-baseline-product first (recommended when the user is new to the product); continue without it if they decline.

## Workflow

### 1. Understand the idea in one exchange
From the user's message (`$ARGUMENTS`) and any files they shared, write back a **one-sentence restatement** of the initiative as a problem, not a solution:

> "So the initiative is about: *enterprise customers can't get large data exports out reliably*, not (yet) *build async export*."

If you can't tell what the problem is, ask one question to find out. Do not start the profile until the problem is clear.

### 2. Capture the profile: infer first, then confirm
Take product-level answers from `product/product.md`. Infer the rest from context, then ask about **only what you couldn't infer**, in one message, with your best guess pre-filled so the user can just say "yes":

| Dimension | Options |
|---|---|
| Audience | external customers · internal tool · platform / developers |
| Product stage | 0→1 new · pre-PMF v1 · scaling · mature / optimising |
| Type of work | feature · major version / new product · **POC → production v1** · platform / infra · fix-it (a metric is failing) · sunset |
| Org context | solo · startup · enterprise |
| Reversibility | two-way door (easy to undo) · one-way door (hard to undo, big investment) |

Also ask, only if relevant and unknown:
- **Decision-maker:** who approves this? ("me" is a fine answer)
- **Deadline or forcing event** (renewal, launch, audit, planning cycle)
- **Parent initiative:** is this part of a bigger effort that already has a folder?

Keep it to **one round of questions**. Use defaults for anything the user skips, and say which defaults you used.

### 3. Pick the playbook
Use the mapping in the [playbook catalog](references/playbooks/README.md). Tell the user which playbook you picked **and why in one line**, and what it means in practice (which stages run, which documents they'll get). Offer the alternative if the choice was close.

If the best fit is a playbook marked *planned*, use the suggested stand-in and record the overrides in the profile (e.g. "scaling-feature + strategy doc + extra leadership review").

### 4. Create the initiative folder
Create `product/<slug>/` (short kebab-case slug, ask only if the user cares) with:
- `profile.md` from [the template](templates/profile.md)
- `evidence/index.md` with the register table header (see conventions §2)
- empty `decisions.md` and `changelog.md` with a title line

If the user already shared evidence (files, pasted notes), **save it into `evidence/`** (pasted text → a markdown file; files → copied or referenced) and register each source with an ID. Don't analyse it yet; that's ph-discover-problems's job.

If `product/<slug>/` already exists, do not overwrite: show the existing profile and ask whether to update it or start a new initiative.

### 5. Hand off
End with a short summary:
- the problem statement
- the playbook and the stages ahead
- the evidence registered so far (count by type) and **what evidence would help most next** (be specific: "3–5 calls with churned enterprise accounts", "export failure rate by row count for the last 30 days")
- next step: `ph-discover-problems` (or `ph-run-all-stages` to go stage by stage)
- add the initiative to the **Initiatives** table in `product/product.md`

## Rules
- **Finish with where you are** (conventions §11): refresh `product/STATUS.md` (rebuilt from the files and any builder traces, plus one new log line for this run) and end your reply with its four-line footer.
- Don't analyse, prioritise or propose solutions here. This stage only frames the work.
- Don't ask more than one round of questions. Defaults are fine and can be changed later.
- Never put personal data (emails, phone numbers) into the profile.
