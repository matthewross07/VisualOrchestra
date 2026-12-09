#!/usr/bin/env python3
"""Look through a folder for things that should not be published.

    python3 privacy_scan.py .                       # before the first commit, and before every push
    python3 privacy_scan.py . --allow lab@example.edu     # an address that is meant to be public

Reads every file (text and binary, skipping .git and node_modules) and reports:
  - e-mail addresses that are not on the --allow list (noreply@ and example.com-style ones are ignored)
  - home-folder and synced-folder paths (/Users/name/, /home/name/, C:\\Users\\name,
    CloudStorage, GoogleDrive-, OneDrive, Dropbox). Build tools, logs and rendered
    notebooks write these into files without telling you.
  - strings shaped like API keys and tokens, private-key headers, and .env files
  - photographs that carry GPS coordinates (needs Pillow; skipped without it)
  - files GitHub will warn about (over 50 MB) or refuse (over 100 MB)

Exit 0 if nothing was found, 1 if anything was. It never prints more than the
first 60 characters of a match, and it changes nothing.

Standard library only; Pillow is optional.
"""
import argparse
import os
import pathlib
import re
import sys

SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv", ".Rproj.user"}
PATTERNS = [
    (rb"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}", "e-mail address"),
    (rb"/Users/[A-Za-z0-9._-]+/", "macOS home path"),
    (rb"/home/[A-Za-z0-9._-]+/", "Linux home path"),
    (rb"[A-Za-z]:\\\\?Users\\\\?[A-Za-z0-9._-]+", "Windows home path"),
    (rb"GoogleDrive-[A-Za-z0-9._%@-]+|Library/CloudStorage|OneDrive - |/Dropbox/", "synced-folder path"),
    (rb"\bsk-[A-Za-z0-9_-]{20,}", "API-key-shaped string"),
    (rb"\bgh[pousr]_[A-Za-z0-9]{30,}", "GitHub-token-shaped string"),
    (rb"\bAKIA[0-9A-Z]{16}\b", "AWS-key-shaped string"),
    (rb"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----", "private key"),
]
NOT_EMAIL = re.compile(rb"\.(png|jpe?g|webp|gif|svg|js|css|md|html|py|json)$|^[\d.]+@[\dx.]+$|^noreply@|@users\.noreply\.github\.com$|@example\.(com|org|edu)$", re.I)
GENERIC_HOMES = (b"/Users/me/", b"/Users/you/", b"/Users/name/", b"/home/user/", b"/home/you/", b"/home/name/", b"/Users/<", b"/home/<")
WARN_MB, BLOCK_MB = 50, 100
ME = pathlib.Path(__file__).resolve()


# An address counts only if it ends in a real top-level domain and has a name of two or more characters.
# Without this, matrix products in code (img@np.array) and random bytes in video files read as addresses.
TLD = re.compile(rb"\.(com|edu|org|net|gov|mil|int|io|ai|co|us|uk|ca|au|nz|de|fr|es|it|nl|se|no|dk|fi|ch|at|be|ie|pt|pl|cz|jp|cn|kr|in|br|mx|ar|cl|za|"
                 rb"info|biz|dev|app|me|xyz|tech|science|earth|cloud|email|live|page|site|online)$", re.I)
BINARY = re.compile(r"\.(mp4|mov|webm|m4v|mp3|wav|png|jpe?g|webp|gif|pdf|zip|gz|woff2?)$", re.I)


def real_email(hit, binary):
    name, _, host = hit.partition(b"@")
    if not TLD.search(host) or len(name) < 2:
        return False
    if binary and (len(name) < 4 or len(host) < 7 or hit != hit.lower()):   # compressed data throws up short mixed-case lookalikes
        return False
    return True


def gps_in_image(path):
    try:
        from PIL import Image
    except ImportError:
        return None
    try:
        with Image.open(path) as im:
            exif = im.getexif()
            return bool(exif and exif.get_ifd(0x8825))
    except Exception:
        return False


def main():
    ap = argparse.ArgumentParser(description="Scan a folder for private strings before publishing.")
    ap.add_argument("folder")
    ap.add_argument("--allow", action="append", default=[], help="an e-mail address that is meant to be public (repeatable)")
    ap.add_argument("--max-per-file", type=int, default=3)
    a = ap.parse_args()

    root = pathlib.Path(a.folder).expanduser()
    if not root.is_dir():
        print(f"not a folder: {root}", file=sys.stderr)
        return 2
    allow = {e.lower().encode() for e in a.allow}
    found, files, pillow_missing = [], 0, False

    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            if name == ".DS_Store":
                continue
            f = pathlib.Path(dirpath) / name
            if f.resolve() == ME:                      # this file is full of the patterns it looks for
                continue
            rel = f.relative_to(root)
            files += 1
            mb = f.stat().st_size / 1e6
            if mb > BLOCK_MB:
                found.append((rel, f"{mb:.0f} MB: GitHub refuses files over {BLOCK_MB} MB"))
            elif mb > WARN_MB:
                found.append((rel, f"{mb:.0f} MB: GitHub warns over {WARN_MB} MB"))
            if name == ".env" or name.startswith(".env."):
                found.append((rel, "an .env file"))
            try:
                data = f.read_bytes()
            except OSError as e:
                found.append((rel, f"could not be read ({e.__class__.__name__}), so it was not checked"))
                continue
            for pat, what in PATTERNS:
                n = 0
                for m in re.finditer(pat, data):
                    hit = m.group(0)
                    if what == "e-mail address" and (hit.lower() in allow or NOT_EMAIL.search(hit)
                                                     or not real_email(hit, bool(BINARY.search(name)))):
                        continue
                    if what.endswith("home path") and hit in GENERIC_HOMES:
                        continue
                    line = data.count(b"\n", 0, m.start()) + 1
                    found.append((rel, f"line {line}: {what}: {hit[:60].decode('utf-8', 'replace')}"))
                    n += 1
                    if n >= a.max_per_file:
                        break
            if f.suffix.lower() in (".jpg", ".jpeg", ".tif", ".tiff", ".heic", ".png", ".webp"):
                g = gps_in_image(f)
                if g is None:
                    pillow_missing = True
                elif g:
                    found.append((rel, "image carries GPS coordinates in its metadata"))

    print(f"scanned {files} files under {root}")
    if pillow_missing:
        print("  note: Pillow is not installed, so image metadata was not checked")
    if not found:
        print("  ok: nothing private found")
        return 0
    for rel, msg in found:
        print(f"  {rel}: {msg}")
    print(f"  {len(found)} finding(s). Fix or --allow each one before you publish.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
