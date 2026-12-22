---
name: monthly-workspace-audit
description: Monthly sweep of the whole workspace. Checks every MEMORY.md against the memory system (size ceilings, 90-day rolling window, [DD-MM-YYYY] entry format, two-sentence cap, contradictions, duplicates), plus Routing Map integrity and workstation/project structure. Use when the user says "monthly audit", "monthly workspace audit", "audit the workspace", or when a monthly scheduled task fires.
---

# Monthly Workspace Audit

*Created by Leila Leung ([github.com/chilinngselect](https://github.com/chilinngselect)). MIT licensed.*

A sweep across **every** workstation and project in this workspace. For a deep-dive on a single workstation, use `workstation-audit` instead.

Report in the reply language set in root CLAUDE.md → Preferences, and keep technical terms as they are.

## Step 1: Load the rules

Read these before judging anything:

1. `CLAUDE.md` (root): the Memory System, the Governance ownership table, Proactive Fixes, and the Routing Map
2. `00_Resources/memory-system.md`: entry format, what not to propose, ceilings, 90-day window, breach fix
3. Every workstation `CLAUDE.md`, for its own ceilings or rules (for example, a line limit on a spec file).

Never read `ARCHIVE.md` for context. Only append to it when an approved archive move happens.

## Step 2: Run the mechanical checks

From the workspace root:

```bash
python3 .claude/skills/monthly-workspace-audit/scripts/memory_check.py .
```

The script reports:
- line counts against ceilings (`BREACH` / `near` / `ok`)
- entries with a missing or invalid `[DD-MM-YYYY]` tag
- entries over two sentences
- entries older than 90 days
- missing structure: routing rows, `<Name> Resources/`, project `MEMORY.md` or `Project Resources/`

Its sentence count is a heuristic, so confirm each `long` hit by reading the entry.

## Step 3: Judgment checks (read every MEMORY.md in full)

For each MEMORY.md:

1. **Old entries (> 90 days):**
   - Decide whether the entry is still current-state: an active project, contact info, a working convention, or a fact that is still true (such as tool paths).
   - If it is, it stays. If it's completed or outdated, propose moving it to ARCHIVE.md.
2. **Incident framing:** entries that describe what happened instead of stating a principle with its reason. Propose a rewrite in the format `[DD-MM-YYYY] <principle>, because <reason>.`
3. **Contradictions:** two entries that conflict, within one file or across files. Flag the conflict and propose which entry replaces the other.
4. **Duplicates (MECE):**
   - The same fact in two MEMORY files. Keep it in the more specific file and remove the other.
   - A behavioral rule sitting in MEMORY.md. It belongs in a CLAUDE.md.
   - A project entry restating its workstation's entry.
5. **Stale open questions:** Working Notes items still open. List them for the user instead of resolving them.
6. **Do NOT propose:** one-off task details that won't recur, or anything the user called a one-time exception.

Across the workspace:

7. **Routing Map:**
   - Every workstation folder has a row, and every row has a folder.
   - Each row's sentence still matches that workstation's Identity paragraph.
8. **Pointers:** every Resources / References table row points to a file that exists, and every file in a Resources folder is listed.

## Step 4: Handle breaches

The fix is always compression and archiving, never raising the ceiling.

1. Compress verbose entries to meet the 2-sentence cap.
2. Archive entries past the 90-day window that aren't current-state.
3. If the file is still over its ceiling, escalate to the user for triage. Some current-state content may need to move to a resource file.

## Step 5: Report

Use this structure:

```
## Monthly Workspace Audit: DD-MM-YYYY

### Over the ceiling (must fix)
### Suggested changes (waiting for your approval)
  Each item: file + line → problem → suggested replacement (full text)
### Open questions for you
### Already fixed (green zone)
### Summary
  | File | Lines / ceiling | Status |
```

If there are no findings, say so plainly: "Clean this month, nothing to change." Don't manufacture findings.

## Step 6: Apply

- **Green zone** (per root CLAUDE.md → Proactive Fixes): fix these during the audit and list each one under "Already fixed". That covers typos, broken markdown, dangling paths, a missing routing row, and a missing date tag on an entry whose date is obvious from context.
- **Everything else** needs the user's approval before writing: compressing or rewriting entries, archive moves, removing duplicates, and changing any CLAUDE.md rule.
- **Scheduled (unattended) runs:** apply only green-zone fixes and leave everything else in the report. Nobody is there to approve.
- **Archive moves:** append each moved entry to `ARCHIVE.md` under `## From <source file>`, newest first, with `(archived DD-MM-YYYY)` at the end, then remove it from the source.
