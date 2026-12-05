---
name: ph-upgrade-product-harness
description: Update Product Harness itself to the latest version, which also brings in any new ph-* skills, and fix common install problems (installed for one project only, skills not showing up). Use when someone says "update product harness", "upgrade the harness", "get the new skills", "a ph- command isn't available", "the skill wasn't available in this session", or ph-help reports a newer version.
argument-hint: ""
---

# ph-upgrade-product-harness: Update the harness

Updating the plugin updates **every** ph-* skill and adds new ones; there is nothing to install skill by skill. Your `product/` folders are never touched.

## Workflow

### 1. See what's installed
In Claude Code, run (with the user's OK) `claude plugin list` and find `product-harness@product-harness`: its version, and its **scope**:
- `user`: available in every folder (recommended)
- `project` / `local`: only in one folder. If that's not the folder the user is working in now, this is why skills "weren't available"

### 2. Update
Run, one at a time, and show the output:
```
claude plugin marketplace update product-harness
claude plugin update product-harness@product-harness --scope <scope from step 1>
```
If it was installed for one project only and the user works in other folders too, offer to install it for the user instead:
```
claude plugin install product-harness@product-harness --scope user
```
(They can remove the project-only install later with `/plugin`.)

If installed from a **local copy** of the harness, run `git pull` in that copy first, then the two update commands.

### 3. Restart
Tell the user plainly: **restart Claude Code (or open a new session) for the update to load.** Skills from the new version aren't available in the current session.

### 4. Tell them what's new
Read the harness `CHANGELOG.md` (or the list of skills in the installed plugin) and list new or changed skills in one line each. Suggest `ph-help` after the restart.

## Other AI tools
Outside Claude Code there's no plugin manager: tell the user to download the latest release (or `git pull` their copy) and re-copy the skills folder into their tool's skills location, as described in the harness's [QUICKSTART](https://github.com/saranga2000/product-harness/blob/main/docs/QUICKSTART.md).

## Rules
- Ask before running commands; show what each one does in plain words.
- Never edit or delete anything in `product/`.
