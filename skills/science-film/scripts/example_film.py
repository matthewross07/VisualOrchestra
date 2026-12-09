#!/usr/bin/env python3
"""A complete 16-second film to copy from. Idea: no one can say when one atom will decay, yet the crowd keeps perfect time.
Notice: one state function (alive) drives both the picture and the diagram, so they cannot disagree."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from filmkit import *

film = Film(total=16)
T = dict(one=1.0, crowd=3.6, axes=4.6, clock=5.6, end=13.2)                   # every beat lives here; nothing else knows a time
N, SIDE, HALF = 900, 30, 2.2                                                  # atoms, grid width, seconds of film per half-life
life = -np.log(1-hashu(np.arange(N), 0, 5))/np.log(2)*HALF                    # each atom's own random lifetime
life[N//2+SIDE//2] = HALF*.63                                                 # the one we follow first
def clock(t): return max(0.0, min(t, T["end"])-T["clock"])
def alive(t): return life > clock(t)
gx, gy = np.meshgrid(np.arange(SIDE), np.arange(SIDE)); XY = np.stack([180+gx.ravel()*27+hashu(np.arange(N), 1)*9, 140+gy.ravel()*27+hashu(np.arange(N), 2)*9], 1); ME = N//2+SIDE//2
X0, X1, Y0, Y1 = 1200, 1800, 760, 280
px = lambda h: X0+(X1-X0)*h/3.5
py = lambda f: Y0+(Y1-Y0)*f

@film.draw
def frame(c, t):
    on = alive(t); crowd = ramp(t, T["crowd"], T["crowd"]+1.2); a = np.full(N, crowd); a[ME] = ramp(t, T["one"], T["one"]+.6)
    flash = np.exp(-np.maximum(clock(t)-life, 0)/.18)*(life <= clock(t))*a     # a brief flash as each one goes
    c.dots(XY[on], BLUE, 3.6, 1.0*a[on]); c.dots(XY[~on], AXIS, 3, .5*a[~on]); c.dots(XY, ORANGE, 8, flash)
    c.text(XY[ME, 0], XY[ME, 1]-40, "when?", 34, SOFT, bump(t, T["one"]+.5, T["crowd"]+.4), "ms")
    g = ramp(t, T["axes"], T["axes"]+.9); c.line([(X0, Y0), (X0+(X1-X0)*g, Y0)], AXIS, 2, g); c.line([(X0, Y0), (X0, Y0+(Y1-Y0)*g)], AXIS, 2, g)
    c.text(X0, Y1-40, "Atoms left", 30, INK, g); c.text((X0+X1)/2, Y0+70, "Half-lives", 30, INK, g, "ms")
    for h in (1, 2, 3):
        seen = ramp(t, T["clock"]+h*HALF, T["clock"]+h*HALF+.4); c.text(px(h), Y0+34, str(h), 22, MUTED, g, "ms"); c.line([(X0, py(.5**h)), (px(h), py(.5**h)), (px(h), Y0)], SOFT, 2, .5*seen, (6, 6)); c.text(X0-14, py(.5**h), ("½", "¼", "1/8")[h-1], 28, SOFT, seen, "rm")
    hs = np.linspace(0, clock(t)/HALF, 160)
    if hs[-1] > 0:
        c.line([(px(h), py((life > h*HALF).mean())) for h in hs], BLUE, 5); c.circle(px(hs[-1]), py(on.mean()), 11, INK); c.circle(px(hs[-1]), py(on.mean()), 8, BLUE)
    c.text(X0, 930, "One is a surprise. The crowd is a clock.", 34, INK, ramp(t, T["end"], T["end"]+.8))
    c.text(film.W-40, film.H-30, "simulated decay of 900 atoms", 17, MUTED, ramp(t, .6, 1.6), "rs", tag=True)
    c.fade(ramp(t, 0, .8)*(1-ramp(t, film.total-.8, film.total)))

if __name__ == "__main__": film.cli()
