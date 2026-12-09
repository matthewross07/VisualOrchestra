#!/usr/bin/env python3
"""Check every skill in skills/ for the things that break quietly.

    python3 tools/check_skills.py

For each skill: the frontmatter has a name that matches its folder and a
description short enough to sit in an agent's skill list (under 1,024
characters; aim for under 100 words); SKILL.md is under 500 lines; every
file it or its references point to exists; every Python script compiles;
every look file passes check_look.py. Exit 1 on any failure.
Standard library only.
"""
import pathlib
import re
import subprocess
import sys

root = pathlib.Path(__file__).resolve().parent.parent
bad = []
skills = sorted(p.parent for p in (root / "skills").glob("*/SKILL.md"))
for d in skills:
    text = (d / "SKILL.md").read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        bad.append(f"{d.name}: no frontmatter")
        continue
    front = m.group(1)
    name = re.search(r"^name:\s*(.+)$", front, re.M)
    desc = re.search(r"^description:\s*(.+)$", front, re.M)
    if not name or name.group(1).strip() != d.name:
        bad.append(f"{d.name}: frontmatter name does not match the folder")
    if not desc:
        bad.append(f"{d.name}: no description")
    else:
        words = len(desc.group(1).split())
        if len(desc.group(1)) > 1024:
            bad.append(f"{d.name}: description is {len(desc.group(1))} characters; the limit is 1,024")
        print(f"{d.name:<20} {text.count(chr(10)):>4} lines   description {words} words")
    if text.count("\n") > 500:
        bad.append(f"{d.name}: SKILL.md is over 500 lines; move detail into references/")
    for md in [d / "SKILL.md", *sorted((d / "references").glob("*.md"))]:
        body = md.read_text(encoding="utf-8")
        for link in re.findall(r"\]\(([^)#\s]+)(?:#[^)]*)?\)", body):
            if re.match(r"[a-z]+:", link):
                continue
            if not (md.parent / link).exists():
                bad.append(f"{md.relative_to(root)}: link to {link} goes nowhere")
        for ref in re.findall(r"`((?:\.\./|references/|scripts/|assets/|skills/)[\w./*-]+)`", body):
            if "*" in ref or "<" in ref:
                continue
            base = root if ref.startswith("skills/") else (md.parent if ref.startswith("../") else d)
            if not (base / ref).exists():
                bad.append(f"{md.relative_to(root)}: mentions {ref}, which does not exist")
    for py in sorted(d.rglob("*.py")):
        try:
            compile(py.read_text(encoding="utf-8"), str(py), "exec")       # in memory: leaves no .pyc behind
        except SyntaxError as e:
            bad.append(f"{py.relative_to(root)}: does not compile (line {e.lineno}: {e.msg})")

check = root / "skills/visual-style/scripts/check_look.py"
for look in sorted((root / "skills/visual-style/assets/looks").glob("*.yml")):
    r = subprocess.run([sys.executable, str(check), str(look)], capture_output=True, text=True)
    if r.returncode:
        bad.append(f"{look.relative_to(root)}: fails check_look.py\n    " + r.stdout.strip().replace("\n", "\n    "))

for b in bad:
    print("FIX: " + b)
print(f"\n{len(skills)} skills, {len(bad)} to fix")
sys.exit(1 if bad else 0)
