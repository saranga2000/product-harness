# Connectors

Product Harness skills are **tool-agnostic**. They refer to tool *categories* with a `~~category` placeholder (for example `~~product analytics`) instead of naming a product. Whatever tool you have connected in that category is used: through MCP in Claude Cowork / Claude Code / Codex / Gemini CLI, or through the host's own connectors in ChatGPT and the Gemini app.

**Nothing is required.** Every skill works with files you paste or upload. Connectors save you the copy-paste and keep evidence fresh.

| Category | Placeholder | Used for | Examples |
|---|---|---|---|
| Files | (always available) | Interview notes, CSV exports, PDFs, docs you drop into `evidence/` | local files, uploads |
| Documents & storage | `~~documents` | Reading notes and past docs; exporting to Docs/Slides; collecting review comments | Google Drive / Docs / Sheets / Slides, Microsoft 365, Notion, Confluence |
| Product analytics | `~~product analytics` | Usage, funnels, retention, feature adoption | Amplitude, Mixpanel, PostHog, Pendo, Google Analytics |
| Data warehouse | `~~data warehouse` | SQL over raw data to test hypotheses | BigQuery, Snowflake, Databricks, Postgres |
| User feedback | `~~user feedback` | Support tickets, feature requests, NPS verbatims | Zendesk, Intercom, Productboard, Canny |
| Project tracker | `~~project tracker` | Existing backlog, bugs, epics; filing issues (ph-raise-issues) and checking them (ph-verify-fixes); creating tasks at handoff | Jira, Linear, GitHub Issues, GitLab, Azure DevOps, Asana, Shortcut, custom web tools (via the browser) |
| Chat | `~~chat` | Customer and internal channel chatter | Slack, Microsoft Teams |
| Meeting transcription | `~~meeting transcription` | Interview and sales-call transcripts | Gong, Fireflies, Otter.ai, Dovetail |
| Competitive intelligence | `~~competitive intelligence` | Competitor positioning, pricing, launches | web search, Crayon, Klue, Similarweb |

## How skills use connectors

1. Check whether the category is connected.
2. If yes: pull **only what the current step needs** (a date range, a segment, a query), then save a short excerpt with its source link and retrieval date into `evidence/`, and register it in `evidence/index.md` (see [shared/conventions.md](shared/conventions.md)).
3. If no: ask the user to paste or upload it, or record the gap as a validation task.

Never pull personal data (names, emails, phone numbers) into evidence unless the user needs it; summarise by segment instead.

---
*The `~~category` placeholder convention is adapted from Anthropic's [knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) (Apache License 2.0). See [NOTICE](NOTICE).*
