# Cowork Template

Leila Leung's folder structure and rule set that turns Claude Code into a long-term work partner, not a chat that forgets everything between sessions.

Most AI setups break the same way. Rules get copied into five files and start to disagree. Memory grows until it slows every session down. Nobody knows which file is the real one. This template fixes that with one idea: **every rule and every fact lives in exactly one place.**

## What's inside

```
.
├── CLAUDE.md                  # Root rules: memory, file ownership, routing, how to create workstations
├── MEMORY.md                  # Cross-cutting facts that build up over time (150-line ceiling)
├── ARCHIVE.md                 # Finished or outdated entries, never loaded at session start
├── 00_Resources/
│   ├── memory-system.md       # Entry format, size ceilings, 90-day window
│   └── voice-principles.md    # How you write, so Claude can write like you
├── Workspace Admin/           # Example workstation: keeps the workspace tidy
│   ├── CLAUDE.md
│   ├── MEMORY.md
│   └── Workspace Admin Resources/
└── .claude/skills/
    ├── monthly-workspace-audit/   # Sweeps every MEMORY.md and the Routing Map
    │   └── scripts/memory_check.py
    └── workstation-audit/         # Deep-dive on one workstation
```

## How it works

- **Workstations.** Each area of your work (sales, hiring, content, finance) gets its own folder with a CLAUDE.md for its rules and a MEMORY.md for what it has learned. Projects sit inside workstations and inherit their rules.
- **Routing.** The root CLAUDE.md has a Routing Map. Claude checks it at the start of a task and loads only the workstation that fits, so it isn't reading everything every time.
- **Rules vs facts.** Behavior ("always / never / before X do Y") goes in CLAUDE.md. Facts that can change (decisions, contacts, preferences) go in MEMORY.md. The ownership table in root CLAUDE.md says which file owns what.
- **Memory that stays small.** Entries are dated, one to two sentences, and written as a principle with its reason. Root memory has a 150-line ceiling, workstations 200. Old entries move to ARCHIVE.md instead of piling up.
- **Safe by default.** Claude fixes small things (typos, broken links, a missing table row) and tells you. Anything that deletes, moves, or changes a rule waits for your OK.
- **Audits.** `monthly-workspace-audit` and `workstation-audit` check every memory file against the rules. `memory_check.py` does the counting (line ceilings, date format, entry length, age, missing folders) so Claude can spend its attention on judgment calls like contradictions and duplicates.

## Quick start

1. Copy this folder and rename it to whatever you like.
2. Open `CLAUDE.md` and fill in the **Preferences** section (reply language, tone, length).
3. Fill in `00_Resources/voice-principles.md`, or paste a few samples of your writing and ask Claude to fill it in.
4. Open Claude Code in the folder.
5. Ask Claude to create your first workstation, e.g. "Create a new workstation called Marketing". It creates the folder, both files, and the Routing Map row.
6. Work as usual. Say "remember this" when something should stick.
7. Once a month, ask for a "monthly audit".

To run the checks by hand:

```bash
python3 .claude/skills/monthly-workspace-audit/scripts/memory_check.py .
python3 .claude/skills/monthly-workspace-audit/scripts/memory_check.py . --only "Workspace Admin"
```

## Who it's for

Small teams and solo operators who use Claude Code every day and want it to keep their rules, remember their decisions, and stay organised as the work grows. No coding needed to use it: everything except the audit script is plain markdown.

## License

MIT. Use it, change it, sell it. Just keep the [LICENSE](LICENSE) file, with my name, in your copy.

## Credit

Created by **Leila Leung**, a Business Analyst who builds AI workflows for SMEs in Hong Kong and Taiwan. It's the workspace I run my own work in.

[GitHub](https://github.com/chilinngselect) · [LinkedIn](https://www.linkedin.com/in/leila-leung/)
