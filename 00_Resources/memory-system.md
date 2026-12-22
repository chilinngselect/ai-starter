# Memory System

*Reference for writing, compressing, and auditing entries in any MEMORY.md or ARCHIVE.md. The session-level rules (read MEMORY.md at start, "remember this", when to archive) live in root CLAUDE.md → Memory System.*

---

## 1. Entry Format

- **One to two sentences max.**
- **Start with the date as `[DD-MM-YYYY]`.**
- **Frame each entry as a principle with its reasoning, not as an incident.**
  - Good: "[21-03-2026] Sponsor emails should lead with the value prop for the partner, not audience stats, because partners care about what they get, not who we reach."
  - Bad: "They didn't like the email on March 21."
- **Flag contradictions.** If a new entry contradicts an existing one, flag the conflict and propose replacing the old entry. Don't keep both.

## 2. Do NOT Propose

- One-off task details that won't recur.
- Anything you explicitly call a one-time exception.

## 3. Compression Philosophy

MEMORY.md files grow silently. Without hard limits, they degrade Claude's performance by consuming context-window tokens every session (root) or every workstation visit (workstation / project). The more often a file loads, the tighter it must be. Reference-only files load on demand, so completeness beats brevity there.

## 4. Size Ceilings

| File | Ceiling | Why | If breached |
| :-- | :-- | :-- | :-- |
| Root MEMORY.md | 150 lines | Loaded every session, so bloat here has the highest cost | An end-of-session check (or the monthly audit) must flag it for immediate compression |
| Workstation / project MEMORY.md | 200 lines | Loaded on routing, so bloat is scoped but still costly for frequently visited workstations | The next workstation-audit or monthly-workspace-audit must flag it |
| ARCHIVE.md | none | Reference-only, loaded on demand (see §3) | n/a |

**Enforcement checkpoints**

- **Session-audit (optional, not included):** an end-of-session check of the root MEMORY.md line count.
- **Monthly-workspace-audit skill:** checks all MEMORY.md files during its monthly sweep.
- **Workstation-audit skill:** checks the target workstation's MEMORY.md during any deep-dive.

**Fixing a breach.** The fix is always compression and archiving, never raising the ceiling.

1. Compress verbose entries to meet the 2-sentence cap.
2. Archive entries past the rolling window. **The rolling window is 90 days for both root and workstation / project MEMORY.md.** Entries older than 90 days move to ARCHIVE.md, except current-state content (active projects, contact info, working conventions), which stays regardless of age.
3. If the file is still over the ceiling after both steps, escalate to the workspace owner for triage. Some current-state content may need to move to a resource file.
