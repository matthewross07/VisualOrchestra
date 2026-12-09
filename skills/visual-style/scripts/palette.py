#!/usr/bin/env python3
"""Read the colours out of someone's figures.

    python3 palette.py fig1.png fig2.jpg paper.pdf [--out work/style] [--n 6]

For each image: the ground (page colour), the ink, the greys, and the few
colours that carry meaning, with how much of the picture each covers. Writes
a swatch strip beside a thumbnail (palette_<name>.png) and palette.json, and
prints a table. For a PDF it first pulls out the embedded images (needs pypdf).

This measures; it does not decide. Which colour means what, and which one is
the turn, is a judgement you make by looking at the figure and reading its
caption. Needs Pillow.
"""
import argparse
import colorsys
import json
import pathlib
import sys

try:
    from PIL import Image, ImageDraw
except ImportError:
    sys.exit("palette.py needs Pillow:  python3 -m pip install pillow")

HUES = ["red", "orange", "yellow", "yellow-green", "green", "blue-green",
        "cyan", "blue", "indigo", "violet", "magenta", "rose"]


def hexs(c):
    return "#%02x%02x%02x" % tuple(int(round(v)) for v in c)


def lum(c):
    def f(v):
        v /= 255
        return v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4
    return .2126 * f(c[0]) + .7152 * f(c[1]) + .0722 * f(c[2])


def chroma(c):
    return (max(c) - min(c)) / 255


def from_pdf(pdf, out):
    try:
        import pypdf
    except ImportError:
        print(f"  {pdf.name}: skipped, reading a PDF needs pypdf (python3 -m pip install pypdf). "
              "Or export the figures as images and pass those.")
        return []
    got = []
    for n, page in enumerate(pypdf.PdfReader(str(pdf)).pages, 1):
        try:
            images = list(page.images)
        except Exception:
            continue
        for k, im in enumerate(images):
            try:
                pic = im.image
            except Exception:
                continue
            if pic is None or min(pic.size) < 300:
                continue                      # logos, icons, rules
            f = out / f"{pdf.stem}_p{n}_{k}.png"
            pic.convert("RGB").save(f)
            got.append(f)
    print(f"  {pdf.name}: {len(got)} figure(s) pulled out into {out}")
    return got


def read(path, n):
    im = Image.open(path).convert("RGBA")
    white = Image.new("RGBA", im.size, (255, 255, 255, 255))
    im = Image.alpha_composite(white, im).convert("RGB")
    im.thumbnail((360, 360))
    w, h = im.size
    px = im.load()
    b = max(2, min(w, h) // 25)                # the ground is whatever the border is made of
    edge = [px[x, y] for x in range(w) for y in list(range(b)) + list(range(h - b, h))]
    edge += [px[x, y] for y in range(h) for x in list(range(b)) + list(range(w - b, w))]
    edge.sort(key=lum)
    ground = edge[len(edge) // 2]

    q = im.quantize(colors=48, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    pal = q.getpalette()
    total = w * h
    cells = sorted(((cnt, tuple(pal[i * 3:i * 3 + 3])) for cnt, i in q.getcolors()), reverse=True)

    greys, bins = [], {}
    for cnt, c in cells:
        share = cnt / total
        if chroma(c) < .16:
            greys.append((share, c))
            continue
        hue = colorsys.rgb_to_hsv(*(v / 255 for v in c))[0]
        k = int((hue * 12 + .5) % 12)
        bins.setdefault(k, []).append((share, c))
    colours = []
    for k, members in bins.items():
        share = sum(s for s, _ in members)
        if share < .004:
            continue
        best = max(members, key=lambda m: chroma(m[1]) * m[0] ** .5)[1]   # the clearest statement of this hue
        colours.append({"hue": HUES[k], "hex": hexs(best), "share": round(share * 100, 1),
                        "loud": round(chroma(best) * share ** .5, 3)})
    colours.sort(key=lambda c: -c["share"])
    colours = colours[:n]

    light = lum(ground) > .35
    inks = [c for s, c in greys if s > .003 and abs(lum(c) - lum(ground)) > .3]
    ink = (min if light else max)(inks, key=lum) if inks else ((0, 0, 0) if light else (255, 255, 255))
    ramp = sorted({hexs(c) for s, c in greys if s > .01}, key=lambda x: lum([int(x[i:i + 2], 16) for i in (1, 3, 5)]))
    return {"file": path.name, "ground": hexs(ground), "is": "light" if light else "dark", "ink": hexs(ink),
            "greys": ramp[:6], "grey_share": round(sum(s for s, _ in greys) * 100),
            "colours": colours}, im


def strip(info, im, out):
    sw = [("ground", info["ground"]), ("ink", info["ink"])] + [(c["hue"], c["hex"]) for c in info["colours"]]
    W, cell = 720, 720 // max(len(sw), 1)
    th = im.copy()
    th.thumbnail((W, 300))
    sheet = Image.new("RGB", (W, th.height + 96), (128, 128, 128))
    sheet.paste(th, ((W - th.width) // 2, 0))
    d = ImageDraw.Draw(sheet)
    for i, (name, hx) in enumerate(sw):
        x = i * cell
        d.rectangle([x, th.height, x + cell - 1, th.height + 60], fill=hx)
        d.text((x + 4, th.height + 64), name, fill=(255, 255, 255))
        d.text((x + 4, th.height + 78), hx, fill=(255, 255, 255))
    f = out / f"palette_{pathlib.Path(info['file']).stem}.png"
    sheet.save(f)
    return f


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("files", nargs="+", help="images, or PDFs to pull images from")
    ap.add_argument("--out", default="work/style", help="where to write swatches and palette.json")
    ap.add_argument("--n", type=int, default=6, help="most colours to report per figure")
    a = ap.parse_args()
    out = pathlib.Path(a.out).expanduser()
    out.mkdir(parents=True, exist_ok=True)

    paths = []
    for f in a.files:
        p = pathlib.Path(f).expanduser()
        if not p.exists():
            print(f"  {f}: not found")
        elif p.suffix.lower() == ".pdf":
            paths += from_pdf(p, out)
        else:
            paths.append(p)
    if not paths:
        return 1

    report = []
    for p in paths:
        try:
            info, im = read(p, a.n)
        except Exception as e:
            print(f"  {p.name}: could not read ({e})")
            continue
        report.append(info)
        f = strip(info, im, out)
        print(f"\n{info['file']}   ground {info['ground']} ({info['is']})   ink {info['ink']}   "
              f"{info['grey_share']}% of the picture is grey or white")
        print("  greys: " + " ".join(info["greys"]))
        for c in info["colours"]:
            print(f"  {c['hex']}  {c['hue']:<13}{c['share']:>5}%   loudness {c['loud']}")
        print(f"  swatches: {f}")

    seen = {}
    for info in report:
        for c in info["colours"]:
            seen.setdefault(c["hue"], []).append(info["file"])
    again = {h: fs for h, fs in seen.items() if len(fs) > 1}
    if again:
        print("\nHues that come back in more than one figure (a colour the authors chose, not an accident):")
        for h, fs in sorted(again.items(), key=lambda kv: -len(kv[1])):
            print(f"  {h}: {len(fs)} figures")
    grounds = {i["is"] for i in report}
    print(f"\nGround: {' and '.join(sorted(grounds))}.  Open the swatch images and look before you choose.")
    (out / "palette.json").write_text(json.dumps(report, indent=1), encoding="utf-8")
    print(f"written: {out / 'palette.json'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
