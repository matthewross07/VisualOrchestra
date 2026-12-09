
# Publishing

A microworld is one file, so it can go almost anywhere. The decisions are who can see it and what else travels with it.

## Contents
- Ask first
- Before anything leaves the machine
- A repository
- GitHub Pages
- Embedding
- Films and large files

## Ask first

Publishing is outward-facing and hard to take back: search engines and archives copy public pages within hours. Ask each time, and be specific about what will become visible:

- "Create the repository as private, or public?"
- "Turn on the website for it? The address would be `https://<user>.github.io/<repo>/`."
- "The folder also holds `<other things>`. Ship them, or only the page and its notes?"

A yes to a private repository is not a yes to a public one.

## Before anything leaves the machine

```bash
python3 skills/visual-deliver/scripts/privacy_scan.py <folder that will ship>
```

Then look by hand for what a scanner cannot judge: a colleague's unpublished data, a draft figure from a paper under review, a photograph of someone, a file the person simply forgot was there.

Check the git identity that will sign the commit (`git config user.name`, `user.email`). It becomes public with the repository. Use the address the person already uses on their public work, or GitHub's no-reply address.

## A repository

```
<repo>/
├── index.html           the page, or a landing page that links to several
├── STORYBOARD.md
├── NOTES.md
├── src/                 template, build script, packed data
├── LICENSE              the person's choice; say what you defaulted to
└── README.md            what it is, how to open it, how to rebuild it, credits
```

- Do not commit `work/` unless asked.
- A licence is the person's decision. If you had to choose a default to proceed, say which and that it is easy to change before the repository is public.
- Third-party data keeps its own licence. List each in the README.

Create private, push, and stop. Tell the person the address and what is in it. Make it public only on a clear yes.

## GitHub Pages

- Pages serves the default branch root or `/docs`. A single `index.html` at the root needs nothing else. Add an empty `.nojekyll` file so folders that start with an underscore are served.
- On some account plans, Pages on a private repository is unavailable or makes the site public while the code stays private. Check before promising either.
- After it is on, open the address yourself and check the page loads, the console is clean and nothing is requested from another host.

## Embedding

```html
<iframe src="https://<user>.github.io/<repo>/" style="width:100%;aspect-ratio:16/9;border:0" loading="lazy"
        title="<what it shows>" allow="fullscreen"></iframe>
```

- The page is built to fill a window. In an iframe narrower than 820 px it switches to the stacked layout; give it enough height.
- `?t=<past the end>` opens it in explore mode, which suits a figure in an article.
- If the host page has a look of its own, that is a designer's instruction: go back to Step 2.

## Films and large files

- Keep each file under 50 MB for an ordinary repository; GitHub refuses files over 100 MB. Re-encode at 1080p for the web and keep the master elsewhere.
- A poster image (one frame, under 200 KB) beside each film lets a landing page show something before the video loads.
- Say in the README if the films carry sound, and who made it.
