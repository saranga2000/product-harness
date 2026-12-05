# Changelog

## 0.3.1 (unreleased)
- `ph-verify-fixes`: checks first whether the builder has done anything yet; new verdicts "in progress" and "waiting on a decision"; asks the owner for pending decisions; never runs the product's own scripts or opens secrets files
- `ph-setup-product`: asks where issues go (tracker, project, fields from an example ticket, public or private)
- README: plain "Who this is for"; the course plan moved to `learn/`

## 0.3.0
- New: `ph-write-prd` (lean PRD for solo builders, full PRD for teams; every requirement traced; metrics with baselines and counter-metrics; revision mode after review)
- New: `ph-review-prd` (evidence check first, define checklist, critique personas incl. privacy/legal when needed, optional rubric, Proceed / Revise / Kill / Park)
- New: `ph-raise-issues` and `ph-verify-fixes`: the Product Harness writes problems up as issues for the builder and later checks they're fixed. It never edits the product's code itself (conventions §9); `ph-help` act-now items now become issues
- Example (data-export): validation results scored (`03-validation/results.md`), Validate → Proceed decision; corrected large-export success baseline (51%, not 32%)

## 0.2.0 (unreleased)
- **All skills renamed to say what they do** (e.g. `ph-start` → `ph-start-initiative`, `ph-discover` → `ph-discover-problems`, `ph-hypothesize` → `ph-generate-hypotheses`, `ph-validate` → `ph-validate-hypotheses`, `ph-setup` → `ph-setup-product`, `ph-baseline` → `ph-baseline-product`). Existing `product/` folders keep working
- New: `ph-help`, an interactive guide that shows where things stand, asks what's on your mind and recommends the next step
- New: `ph-upgrade-product-harness` updates the harness and brings in new skills
- New: `ph-setup-product` for product set-up in chat; `ph-baseline-product` to understand an existing product
- `ph-help`: a "POC → production v1" path, with a production-readiness checklist in the playbook catalog
- `ph-generate-hypotheses`: backfill mode for products built before their bets were tested
- Docs: quickstart, visual user journey

## 0.1.0
- `ph-start-initiative`, `ph-discover-problems`, `ph-generate-hypotheses`, `ph-validate-hypotheses`; playbooks solo-0to1 and scaling-feature; data-export example
