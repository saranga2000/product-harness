---
name: ph-export-documents
description: Export Product Harness documents (insights, hypotheses, validation results, PRD, reviews, spec, baseline) to Word (.docx) or Google Docs, ready to share with people who won't read markdown. Keeps evidence citations, adds a sources appendix, moves working notes (revision notes, checklists, traceability) to an appendix for outside readers, and records every export so it can be refreshed when the document changes. Use when someone says "export", "send this to my boss", "make a Word doc", "put the PRD in Google Docs", "share this with the team", or needs a file to attach.
argument-hint: "<initiative slug> [document: prd | insights | hypotheses | results | review | spec | baseline | all] [word | google-docs]"
---

# ph-export-documents: Get documents out of the product folder

Turn the markdown in the product folder into files other people open every day. **The markdown stays the source of truth**; exports are copies, refreshed when the source changes.

Read first: [shared conventions](references/conventions.md). Then `product/product.md` (house rules, **Shares documents as**, documents location) and the initiative's `evidence/index.md`.

## Workflow

### 1. What, for whom, where
Work out (ask only what isn't clear from the request and `product.md`, in one message):
- **Which documents:** default is the latest stage document (usually `05-prd.md`). `all` = every stage document of the initiative that exists.
- **For whom:** **outside the team** (default: leadership, other teams, customers' reviewers) → reader copy; **the team** → full copy as written.
- **Format:** from `product.md` "Shares documents as"; otherwise ask: Word (`.docx`) or Google Docs. Markdown-only users don't need this skill; say so.
- PowerPoint and Google Slides come with `ph-make-leadership-deck` (v1.1); say so if asked.

### 2. Check before exporting
- **Status:** if the document is `draft` or its review isn't done, say so; export anyway only if the user wants (the file name gets `-DRAFT`).
- **Stale:** if the document is stale against its inputs (conventions §6), say so first.
- **House rules:** exports leave the product folder, so check them against "Never copy" in `product.md`. Documents cite evidence by ID and describe people by role; never add raw evidence (interview notes, tickets, screenshots) to an export. If anything in the document looks like personal data, children's data or a secret, stop and ask.

### 3. Sources and links
- Every export gets a **Sources** table: for each evidence ID the document cites, its row from `evidence/index.md` (what it is, date, who / segment, reliability). Never the raw evidence. The converter builds it with `--sources`.
- Relative links to other product-folder files stay as text: readers of the export can't open them.

### 4. Convert
- **Word:** run the converter that ships with this skill (standard Python 3, nothing to install):
  `python3 <this skill's folder>/scripts/md_to_docx.py <document>.md exports/<document>-v<version>.docx --sources evidence/index.md --reader --title "<document title>"` (drop `--reader` for a team copy; add `-DRAFT` to the name for drafts).
  If the host can't run Python, write the document plus its Sources table to `exports/<document>-v<version>.md` and say it can be opened in Word or pasted into Google Docs as-is.
- **Google Docs:** through the host's `~~documents` connector, into the documents folder from `product.md` (ask which folder if none is set). Creating a file in someone's Drive is visible to others who share that folder: **say where it will go and ask once** before creating it. Make HTML with the same converter (`--html` instead of a `.docx`, same `--sources`, `--reader` and `--title`), then create the file with the connector's create/upload call, content type `text/html`, letting Drive convert it to a Google Doc: headings, lists, tables and bold come through natively. Read the new doc back to check. (Drive's text read can drop spaces between two `$` signs, treating them as a formula; that's the read, not the doc.) Never change sharing settings; tell the user to share it themselves.
- Check the result: open the file (or its text) and confirm the headings and tables came through. Report anything that didn't.

### 5. Record
Append to `exports/index.md` (create it with a header row if missing):

| File or link | Source document | Version | Copy | Exported | Where |
|---|---|---|---|---|---|

And a line in the initiative's `changelog.md`. When a source document's `version` moves past its last export, the export is **stale**: `ph-help` and this skill say so, and re-exporting writes a new file (old exports are kept).

### 6. Hand off
Chat summary: what was exported, where, reader or team copy, anything that didn't convert well. Remind the user that edits made in Word or Google Docs don't flow back: change the markdown (or, from v1.1, use `ph-apply-doc-comments` to pull comments back) and re-export.

## Rules
- **Finish with where you are** (conventions §11): refresh `product/STATUS.md` (rebuilt from the files and any builder traces, plus one new log line for this run) and end your reply with its four-line footer.
- The markdown is the source of truth. Never edit a stage document to make an export look better; fix the source, bump its version, re-export.
- Exports carry citations and a sources appendix, never raw evidence.
- Ask once before putting anything in a shared location; never change who can see it.
