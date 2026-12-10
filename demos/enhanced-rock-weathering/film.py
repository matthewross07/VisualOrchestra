#!/usr/bin/env python3
"""Enhanced rock weathering: dissolved is not delivered. A 60-second silent film.

One state drives both sides: every bead has four fixed moments (born, stuck, freed, out).
The picture draws where each bead is; the diagram counts how many are born and how many are out.
The field, the beads and the curves are invented. Every number in the words has its source in NARRATION.md.

    python3 film.py sheet 2 8 14 20 25 32 37 43 49 56
    python3 film.py check
    python3 film.py narration NARRATION.md
    python3 film.py final out.mp4
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "skills", "science-film", "scripts"))
from filmkit import *
from scenekit import slab, bloom

film = Film(total=60)
T = dict(slide=3.4, idea=4.3, spread=10.5, path=17.2, trial=22.2, turn=28.2, lab=29.6, model=34.7, small=40.2, goal=46.2, end=52.3)   # every beat lives here

# ---------------------------------------------------------------- the look (work/look.yml)
HELD = ORANGE                                             # the turn: released by the rock, still held in the soil
WATER = BLUE                                              # carbon that water is carrying out
CROP = GREEN                                              # the crop
STONE, DUST, AIR = (150, 156, 166), (214, 216, 220), (190, 200, 218)
SOIL = [(0, 1.7, (80, 61, 44)), (1.7, 3.4, (63, 50, 41)), (3.4, 4.9, (50, 44, 42)), (4.9, 5.6, (30, 50, 78)), (5.6, 6.2, (22, 27, 39))]   # depth from, to, colour; the fourth is the wet layer
HX, HZ, WET = 10.0, 5.0, 5.25

# ---------------------------------------------------------------- the state: grains and beads, fixed in advance
NG = 170
gi = np.arange(NG)
gx = -9.4+18.8*hashu(gi, 1); gd = .14+1.4*hashu(gi, 2)
g_on = T["spread"]+(gx+HX)/(2*HX)*3.0+.5                   # the spreader passes left to right
bi = np.arange(NG*2); bg = bi//2                           # two beads a grain
born = g_on[bg]+.6-np.log(1-hashu(bi, 3))*14.0
sx = np.clip(gx[bg]+(hashu(bi, 4)-.5)*1.4, -9.6, 9.6); sd = 1.95+2.6*hashu(bi, 5)
hold = np.where(hashu(bi, 6) < .06, .3, 3.0-np.log(1-hashu(bi, 7))*80.0)   # a few pass straight through; most wait
x0, d0 = gx[bg], gd[bg]
# a few old stones, for the slow natural version
SX, SD = np.array([-6.6, -1.4, 3.3, 7.2]), np.array([2.3, 3.0, 2.0, 2.8])
ni = np.arange(18); ns = ni % 4
n_born = np.where(ni < 8, 4.6+ni*1.15+.5*hashu(ni, 8), 14+44*hashu(ni, 9))
born = np.concatenate([born, n_born]); x0 = np.concatenate([x0, SX[ns]+.25*(hashu(ni, 10)-.5)]); d0 = np.concatenate([d0, SD[ns]+.2])
sx = np.concatenate([sx, SX[ns]+(hashu(ni, 11)-.5)*1.2]); sd = np.concatenate([sd, SD[ns]+1.0+.8*hashu(ni, 12)]); hold = np.concatenate([hold, np.full(18, .2)])
CRUSHED = np.arange(len(born)) < NG*2                      # the diagram counts only the spread rock
SINK, DROP, SPEED = 2.2, 1.4, 2.6
stuck = born+SINK; freed = stuck+hold; wet = freed+DROP; out = wet+(HX-sx)/SPEED
mx, my = -11+22*hashu(np.arange(len(born)), 13), 2.5+5*hashu(np.arange(len(born)), 14)      # where each bead's CO2 comes down from

def weathered(u): return float((born[CRUSHED] <= u).mean())
def carried(u): return float((out[CRUSHED] <= u).mean())

def beads(t):
    """Where every bead is at time t: x, depth, alpha, and whether it is sitting still."""
    k = sm((t-born)/SINK); x = x0+(sx-x0)*k; d = d0+(sd-d0)*k
    d = d+(WET-sd)*ss((t-freed)/DROP); x = x+np.clip(t-wet, 0, None)*SPEED*(t >= wet)
    q = np.clip((t-out)/1.2, 0, 1); x = np.where(t >= out, HX+.9*q, x); d = np.where(t >= out, WET+3*q*q, d)
    a = (t >= born)*(1-q); held = (t >= stuck) & (t < freed)
    return x, d, a, held

# ---------------------------------------------------------------- scenery
ri = np.arange(110); rx, rz, rp = -11.5+23*hashu(ri, 20), -HZ+2*HZ*hashu(ri, 21), hashu(ri, 22)
ci = np.arange(7*52); cx = -9.6+(ci % 52)*.376+.08*(hashu(ci, 30)-.5); cz = -4.2+(ci//52)*1.4+.06*(hashu(ci, 31)-.5)
ccol = np.array(CROP, float)[None]/255*(.75+.5*hashu(ci, 32))[:, None]
tips = [None]*3
mi = np.arange(60); ax, ay, ap = -12+24*hashu(mi, 40), 1.2+6.5*hashu(mi, 41), hashu(mi, 42)

def spread_at(x, t): return ramp(t, T["spread"]+(x+HX)/(2*HX)*3.0, T["spread"]+(x+HX)/(2*HX)*3.0+.9)

def ground(t):
    def top(x, z):
        row = .5+.5*np.cos((z+4.2)/1.4*2*np.pi)                                     # crop rows run east-west
        base = np.stack([.30-.06*row, .235-.04*row, .17-.03*row], -1)
        cell = hashu(np.floor(x*11), np.floor(z*11), 50); dust = (.25+.75*cell)*spread_at(x, t)
        return (base+(np.array(DUST)/255*.8-base)*dust[..., None]*.62).astype(np.float32)
    return top

X0, X1, Y0, Y1 = 1230, 1840, 730, 480                                                # the diagram
U0, U1 = T["spread"], 60.0
px = lambda u: X0+(X1-X0)*(u-U0)/(U1-U0)
py = lambda f: Y0+(Y1-Y0)*f
COLX = 1210

LINES = [  # start, end, the line, the smaller line(s), small print
    (T["idea"], T["spread"]-.2, ["Rain and rock take CO2", "out of the air."], ["Slowly. It is part of Earth's carbon cycle."], ""),
    (T["spread"]+.3, T["path"]-.3, ["Crush the rock.", "Spread it on farms."], ["More surface, faster weathering.", "That is the idea."], ""),
    (T["path"], T["trial"]-.3, ["Water should carry", "the carbon to the sea."], ["Stored there for 10,000 years or longer."], "Cascade Climate 2025"),
    (T["trial"], T["turn"]-.3, ["Trials measure", "the rock dissolving."], ["Illinois, 4 years of basalt:", "10.5 ± 3.8 t CO2 per hectare, as a potential"], "Beerling et al. 2024, PNAS"),
    (T["turn"], T["small"]-.3, ["But dissolved", "is not delivered."], [], ""),
    (T["small"], T["goal"]-.3, ["So far, it is small."], ["Verified removed, 2025: about 3,800 tonnes", "World emissions, 2025: about 43 billion tonnes"], "State of CDR 2026 · Global Carbon Budget 2026"),
    (T["goal"], T["end"]-.3, ["The goals are large."], ["A model study, assessed for 2050:", "0.5 to 2 billion tonnes a year"], "Beerling et al. 2020, Nature"),
    (T["end"], 99, ["The rock dissolves.", "When the carbon counts", "is still open."], [], ""),
]
SUB = [  # the two findings under the turn, one after the other
    (T["lab"], T["model"]-.3, ["Lab soil columns, 64 days:", "93–98% still in the soil"], "te Pas et al. 2025, Frontiers in Climate"),
    (T["model"], T["small"]-.3, ["Models: the wait is", "years to many decades"], "Kanzaki et al. 2025, Environ. Res. Lett."),
]

@film.draw
def frame(c, t):
    slide = sm((t-T["slide"])/2.6); turn = ramp(t, T["turn"], T["turn"]+1.4); quiet = 1-.55*bump(t, T["turn"], T["small"], 1.2)
    cam = Camera((0, -2.7, 0), 50, az=-5-13*t/film.total, el=19, shift=(7.6*slide, .4))
    P = lambda x, d: cam.project(np.stack([np.asarray(x, float), -np.asarray(d, float), np.full(np.shape(x), HZ+.02)], -1))[0]
    mid = P([0], [2.5])[0]; c.glow(mid[0], mid[1], 430, (26, 36, 62), .5)             # a faint pool of light behind the field

    # rain, behind and in front
    ph = (t/1.5+rp) % 1; top_y = 9-9.6*ph
    a, _ = cam.project(np.stack([rx, top_y, rz], -1)); b, _ = cam.project(np.stack([rx, top_y-.55, rz], -1))
    for k in range(len(ri)):
        if top_y[k] > .15: c.line([a[k], b[k]], (150, 180, 225), 1.6, .26*min(1, top_y[k]/1.5))

    slab(c, cam, half=(HX, HZ), top=ground(t), layers=SOIL)
    # the crop: rows of young plants, three blades each, drawn far to near
    base, depth = cam.project(np.stack([cx, np.zeros(len(ci)), cz], -1)); sway = .03*np.sin(t*1.3+cx*2.1)
    for j, (lean, h) in enumerate(((-.17, .46), (.03, .62), (.2, .5))):
        tips[j] = cam.project(np.stack([cx+lean*(.7+.6*hashu(ci, 33+j))+sway, np.full(len(ci), h)*(.8+.4*hashu(ci, 36+j)), cz], -1))[0]
    for k in np.argsort(-depth):
        for j in range(3): c.line([base[k], tips[j][k]], tuple(ccol[k]*255*(.8+.15*j)), 2.6, .95)

    # old stones, then the crushed grains: each grain fades as its beads leave it
    for x, d in zip(SX, SD):
        q = P([x], [d])[0]; c.circle(q[0], q[1], 12, (74, 77, 86)); c.circle(q[0]-3, q[1]-3, 5, (104, 108, 118))
    left = 1-.5*((born[:NG*2:2] <= t).astype(float)+(born[1:NG*2:2] <= t))
    c.dots(P(gx, gd), DUST, 2.7, spread_at(gx, t)*(.22+.78*left)*quiet)

    # carbon dioxide: a few motes adrift, and one coming down to the rock for each bead
    drift = np.stack([ax+.5*np.sin(t*.35+ap*6.3), ay+.35*np.sin(t*.5+ap*9), np.full(len(mi), HZ)], -1)
    c.dots(cam.project(drift)[0], AIR, 2.6, .30*ramp(t, .5, 2)*quiet)
    k = np.clip((t-(born-1.8))/1.8, 0, 1); live = (k > 0) & (k < 1)
    if live.any():
        kk = sm(k[live]); c.dots(cam.project(np.stack([mx[live]+(x0[live]-mx[live])*kk, my[live]+(-d0[live]-my[live])*kk, np.full(live.sum(), HZ+.02)], -1))[0], AIR, 2.8, .75*np.sin(np.pi*k[live])**.5*quiet)

    # the beads: moving ones are water's; still ones are held, and take their colour at the turn
    x, d, a, held = beads(t); q = P(x, d); move = ~held & (a > 0)
    c.dots(q[move], WATER, 3.3, a[move]*(1-.35*turn*(1-ramp(t, T["small"], T["small"]+1))))
    hcol = tuple(np.array(WATER)*(1-turn)+np.array(HELD)*turn); pulse = 1+.25*bump(t, T["turn"]+.6, T["turn"]+4, 1.2)
    c.dots(q[held], hcol, 3.3*pulse, (.5+.5*turn)*a[held])
    qq = np.linspace(0, 1, 12); o = P(HX+.9*qq, WET+3*qq*qq); o1 = o[-1]; c.line([tuple(v) for v in o], WATER, 3, .4)
    bloom(c, .3)

    # words in the picture
    if t < T["trial"]:
        s = cam.project([(-7.5, 5.6, HZ)])[0][0]; c.text(s[0], s[1], "CO2 in the air", 24, SOFT, bump(t, T["idea"]+.4, T["spread"]-.4), "ms")
        s = cam.project([(-3.5, 2.6, 0)])[0][0]; c.text(s[0], s[1], "crushed rock", 24, SOFT, bump(t, T["spread"]+1.4, T["path"]-.6), "ms")
    c.text(o1[0]-10, o1[1]+44, "to rivers, then the sea", 24, SOFT, bump(t, T["path"]+.5, T["turn"]-.4), "ms")

    # the diagram: counted from the same beads
    g = ramp(t, T["trial"], T["trial"]+1.0); dim = 1-.72*bump(t, T["small"], T["end"], 1.0); pt = ramp(t, T["turn"]+1.0, T["turn"]+2.4)   # the picture turns first, then the diagram
    if g > 0:
        c.line([(X0, Y0), (X0+(X1-X0)*g, Y0)], AXIS, 2, g*dim); c.line([(X0, Y0), (X0, Y0+(Y1-Y0)*g)], AXIS, 2, g*dim)
        c.text(X0, Y0+38, "time since spreading", 21, MUTED, g*dim, "ls", tag=True)
        us = np.linspace(U0, min(t, U1), 140); W = [weathered(u) for u in us]; O = [carried(u) for u in us]
        if pt > 0:
            c.poly([(px(u), py(w)) for u, w in zip(us, W)]+[(px(u), py(o)) for u, o in zip(us[::-1], O[::-1])], HELD, .30*pt*dim)
            c.line([(px(u), py(o)) for u, o in zip(us, O)], WATER, 4.5, pt*dim); c.circle(px(us[-1]), py(O[-1]), 7, WATER, pt*dim)
            lw = font(21).getlength("carried out of the field"); c.bar(X1-lw-34, Y0+26, X1-lw-12, Y0+31, WATER, pt*dim, 2); c.text(X1, Y0+38, "carried out of the field", 21, SOFT, pt*dim, "rs")
            mu = U0+(us[-1]-U0)*.64; k = sm((t-T["small"]-.5)/2.5)                          # beside the gap while it is narrow, inside it once it is wide
            lx = (px(us[-1])+18)*(1-k)+(px(mu)-95)*k; ly = py((W[-1]+O[-1])/2)*(1-k)+(py((weathered(mu)+carried(mu))/2)+8)*k
            c.bar(lx, ly-9, lx+12, ly+3, HELD, ramp(t, T["turn"]+1.6, T["turn"]+2.6)*dim, 2); c.text(lx+20, ly, "still held in the soil", 22, INK, ramp(t, T["turn"]+1.6, T["turn"]+2.6)*dim, "ls")
        c.line([(px(u), py(w)) for u, w in zip(us, W)], INK, 4.5, g*dim); c.circle(px(us[-1]), py(W[-1]), 7, INK, g*dim)
        c.bar(X0, Y1-28, X0+22, Y1-23, INK, g*dim, 2); c.text(X0+32, Y1-18, "weathered from the rock", 21, SOFT, g*dim, "ls")

    # the line, the smaller line, the small print
    for a0, a1, big, small, src in LINES:
        al = bump(t, a0, a1, .7) if a1 < 90 else ramp(t, a0, a0+.9)
        for n, s in enumerate(big): c.text(COLX, 205+50*n, s, 40, INK, al)
        for n, s in enumerate(small): c.text(COLX, 205+50*len(big)+18+36*n, s, 25, SOFT, al, weight="medium")
        if src: c.text(film.W-40, film.H-30, src, 17, MUTED, al, "rs", tag=True)
    for a0, a1, small, src in SUB:
        al = bump(t, a0, a1, .7)
        for n, s in enumerate(small): c.text(COLX, 323+36*n, s, 25, SOFT, al, weight="medium")
        c.text(film.W-40, film.H-30, src, 17, MUTED, al, "rs", tag=True)
    c.text(40, film.H-30, "an invented field, not to scale · the beads and both curves are illustrative, not data", 17, MUTED, ramp(t, 1.2, 2.4), "ls", tag=True)
    c.fade(ramp(t, 0, .9)*(1-ramp(t, film.total-.9, film.total)))

if __name__ == "__main__": film.cli()
