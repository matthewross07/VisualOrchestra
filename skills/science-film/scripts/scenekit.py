"""scenekit: give a filmkit film a physical subject (a lit block of land with things standing on it) without a 3D renderer.

    cam = Camera((0, 0, 0), 55, az=30+15*t/film.total, el=38, shift=(10, 0))
    slab(c, cam, half=(10, 10), top=lambda x, z: np.stack([...], -1))        # top(x, z) -> colour 0..1 at every point of the ground
    sprites(c, cam, P, size, colour, kind="crown")                            # P (n,3) in world units; drawn far to near
    bloom(c)

Draw in that order. World units are yours; x east, y up, z south. Make 'top' darker under and beside objects, or they will float."""
import math
import numpy as np
from PIL import Image, ImageFilter

ROCK = [(0, .16, (60, 50, 40)), (.16, .5, (50, 47, 47)), (.5, .9, (40, 43, 52)), (.9, 1.35, (31, 36, 48)), (1.35, 1.85, (22, 27, 39))]   # depth from, depth to, colour
def slab(c, cam, half=(10, 10), top=(84/255, 83/255, 75/255), layers=ROCK):
    """A block seen from above: layered sides, then a flat top whose colour can vary from place to place."""
    hx, hz = half
    for n, a, b in (((0, 0, 1), (-hx, hz), (hx, hz)), ((1, 0, 0), (hx, hz), (hx, -hz)), ((0, 0, -1), (hx, -hz), (-hx, -hz)), ((-1, 0, 0), (-hx, -hz), (-hx, hz))):
        if np.dot(n, cam.pos-np.array([n[0]*hx, 0, n[2]*hz])) <= 0: continue
        shade, s = (1.15 if n[0] < 0 or n[2] > 0 else .62), np.linspace(0, 1, 60)
        for d0, d1, col in layers:
            edge = lambda d: np.stack([a[0]+(b[0]-a[0])*s, -d-(.05*np.sin(s*11+d*14+a[0])+.03*np.sin(s*27+d*7))*(0 < d < layers[-1][1]), a[1]+(b[1]-a[1])*s], 1)
            c.poly([tuple(p) for p in np.concatenate([cam.project(edge(d0))[0], cam.project(edge(d1))[0][::-1]])], tuple(np.array(col)*shade))
    q, _ = cam.project([(x, 0, z) for x in (-hx, hx) for z in (-hz, hz)]); x0, x1 = int(max(q[:, 0].min()-3, 0)), int(min(q[:, 0].max()+3, c.W)); y0, y1 = int(max(q[:, 1].min()-3, 0)), int(min(q[:, 1].max()+3, c.H))
    if x1 <= x0 or y1 <= y0: return
    Y, X = np.mgrid[y0:y1, x0:x1].astype(np.float32); sx, sy = (X+.5)/c.W*2-1, 1-(Y+.5)/c.H*2; kx = cam.k*cam.W/cam.H
    d = [cam.fwd[i]+cam.right[i]*sx*kx+cam.up[i]*sy*cam.k for i in range(3)]; r = -cam.pos[1]/d[1]; gx, gz = cam.pos[0]+d[0]*r, cam.pos[2]+d[2]*r; ppu = cam.W/(2*np.median(r)*kx)
    cov = np.clip((hx-abs(gx))*ppu+.5, 0, 1)*np.clip((hz-abs(gz))*ppu+.5, 0, 1); col = np.asarray(top(gx, gz) if callable(top) else top, np.float32); v = c.img[y0:y1, x0:x1]; v += (col-v)*cov[..., None].astype(np.float32)

OS, _master, _cache = 8, {}, {}
def _make(kind, k):
    r = np.random.RandomState(k+3); n = 160; Y, X = np.mgrid[0:n, 0:n]/n; lum, al = np.zeros((n, n)), np.zeros((n, n))
    if kind == "ball":                                                       # cells, molecules, planets
        dx, dy = (X-.5)/.48, (Y-.5)/.48; q = dx*dx+dy*dy; i = q < 1; nz = np.sqrt(np.clip(1-q, 0, 1)); lum[i] = (.25+.85*np.clip(-.45*dx-.6*dy+.66*nz, 0, 1))[i]; al[i] = 1
    else:                                                                    # "crown": a tree as a pile of leaf clumps, lit from the upper left
        core = ((X-.5)/.3)**2+((Y-.5)/.36)**2 < 1; al[core] = 1; lum[core] = .18; tr = (abs(X-.5) < .05) & (Y > .7); al[tr] = 1; lum[tr] = .16; B = []
        for _ in range(46): a, q = r.uniform(0, 6.283), math.sqrt(r.uniform(0, 1)); B.append((.5+.34*q*math.cos(a), .46+.32*q*math.sin(a), r.uniform(.07, .13)))
        for x, y, R in sorted(B, key=lambda b: -b[1]):
            dx, dy = (X-x)/R, (Y-y)/R; i = dx*dx+dy*dy < 1; lum[i] = (np.clip(.62-.95*(x-.5)-1.35*(y-.46), .05, 1.25)*(.78+.42*np.clip(-.5*dx-.7*dy, -.6, 1))*r.uniform(.8, 1.2))[i]; al[i] = 1
    return lum, al
def _sprite(kind, k, s4, fx, fy):
    key = (kind, k, s4, fx, fy)
    if key not in _cache:
        if (kind, k) not in _master: _master[kind, k] = _make(kind, k)
        S = max(4, round(s4/4*OS)); lum, al = [np.asarray(Image.fromarray((q*200).clip(0, 255).astype(np.uint8)).resize((S, int(S*(1.5 if kind == "crown" else 1))), Image.BILINEAR), float)/200 for q in _master[kind, k]]
        h, w = math.ceil(al.shape[0]/OS)+2, math.ceil(S/OS)+2; A = np.zeros((h*OS, w*OS)); B = A.copy(); oy, ox = fy*OS//4, fx*OS//4; A[oy:oy+al.shape[0], ox:ox+S] = al; B[oy:oy+al.shape[0], ox:ox+S] = lum*al
        _cache[key] = tuple(q.reshape(h, OS, w, OS).mean((1, 3))[..., None].astype(np.float32) for q in (A, B))
    return _cache[key]
def sprites(c, cam, P, size, colour, kind="crown"):
    """Thousands of small lit objects, far to near. P (n,3): where each one stands. size: width in world units. colour: 0..1, one or (n,3).
    Placed to a quarter pixel, so nothing jitters as the camera drifts."""
    P = np.atleast_2d(np.asarray(P, float)); n = len(P); size = np.broadcast_to(size, n); colour = np.broadcast_to(np.asarray(colour, np.float32), (n, 3)); xy, z = cam.project(P); ppu = cam.H/(2*z*cam.k); s4 = np.round(size*ppu*4).astype(int)
    for q in np.argsort(-z):
        if s4[q] < 8 or z[q] <= 0: continue
        w = s4[q]/4; X, Y = xy[q, 0]-w/2, xy[q, 1]-w*(1.38 if kind == "crown" else .5); x0, y0 = math.floor(X), math.floor(Y); a, b = _sprite(kind, q % 5 if kind == "crown" else 0, s4[q], int((X-x0)*4), int((Y-y0)*4)); h, v = a.shape[:2]
        l, t, r_, u = max(-x0, 0), max(-y0, 0), min(c.W-x0, v), min(c.H-y0, h)
        if r_ <= l or u <= t: continue
        r = c.img[y0+t:y0+u, x0+l:x0+r_]; r *= 1-a[t:u, l:r_]; r += b[t:u, l:r_]*colour[q]

def bloom(c, strength=.35, threshold=.42, radius=9):
    """Light spills from bright things. Call it before drawing the diagram, or the text will glow too."""
    b = (np.clip(c.img-threshold, 0, 1)*255).astype(np.uint8); c.img += np.asarray(Image.fromarray(b).resize((c.W//4, c.H//4), Image.BOX).filter(ImageFilter.GaussianBlur(radius)).resize((c.W, c.H), Image.BILINEAR), np.float32)/255*strength
