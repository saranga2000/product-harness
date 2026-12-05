# Learn: how AI agents work, through product work

This folder is the **optional learning track** of Product Harness. The tool itself (the `ph-*` skills) doesn't need any of it.

Product Harness began as a course: teach the building blocks of AI agents through the everyday problems of product managers, one module per building block. The tool came first in the end, but the idea is still useful for anyone who wants to understand what the skills do under the hood.

**Status:** only Module 00 exists. The other modules are a plan, not yet written.

| Module | Product problem | What it teaches about AI agents | Code |
| :--- | :--- | :--- | :--- |
| **00: Baseline** | Sorting through customer calls, noisy chat channels and support tickets | System prompts, roles, rejecting noise | [`01_raw_draft_agent.py`](module-00-baseline/01_raw_draft_agent.py): turns messy interview notes into a one-page PRD ([how to run it](module-00-baseline/README.md)) |
| 01: Grounding | Checking customer complaints against real metrics and competitors | Tools, function calling, retrieval (RAG) | planned |
| 02: Collaboration | Getting feedback from design, data and go-to-market | Several specialist agents working on one task | planned |
| 03: Governance | Getting a proposal approved by leadership | Review loops: critique, revise, repeat | planned |
| 04: Orchestration | Tracking milestones, launch gates and rollbacks | Agent state and memory across steps | planned |
| 05: Handoff | Turning an approved PRD into a spec and tests for a coding agent | Structured output, acceptance criteria | planned |
| 06: Quality | Keeping documents good across a whole team | Validation and evals (LLM-as-a-judge) | planned |

Each of these ideas now shows up in a Product Harness skill: grounding in `ph-validate-hypotheses`, specialist reviewers and review loops in `ph-review-prd`, state in the product folder, handoff in `ph-handoff-to-developers`.
