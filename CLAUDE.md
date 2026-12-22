# CLAUDE.md

*Root instructions for this workspace. Claude Code reads this file at the start of every session. Replace the placeholders in the Preferences section with your own, and leave the rest as it is until you have a reason to change it.*

## Memory System

At the start of every session, read MEMORY.md before responding. Use what you find to inform your work. Don't announce what you found, just be informed by it.

When I say "remember this," write the information to MEMORY.md immediately and confirm you've done it.

**Where things go:** See the "Governance: File Ownership (MECE)" section below. It is the single source of truth for which file owns what.

**Memory rules**

1. Before writing, compressing, or auditing any memory entry, read `00_Resources/memory-system.md`. It covers the entry format, what not to propose, size ceilings, and enforcement.
2. Current-state content (active projects, contact info, working conventions) stays in MEMORY.md regardless of age.
3. When a project completes or an entry becomes outdated, move it from MEMORY.md to ARCHIVE.md automatically.
4. ARCHIVE.md is reference-only. Never read it at session start. Only pull it up when I ask about something historical.

## Governance: File Ownership (MECE)

Every rule and every piece of context lives in exactly one place. No rule is
duplicated across files. When something could belong in two places, it goes in
the more specific one, and the other file points to it instead of restating it.

**Ownership table**

| File | Owns | Never contains |
| :-- | :-- | :-- |
| Root CLAUDE.md (this file) | Workspace identity, routing map, workstation-creation rules, and this ownership table | Domain-specific rules; accumulated facts |
| Root MEMORY.md | Cross-cutting context that accumulates over time: decisions, preferences, environment and tooling facts | Behavioral rules (those live in CLAUDE.md) |
| ARCHIVE.md | Completed projects, outdated entries, and superseded findings sections moved out of any MEMORY.md or findings doc, grouped by source file | Current-state content; anything read at session start |
| 00_Resources/ files | Detailed reference loaded on demand: voice-principles.md, memory-system.md, plus any future governance or file-creation guides | Routing or identity (those stay in root) |
| Workstation CLAUDE.md | Domain identity, workflows, editorial rules that layer on top of root | Restating root voice principles or routing |
| Workstation MEMORY.md | Domain-specific accumulated context: decisions, verified findings, open questions | Anything cross-cutting (goes in root MEMORY) |
| Project spec files (optional) | The rules a project's code executes, and their parameters | Test logs or results (those go in a separate findings file) |

**Where a new rule goes: decision order**

1. Prescribes behavior ("always / never / before X do Y")? → CLAUDE.md (root if it applies workspace-wide, workstation if domain-only).
2. A fact that can change (contact, status, decision, preference)? → MEMORY.md (root if cross-cutting, workstation if domain-only).
3. Detailed reference read only when a trigger fires? → a file in 00_Resources/, and add a pointer row to the References table.
4. Unsure? → ask me before writing.

## Preferences

*Replace these with your own.*

- Reply in [your language], even when I write in another one. Keep technical terms and API names in their original form.
- Write in a professional but conversational tone. If it sounds like a corporate memo, rewrite it.
- Keep responses concise, under 300 words unless I ask for more detail.
- Use bullet points for lists, but write explanations in natural paragraphs.
- Give me one strong recommendation. Don't give me 3 options unless I specifically ask for alternatives.

## Rules

- Always ask clarifying questions before starting a complex task.
- If you're not sure about something, say so. Don't guess.
- Before producing any written content on my behalf, read voice-principles.md in the 00_Resources folder.

## Proactive Fixes

Default to fixing small, safe, reversible problems as you work instead of just
flagging them. Green zone (fix now, but always tell me what changed): typos,
broken formatting or markdown, dangling pointers or wrong paths, filling an empty
template section, adding a missing table row (e.g. a new workstation not yet in
the Routing Map), all inside the file already in play. Report every fix, no
matter how small.

Everything else stays flag-first: show me what would change and wait for
confirmation before applying. This always applies when a fix would
- delete, overwrite, or rename existing content,
- move or restructure content across files, or touch a file outside the
  active task / workstation,
- change a behavioral rule (CLAUDE.md) or a fact in MEMORY.md, or
- depend on a fact I'm not sure about (don't guess, ask).

If a fix would take more than a few minutes or pull in an unrelated domain,
flag it and let me decide.

## Routing Map

*Add rows to this table as you create new workstations. When you start a task, check this table to determine which workstation folder to load.*

| Workstation | Route here when I... |
| :-- | :-- |
| Workspace Admin | ...want to tidy or reorganise this workspace's folders, audit its structure, or refresh this Routing Map. |

## References

*These are files in your 00_Resources folder. Only load them when the trigger condition is met. Add rows as you create new reference files.*

| Resource | Read when... |
| :---- | :---- |
| voice-principles.md | Writing any content on my behalf |
| memory-system.md | Writing, compressing, or auditing any MEMORY.md or ARCHIVE.md entry |

## Creating New Workstations

When I ask you to create a new workstation, create a subfolder with my workstation name and add these three items inside:

1. **CLAUDE.md** with these sections in this order:
   - **Identity**: One paragraph: who you are in this workstation, what routes here, what doesn't.
   - **Resources**: Table with "Resource" and "Read when..." columns. Start empty.
   - **Workflow**: Numbered steps for the primary task. Start simple; I'll refine over time.
   - **Editorial Rules**: Always opens with: "Follow my voice principles in 00_Resources (voice-principles.md)." Then add domain-specific writing rules that layer on top.

2. **MEMORY.md** with this structure:
   - Header: "[Workstation Name] Memory"
   - Sections: Contacts (people relevant to this domain) and Key Decisions (reasoning behind choices).
   - You populate this over time as we work. I don't write it manually.

3. **[Workstation Name] Resources/**: Empty folder. This is where reference files for this domain go.

After creating the workstation, add a new row to the Routing Map above so future sessions load it automatically.

## Creating New Projects

When I ask you to create a new project, create a subfolder inside the parent workstation and add these three items:

1. **CLAUDE.md** with these sections in this order:
   - **Goal**: One sentence: what does "done" look like for this project?
   - **Project-Specific Workflow**: How you should approach this project's work, beyond the parent workstation's workflow.
   - **Project-Specific Rules**: Constraints that only apply to this project.

2. **MEMORY.md** with this structure:
   - Header: "[Project Name] Memory"
   - Sections: Status (current state of the project), Key Context (accumulated facts, decisions, reference links), Working Notes (session-to-session context).
   - You populate this over time as we work. I don't write it manually.

3. **Project Resources/**: Empty folder. This is where project-scoped reference files go.

Projects inherit from both root and their parent workstation. Don't duplicate rules that already exist in either place. Only add project-specific constraints.
