---
name: visual-deliver
description: Step 6 of the visual-orchestra pipeline. Hand over a finished science visual - write STORYBOARD.md and NOTES.md (what is real, what is invented, every number's source, where the look came from, what was not checked), scan for private data, and publish only if asked. Use when a microworld, real-place page or film is ready to share, or when preparing one for a repository or GitHub Pages.
metadata:
  author: Matthew Ross (@matthewross07)
  version: "0.2"
license: MIT
---

# Deliver (Step 6)

The page is checked. Now make it something another person can stand behind: the maker in front of colleagues, a journalist asking where a number came from, or you in a year.

## Your task

1. **`STORYBOARD.md`.** Copy `work/storyboard.md` and correct it against the finished page, second for second. The words in the **Line** column must be the words on screen. The **Say** column is the narration, in the look's voice.
2. **`NOTES.md`.** Follow [references/notes.md](references/notes.md). Eight headings, none left out.
3. **Scan for private data.**
   ```bash
   python3 skills/visual-deliver/scripts/privacy_scan.py <project folder>
   ```
   It looks at every file for email addresses, home-folder and synced-drive paths, key-shaped strings, private keys, `.env` files, GPS in image metadata and oversized files. Fix every finding. Paths are the usual leak: a synced-drive folder name often contains an email address, and it ends up in a log or a notebook output.
4. **Leave `work/` out** of what ships, unless the person wants the working files. Keep `src/`.
5. **Publish only if asked**, and only as far as asked. [references/publishing.md](references/publishing.md).
6. **Write the closing message.**

## The closing message

In this order, in plain sentences:

1. The turn.
2. What the viewer sees, chapter by chapter, in a few lines.
3. Whose look it is, and the two or three things most visibly borrowed.
4. What is real and what is invented.
5. Every caveat that survived the wince test.
6. What you could not find, and what you did not check. Typical: other browsers, a real phone, frame rate on an old laptop, the story played at speed, colour on a projector.
7. Where the files are, and how to freeze a frame (`?t=`).

Lead with the page, not with the process. Do not say it is verified when you checked frames in one headless browser.

## Hard rules

- **Nothing ships that the notes do not cover.** A number on screen with no row in the notes is a bug.
- **"Not checked" is never empty.** There is always something.
- **No private strings** in any shipped file, including image metadata and commented-out code.
- **Credit data and sources on the page**, in the small print, and in the notes.
- **Say who made it and how**, in the notes: the maker, and that an AI model built it under their direction, if that is so. Use the maker's own wording if they have one.
- **Publishing is the person's decision each time.** A repository made public, a website switched on, a post sent: ask, even if they said yes last time.

## Gate

`privacy_scan.py` exits 0 on the folder that ships; `NOTES.md` has all eight headings; the closing message names at least one thing not checked.

## Resources

- `references/notes.md` — the notes, heading by heading, with examples
- `references/publishing.md` — a repository, GitHub Pages, embedding, and what to ask first
- `scripts/privacy_scan.py` — emails, paths, keys, GPS and large files, across a whole folder
