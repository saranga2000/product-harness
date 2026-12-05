# Product Harness (`product-harness`) 🧭⚡

> **The product management equivalent of a coding harness — turning raw customer and market signals into validated strategy, executive alignment, and developer-ready specs.**

[![License: Apache 2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-d97757.svg)](docs/QUICKSTART.md)
[![ChatGPT and Gemini: coming](https://img.shields.io/badge/ChatGPT%20%7C%20Gemini-coming%20in%20v1.1-lightgrey.svg)](ROADMAP.md)

**New here?** Start with the [quickstart](docs/QUICKSTART.md), or see the [user journey](docs/USER-JOURNEY.md): what you type, what you get, and where the files go.

---

## 💡 Philosophy & Context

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

Traditional AI Agent tutorials teach agent architecture through dry, academic developer abstractions: vector store embeddings, abstract graph nodes, AST parsing, and synthetic math benchmarks.

**Product Harness flips this paradigm.** We teach **AI Agents 101 from First Principles**, using the natural journey of **Product Managers and Product Builders** as the curriculum backbone. Each AI agent primitive is introduced as a direct, intuitive solution to a high-stakes PM bottleneck.

---

## 🗺️ Curriculum: The 7-Layer Agent Stack

| Module | PM Real-World Workflow | Target Audience Value | Core AI Agent Primitive | Code Deliverable |
| :--- | :--- | :--- | :--- | :--- |
| **Module 00: Baseline** | **Raw Signal Synthesis**<br>Sorting through customer discovery calls, noisy Slack channels, and angry support tickets. | Stop wasting 10+ hours manually aggregating feedback; eliminate feature-request bias. | **System Prompting & Role Constraints**<br>Context window management, persona injection, noise rejection heuristics. | [`01_raw_draft_agent.py`](learn/module-00-baseline/01_raw_draft_agent.py)<br>Turns messy interview logs into a structured 1-page PRD. |
| **Module 01: Grounding** | **Grounded Insights**<br>Validating customer complaints against live analytics metrics and competitor offerings. | Ground hypotheses in hard data; eliminate hallucinations and unverified claims. | **Tools, Function Calling & RAG**<br>External API connectors, SQL query tools, web search retrieval. | `02_grounded_researcher.py`<br>Agent querying database metrics & competitor docs to validate problem severity. |
| **Module 02: Collaboration** | **Specialist Inputs**<br>Getting structured feedback from UX Design, Data Engineering, and Go-To-Market leads. | Replicate a 4-person cross-functional PM review panel asynchronously in seconds. | **Multi-Agent Sub-Tasking & Swarms**<br>Specialized subagent personas, communication protocols, role boundaries. | `03_cross_functional_panel.py`<br>Specialized UX, Tech, and Business agents red-teaming the PRD. |
| **Module 03: Governance** | **Executive Greenlight**<br>Presenting to the VP of Product and CPO for budget approval and strategic alignment. | Prepare bulletproof proposals; catch blind spots before executive reviews. | **Evaluator-Optimizer Review Loops**<br>Self-reflection loops, critique scoring rubrics, iterative revision cycles. | `04_executive_review_loop.py`<br>CPO Gatekeeper agent demanding revisions until rubric threshold is met. |
| **Module 04: Orchestration** | **Execution Roadmap**<br>Managing dependencies, milestones, launch gates, and rollback criteria. | Dynamic project tracking that self-adjusts when blockers arise. | **Agent State & Event Loops**<br>State machines, memory persistence, checkpoint transitions. | `05_stateful_roadmap_engine.py`<br>Stateful event engine tracking milestone progress and gate approvals. |
| **Module 05: Handoff** | **Developer Handoff**<br>Translating the approved PRD into Cursor / Claude Code developer specs and test suites. | Bridge the PM-to-Engineering gap with machine-readable, testable specs. | **Spec-to-Code Translation & Schema Generation**<br>Structured JSON/YAML generation, acceptance criteria synthesis. | `06_dev_handoff_generator.py`<br>Produces `SPEC.md`, JSON schemas, and automated Gherkin test scenarios. |
| **Module 06: Quality** | **Enterprise Hardening**<br>Standardizing PRD quality benchmarks across an entire enterprise PM organization. | Automated quality scoring and PRD linting against organizational guidelines. | **Custom Schemas, Rule Tuning & Evals**<br>Pydantic validation, LLM-as-a-judge evaluation benchmarks. | `07_enterprise_prd_linter.py`<br>Automated quality harness scoring PRDs on clarity, feasibility, and impact. |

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
```

Full steps, local installs and troubleshooting: **[docs/QUICKSTART.md](docs/QUICKSTART.md)**. The whole journey, including where files go: **[docs/USER-JOURNEY.md](docs/USER-JOURNEY.md)**. The original Python baseline script now lives in [learn/module-00-baseline/](learn/module-00-baseline/README.md).

---

## 📂 Repository Structure

```text
product-harness/
├── README.md                      # Core documentation & curriculum map
├── requirements.txt               # Dependencies (google-genai, pydantic, python-dotenv)
├── .env.example                   # Environment template for API keys
├── .gitignore                     # Standard git exclusions
└── modules/
    ├── module-00-baseline/        # Module 0: System Prompting & Role Constraints
    │   ├── sample_notes.txt       # Raw, noisy customer discovery interview notes
    │   ├── 01_raw_draft_agent.py  # First-principles signal synthesis agent
    │   └── draft_prd.md           # Output generated by the agent
    ├── module-01-grounding/       # Module 1: Tools, SQL & RAG (Coming next)
    ├── module-02-collaboration/   # Module 2: Multi-Agent Sub-Tasking (Coming soon)
    ├── module-03-governance/      # Module 3: Evaluator-Optimizer Review Loops
    ├── module-04-orchestration/   # Module 4: Agent State & Event Loops
    ├── module-05-handoff/         # Module 5: Spec-to-Code Translation for Claude/Cursor
    └── module-06-quality/         # Module 6: Enterprise PRD Linter & Evals
```

---

## 🎯 Who Is This For?

- **Product Managers & Builders**: Learn how to build and orchestrate AI agent workflows that automate repetitive discovery, research, review, and spec-writing tasks.
- **AI Engineers & Architects**: Understand the product-side lifecycle to build better developer tooling, agents, and autonomous workflows.
- **Technical Founders & Leaders**: Establish an end-to-end autonomous pipeline from customer discovery to shipping code.

---

## 📄 License

Distributed under the Apache License 2.0. See `LICENSE` and `NOTICE` for more information.
