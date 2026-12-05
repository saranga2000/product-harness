# The Product Harness user journey

**From "I have a pile of notes and an idea" to "a coding agent is building the right thing", with every step backed by evidence and every big call made by you.**

Product Harness is a set of skills you install into an AI agent host (Claude Code or Claude Cowork today; ChatGPT and Gemini packages later). You talk to it in plain language; it writes a folder of product documents **inside your own project**, and stops at each decision point to let you decide.

## The whole journey on one page

```mermaid
flowchart TD
    A["Install once<br/>/plugin marketplace add saranga2000/product-harness<br/>/plugin install product-harness"] --> B

    subgraph YOU["Your project folder (your repo, your laptop)"]
        B["/ph-start 'will other parents want this?'<br/>5 quick questions"] --> C["product/&lt;initiative&gt;/<br/>profile.md + evidence/"]
        C --> D["Drop in evidence<br/>notes, tickets, CSVs, docs<br/>or let connectors pull them"]
        D --> E["/ph-discover<br/>→ 01-insights.md"]
        E --> F{"You decide<br/>Proceed / Revise / Kill / Park"}
        F -->|Proceed| G["/ph-hypothesize<br/>→ 02-hypotheses.md"]
        G --> H{"You decide<br/>which bet to test first"}
        H --> I["/ph-validate<br/>→ 03-validation/<br/>interview guide, data checks, MVP spec"]
        I --> J["You run the tests<br/>talk to people, ship the fake door,<br/>drop the results back in"]
        J -->|results| I
        I --> K{"You decide<br/>Proceed / Pivot / Kill"}
        K -->|Proceed| L["/ph-define → PRD<br/>/ph-review → reviewer critiques<br/>/ph-handoff → 08-spec/"]
        L --> M["Coding agent builds it<br/>Claude Code, Codex, Cursor"]
        F -->|Kill or Park| Z["decisions.md records why"]
        K -->|Kill| Z
    end

    L -.-> X["/ph-export<br/>Word, PowerPoint, Google Docs/Slides"]
```

## What you type, what you see, where it goes

| Step | You type | You see in chat | Files written (in **your** project) |
|---|---|---|---|
| Install | `/plugin marketplace add saranga2000/product-harness` then `/plugin install product-harness` | The `ph-*` skills become available | Nothing in your project |
| Start | `/ph-start <idea in one line>` | A one-sentence restatement of the *problem*, then about 5 questions (who is it for, how early is it, how reversible) and the playbook it picked | `product/<slug>/profile.md`, `evidence/index.md`, `decisions.md`, `changelog.md` |
| Add evidence | Paste notes, attach files, or say "pull the export tickets from Zendesk" | Each source gets an ID (`INT-01`, `TKT-03`, `MET-02`...) | `product/<slug>/evidence/` |
| Discover | `/ph-discover` | Top 3 problems with confidence levels, conflicts between sources, a ✅/⚠️/❌ checklist, then a question: Proceed / Revise / Kill / Park? | `01-insights.md` |
| Hypothesize | `/ph-hypothesize` | The bets as testable statements, which one is riskiest, the cheapest test for each, and what result would kill it | `02-hypotheses.md` |
| Validate | `/ph-validate` | Data checks it could run now, plus ready-to-use plans for the rest: interview guide, survey, fake-door page, MVP spec | `03-validation/` |
| Report back | "Talked to 4 parents, here are my notes" | Results scored against the criteria set *before* the test; then Proceed / Pivot / Kill? | `03-validation/results.md` |
| Define → Handoff | `/ph-define`, `/ph-review`, `/ph-handoff` | PRD, reviewer critiques, then a spec a coding agent can build from | `05-prd.md`, `06-reviews/`, `08-spec/` |
| Share | `/ph-export docx` (or pptx, Google Docs) | A link or file path | `exports/` |

On Claude, commands are namespaced by the plugin: `/product-harness:ph-start`. Most hosts also let you just say "start a new initiative" and pick the right skill.

## Two places, never mixed

This is the part that surprises people the first time:

```mermaid
flowchart LR
    subgraph H["The harness (installed, read-only to you)"]
        S["skills/ph-*<br/>how each stage works"]
        P["playbooks/<br/>how much rigour, which checks"]
        CV["shared/conventions.md<br/>evidence IDs, citations"]
    end
    subgraph Y["Your project (yours, version it)"]
        PR["product/&lt;initiative&gt;/<br/>profile, evidence, insights,<br/>hypotheses, validation, PRD, spec,<br/>decisions.md, changelog.md"]
        CODE["your code"]
    end
    H -- "the agent reads the method" --> AG(("AI agent"))
    AG -- "writes the artifacts" --> PR
    PR -- "08-spec/ feeds" --> CODE
```

- **The harness** (this repository) is the *method*: skills, playbooks and conventions. You install it once and update it like any plugin. It never stores your data.
- **Your project** gets a `product/` folder, one sub-folder per initiative (for example `product/beyond-our-household/`). That folder is yours: commit it next to your code so product reasoning and code live together, or add `product/` to `.gitignore` if the evidence is private (customer names, children's data, internal metrics).
- Each initiative is self-contained, so you can run several side by side, and a child initiative can point to its parent.

## Why it feels different from asking a chatbot

- **It remembers between sessions.** State lives in files, not chat history. Close the laptop, come back next week, run `/ph-validate`.
- **Every claim points to a source.** `[INT-03]` means interview 3; anything without a source is labelled an assumption.
- **It disagrees with itself out loud.** If the sales note says 40% and the metrics say 18%, you get a conflict to resolve, not a blended number.
- **You make the calls.** At every decision point it stops and asks; `decisions.md` keeps the record of who decided what and why.
- **The rigour fits the work.** A solo founder's weekend bet gets a light playbook; a change to a product with thousands of customers gets a heavier one.

## See it on a real example

[examples/data-export/](../examples/data-export/README.md) is a fictional B2B team going through the whole journey, with the inputs they started from and every file the harness wrote.
