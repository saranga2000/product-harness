---
product: <name>
stage: setup
version: 1
updated: <YYYY-MM-DD>
---

# <Product name>

<One sentence: what it does and for whom.>

## Profile
| Setting | Value | Source |
|---|---|---|
| New or existing | <idea only / built, not released / live with users> | <user / inferred> |
| Who it's for | <external customers / internal tool / platform> | |
| Organisation | <solo / startup / enterprise> | |
| Decides what gets built | <name or role> | |

## Where things live
| Kind | Location | Access |
|---|---|---|
| Code | <path or repo URL, branch> | ✅ / ⚠️ <how to fix> / ❌ |
| Documents | <Drive folder name or link / local folder / product/sources/> | |
| Screens | <product/sources/screens/, design link, live or staging URL> | |
| Analytics / dashboards | <tool, connected or not> | |
| Feedback (tickets, chat, reviews) | <tool, connected or not> | |

## Issue tracker
| Setting | Value |
|---|---|
| Tool | <GitHub Issues / Jira / Linear / Azure DevOps / custom web tool / none: product/issues.md> |
| Where | <repo, project key, team or board; issue type> |
| Reached by | <connector / gh, glab, az, jira CLI / browser / user pastes> · <✅ / ⚠️ / ❌> |
| Visible to | <public / private> |
| Filing | <ask each time / file without asking> |

**Fields** (structure copied from an example ticket, not its content):
| Field | Required | Allowed values / format |
|---|---|---|
| Title | yes | <style, e.g. "Area: problem"> |
| Description | yes | <section layout> |
| <Priority> | | <scale> |
| <Labels / components> | | <values; always add `product-harness`> |

## House rules
- **Never copy:** <e.g. children's names and work, customer names, secrets>; people are summarised by role
- **`product/` in git:** <committed / in .gitignore>
- **Builds with:** <you or team> using <Claude Code / Codex / GitHub Copilot / Cursor / Gemini CLI / other>
- **Shares documents as:** <Google Docs / Word and PowerPoint / markdown>

## Initiatives
| Initiative | Started | Stage | Status |
|---|---|---|---|

## Next step
<ph-baseline-product (existing product) or ph-start-initiative "<idea>" (new)>
