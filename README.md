# Product Harness (`product-harness`) 🧭⚡

> **The product management equivalent of a coding harness — turning raw customer and market signals into validated strategy, executive alignment, and developer-ready specs.**

[![License: Apache 2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-d97757.svg)](docs/QUICKSTART.md)
[![ChatGPT and Gemini: coming](https://img.shields.io/badge/ChatGPT%20%7C%20Gemini-coming%20in%20v1.1-lightgrey.svg)](ROADMAP.md)

**New here?** Start with the [quickstart](docs/QUICKSTART.md), or see the [user journey](docs/USER-JOURNEY.md): what you type, what you get, and where the files go.

---

## 💡 Why this exists

In the modern software landscape, **Coding Harnesses** (like SWE-bench, Claude Code, Cursor, and agentic IDEs) take unambiguous technical specifications and orchestrate coding agents to write, test, and deploy code.

**However, the biggest point of failure in software is rarely writing the code — it is building the wrong thing.**

```
┌─────────────────────────────────────────────────────────────────────────────────────────────┐
│                                   THE MODERN AI VALUE CHAIN                                 │
├───────────────────────────────────────────────┬─────────────────────────────────────────────┤
│               PRODUCT HARNESS                 │               CODING HARNESS                │
│             (What to build & why)             │           (How to build & deploy)           │
├───────────────────────────────────────────────┼─────────────────────────────────────────────┤
│  Raw Feedback & Logs ───►  [PRODUCT AGENTS]   │  Technical Spec ───────►  [CODING AGENTS]   │
│  Competitor Intel         • Signal Filter     │  Architecture Diffs       • Code Generator  │
│  Data Metrics             • Multi-Agent Panel │  Acceptance Tests         • Linter & CI/CD  │
│  Exec Constraints         • Review Loops      │  API Contracts            • Automated Fixes │
│                                   │           │                                   │         │
│                                   ▼           │                                   ▼         │
│                      Validated PRD & Exec Spec ────────────────────────► Working Software  │
└─────────────────────────────────────────────────────────────────────────────────────────────┘
```

Product Harness is the step before the coding tool: it helps you work out what to build and why, from real evidence, and hands a clear spec to whatever builds it.

---

## 🎯 Who this is for

- **People building a product on their own:** founders, indie hackers, side projects. Find out whether people actually need it before you spend weeks building it.
- **Product managers at a company:** turn customer notes, support tickets and data into decisions, PRDs and specs you can defend, with every claim traced to where it came from.
- **Anyone who builds with an AI coding tool** (Claude Code, Cursor, Codex, Copilot): give it a clear spec of what to build and why, instead of a vague idea.

You don't need to know how AI agents work to use it. If you'd like to learn, see [learn/](learn/README.md).

---

## ⚡ Quick Start

![Using Product Harness, start to finish](docs/images/user-journey.svg)

In **Claude Code** (terminal or VS Code; Codex, Copilot, Gemini and others in v1.1), install once:

```
/plugin marketplace add saranga2000/product-harness
/plugin install product-harness@product-harness
```

Then open **your own product's folder** and set it up in chat (new or existing, where the code and docs live, house rules):

```
/product-harness:ph-help              # anytime: "what should I do next?"
/product-harness:ph-setup-product             # once per product
/product-harness:ph-baseline-product          # existing product? understand it first
/product-harness:ph-start-initiative <your idea or problem in one line>
/product-harness:ph-discover-problems
/product-harness:ph-generate-hypotheses
/product-harness:ph-validate-hypotheses
/product-harness:ph-write-prd
/product-harness:ph-review-prd
/product-harness:ph-handoff-to-developers   # spec + tests + tasks for your coding tool
/product-harness:ph-export-documents        # Word or Google Docs
```

Full steps, local installs and troubleshooting: **[docs/QUICKSTART.md](docs/QUICKSTART.md)**. The whole journey, including where files go: **[docs/USER-JOURNEY.md](docs/USER-JOURNEY.md)**.

---

## 📂 What's in this repo

```text
product-harness/
├── skills/            # the ph-* skills: one folder each, with templates
├── playbooks/         # preset ways of working (solo 0→1, scaling feature) with checklists and reviewers
├── shared/            # conventions every skill follows (evidence IDs, citations, decisions)
├── examples/          # a fictional worked example, from raw notes to an approved PRD, spec and Word/Google Docs exports
├── evals/             # checks for any product folder, and behaviour tests of the skills
├── scripts/           # maintenance (sync_references.py keeps each skill self-contained)
├── docs/              # quickstart and user journey
├── learn/             # optional: how AI agents work, through product work
├── CONNECTORS.md      # which tools it can read from (Drive, analytics, trackers…)
├── ROADMAP.md         # what's coming
└── CHANGELOG.md
```

---

## 📄 License

Distributed under the Apache License 2.0. See `LICENSE` and `NOTICE` for more information.
