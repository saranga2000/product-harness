---
name: ph-verify-fixes
description: Check that issues raised by the Product Harness are really fixed, after the builder or coding agent says they're done. Re-runs each issue's "fixed when" checks against the code, docs, tests and screens, marks each issue verified, not fixed, or can't check (needs a person), and updates the issue and the tracker with the evidence. Never fixes anything itself. Use when someone says "verify the fixes", "check the issues are resolved", "the developer says it's done", "did they fix it", or after a coding session that worked on ph-raise-issues issues.
argument-hint: "[issue IDs, or 'all open']"
---

# ph-verify-fixes: Check it's really fixed

"Done" means the issue's **fixed when** checks pass, not that someone closed the ticket. This skill reads and runs checks; it never edits the product's code, settings or data.

Read first: [shared conventions](../../shared/conventions.md). Then `product/product.md` (where code lives, house rules) and `product/issues.md`.

## Workflow

### 1. Pick the issues
The IDs the user names, or every issue that is `open` or marked done in the tracker. If the tracker is connected, read each issue's current state and comments: the builder may have explained what they changed, or argued the issue is wrong.

### 2. Run each check
For every **fixed when** item:
- **Can check directly**: read the code or docs at the current commit, run the named command or test (read-only commands only: tests, linters, `git ls-files`, `grep`, the product's own eval scripts if the user agrees to the cost), look at the screen if the host can open it. Record the commit and what you saw.
- **Can't check without a person** (e.g. "the photos are really deleted on the laptop", "the auditor accepts it"): say exactly what the user should look at, and ask them.
- Don't trust a description of the fix: check the result. Don't widen the check either: judge only against the "fixed when" written when the issue was raised. If you think the check was wrong, say so separately and offer to raise a new issue.

### 3. Verdict per issue
- ✅ **Verified**: every check passed. Note the evidence (commit, test output, file and line).
- ❌ **Not fixed**: at least one check failed. Say which and what you saw.
- ⚪ **Can't check**: needs a person or access the host lacks. Say what's needed.
- Also flag **side effects** you noticed while checking (a doc now disagrees with code, a test was deleted or skipped instead of fixed). Raise them as new issues with ph-raise-issues if the user agrees.

### 4. Record
- Append to each issue's **Verification log** in `product/issues.md`; set status to `verified` or leave `open`.
- If a tracker is connected: comment with the evidence. Close the issue only if it's verified **and** the user agrees; reopen it if it was closed but isn't fixed.
- If an issue came from `baseline.md`, note in `product/changelog.md` that the baseline is now out of date for that row (refresh with ph-baseline-product). If it came from an initiative, add a line to that initiative's `changelog.md`.

### 5. Hand off
Chat summary: a table of issue → verdict → evidence; what the user must check by hand; what goes back to the builder.

## Rules
- Never edit the product's code, settings, data or docs, and never mark a check passed that you didn't run or see.
- The "fixed when" checks are frozen once the issue is raised, like success criteria in validation.
- Report "not fixed" plainly; it's useful, not a criticism of the builder.
