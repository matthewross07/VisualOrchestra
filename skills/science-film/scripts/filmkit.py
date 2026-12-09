"""filmkit: a small engine for short, narratable science films. Needs Python 3.9+, numpy, Pillow, and ffmpeg on the PATH.

    from filmkit import *
    film = Film(total=20)                          # seconds; 1920x1080 at 30 fps
    @film.draw
    def frame(c, t):                               # c: Canvas, t: seconds
        c.text(200, 200, "Hello", 60, alpha=ramp(t, 1, 2))
    if __name__ == "__main__": film.cli()

    python myfilm.py sheet 1 5 9 14                contact sheet of those moments (sheet.png); look at this first
    python myfilm.py check                         layout audit: collisions, off-frame, too small, too faint, missing characters, too many words
    python myfilm.py narration NARRATION.md        can a person say the script in the time the film allows?
    python myfilm.py draft out.mp4                 half size, 15 fps
    python myfilm.py final out.mp4                 full quality; refuses to overwrite, fails loudly if the film comes out short
    python myfilm.py videosheet out.mp4            contact sheet from the finished file (final_sheet.png)
"""
import os, re, sys, math, shutil, signal, tempfile, subprocess
for _v in ("OMP", "OPENBLAS", "MKL", "VECLIB_MAXIMUM", "NUMEXPR"): os.environ.setdefault(_v+("_THREADS" if "MAX" in _v else "_NUM_THREADS"), "1")      # many processes, one thread each; must come before numpy
import numpy as np
from PIL import Image, ImageDraw, ImageFont

# ---------------------------------------------------------------- look: dark surface, quiet greys, three colours that stay apart for colour-blind viewers
BG, INK, SOFT, MUTED, AXIS = (7, 11, 20), (234, 240, 250), (190, 200, 218), (140, 155, 181), (70, 84, 112)
BLUE, GREEN, ORANGE = (60, 154, 240), (79, 176, 106), (224, 120, 42)

# ---------------------------------------------------------------- time
def clamp(x): return np.clip(x, 0, 1)
def ss(x): x = clamp(x); return x*x*(3-2*x)                                # smooth start and stop
def sm(x): x = clamp(x); return x*x*x*(x*(6*x-15)+10)                      # smoother: for state changes and camera moves
def ramp(t, a, b): return ss((t-a)/(b-a))                                  # 0 before a, 1 after b
def bump(t, a, b, e=.6): return ramp(t, a, a+e)*(1-ramp(t, b-e, b))        # fades in at a, out by b
def hashu(i, k=0, s=0):
    """Repeatable random numbers in [0,1): the same particle does the same thing in every frame, however frames are split between processes."""
    q = lambda x: np.round(np.asarray(x, float)*1024).astype(np.int64).astype(np.uint64)
    with np.errstate(over="ignore"):
        v = q(i)*np.uint64(0x9E3779B97F4A7C15)+q(k)*np.uint64(0xC2B2AE3D27D4EB4F)+q(s)*np.uint64(0x165667B19E3779F9)
        for a, m in ((30, 0xBF58476D1CE4E5B9), (27, 0x94D049BB133111EB)): v = (v ^ (v >> np.uint64(a)))*np.uint64(m)
    return (v ^ (v >> np.uint64(31))).astype(np.float64)/2.0**64

# ---------------------------------------------------------------- fonts
_FONTS = [("/System/Library/Fonts/Avenir Next.ttc", dict(bold=0, demi=2, medium=5, regular=7))] + [
    (d+f, w) for d in ("/usr/share/fonts/truetype/inter/", "/usr/share/fonts/opentype/inter/", "/usr/share/fonts/truetype/dejavu/", "/usr/share/fonts/truetype/liberation/", "C:/Windows/Fonts/")
    for f, w in (("Inter-Medium.otf", {}), ("DejaVuSans.ttf", {}), ("LiberationSans-Regular.ttf", {}), ("segoeui.ttf", {}))]
_cache = {}
def font(size, weight="demi"):
    key = (int(size), weight)
    if key not in _cache:
        env = os.environ.get("FILMKIT_FONT")
        for path, idx in ([(env, {})] if env else [])+_FONTS:
            if path and os.path.exists(path): _cache[key] = ImageFont.truetype(path, int(size), index=idx.get(weight, 0)); break
        else: _cache[key] = ImageFont.load_default(int(size))
    return _cache[key]

def missing_glyphs(string, weight="demi"):
    f = font(40, weight); blank = bytes(f.getmask("\U0010FFFD")); return sorted({ch for ch in string if not ch.isspace() and bytes(f.getmask(ch)) == blank})

class Camera:
    """A perspective camera orbiting a target. x east, y up, z south. project(points[n,3]) -> pixel xy, depth."""
    def __init__(s, target, dist, az=30, el=30, fov=27, size=(1920, 1080), shift=(0, 0)):
        a, e = math.radians(az), math.radians(el); f = np.array([-math.sin(a)*math.cos(e), math.sin(e), math.cos(a)*math.cos(e)])
        s.right = np.array([math.cos(a), 0, math.sin(a)]); s.fwd = -f; s.up = np.cross(s.right, s.fwd); s.pos = np.array(target, float)+f*dist+s.right*shift[0]+s.up*shift[1]; s.k = math.tan(math.radians(fov)/2); s.W, s.H = size
    def project(s, p):
        d = np.atleast_2d(np.asarray(p, float))-s.pos; z = d@s.fwd
        return np.stack([(d@s.right/(z*s.k*s.W/s.H)*.5+.5)*s.W, (.5-d@s.up/(z*s.k)*.5)*s.H], -1), z

class Canvas:
    SS = 3                                                                  # supersampling for crisp edges
    def __init__(s, W, H): s.W, s.H = W, H; s.img = np.broadcast_to(np.array(BG, np.float32)/255, (H, W, 3)).copy(); s.log = []
    # every shape is drawn as a coverage mask over its own bounding box, then blended
    def _blend(s, x0, y0, cov, col, a):
        h, w = cov.shape; X0, Y0, X1, Y1 = max(x0, 0), max(y0, 0), min(x0+w, s.W), min(y0+h, s.H)
        if X1 <= X0 or Y1 <= Y0: return
        r = s.img[Y0:Y1, X0:X1]; k = cov[Y0-y0:Y1-y0, X0-x0:X1-x0, None]*float(a); r += (np.array(col, np.float32)/255-r)*k
    def _shape(s, xs, ys, pad, fn, col, a):
        if a <= .004 or not np.isfinite([*xs, *ys]).all(): return
        x0, x1 = int(max(min(xs)-pad, -50)), int(min(max(xs)+pad, s.W+50))+2; y0, y1 = int(max(min(ys)-pad, -50)), int(min(max(ys)+pad, s.H+50))+2
        if x1 <= x0 or y1 <= y0: return
        m = Image.new("L", ((x1-x0)*s.SS, (y1-y0)*s.SS), 0); fn(ImageDraw.Draw(m), lambda x, y: ((x-x0)*s.SS, (y-y0)*s.SS)); s._blend(x0, y0, np.asarray(m.resize((x1-x0, y1-y0), Image.BOX), np.float32)/255, col, a)
    def line(s, pts, col=INK, width=3, alpha=1, dash=None):
        """dash=(on, off) in pixels. Dashed is a good way to show 'estimated' or 'hypothetical'."""
        pts = [(float(x), float(y)) for x, y in pts]
        if len(pts) < 2: return
        segs = [pts]
        if dash:
            on, off = dash; segs, cur, u = [], [pts[0]], 0.0
            for (x0, y0), (x1, y1) in zip(pts[:-1], pts[1:]):
                L = math.hypot(x1-x0, y1-y0); d = 0.0
                while L-d > 1e-6:
                    drawing = (u % (on+off)) < on; step = min(L-d, (on if drawing else on+off)-(u % (on+off)) or on); d += step; u += step; p = (x0+(x1-x0)*d/L, y0+(y1-y0)*d/L)
                    if drawing:
                        cur.append(p)
                        if u % (on+off) >= on-1e-6: segs.append(cur); cur = []
                    else: cur = [p]
            if len(cur) > 1: segs.append(cur)
        def fn(d, f):
            for g in segs:
                if len(g) > 1: d.line([f(*p) for p in g], fill=255, width=max(1, int(round(width*s.SS))), joint="curve")
        s._shape([p[0] for p in pts], [p[1] for p in pts], width+2, fn, col, alpha)
    def poly(s, pts, col, alpha=1): s._shape([p[0] for p in pts], [p[1] for p in pts], 2, lambda d, f: d.polygon([f(*p) for p in pts], fill=255), col, alpha)
    def bar(s, x0, y0, x1, y1, col, alpha=1, radius=4):
        if x1-x0 > .4 and y1-y0 > .4: s._shape([x0, x1], [y0, y1], 2, lambda d, f: d.rounded_rectangle([f(x0, y0), f(x1, y1)], radius=min(radius, (x1-x0)/2, (y1-y0)/2)*s.SS, fill=255), col, alpha)
    def outline(s, x0, y0, x1, y1, col, width=2.5, alpha=1, dash=None): s.line([(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)], col, width, alpha, dash)
    def circle(s, x, y, r, col, alpha=1, width=0): s._shape([x-r, x+r], [y-r, y+r], 2, lambda d, f: d.ellipse([f(x-r, y-r), f(x+r, y+r)], fill=None if width else 255, outline=255 if width else None, width=int(width*s.SS)), col, alpha)
    def dots(s, xy, col, sigma=2.0, alpha=1.0):
        """Many soft glowing dots (n,2). They add light, so crowds look brighter. alpha may be one number or one per dot."""
        xy = np.atleast_2d(np.asarray(xy, float)); a = np.broadcast_to(np.asarray(alpha, float), len(xy)); R = int(math.ceil(3*sigma)); ok = (xy[:, 0] > R) & (xy[:, 0] < s.W-R-1) & (xy[:, 1] > R) & (xy[:, 1] < s.H-R-1) & (a > 1e-3); xy, a = xy[ok], a[ok]
        if not len(xy): return
        o = np.arange(-R, R+1); ix = np.floor(xy).astype(int); f = xy-ix; gx = np.exp(-((o[None]-f[:, :1])/sigma)**2/2); gy = np.exp(-((o[None]-f[:, 1:])/sigma)**2/2); buf = np.zeros((s.H, s.W), np.float32)
        np.add.at(buf, ((ix[:, 1, None]+o[None])[:, :, None], (ix[:, 0, None]+o[None])[:, None, :]), (gy[:, :, None]*gx[:, None, :]*a[:, None, None]).astype(np.float32)); s.img += buf[..., None]*np.array(col, np.float32)/255
    def glow(s, x, y, r, col, alpha=.3):
        Y, X = np.mgrid[0:s.H, 0:s.W].astype(np.float32); s.img += (np.exp(-((X-x)**2+(Y-y)**2)/(2*r*r))*alpha)[..., None]*np.array(col, np.float32)/255
    def picture(s, rgb, x=0, y=0, mask=None, alpha=1):
        """Place a rendered layer: rgb float 0..1 (h,w,3) and an optional coverage mask (h,w). This is how frames from any 3D renderer come in."""
        h, w = rgb.shape[:2]; k = (np.ones((h, w), np.float32) if mask is None else mask)[..., None]*alpha; r = s.img[y:y+h, x:x+w]; r += (rgb-r)*k
    def text(s, x, y, string, size=28, col=INK, alpha=1.0, anchor="ls", weight="demi", tag=False):
        """anchor is Pillow's: l/m/r then a/m/s (top, middle, baseline). tag=True marks small print that the layout audit should let be small."""
        if alpha <= .01 or not string: return
        f = font(size, weight); bb = f.getbbox(string, anchor=anchor); x0, y0 = int(math.floor(x+bb[0]))-2, int(math.floor(y+bb[1]))-2; w, h = int(bb[2]-bb[0])+6, int(bb[3]-bb[1])+6
        under = s.img[max(y0, 0):max(y0+h, 0), max(x0, 0):max(x0+w, 0)]; s.log.append(dict(s=string, w=weight, box=(x0+2, y0+2, x0+w-4, y0+h-4), size=size, a=float(alpha), col=col, tag=tag, under=under.mean((0, 1)).copy() if under.size else np.zeros(3)))
        m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).text((x-x0, y-y0), string, font=f, fill=255, anchor=anchor); s._blend(x0, y0, np.asarray(m, np.float32)/255, col, alpha)
    def fade(s, k): b = np.array(BG, np.float32)/255; s.img = b+(s.img-b)*float(k)                             # k=0 is the empty background
    def out(s, seed=0): return np.clip(s.img*255+np.random.RandomState(seed % 99991).rand(s.H, s.W, 1)-.5, 0, 255).round().astype(np.uint8)      # dithered, so dark gradients do not band

def _lum(c): c = np.asarray(c, float); c = np.where(c <= .04045, c/12.92, ((c+.055)/1.055)**2.4); return float(c@[.2126, .7152, .0722])
def _contrast(a, b): a, b = sorted((_lum(a), _lum(b))); return (b+.05)/(a+.05)

class Film:
    def __init__(s, total, size=(1920, 1080), fps=30): s.total, (s.W, s.H), s.fps, s.fn = float(total), size, fps, None
    def draw(s, fn): s.fn = fn; return fn
    def canvas(s, t): c = Canvas(s.W, s.H); s.fn(c, float(t)); return c
    def frame(s, t): return s.canvas(t).out(int(t*1000))
    def sheet(s, ts, out="sheet.png", cols=2):
        ims = [Image.fromarray(s.frame(t)) for t in ts]
        if len(ims) == 1: ims[0].save(out)
        else:
            w = 960; h = round(w*s.H/s.W); rows = math.ceil(len(ims)/cols); g = Image.new("RGB", (w*cols, h*rows), BG)
            for k, i in enumerate(ims): g.paste(i.resize((w, h), Image.LANCZOS), (k % cols*w, k//cols*h))
            g.save(out)
        print("wrote", out)
    def check(s, step=.5):
        """Layout audit. Each problem is listed once, with the first moment it happens."""
        found = {}; note = lambda key, t, msg: found.setdefault(key, (t, msg)); peak = (0, 0)
        for t in np.arange(step/2, s.total, step):
            L = [q for q in s.canvas(t).log if q["a"] > .3]; words = sum(len(q["s"].split()) for q in L if not q["tag"]); peak = max(peak, (words, t))
            for q in L:
                x0, y0, x1, y1 = q["box"]; n = q["s"][:40]
                if x0 < 16 or y0 < 12 or x1 > s.W-16 or y1 > s.H-12: note(("edge", n), t, f'"{n}" is at or past the edge of the frame')
                if q["size"] < (15 if q["tag"] else 20)*s.H/1080: note(("small", n), t, f'"{n}" is {q["size"]} px; under 20 is hard to read in a room')
                if missing_glyphs(q["s"], q["w"]): note(("glyph", n), t, f'"{n}" has characters this font cannot draw: {" ".join(missing_glyphs(q["s"], q["w"]))}')
                if q["a"] > .9 and _contrast(np.array(q["col"])/255, np.clip(q["under"], 0, 1)) < 3: note(("faint", n), t, f'"{n}" has low contrast with what is behind it')
            for i, p in enumerate(L):
                for q in L[i+1:]:
                    ox = min(p["box"][2], q["box"][2])-max(p["box"][0], q["box"][0]); oy = min(p["box"][3], q["box"][3])-max(p["box"][1], q["box"][1])
                    if ox > 2 and oy > 2: note(("hit", p["s"][:24], q["s"][:24]), t, f'"{p["s"][:24]}" and "{q["s"][:24]}" overlap')
        for t, m in sorted(found.values()): print(f"  {t:6.2f}s  {m}")
        print(f"{len(found)} layout problem(s). Most words on screen at once: {peak[0]} (at {peak[1]:.1f}s); aim for under 25."); return len(found)
    def narration(s, path, wps=2.8):
        """Read a Markdown table whose first column is m:ss and whose last column is the spoken line."""
        rows = []
        for l in open(path, encoding="utf-8"):
            m = re.match(r"\s*\|\s*(\d+):(\d+(?:\.\d+)?)\s*\|", l)
            if m: rows.append((int(m[1])*60+float(m[2]), l.strip().strip("|").split("|")[-1].strip().strip('"“”')))
        bad = 0
        for (t, say), nxt in zip(rows, [r[0] for r in rows[1:]]+[s.total]):
            n = len(say.split()); room = max(nxt-t, .1); r = n/room; flag = r > wps; bad += flag; print(f"  {t:5.1f}s  {n:3d} words in {room:4.1f}s = {r:.1f}/s {'  <- too fast' if flag else ''}")
        print(f"{sum(len(r[1].split()) for r in rows)} words, {bad} line(s) faster than {wps} words a second."); return bad
    def render(s, out, draft=False, workers=None):
        """Split the film between separate processes, each in its own private folder, so a cancelled render can never damage the next one."""
        if os.path.exists(out): sys.exit(f"{out} already exists. Choose a new name.")
        if not shutil.which("ffmpeg"): sys.exit("ffmpeg is not installed.")
        fps = 15 if draft else s.fps; n = round(s.total*fps); k = max(1, min(workers or max(1, (os.cpu_count() or 2)-2), math.ceil(n/8))); tmp = tempfile.mkdtemp(prefix="filmkit_"); edges = np.linspace(0, n, k+1).round().astype(int); scale = "960:-2" if draft else f"{s.W}:{s.H}"
        ps = []; signal.signal(signal.SIGTERM, lambda *_: sys.exit("Cancelled."))        # so a cancelled render still cleans up below
        try:
            ps += [subprocess.Popen([sys.executable, os.path.abspath(sys.argv[0]), "_chunk", f"{tmp}/{i:03d}.mkv", str(a), str(b), str(fps)]) for i, (a, b) in enumerate(zip(edges[:-1], edges[1:]))]
            if any([p.wait() for p in ps]): sys.exit("A render process failed; see the error above. No film was written.")
            with open(tmp+"/list.txt", "w") as f: f.writelines(f"file '{tmp}/{i:03d}.mkv'\n" for i in range(k))
            subprocess.run(["ffmpeg", "-v", "error", "-n", "-f", "concat", "-safe", "0", "-i", tmp+"/list.txt", "-vf", f"scale={scale}:out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-preset", "medium", "-crf", "23" if draft else "16", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", out], check=True)
        finally:
            for p in ps:
                if p.poll() is None: p.terminate()
            shutil.rmtree(tmp, ignore_errors=True)
        d = subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", out], capture_output=True, text=True).stdout.strip().strip(",")
        if int(d) != n: sys.exit(f"PROBLEM: {out} has {d} frames; it should have {n}. Do not deliver it.")
        print(f"wrote {out}: {n} frames, {n/fps:.1f} s")
    def _chunk(s, out, a, b, fps):
        ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{s.W}x{s.H}", "-r", str(fps), "-i", "-", "-c:v", "libx264rgb", "-preset", "ultrafast", "-qp", "0", out], stdin=subprocess.PIPE)
        for k in range(a, b): ff.stdin.write(s.frame(k/fps).tobytes())
        ff.stdin.close()
        if ff.wait(): sys.exit(1)
    def videosheet(s, video, n=10, out="final_sheet.png"):
        """A contact sheet from the finished file, to check what will actually be delivered."""
        d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", video], capture_output=True, text=True, check=True).stdout)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(d/n/2), "-i", video, "-vf", f"fps={n/d},scale=960:-2,tile=2x{math.ceil(n/2)}", "-frames:v", "1", out], check=True); print(f"wrote {out}; {video} is {d:.1f} s")
    def cli(s):
        a = sys.argv[1:]
        if not a: print(__doc__); return
        if a[0] == "sheet": s.sheet([float(x) for x in a[1:]] or list(np.linspace(s.total*.06, s.total*.94, 8)))
        elif a[0] == "check": sys.exit(min(s.check(), 1))
        elif a[0] == "narration": sys.exit(min(s.narration(a[1]), 1))
        elif a[0] in ("draft", "final"): s.render(a[1], a[0] == "draft")
        elif a[0] == "videosheet": s.videosheet(a[1])
        elif a[0] == "_chunk": s._chunk(a[1], int(a[2]), int(a[3]), int(a[4]))
        else: print(__doc__)
