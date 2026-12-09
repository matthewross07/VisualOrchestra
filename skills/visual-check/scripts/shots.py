#!/usr/bin/env python3
"""Freeze a microworld at chosen seconds, screenshot each, and lay them on one sheet.

    python3 shots.py index.html 5 24 47 80 134 247
    python3 shots.py index.html 300 --params "mine=0.8&ovl=1"      # explore mode, dial at 80%
    python3 shots.py index.html 47 134 --size 375x812 --name phone  # a phone-sized window

It opens  file://.../index.html?t=<seconds>  in a headless Chrome, Chromium, Edge
or Brave that is already installed, so the page must honour ?t= (frozen mode).
Each frame is saved as <out>/<name>_<t>.png and, if Pillow is installed, all of
them are joined into <out>/<name>_sheet.png with the time printed on each.

Then LOOK at the sheet. This script cannot tell you whether the frames are good.

Options:
    --out DIR        where to write (default: work/shots next to the page, else ./shots)
    --size WxH       window size (default 1600x900)
    --params STR     extra URL parameters, e.g. "seed=12" or "mine=0.8&ovl=1"
    --wait MS        how long to let the page settle (default 6000)
    --cols N         columns on the sheet (default 3)
    --name STR       file prefix (default: shot)
    --chrome PATH    browser binary, if it is not found automatically (or set CHROME)

Standard library only; Pillow is optional (for the sheet).
"""
import argparse
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile

CANDIDATES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
]
NAMES = ["google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "microsoft-edge", "brave-browser", "chrome"]


def find_browser(explicit=None):
    for c in [explicit, os.environ.get("CHROME")]:
        if c and pathlib.Path(c).exists():
            return c
    for c in CANDIDATES:
        if pathlib.Path(c).exists():
            return c
    for n in NAMES:
        w = shutil.which(n)
        if w:
            return w
    return None


def shoot(browser, url, png, size, wait, profile):
    cmd = [
        browser, "--headless=new", "--hide-scrollbars", "--no-first-run", "--disable-extensions",
        "--mute-audio", "--force-device-scale-factor=1", f"--user-data-dir={profile}",
        f"--window-size={size[0]},{size[1]}", f"--virtual-time-budget={wait}",
        "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist",
        f"--screenshot={png}", url,
    ]
    try:
        r = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=120)
    except subprocess.TimeoutExpired:
        return "timed out after 120 s"
    if not pathlib.Path(png).exists():
        return (r.stderr.decode("utf-8", "replace").strip().splitlines() or ["no screenshot written"])[-1]
    return None


def sheet(frames, out, cols, cell_w=800):
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        return None
    ims = [(label, Image.open(p).convert("RGB")) for label, p in frames]
    w0, h0 = ims[0][1].size
    cell_h = round(cell_w * h0 / w0)
    cols = max(1, min(cols, len(ims)))
    rows = -(-len(ims) // cols)
    gap = 6
    big = Image.new("RGB", (cols * cell_w + (cols + 1) * gap, rows * cell_h + (rows + 1) * gap), (30, 34, 44))
    draw = ImageDraw.Draw(big)
    try:
        font = ImageFont.load_default(size=22)
    except TypeError:
        font = ImageFont.load_default()
    for i, (label, im) in enumerate(ims):
        x = gap + (i % cols) * (cell_w + gap)
        y = gap + (i // cols) * (cell_h + gap)
        big.paste(im.resize((cell_w, cell_h), Image.LANCZOS), (x, y))
        tw = draw.textlength(label, font=font)
        draw.rectangle([x, y, x + tw + 16, y + 32], fill=(0, 0, 0))
        draw.text((x + 8, y + 4), label, fill=(255, 255, 255), font=font)
    big.save(out)
    return out


def main():
    ap = argparse.ArgumentParser(description="Screenshot a microworld at frozen times and make a contact sheet.")
    ap.add_argument("page")
    ap.add_argument("times", nargs="+", help="seconds into the story, e.g. 5 24 47.5")
    ap.add_argument("--out")
    ap.add_argument("--size", default="1600x900")
    ap.add_argument("--params", default="")
    ap.add_argument("--wait", type=int, default=6000)
    ap.add_argument("--cols", type=int, default=3)
    ap.add_argument("--name", default="shot")
    ap.add_argument("--chrome")
    a = ap.parse_args()

    page = pathlib.Path(a.page).expanduser().resolve()
    if not page.is_file():
        print(f"no such page: {page}", file=sys.stderr)
        return 2
    browser = find_browser(a.chrome)
    if not browser:
        print("No Chrome, Chromium, Edge or Brave found. Install one, or pass --chrome PATH,\n"
              "or open the page yourself at ?t=<seconds> and take the screenshots by hand.", file=sys.stderr)
        return 2
    try:
        size = tuple(int(v) for v in a.size.lower().split("x"))
        if size[0] < 500:                      # headless Chrome will not make a window narrower than 500 px;
            print(f"note: headless Chrome cannot go narrower than 500 px, so {size[0]} px was widened to 500. "
                  "This still shows the stacked phone layout. For a true 375 px check use a browser's device mode.")
            size = (500, size[1])
        assert len(size) == 2
    except Exception:
        print("--size must look like 1600x900", file=sys.stderr)
        return 2

    work = page.parent / "work" / "shots"
    out = pathlib.Path(a.out).expanduser() if a.out else (work if (page.parent / "work").is_dir() else pathlib.Path("shots"))
    out.mkdir(parents=True, exist_ok=True)

    extra = ("&" + a.params.lstrip("?&")) if a.params else ""
    frames, failed = [], 0
    with tempfile.TemporaryDirectory(prefix="shots-profile-") as profile:
        for t in a.times:
            png = (out / f"{a.name}_{t}.png").resolve()
            if png.exists():
                png.unlink()
            err = shoot(browser, f"{page.as_uri()}?t={t}{extra}", str(png), size, a.wait, profile)
            if err:
                failed += 1
                print(f"  t={t}: FAILED ({err})")
            else:
                frames.append((f"t={t}", png))
                print(f"  t={t}: {png}")
    if not frames:
        return 1
    made = sheet(frames, out / f"{a.name}_sheet.png", a.cols)
    if made:
        print(f"sheet: {made.resolve()}")
        print("Now open the sheet and look at it. Then look at one frame at full size.")
    else:
        print("Pillow is not installed, so no sheet was made. Look at the frames one by one.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
