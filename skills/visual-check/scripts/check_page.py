#!/usr/bin/env python3
"""Read a microworld's HTML and report what a careful reviewer would catch without opening it.

    python3 check_page.py index.html
    python3 check_page.py src/template.html --template    # a template may still hold /*DATA*/{}
    python3 check_page.py index.html --max-kb 600         # a real-place page is bigger
    python3 check_page.py index.html --strict             # warnings fail too

ERRORS (exit 1): things that break the promises of the form.
  - anything loaded from the network (scripts, styles, fonts, images, fetch, sockets)
  - private strings: e-mail addresses, home-folder paths, things shaped like keys
  - no <title>, or a placeholder title; no viewport meta tag
  - an unfilled /*DATA*/{} placeholder in a built page

WARNINGS (exit 0, or 1 with --strict): things the best pages all have.
  - ?t= frozen mode, ?seed=, prefers-reduced-motion
  - small print that says what is real and what is invented
  - an aria-live region for the words, a labelled canvas, a keyboard-usable control
  - size over the budget, leftover console.log / debugger / TODO

It reads text only. It cannot see a dull frame or a wrong number: use shots.py
and your eyes for the first, check_ledger.py for the second.

Standard library only.
"""
import argparse
import pathlib
import re
import sys

LINK_OK = re.compile(r"<a\b[^>]*>", re.I | re.S)

NETWORK = [
    (r"<script\b[^>]*\bsrc\s*=", "a <script src=…>"),
    (r"<link\b[^>]*\bhref\s*=\s*[\"']?(?!data:)", "a <link href=…> (stylesheet, font or icon)"),
    (r"<(?:img|video|audio|source|iframe|embed|object)\b[^>]*\b(?:src|data)\s*=\s*[\"']?(?:https?:)?//", "media or a frame loaded from the network"),
    (r"@import\b", "a CSS @import"),
    (r"url\(\s*[\"']?(?:https?:)?//", "a CSS url() to the network"),
    (r"\bfetch\s*\(", "fetch()"),
    (r"\bXMLHttpRequest\b", "XMLHttpRequest"),
    (r"\bnew\s+WebSocket\b", "a WebSocket"),
    (r"\bnew\s+EventSource\b", "an EventSource"),
    (r"\bsendBeacon\s*\(", "navigator.sendBeacon()"),
    (r"\bimport\s*\(\s*[\"']https?:", "a dynamic import from the network"),
    (r"\bimport\b[^;\n]*\bfrom\s*[\"']https?:", "a module import from the network"),
    (r"\bnew\s+Worker\s*\(\s*[\"']https?:", "a Worker from the network"),
]

PRIVATE = [
    (r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}", "an e-mail address"),
    (r"/Users/[^/\s\"'<>]+/", "a macOS home-folder path"),
    (r"/home/[^/\s\"'<>]+/", "a Linux home-folder path"),
    (r"[A-Za-z]:\\Users\\[^\\\s\"'<>]+", "a Windows home-folder path"),
    (r"GoogleDrive-|CloudStorage/|OneDrive|Dropbox/", "a synced-folder path"),
    (r"\bsk-[A-Za-z0-9_-]{20,}", "something shaped like an API key"),
    (r"\bgh[pousr]_[A-Za-z0-9]{30,}", "something shaped like a GitHub token"),
    (r"\bAKIA[0-9A-Z]{16}\b", "something shaped like an AWS key"),
]

GOOD = [
    (r"""(?:has|get)\(\s*['"]t['"]\s*\)""", "no ?t= frozen mode found, so frames cannot be checked"),
    (r"""get\(\s*['"]seed['"]\s*\)""", "no ?seed= found, so another world cannot be asked for by address"),
    (r"prefers-reduced-motion", "prefers-reduced-motion is not handled"),
    (r"aria-live", "no aria-live region for the words"),
    (r"""role\s*=\s*["']slider["']|type\s*=\s*["']?range""", "no slider control found (role=\"slider\" or <input type=range>)"),
    (r"<canvas\b[^>]*aria-label", "the canvas has no aria-label"),
    (r"<html\b[^>]*\blang\s*=", "<html> has no lang attribute"),
]

SMALL_PRINT = re.compile(r"\b(invented|illustrative|synthetic|made[- ]up|simulated|real data|is real|are real)\b", re.I)
PLACEHOLDER_TITLES = {"", "untitled", "document", "title", "microworld", "untitled microworld", "index"}


def line_of(text, pos):
    return text.count("\n", 0, pos) + 1


def main():
    ap = argparse.ArgumentParser(description="Static checks for a one-file microworld.")
    ap.add_argument("page")
    ap.add_argument("--template", action="store_true", help="allow an unfilled /*DATA*/{} placeholder")
    ap.add_argument("--max-kb", type=float, default=150, help="size budget in KB (default 150)")
    ap.add_argument("--strict", action="store_true", help="treat warnings as errors")
    ap.add_argument("--allow-email", action="append", default=[], help="an address that is meant to be public (repeatable)")
    a = ap.parse_args()

    p = pathlib.Path(a.page).expanduser()
    if not p.is_file():
        print(f"no such file: {p}", file=sys.stderr)
        return 2
    raw = p.read_bytes()
    text = raw.decode("utf-8", "replace")
    errors, warns = [], []

    # links the viewer may click (<a href>) are fine; everything else that reaches out is not
    scan = LINK_OK.sub(lambda m: " " * len(m.group(0)), text)
    for pat, what in NETWORK:
        for m in re.finditer(pat, scan, re.I):
            errors.append(f"line {line_of(scan, m.start())}: loads from outside the file: {what}")
            break

    allowed = {e.lower() for e in a.allow_email}
    for pat, what in PRIVATE:
        for m in re.finditer(pat, text):
            hit = m.group(0)
            if what == "an e-mail address":
                if hit.lower() in allowed or re.search(r"\.(png|jpe?g|webp|gif|svg|js|css)$", hit, re.I):
                    continue
                if re.fullmatch(r"[\d.]+@[\d.x]+", hit):          # e.g. "1.5@2x"
                    continue
            errors.append(f"line {line_of(text, m.start())}: contains {what}: {hit[:60]}")
            break

    m = re.search(r"<title>(.*?)</title>", text, re.I | re.S)
    if not m:
        errors.append("no <title>")
    elif m.group(1).strip().lower() in PLACEHOLDER_TITLES:
        errors.append(f"placeholder <title>: {m.group(1).strip()!r}")
    if not re.search(r"<meta\b[^>]*name\s*=\s*[\"']?viewport", text, re.I):
        errors.append("no <meta name=viewport>, so phones will show a shrunken desktop page")
    if "/*DATA*/{}" in text and not a.template:
        errors.append("/*DATA*/{} is still empty: run build.py, or pass --template for a template")

    for pat, msg in GOOD:
        if not re.search(pat, text, re.I):
            warns.append(msg)

    body = re.sub(r"<script\b.*?</script>|<style\b.*?</style>", " ", text, flags=re.I | re.S)
    visible = re.sub(r"<[^>]+>", " ", body)
    if not SMALL_PRINT.search(visible):
        warns.append("no small print in the page body saying what is real and what is invented")

    kb = len(raw) / 1024
    if kb > a.max_kb:
        warns.append(f"{kb:.0f} KB is over the {a.max_kb:.0f} KB budget (use --max-kb for a real-place page)")
    for pat, what in [(r"\bconsole\.(log|debug)\s*\(", "console.log"), (r"\bdebugger\b", "debugger"), (r"\b(TODO|FIXME|XXX)\b|lorem ipsum", "TODO / FIXME / filler text")]:
        mm = re.search(pat, text, re.I if "lorem" in pat else 0)
        if mm:
            warns.append(f"line {line_of(text, mm.start())}: leftover {what}")

    print(f"{p}  ({kb:.1f} KB)")
    for e in errors:
        print(f"  ERROR  {e}")
    for w in warns:
        print(f"  warn   {w}")
    if not errors and not warns:
        print("  ok: nothing to report")
    elif not errors:
        print(f"  ok, with {len(warns)} warning(s)")
    return 1 if errors or (a.strict and warns) else 0


if __name__ == "__main__":
    sys.exit(main())
