#!/usr/bin/env python3
"""Mechanical checks for the workspace memory system (00_Resources/memory-system.md).

Usage:
    python3 memory_check.py [WORKSPACE_ROOT] [--only "Workstation Name"] [--today DD-MM-YYYY]

Prints a plain-text report. Judgment calls (incident framing, contradictions,
current-state vs outdated) are left to Claude; this script only measures.
"""
import argparse
import datetime as dt
import os
import re
import sys

CEILING = {"root": 150, "workstation": 200, "project": 200}
WINDOW_DAYS = 90
SKIP_DIRS = {"skill", ".claude", ".obsidian", "node_modules", "venv", ".venv",
             "cache", "__pycache__", ".git"}
CURRENT_STATE_SECTIONS = {"active projects", "contacts", "status"}

DATE_FULL = re.compile(r"^- \[(\d{2})-(\d{2})-(\d{4})\]")
DATE_MONTH = re.compile(r"^- \[(\d{2})-(\d{4})\]")
DATE_OTHER = re.compile(r"^- \[([^\]]+)\]")


def count_lines(path):
    with open(path, encoding="utf-8") as f:
        return sum(1 for _ in f)


def sentences(text):
    t = re.sub(r"`[^`]*`", "X", text)          # code spans
    t = re.sub(r"\([^)]*\)", "X", t)            # parentheticals
    t = re.sub(r"(\d)\.(\d)", r"\1\2", t)       # decimals
    t = re.sub(r"\b(e\.g|i\.e|vs|etc)\.", r"\1", t)
    parts = [p for p in re.split(r"(?<=[.!?。！？])\s+", t.strip()) if p.strip()]
    return len(parts)


def find_memory_files(root):
    out = []
    root_mem = os.path.join(root, "MEMORY.md")
    if os.path.isfile(root_mem):
        out.append(("root", "(root)", root_mem))
    for name in sorted(os.listdir(root)):
        ws = os.path.join(root, name)
        if name in SKIP_DIRS or name.startswith(".") or not os.path.isdir(ws):
            continue
        if os.path.isfile(os.path.join(ws, "MEMORY.md")):
            out.append(("workstation", name, os.path.join(ws, "MEMORY.md")))
        for sub in sorted(os.listdir(ws)):
            pj = os.path.join(ws, sub)
            if sub in SKIP_DIRS or sub.startswith(".") or not os.path.isdir(pj):
                continue
            if os.path.isfile(os.path.join(pj, "MEMORY.md")):
                out.append(("project", f"{name}/{sub}", os.path.join(pj, "MEMORY.md")))
    return out


def check_entries(path, today):
    issues = {"format": [], "long": [], "old": []}
    section = ""
    with open(path, encoding="utf-8") as f:
        for n, line in enumerate(f, 1):
            s = line.rstrip("\n")
            if s.startswith("## ") or s.startswith("### "):
                section = s.lstrip("# ").strip().lower()
                continue
            if not s.startswith("- "):
                continue
            body = s
            m = DATE_FULL.match(s)
            if m:
                try:
                    d = dt.date(int(m[3]), int(m[2]), int(m[1]))
                    age = (today - d).days
                    if age > WINDOW_DAYS:
                        tag = "current-state section" if section in CURRENT_STATE_SECTIONS else "archive candidate"
                        issues["old"].append((n, age, tag, s[:110]))
                except ValueError:
                    issues["format"].append((n, "invalid date", s[:110]))
                body = s[m.end():]
            elif DATE_MONTH.match(s):
                body = s[DATE_MONTH.match(s).end():]
            elif section == "active projects":
                pass  # current-state list, dates optional
            elif DATE_OTHER.match(s):
                issues["format"].append((n, "non-date tag", s[:110]))
            elif s.startswith("- **") or s.startswith("- ["):
                issues["format"].append((n, "missing [DD-MM-YYYY]", s[:110]))
            else:
                issues["format"].append((n, "missing [DD-MM-YYYY]", s[:110]))
            k = sentences(body)
            if k > 2:
                issues["long"].append((n, k, s[:110]))
    return issues


def routing_map(root):
    path = os.path.join(root, "CLAUDE.md")
    rows, inside = [], False
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.startswith("## Routing Map"):
                inside = True
                continue
            if inside and line.startswith("## "):
                break
            if inside and line.startswith("| ") and not line.startswith("| Workstation") and not line.startswith("| :"):
                rows.append(line.split("|")[1].strip())
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("root", nargs="?", default=os.getcwd())
    ap.add_argument("--only", help="limit to one workstation folder name")
    ap.add_argument("--today", help="DD-MM-YYYY, defaults to system date")
    a = ap.parse_args()
    root = os.path.abspath(a.root)
    today = (dt.datetime.strptime(a.today, "%d-%m-%Y").date() if a.today else dt.date.today())

    print(f"# memory_check  root={root}  today={today.strftime('%d-%m-%Y')}  window={WINDOW_DAYS}d\n")

    files = find_memory_files(root)
    if a.only:
        files = [f for f in files if f[1] == a.only or f[1].startswith(a.only + "/")]
        if not files:
            print(f"!! no MEMORY.md found for workstation '{a.only}'")
            sys.exit(1)

    print("## Size ceilings")
    for kind, name, path in files:
        n = count_lines(path)
        cap = CEILING[kind]
        flag = "BREACH" if n > cap else ("near" if n > cap * 0.8 else "ok")
        print(f"- [{flag}] {kind:<11} {name:<35} {n:>4}/{cap}")
    print("\n## Entries")
    for kind, name, path in files:
        iss = check_entries(path, today)
        total = sum(len(v) for v in iss.values())
        print(f"### {name}  ({os.path.relpath(path, root)})  issues={total}")
        for n, why, s in iss["format"]:
            print(f"  - format  L{n}: {why} | {s}")
        for n, k, s in iss["long"]:
            print(f"  - long    L{n}: {k} sentences | {s}")
        for n, age, tag, s in iss["old"]:
            print(f"  - old     L{n}: {age}d, {tag} | {s}")

    print("\n## Structure")
    ws_dirs = [f[1] for f in find_memory_files(root) if f[0] == "workstation"]
    rows = routing_map(root)
    targets = [a.only] if a.only else ws_dirs
    for ws in targets:
        base = os.path.join(root, ws)
        missing = [x for x in ("CLAUDE.md", "MEMORY.md", f"{ws} Resources") if not os.path.exists(os.path.join(base, x))]
        print(f"- {ws}: routing row={'yes' if ws in rows else 'MISSING'}"
              f"{'; missing ' + ', '.join(missing) if missing else ''}")
        for sub in sorted(os.listdir(base)):
            pj = os.path.join(base, sub)
            if os.path.isdir(pj) and os.path.isfile(os.path.join(pj, "CLAUDE.md")):
                miss = [x for x in ("MEMORY.md", "Project Resources") if not os.path.exists(os.path.join(pj, x))]
                print(f"  - project {sub}{': missing ' + ', '.join(miss) if miss else ': ok'}")
    if not a.only:
        for r in rows:
            if r not in ws_dirs:
                print(f"- routing row '{r}' has no matching workstation folder")


if __name__ == "__main__":
    main()
