#!/usr/bin/env python3
"""Check a look file, and turn it into the block of tokens a page reads.

    python3 check_look.py work/look.yml                 check it
    python3 check_look.py work/look.yml --css           check it, then print the CSS token block
    python3 check_look.py work/look.yml --page index.html     also check the page really uses it
    python3 check_look.py --from-brand _brand.yml       print a starting look.yml from a brand.yml file

A look is free to be anything. These are the few things that are not free:
text must be readable on its ground, each colour that carries a meaning must
stand off the ground and off the other meanings (also for people who do not
see red and green apart), exactly one meaning is the turn, and every choice
says where it came from.

Exit 1 on an error. Warnings are for you to look at and decide. Standard library only.
"""
import argparse
import pathlib
import re
import sys

AUTHORITY = ("designer", "maker", "source", "subject")
GENERIC = ("serif", "sans-serif", "monospace", "system-ui", "ui-serif", "ui-sans-serif", "ui-monospace", "cursive")


# ---------- a small YAML reader: nested maps, lists of plain items, quoted or bare values ----------
def uncomment(line):
    out, q = [], None
    for i, ch in enumerate(line):
        if q:
            q = None if ch == q else q
        elif ch in "\"'":
            q = ch
        elif ch == "#" and (i == 0 or line[i - 1] in " \t"):
            break
        out.append(ch)
    return "".join(out).rstrip()


def scalar(v):
    v = v.strip()
    if len(v) > 1 and v[0] == v[-1] and v[0] in "\"'":
        return v[1:-1]
    if v in ("true", "yes"):
        return True
    if v in ("false", "no"):
        return False
    return v


def load(text):
    rows = [(len(l) - len(l.lstrip(" ")), l.strip()) for l in map(uncomment, text.splitlines()) if l.strip()]

    def block(i, depth):
        if i < len(rows) and rows[i][1].startswith("- "):
            items = []
            while i < len(rows) and rows[i][0] == depth and rows[i][1].startswith("- "):
                items.append(scalar(rows[i][1][2:]))
                i += 1
            return items, i
        d = {}
        while i < len(rows) and rows[i][0] == depth:
            line = rows[i][1]
            m = re.match(r"([^:]+?):(?:\s+(.*))?$", line)
            if not m:
                raise ValueError(f"cannot read this line: {line!r}")
            key, val = m.group(1).strip(), m.group(2)
            i += 1
            if val is None or val == "":
                if i < len(rows) and rows[i][0] > depth:
                    d[key], i = block(i, rows[i][0])
                else:
                    d[key] = ""
            else:
                d[key] = scalar(val)
        return d, i

    data, _ = block(0, rows[0][0] if rows else 0)
    return data


# ---------- colour ----------
def rgb(v):
    v = str(v).strip()
    m = re.fullmatch(r"#?([0-9a-fA-F]{6})", v)
    if m:
        return tuple(int(m.group(1)[i:i + 2], 16) for i in (0, 2, 4))
    m = re.fullmatch(r"#?([0-9a-fA-F]{3})", v)
    if m:
        return tuple(int(ch * 2, 16) for ch in m.group(1))
    m = re.fullmatch(r"rgba?\(\s*([\d.]+)[,\s]+([\d.]+)[,\s]+([\d.]+).*\)", v)
    if m:
        return tuple(int(float(m.group(i))) for i in (1, 2, 3))
    return None


def lin(c):
    return [v / 255 / 12.92 if v / 255 <= .04045 else ((v / 255 + .055) / 1.055) ** 2.4 for v in c]


def lum(c):
    r, g, b = lin(c)
    return .2126 * r + .7152 * g + .0722 * b


def contrast(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + .05) / (lb + .05)


SIM = {  # Machado, Oliveira & Fernandes (2009), severity 1.0, applied in linear RGB
    "no red cones": ((.152286, 1.052583, -.204868), (.114503, .786281, .099216), (-.003882, -.048116, 1.051998)),
    "no green cones": ((.367322, .860646, -.227968), (.280085, .672501, .047413), (-.011820, .042940, .968881)),
    "no blue cones": ((1.255528, -.076749, -.178779), (-.078411, .930809, .147602), (.004733, .691367, .303900)),
}


def lab(l3):
    r, g, b = [min(1, max(0, v)) for v in l3]
    x = (.4124 * r + .3576 * g + .1805 * b) / .95047
    y = .2126 * r + .7152 * g + .0722 * b
    z = (.0193 * r + .1192 * g + .9505 * b) / 1.08883
    f = lambda t: t ** (1 / 3) if t > .008856 else 7.787 * t + 16 / 116
    return 116 * f(y) - 16, 500 * (f(x) - f(y)), 200 * (f(y) - f(z))


def apart(a, b, m=None):
    la, lb = lin(a), lin(b)
    if m:
        la = [sum(m[i][j] * la[j] for j in range(3)) for i in range(3)]
        lb = [sum(m[i][j] * lb[j] for j in range(3)) for i in range(3)]
    A, B = lab(la), lab(lb)
    return sum((p - q) ** 2 for p, q in zip(A, B)) ** .5


def chroma(c):
    _, a, b = lab(lin(c))
    return (a * a + b * b) ** .5


# ---------- the checks ----------
def check(look):
    err, warn = [], []
    need = lambda cond, msg: err.append(msg) if not cond else None

    need(look.get("name"), "name: give the look a short name")
    need(look.get("authority") in AUTHORITY,
         f"authority: say whose look this is, one of {', '.join(AUTHORITY)}")
    need(look.get("ground") in ("light", "dark"), "ground: light or dark")

    col = look.get("color") if isinstance(look.get("color"), dict) else {}
    c = {}
    for k in ("bg", "ink", "ink2", "ink3"):
        c[k] = rgb(col.get(k, ""))
        need(c[k], f"color.{k}: missing, or not a colour. Put hex colours in quotes: \"#1a2ac8\"")
    if all(c.values()):
        need((lum(c["bg"]) > .35) == (look.get("ground") == "light"),
             f"ground says {look.get('ground')} but color.bg is {'light' if lum(c['bg']) > .35 else 'dark'}")
        for k, least in (("ink", 7), ("ink2", 4.5), ("ink3", 4.5)):
            r = contrast(c[k], c["bg"])
            need(r >= least, f"color.{k} on the ground has contrast {r:.1f}; it needs {least} to be read")

    means = look.get("meanings") if isinstance(look.get("meanings"), dict) else {}
    need(1 <= len(means) <= 4, f"meanings: {len(means)} given. One to four colours carry meaning; a fifth is a second page")
    turns, cols = [], {}
    for name, m in means.items():
        if not isinstance(m, dict):
            err.append(f"meanings.{name}: needs color, means and backup under it")
            continue
        cols[name] = rgb(m.get("color", ""))
        need(cols[name], f"meanings.{name}.color: missing, or not a colour (quote hex colours)")
        need(m.get("means"), f"meanings.{name}.means: say the one thing this colour means")
        need(m.get("backup"), f"meanings.{name}.backup: say what besides colour tells it apart (position, shape, dash, a label)")
        if m.get("turn") is True:
            turns.append(name)
        if cols[name] and c.get("bg"):
            r = contrast(cols[name], c["bg"])
            need(r >= 3, f"meanings.{name} on the ground has contrast {r:.1f}; a mark needs 3 to be seen")
        if cols[name] and c.get("ink") and apart(cols[name], c["ink"]) < 18:
            warn.append(f"meanings.{name} is nearly the text colour; it will read as text, not as a meaning")
    need(len(turns) == 1, f"meanings: exactly one must have turn: true (found {len(turns)}). The turn gets the loudest colour and nothing else may use it")
    names = [n for n in cols if cols[n]]
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            d = apart(cols[a], cols[b])
            if d < 25:
                err.append(f"meanings.{a} and meanings.{b} are too alike (distance {d:.0f}; want 25 or more)")
            for who, m in SIM.items():
                ds = apart(cols[a], cols[b], m)
                if ds < 18:
                    warn.append(f"{a} and {b} look alike to someone with {who} (distance {ds:.0f}). "
                                "The backup has to carry it; check a frame in grey")
    if len(turns) == 1 and cols.get(turns[0]):
        loud = max(names, key=lambda n: chroma(cols[n]))
        if loud != turns[0] and chroma(cols[loud]) > chroma(cols[turns[0]]) * 1.5:
            warn.append(f"the turn ({turns[0]}) is much quieter than {loud}. Look at a frame: does the eye go to {loud} first?")

    typ = look.get("type") if isinstance(look.get("type"), dict) else {}
    for k in ("display", "text"):
        v = str(typ.get(k, ""))
        need(v, f"type.{k}: name a font stack")
        if v:
            need("url(" not in v and "http" not in v, f"type.{k}: no web fonts; the page loads nothing")
            if v.split(",")[-1].strip().strip("\"'") not in GENERIC:
                warn.append(f"type.{k} should end in a generic family (serif, sans-serif, system-ui), "
                            "since the named fonts will not be on every machine")

    fin = look.get("finish") if isinstance(look.get("finish"), dict) else {}
    need(fin.get("land"), "finish.land: say how the land is drawn (dusk, relief, or a finish you will write)")
    need(fin.get("lines"), "finish.lines: say how lines are drawn (glow or ink)")
    voice = look.get("voice") if isinstance(look.get("voice"), dict) else {}
    need(voice.get("register"), "voice.register: say what the words should sound like")
    need(voice.get("sample"), "voice.sample: write one line of the page in this voice")
    for k in ("diagram", "camera"):
        if not look.get(k):
            warn.append(f"{k}: not said. The build will fall back on what the example does")
    b = look.get("borrowed")
    need(isinstance(b, list) and len(b) >= 2,
         "borrowed: list at least two things and where each came from (\"red for novel: Fig. 4\"). "
         "A look with no sources is a default in disguise")
    return err, warn, c, cols


def css(look, c, cols):
    fin, typ, col = look.get("finish", {}), look.get("type", {}), look.get("color", {})
    r = lambda v: "rgb(%d,%d,%d)" % v
    soft = lambda a: "rgba(%d,%d,%d,%s)" % (*c["ink3"], a)
    block = fin.get("block", "strata")
    lines = [f" --bg:{r(c['bg'])}; --ink:{r(c['ink'])}; --ink2:{r(c['ink2'])}; --ink3:{r(c['ink3'])};",
             f" --track:{soft('.16')}; --edge:{soft('.4')};"]
    for name, v in cols.items():
        m = look["meanings"][name]
        lines.append(f" --{name}:{r(v)};".ljust(40) + f"/* {m.get('means', '')}{' (the turn)' if m.get('turn') is True else ''} */")
    drop = rgb(col.get("drop", "")) or c["ink"]
    lines += [f" --drop:{r(drop)};",
              f" --display:{typ.get('display')}; --display-weight:{typ.get('display-weight', 600)}; --text:{typ.get('text')};",
              f" --round:{fin.get('corners', '4px')}; --bar-h:{fin.get('bar', '10px')}; --bar-r:{fin.get('bar-corners', '0px')};",
              f" --finish:{fin.get('land')}; --lines:{fin.get('lines')}; --wall:{r(rgb(block)) if rgb(block) else block}; --floor:{fin.get('floor', 'none')};",
              f" color-scheme:{look.get('ground')}}}"]
    return f":root{{  /* {look.get('name')}: {look.get('from', '')} */\n" + "\n".join(lines)


def page_uses(page, c, cols):
    text = pathlib.Path(page).read_text(encoding="utf-8", errors="replace")
    found = {}
    for m in re.finditer(r"--([\w-]+)\s*:\s*(rgb\([^)]*\)|#[0-9a-fA-F]{3,6})", text):
        found.setdefault(m.group(1), set()).add(rgb(m.group(2)))
    missing = []
    for k, v in list(c.items()) + list(cols.items()):
        if v and v not in found.get(k, ()):
            have = ", ".join("rgb(%d,%d,%d)" % x for x in sorted(found.get(k, ()))) or "absent"
            missing.append(f"--{k} in the page is {have}; the look says rgb(%d,%d,%d)" % v)
    return missing


def from_brand(path):
    b = load(pathlib.Path(path).read_text(encoding="utf-8"))
    col = b.get("color", {}) if isinstance(b.get("color"), dict) else {}
    pal = col.get("palette", {}) if isinstance(col.get("palette"), dict) else {}
    get = lambda k, d: pal.get(col.get(k), col.get(k)) or d
    typ = b.get("typography", {}) if isinstance(b.get("typography"), dict) else {}
    fam = lambda k: (typ.get(k, {}).get("family") if isinstance(typ.get(k), dict) else typ.get(k)) or ""
    bg, fg = get("background", "#ffffff"), get("foreground", "#111111")
    out = [f"# started from {pathlib.Path(path).name}; fill in the rest, then run check_look.py on it",
           "name: brand", "authority: designer", f"from: \"{pathlib.Path(path).name}\"",
           f"ground: {'light' if lum(rgb(bg) or (255, 255, 255)) > .35 else 'dark'}",
           "color:", f"  bg: \"{bg}\"", f"  ink: \"{fg}\"", f"  ink2: \"{fg}\"   # soften", f"  ink3: \"{fg}\"   # soften more",
           "meanings:        # choose from the brand palette below; one of them is the turn"]
    for k in ("primary", "secondary", "tertiary"):
        if col.get(k):
            out.append(f"  # {k}: \"{get(k, '')}\"")
    for k, v in pal.items():
        out.append(f"  # palette.{k}: \"{v}\"")
    out += ["type:", f"  display: '{fam('headings') or fam('base')}, sans-serif'", f"  text: '{fam('base')}, sans-serif'"]
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("look", nargs="?", help="work/look.yml")
    ap.add_argument("--css", action="store_true", help="print the token block for the page")
    ap.add_argument("--page", help="a built page; check it carries this look's colours")
    ap.add_argument("--from-brand", metavar="_brand.yml", help="print a starting look.yml from a brand.yml file")
    a = ap.parse_args()
    if a.from_brand:
        print(from_brand(a.from_brand))
        return 0
    if not a.look:
        ap.error("give a look file")
    try:
        look = load(pathlib.Path(a.look).expanduser().read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        print(f"could not read {a.look}: {e}")
        return 1
    err, warn, c, cols = check(look)
    if a.page and not err:
        err += page_uses(a.page, c, cols)
    for w in warn:
        print("look:  " + w)
    for e in err:
        print("FIX:   " + e)
    if err:
        print(f"\n{len(err)} to fix, {len(warn)} to look at")
        return 1
    if all(c.values()):
        print(f"ok: {look.get('name')} ({look.get('ground')} ground, {len(cols)} meaning{'s' * (len(cols) != 1)}; "
              f"text contrast {contrast(c['ink'], c['bg']):.1f}, small print {contrast(c['ink3'], c['bg']):.1f})"
              + (f"; {len(warn)} to look at" if warn else ""))
    if a.css:
        print("\n" + css(look, c, cols))
    return 0


if __name__ == "__main__":
    sys.exit(main())
