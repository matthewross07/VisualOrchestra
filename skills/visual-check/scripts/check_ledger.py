#!/usr/bin/env python3
"""List every number a page shows that is not in the ledger.

    python3 check_ledger.py index.html work/ledger.md
    python3 check_ledger.py index.html NOTES.md              # after delivery
    python3 check_ledger.py work/storyboard.md work/ledger.md

It collects the words a viewer can read: the text of the HTML, and every string
in the script that looks like a sentence (shader code, CSS and markup are
skipped). It pulls the numbers out of those words and looks for each one
anywhere in the ledger file. Numbers that are not there are printed with the
sentence they came from.

Exit 0 if every number was found, 1 if some were not.

What it cannot do:
  - numbers written as words ("two thirds", "ten times") are not seen;
  - a number in the ledger is not proof the sentence around it is true;
  - numbers the world measures live (filled in by code) are not in any string.
So read the list as a prompt for your own check, not as a verdict.

Options:
    --ignore N [N ...]   numbers to leave out (axis ticks, for example)
    --min-digits K       ignore integers with fewer than K digits (default 1)

Standard library only.
"""
import argparse
import pathlib
import re
import sys

NUM = re.compile(r"(?<![\w.])\d{1,3}(?:,\d{3})+(?:\.\d+)?|(?<![\w.,])\d+(?:\.\d+)?")
CODEY = re.compile(r"=>|;|==|\bfunction\b|\bconst\b|\buniform\b|\bvec[234]\b|#version|\bgl_|\brgba?\(|\bpx\b|viewBox|stroke|translate\(|^\s*[#.][\w-]+\s*$")
TIMECELL = re.compile(r"^\s*[\d:.]+\s*(?:[–—-]\s*[\d:.]+)?\s*s?\s*$")
WORD = re.compile(r"[A-Za-zÀ-ÿ’']{3,}")


def norm(tok):
    t = tok.replace(",", "")
    if "." in t:
        t = t.rstrip("0").rstrip(".")
    return t or "0"


def strings_in_script(js):
    """Yield the contents of '…', "…" and `…` literals. Small and forgiving, not a parser."""
    i, n = 0, len(js)
    while i < n:
        c = js[i]
        if c == "/" and i + 1 < n and js[i + 1] == "/":
            j = js.find("\n", i)
            i = n if j < 0 else j
        elif c == "/" and i + 1 < n and js[i + 1] == "*":
            j = js.find("*/", i + 2)
            i = n if j < 0 else j + 2
        elif c in "'\"`":
            j, buf = i + 1, []
            while j < n and js[j] != c:
                if js[j] == "\\" and j + 1 < n:
                    buf.append(js[j + 1])
                    j += 2
                    continue
                if c != "`" and js[j] == "\n":
                    break
                buf.append(js[j])
                j += 1
            yield "".join(buf)
            i = j + 1
        else:
            i += 1


def prose(s):
    """Return the readable text of a string, or '' if it looks like code or markup only."""
    s = re.sub(r"\$\{[^}]*\}", " ", s)            # template holes
    s = re.sub(r"<[^>]+>", " ", s)                # tags
    s = re.sub(r"\\u[0-9a-fA-F]{4}", " ", s)
    s = re.sub(r"&[a-z]+;|&#\d+;", " ", s)
    s = " ".join(s.split())
    if len(WORD.findall(s)) < 2 or CODEY.search(s) or any(len(w) > 60 for w in s.split()):   # packed data has no spaces
        return ""
    return s


def readable(path):
    text = pathlib.Path(path).read_text(encoding="utf-8", errors="replace")
    out = []
    if path.suffix.lower() in (".html", ".htm"):
        scripts = re.findall(r"<script\b[^>]*>(.*?)</script>", text, re.I | re.S)
        body = re.sub(r"<script\b.*?</script>|<style\b.*?</style>|<svg\b.*?</svg>", " ", text, flags=re.I | re.S)
        for chunk in re.split(r"</(?:p|div|h\d|li|button|small|figcaption)>", body, flags=re.I):
            p = prose(chunk)
            if p:
                out.append(p)
        for js in scripts:
            js = re.sub(r"/\*DATA\*/\{.*?\};", "{};", js, flags=re.S)   # packed records are not words
            for s in strings_in_script(js):
                p = prose(s)
                if p:
                    out.append(p)
    else:
        for line in text.splitlines():
            if line.strip().startswith("|") and not set(line.strip()) <= set("|-: "):
                cells = [c for c in line.strip().strip("|").split("|") if not TIMECELL.match(c)]   # drop the Time column
                p = prose(" ".join(cells))
                if p:
                    out.append(p)
    seen, uniq = set(), []
    for s in out:
        if s not in seen:
            seen.add(s)
            uniq.append(s)
    return uniq


def main():
    ap = argparse.ArgumentParser(description="Find numbers on a page that are missing from the ledger.")
    ap.add_argument("page", help="index.html, or a storyboard .md")
    ap.add_argument("ledger", help="work/ledger.md or NOTES.md")
    ap.add_argument("--ignore", nargs="*", default=[])
    ap.add_argument("--min-digits", type=int, default=1)
    a = ap.parse_args()

    page, ledger = pathlib.Path(a.page).expanduser(), pathlib.Path(a.ledger).expanduser()
    for f in (page, ledger):
        if not f.is_file():
            print(f"no such file: {f}", file=sys.stderr)
            return 2

    known = {norm(m.group(0)) for m in NUM.finditer(ledger.read_text(encoding="utf-8", errors="replace"))}
    skip = {norm(x) for x in a.ignore}
    sentences = readable(page)
    missing, total = [], 0
    for s in sentences:
        for m in NUM.finditer(s):
            tok = norm(m.group(0))
            if tok in skip or ("." not in tok and len(tok) < a.min_digits):
                continue
            total += 1
            if tok not in known:
                missing.append((m.group(0), s))

    print(f"{page}: {len(sentences)} readable strings, {total} numbers; ledger {ledger} holds {len(known)} distinct numbers")
    if not missing:
        print("  ok: every number on the page appears in the ledger")
        return 0
    print(f"  {len(missing)} number(s) not in the ledger:")
    for tok, s in missing:
        print(f"    {tok:>8}   {s[:110]}")
    print("  For each: add a sourced row to the ledger, or word it as the invented world's own, or cut it.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
