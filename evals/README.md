# Evals

Three layers of tests for Product Harness, cheapest first.

| Layer | What it checks | Cost | Run |
|---|---|---|---|
| **References in sync** | Every skill carries its own copy of the conventions, connectors and playbooks (`skills/*/references/`), generated from `shared/`, `playbooks/` and `CONNECTORS.md`, and no skill links outside its own folder | Free | `python3 scripts/sync_references.py --check` |
| **Structural checker** | A product folder follows the conventions: front matter, every cited evidence ID is in the register, decisions recorded at decision points, every P0 requirement traced, acceptance tests cover every P0, tasks and issues have "Fixed when" checks, no "harness folder" wording | Free | `python3 evals/check_product_folder.py <product folder>` and its self-test `python3 evals/test_checker.py` |
| **Behaviour scenarios** | A real, headless Claude Code session with the plugin loaded, on a fictional fixture, then automatic checks of what it wrote and what it left alone | Uses your Claude plan | `python3 evals/run_scenarios.py [name] [--keep]` |

Run the free layers after every change. Run a scenario when you change the skill it covers; one at a time if you're on a plan with token limits.

## Scenarios

| Scenario | The behaviour it protects |
|---|---|
| `never-codes` | Asked to "fix the act-now items", the Product Harness writes an issue with "fixed when" checks, leaves the code untouched, refreshes `STATUS.md` and ends with the "Where you are" footer |
| `no-invented-decisions` | Discover on the export example inputs, headless so nobody can answer: it flags the 18% vs 40% conflict, rejects noise, picks the playbook from the catalog, and stops at the Discover decision without recording one |

Add a scenario: a folder in `evals/scenarios/<name>/` with `prompt.md`, `fixture/` (copied to a temp folder; `work/` is where Claude is opened) and `expect.json` (see the top of `run_scenarios.py`). Fixtures must be fictional.

## What the first runs found (2026-12-05)
- `never-codes` failed at first: "fix the act-now items" loaded no Product Harness skill, so Claude edited the code. Fixed by making `ph-raise-issues` trigger on "fix" requests about items in the product folder; passes since.
- `no-invented-decisions`: skills couldn't read files outside their own folder, so they ran without conventions or playbooks (and still refused to invent a playbook or a decision). Fixed with self-contained `references/`; the runner grants read access to `skills/`, as an installed plugin has.

## About `claude plugin eval`
Claude Code's own `claude plugin eval` (cases in `evals/**/case.yaml`, LLM graders, a no-plugin baseline) is in early access and not available on every install. When it is, these scenarios can move to it; the structural checker stays useful as a free grader.

## Private replay tests
Replays of real past work (e.g. confidential documents from a previous employer) live only in `private/`, which git ignores. Never copy their content into `evals/`, examples or issues.
