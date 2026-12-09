#!/usr/bin/env python3
"""Same forest. No inside.  Turn: cut a forest into pieces and you can lose its whole middle without losing a tree.
Units: 1 = 100 m. One state (keep, spread, e_out, e_in) drives both the landscape and the bars."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from filmkit import *
from PIL import ImageFilter

film = Film(total=38)
T = dict(birds=.8, clear=4.0, cleared=8.0, bar=8.2, edge=10.6, edged=13.8, cut=18.4, apart=23.2, flood=19.4, flooded=27.4, line=30.4)

# ---------------------------------------------------------------- state
def spread(t): return sm((t-T["cut"])/(T["apart"]-T["cut"]))               # 0 = one block, 1 = 25 pieces 200 m apart
def e_out(t): return sm((t-T["edge"])/(T["edged"]-T["edge"]))               # reach of the block's outside edge, in 100 m
def e_in(t): return sm((t-T["flood"])/(T["flooded"]-T["flood"]))            # reach of the new edges made by cutting
def deep(t):                                                                # exact: hectares farther than the reach from any edge (total is 100 ha)
    return (2*(2-e_out(t)-e_in(t))+3*(2-2*e_in(t)))**2

# ---------------------------------------------------------------- trees: 160 x 160 over 4 km2; the middle 80 x 80 stay, in 25 pieces of 16 x 16
NG, SP = 160, 20/160
gi, gj = [q.ravel() for q in np.meshgrid(np.arange(NG), np.arange(NG))]; idx = np.arange(NG*NG)
HX = -10+(gi+.5+(hashu(idx, 1)-.5)*.75)*SP; HZ = -10+(gj+.5+(hashu(idx, 2)-.5)*.75)*SP
CH = np.maximum(abs(HX), abs(HZ)); KEEP = CH < 5
def piece(x, z):
    i = np.clip(np.floor((x+5)/2), 0, 4); j = np.clip(np.floor((z+5)/2), 0, 4); return i, j, -4+2*i, -4+2*j
def edge_f(x, z, t, soft=.22, n=0):
    """0 deep forest .. 1 edge, for a point at home position x,z in the kept block."""
    i, j, cx, cz = piece(x, z); lx, lz = x-cx, z-cz; eo, ei = e_out(t), e_in(t); f = np.zeros(len(x))
    for d, outer in ((1+lx, i == 0), (1-lx, i == 4), (1+lz, j == 0), (1-lz, j == 4)):
        e = np.where(outer, np.maximum(eo, 0), ei+.14*ss((ei-.8)/.2)); f = np.maximum(f, ss((e-d+n)/soft+.5)*np.minimum(e*4, 1))
    return f
TFALL = np.where(KEEP, 1e9, T["clear"]+(T["cleared"]-T["clear"]-.5)*np.clip(1-(CH-5)/5+(hashu(idx, 3)-.5)*.16, 0, 1))
v = hashu(idx, 4); w = hashu(idx, 5); blotch = .5+.5*np.sin(HX*1.3+np.sin(HZ*.9)*1.5)*np.sin(HZ*1.1+1+np.sin(HX*.7))
GRN = np.stack([34+40*v+20*blotch, 112+46*w+20*blotch, 58+18*v-8*blotch], 1)/255*(.62+.5*hashu(idx, 6))[:, None]
ORG = np.stack([255+30*v, 136+30*w, 44+16*v], 1)/255*(.68+.42*hashu(idx, 6))[:, None]
_g = np.random.RandomState(8).rand(9, 9).astype(np.float32); _b = np.asarray(Image.fromarray(_g).resize((NG, NG), Image.BICUBIC)); _g2 = np.random.RandomState(9).rand(34, 34).astype(np.float32); _b = _b+.4*np.asarray(Image.fromarray(_g2).resize((NG, NG), Image.BICUBIC))
_rel = -(np.gradient(_b, axis=1)+.8*np.gradient(_b, axis=0)); ROLL = (.92+.27*np.clip(_rel/_rel.std(), -1.8, 1.8)).ravel()*(1.08-.012*(HX+HZ))                  # light from the upper left on a rolling canopy
EMERGE = hashu(idx, 10) < .035; GRN *= (ROLL*np.where(EMERGE, 1.25, 1))[:, None]; ORG *= (.9+.15*ROLL)[:, None]
TSIZE = .72+.62*hashu(idx, 7)**1.3+.45*EMERGE; TVAR = (hashu(idx, 8)*5).astype(int)

# ---------------------------------------------------------------- tree sprites: shape x light, at 1/4-pixel offsets so nothing jitters as the camera drifts
OS = 8
def _master(k):
    r = np.random.RandomState(k+3); n = 160; Y, X = np.mgrid[0:n, 0:n]/n; lum = np.zeros((n, n)); al = np.zeros((n, n))
    # a crown is a pile of small leaf clumps, back to front: upper left ones catch the light, gaps and undersides stay dark
    tall = r.uniform(.8, 1.0); B = []
    for _ in range(46):
        a_, q_ = r.uniform(0, 6.283), np.sqrt(r.uniform(0, 1)); B.append((.5+.34*q_*np.cos(a_), .46+.36*tall*q_*np.sin(a_), r.uniform(.07, .13)))
    core = ((X-.5)/.3)**2+((Y-.5)/.36)**2 < 1; al[core] = 1; lum[core] = .18; al[(abs(X-.5) < .05) & (Y > .7)] = 1; lum[(abs(X-.5) < .05) & (Y > .7)] = .16
    for x, y, R in sorted(B, key=lambda b: -b[1]):
        dx, dy = (X-x)/R, (Y-y)/R; q = dx*dx+dy*dy; ins = q < 1; big = np.clip(.62-.95*(x-.5)-1.35*(y-.46), .05, 1.25); L = big*(.78+.42*np.clip(-.5*dx-.7*dy, -.6, 1))*r.uniform(.8, 1.2); lum[ins] = L[ins]; al[ins] = 1
    return lum, al
MASTER = [_master(k) for k in range(5)]; _sp = {}
def sprite(k, size, fx, fy):
    key = (k, size, fx, fy)
    if key not in _sp:
        px = size/4; S = max(4, int(round(px*OS))); lum, al = [np.asarray(Image.fromarray((q*200).clip(0, 255).astype(np.uint8)).resize((S, int(S*1.5)), Image.BILINEAR), float)/200 for q in MASTER[k]]
        h, w_ = int(np.ceil(al.shape[0]/OS))+2, int(np.ceil(px))+2; A = np.zeros((h*OS, w_*OS)); B = A.copy(); oy, ox = fy*OS//4, fx*OS//4
        A[oy:oy+al.shape[0], ox:ox+al.shape[1]] = al; B[oy:oy+al.shape[0], ox:ox+al.shape[1]] = lum*al
        a = A.reshape(h, OS, w_, OS).mean((1, 3)); b = B.reshape(h, OS, w_, OS).mean((1, 3)); _sp[key] = (a[..., None].astype(np.float32), b[..., None].astype(np.float32))
    return _sp[key]
def trees(c, cam, P, size, col, var):
    xy, z = cam.project(P); pxu = cam.W/(2*z*cam.k*cam.W/cam.H); o = np.argsort(-z); sz = np.round(size*pxu*4).astype(int)
    for q in o:
        s4 = sz[q]
        if s4 < 10: continue
        pw = s4/4; X, Y = xy[q, 0]-pw/2, xy[q, 1]-pw*1.38; x0, y0 = int(math.floor(X)), int(math.floor(Y)); a, b = sprite(var[q], s4, int((X-x0)*4), int((Y-y0)*4)); h, w_ = a.shape[:2]
        if x0 < 0 or y0 < 0 or x0+w_ > c.W or y0+h > c.H: continue
        r = c.img[y0:y0+h, x0:x0+w_]; r *= 1-a; r += b*col[q]

# ---------------------------------------------------------------- ground
def _noise(n, cells, seed):
    g = np.random.RandomState(seed).rand(cells, cells).astype(np.float32); return np.asarray(Image.fromarray(g).resize((n, n), Image.BICUBIC))
TX = 2048; TEX = .5*_noise(TX, 40, 1)+.3*_noise(TX, 160, 2)+.25*_noise(TX, 640, 3); TEX = (TEX-TEX.mean())/TEX.std()
def ground(c, cam, t):
    cs, _ = cam.project([(x, 0, z) for x in (-10, 10) for z in (-10, 10)]); x0, x1 = int(max(cs[:, 0].min()-3, 0)), int(min(cs[:, 0].max()+3, c.W)); y0, y1 = int(max(cs[:, 1].min()-3, 0)), int(min(cs[:, 1].max()+3, c.H))
    Y, X = np.mgrid[y0:y1, x0:x1].astype(np.float32); sx = (X+.5)/c.W*2-1; sy = 1-(Y+.5)/c.H*2; kx, ky = cam.k*cam.W/cam.H, cam.k
    d = [cam.fwd[i]+cam.right[i]*sx*kx+cam.up[i]*sy*ky for i in range(3)]; s = -cam.pos[1]/d[1]; gx = cam.pos[0]+d[0]*s; gz = cam.pos[2]+d[2]*s
    ppu = cam.W/(2*np.median(s)*kx); cov = np.clip((10-np.abs(gx))*ppu+.5, 0, 1)*np.clip((10-np.abs(gz))*ppu+.5, 0, 1)
    n = TEX[np.clip(((gz+10)/20*TX).astype(int), 0, TX-1), np.clip(((gx+10)/20*TX).astype(int), 0, TX-1)]
    u = spread(t); k = ss((t-T["clear"])/(T["cleared"]-T["clear"])); half = 10.2-5.2*k
    def prof(q, soft):
        if u < 1e-4: return ss((half-np.abs(q))/soft+.5)
        return sum(ss((1-np.abs(q-(-4+2*i)*(1+u)))/soft+.5) for i in range(5)).clip(0, 1)
    sh = prof(gx, .25)*prof(gz, .25)
    for h in (.25, .5, .75): sh = np.maximum(sh, prof(gx-.75*h, .35)*prof(gz-.45*h, .35)*.95)                    # light comes from the left and behind
    near = prof(gx, 1.6)*prof(gz, 1.6)*.25
    # fallow land: quiet field strips, cool grey-brown so the orange stays the only warm thing
    fx, fz = np.floor((gx+10)/2.857), np.floor((gz+10)/2.5); hv = hashu(fx*7+fz*13, 1, 3).astype(np.float32); fields = (hv-.5)*.34+.05*np.where(hv > .5, np.sin(gx*26), np.sin(gz*26))
    lum = (1+.07*n+fields)*(1-.72*sh)*(1-near)*(.92+.012*(-gx-gz)); col = np.array([84, 83, 75], np.float32)/255
    r = c.img[y0:y1, x0:x1]; r += (lum[..., None]*col-r)*cov[..., None]
LAYERS = [(0, .16, (60, 50, 40)), (.16, .5, (50, 47, 47)), (.5, .9, (40, 43, 52)), (.9, 1.35, (31, 36, 48)), (1.35, 1.85, (22, 27, 39))]
def sides(c, cam):
    for nrm, a, b in (((0, 0, 1), (-10, 10), (10, 10)), ((1, 0, 0), (10, 10), (10, -10)), ((0, 0, -1), (10, -10), (-10, -10)), ((-1, 0, 0), (-10, -10), (-10, 10))):
        if np.dot(nrm, cam.pos-np.array([nrm[0]*10, 0, nrm[2]*10])) <= 0: continue
        shade = 1.15 if nrm[0] < 0 or nrm[2] > 0 else .62
        for y0, y1, col in LAYERS:
            xs = np.linspace(0, 1, 60); line = lambda y, k: [(a[0]+(b[0]-a[0])*s, -y-(.05*np.sin(s*11+k*2+a[0])+.03*np.sin(s*27+k))*(0 < y < 1.8), a[1]+(b[1]-a[1])*s) for s in xs]
            p = np.concatenate([cam.project(line(y0, y0*7))[0], cam.project(line(y1, y1*7))[0][::-1]]); c.poly([tuple(q) for q in p], tuple(np.array(col)*shade), 1)
def bloom(c, k=.35, thr=.42, rad=9):
    b = np.clip(c.img-thr, 0, 1); im = Image.fromarray((b*255).astype(np.uint8)).resize((c.W//4, c.H//4), Image.BOX).filter(ImageFilter.GaussianBlur(rad)).resize((c.W, c.H), Image.BILINEAR); c.img += np.asarray(im, np.float32)/255*k

# ---------------------------------------------------------------- birds (illustrative): each lives above one spot of forest and leaves when that spot becomes edge
NS = 14; _k = np.arange(NS*NS); BX = -9.3+18.6*(_k % NS+.2+.6*hashu(_k, 21))/NS; BZ = -9.3+18.6*(_k//NS+.2+.6*hashu(_k, 22))/NS
_in = np.maximum(abs(BX), abs(BZ)); _ok = ((_in < 3.75) | ((_in > 4.2) & (hashu(_k, 28) < .45))); BX, BZ = BX[_ok], BZ[_ok]; NB = len(BX); bi = np.arange(NB)
BK = np.maximum(abs(BX), abs(BZ)) < 5; BFALL = np.where(BK, 1e9, T["clear"]+(T["cleared"]-T["clear"]-.5)*np.clip(1-(np.maximum(abs(BX), abs(BZ))-5)/5, 0, 1))
def birds(c, cam, t):
    i, j, cx, cz = piece(BX, BZ); u = spread(t); gone = np.where(BK, edge_f(BX, BZ, t, .12), ss((t-BFALL)/.8)); a = (1-gone)*ramp(t, T["birds"], T["birds"]+1.5)
    ph = hashu(bi, 23)*6.283+t*(.9+.5*hashu(bi, 24))*np.where(hashu(bi, 25) > .5, 1, -1); R = .22+.2*hashu(bi, 26); X = np.where(BK, BX+cx*u, BX); Z = np.where(BK, BZ+cz*u, BZ)
    pos = lambda p: np.stack([X+R*np.cos(p), .95+.4*hashu(bi, 27)+gone*1.3+.08*np.sin(p*2), Z+R*np.sin(p)], 1)
    P, z = cam.project(pos(ph)); Q, _ = cam.project(pos(ph+.2*np.where(hashu(bi, 25) > .5, 1, -1))); c.dots(P, BLUE, 6, .22*a)
    for q in range(NB):
        if a[q] < .02: continue
        d = Q[q]-P[q]; d = d/(np.hypot(*d)+1e-6); n = np.array([-d[1], d[0]]); fl = .75+.35*math.sin(t*13+q*1.7); W = 11
        tip1 = P[q]+n*W*fl-d*5; tip2 = P[q]-n*W*fl-d*5; nose = P[q]+d*3
        c.poly([tuple(tip1), tuple(P[q]+n*2+d*2.5), tuple(nose), tuple(P[q]-n*2+d*2.5), tuple(tip2), tuple(P[q]-d*1.5)], (112, 184, 255), a[q])

# ---------------------------------------------------------------- diagram
BX0, BX1 = 1210, 1810; BH = 48
def bar_row(c, y, label, dp, a, words, dim=1):
    if a <= .01: return
    A = a*dim; c.text(BX0, y-22, label, 32, INK, A); xm = BX0+(BX1-BX0)*dp/100*a; xe = BX0+(BX1-BX0)*a
    c.bar(BX0, y, xm-(1.5 if dp < 99.9 else 0), y+BH, GREEN, A, 4); c.bar(xm+(1.5 if dp > .1 else 0), y, xe, y+BH, ORANGE, A, 4)
    W = words*A; c.text(BX0, y+BH+68, f"{dp:.0f}%", 60, INK, W); wd = font(60).getlength("64%") if dp < 99.5 else font(60).getlength("100%")
    c.text(BX0+wd+14, y+BH+68, "deep forest", 30, SOFT, W); c.bar(BX0+wd+16, y+BH+80, BX0+wd+16+165, y+BH+84, GREEN, W, 2)
    c.text(BX1, y+BH+68, "edge", 30, SOFT, W, "rs"); ew = font(30).getlength("edge"); c.bar(BX1-ew, y+BH+80, BX1, y+BH+84, ORANGE, W, 2)

@film.draw
def frame(c, t):
    m = sm((t-T["clear"]-.6)/4.2); cam = Camera((0, -.6, 0), 49+10*m, az=-32+18*t/film.total, el=41, shift=(9.9*m, -.9+.5*m))
    gx0, gy0 = cam.project([(0, 0, 0)])[0][0]; c.glow(gx0, gy0-30, 430, (70, 100, 150), .085)
    sides(c, cam); ground(c, cam, t)
    u = spread(t); _, _, cx, cz = piece(HX, HZ); X = np.where(KEEP, HX+cx*u, HX); Z = np.where(KEEP, HZ+cz*u, HZ); fall = ss((t-TFALL)/.6); on = fall < .99
    f = np.zeros(len(HX)); f[KEEP] = edge_f(HX[KEEP], HZ[KEEP], t, n=(hashu(idx, 9)[KEEP]-.5)*.16); col = GRN*(1-f[:, None])+ORG*f[:, None]
    trees(c, cam, np.stack([X, np.zeros(len(X)), Z], 1)[on], (.245*TSIZE*(1-fall))[on], col[on], TVAR[on]); bloom(c)
    # how far the edge reaches: dashed, because it is an estimate
    k = bump(t, T["edged"]-.6, T["cut"]-.2, .8)
    if k > 0:
        c.line(cam.project([(x, .3, z) for x, z in ((-4, 4), (4, 4), (4, -4), (-4, -4), (-4, 4))])[0], INK, 2.5, .85*k, (9, 8))
        p, q = cam.project([(1.2, .3, 4), (1.2, .3, 5)])[0]; c.line([p, q], INK, 4, k); c.line([q, (q[0]+26, q[1]+58)], INK, 1.5, .8*k); c.text(q[0]+32, q[1]+82, "100 m", 30, INK, k, "ls")
    birds(c, cam, t)
    b = ramp(t, T["bar"], T["bar"]+1.0); w1 = ramp(t, T["edge"]+.6, T["edge"]+1.6); r2 = ramp(t, T["flood"]+.4, T["flood"]+1.6); dim = 1-.55*bump(t, T["cut"], T["line"], .9)
    c.text(BX0, 262, "100 hectares of forest left", 26, MUTED, b, weight="medium")
    d1 = (10-2*e_out(t))**2; bar_row(c, 350, "In one piece", d1, b, w1, dim); bar_row(c, 600, "In 25 pieces", deep(t), r2, r2)
    c.text(BX0, 872, "Same forest. No inside.", 50, INK, ramp(t, T["line"], T["line"]+1))
    c.text(film.W-40, film.H-30, "Geometry exact  ·  100 m edge is a typical reach  ·  trees and birds illustrative", 17, MUTED, ramp(t, 1.2, 2.2)*.9, "rs", tag=True, weight="medium")
    c.fade(ramp(t, 0, 1.2)*(1-ramp(t, film.total-.7, film.total)))

if __name__ == "__main__": film.cli()
