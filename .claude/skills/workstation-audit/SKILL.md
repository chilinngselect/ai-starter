---
name: workstation-audit
description: Deep-dive audit of ONE workstation in this workspace and its projects. Checks the workstation's and each project's MEMORY.md against the memory system (200-line ceiling, 90-day window, [DD-MM-YYYY] format, two-sentence cap, contradictions), CLAUDE.md structure against the workstation/project templates, inheritance duplicates, Resources tables, the Routing Map row, and any ceilings the workstation's own CLAUDE.md defines. Use when the user says "audit <workstation>", "workstation audit", "deep-dive <workstation>", or "check the <workstation> files".
---

# Workstation Audit

*Created by Leila Leung ([github.com/chilinngselect](https://github.com/chilinngselect)). MIT licensed.*

A deep-dive on **one** workstation and every project inside it. For the whole workspace, use `monthly-workspace-audit`.

Report in the reply language set in root CLAUDE.md → Preferences, and keep technical terms as they are.

## Step 0: Pick the target

Take the workstation name from the user's request and match it to a row in the root CLAUDE.md Routing Map. If no name was given or it doesn't match a row, list the rows and ask which one. Don't guess.

## Step 1: Load the rules and the target

1. `CLAUDE.md` (root): Memory System, Governance ownership table, Proactive Fixes, Routing Map, and the "Creating New Workstations" / "Creating New Projects" templates
2. `00_Resources/memory-system.md`
3. `<Workstation>/CLAUDE.md` and `<Workstation>/MEMORY.md`
4. Each project inside it: `CLAUDE.md` and `MEMORY.md`
5. The list of files in `<Workstation> Resources/` and each `Project Resources/`

Never read `ARCHIVE.md` for context.

## Step 2: Run the mechanical checks

From the workspace root:

```bash
python3 .claude/skills/monthly-workspace-audit/scripts/memory_check.py . --only "<Workstation>"
```

It gives line counts against ceilings, date-format problems, entries over two sentences, entries older than 90 days, and missing structure. Confirm each `long` hit by reading the entry.

## Step 3: MEMORY.md checks (workstation + every project)

1. **Ceiling:** 200 lines each. A breach must be fixed.
2. **Old entries (> 90 days):** keep current-state content (active status, contacts, conventions, facts still true). Propose archiving what's completed or outdated.
3. **Entry format:** `[DD-MM-YYYY]`, one to two sentences, principle with reasoning. Propose exact rewrites for incident-style entries.
4. **Contradictions:** within a file, between the workstation and its projects, or against the workstation CLAUDE.md. Flag them and propose which entry replaces which.
5. **Wrong home:**
   - A behavioral rule in MEMORY.md belongs in a CLAUDE.md.
   - A cross-cutting fact belongs in root MEMORY.md.
   - A project-only fact sitting in workstation MEMORY.md belongs in the project.
6. **Open questions** in Working Notes: list them for the user.
7. **Do NOT propose:** one-off task details, or anything the user called a one-time exception.

## Step 4: CLAUDE.md checks

1. **Template structure:**
   - Workstation CLAUDE.md: Identity → Resources → Workflow → Editorial Rules, and Editorial Rules opens with the voice-principles line.
   - Workstation MEMORY.md: Contacts, Key Decisions.
   - Project CLAUDE.md: Goal → Project-Specific Workflow → Project-Specific Rules.
   - Project MEMORY.md: Status, Key Context, Working Notes.
2. **Inheritance duplicates:** a project rule that restates a workstation or root rule, or a workstation rule that restates root. Propose deleting the copy and keeping it in the most specific correct place.
3. **Resources tables:** every row points to a file that exists, and every file in a Resources folder has a row.
4. **Routing Map:** the root row's sentence still matches the workstation's Identity paragraph.
5. **Workstation-defined checks:** apply any ceiling or audit rule the workstation's own CLAUDE.md sets.
6. **Drift:** file names, paths, and commands mentioned in CLAUDE.md still exist.

## Step 5: Handle breaches

Compress to the 2-sentence cap, then archive entries past the 90-day window. If it's still over the ceiling, escalate to the user for triage. Never raise a ceiling.

## Step 6: Report

```
## Workstation Audit: <Workstation>, DD-MM-YYYY

### Over the ceiling (must fix)
### Suggested changes (waiting for your approval)
  Each item: file + line → problem → suggested replacement (full text)
### Open questions for you
### Already fixed (green zone)
### Summary
  | File | Lines / ceiling | Status |
```

If there are no findings: "<Workstation> is clean, nothing to change." Don't manufacture findings.

## Step 7: Apply

- **Green zone** (root CLAUDE.md → Proactive Fixes): fix these during the audit and list each one under "Already fixed".
- **Everything else** needs the user's approval before writing: rewrites, compression, archive moves, relocating entries, and rule changes.
- **Archive moves:** append to `ARCHIVE.md` under `## From <source file>`, newest first, with `(archived DD-MM-YYYY)`, then remove the entry from the source.
