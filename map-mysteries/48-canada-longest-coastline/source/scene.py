"""Map Mysteries #48: Which Country Actually Has the World's Longest Coastline (Canada). Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
PARCH = '#E8D7A8'
OCEAN = '#0E3E63'
ACCENT = '#5CC8FF'
LAND = '#6FA85A'
WHITE = '#FFFFFF'


def S(v):
    return max(.001, v)


def canada_blob(g, x, y, s=1.0, a=1.0, col=LAND):
    with g.at(x, y, S(s), 0, a):
        g.poly([(-200, -90), (-80, -140), (60, -120), (190, -60), (210, 20),
                (120, 90), (-20, 70), (-120, 110), (-210, 40)])
        g.fill(col)


def zigzag(g, x0, x1, y, levels=1, a=1.0, col=PARCH, w=5):
    n = max(2, int(4 * levels))
    pts = []
    for i in range(n + 1):
        xx = lerp(x0, x1, i / n)
        yy = y + (20 if i % 2 == 0 else -20) / max(1, levels * .6)
        pts.append((xx, yy))
    g.poly(pts, close=False)
    g.stroke(col, w, a)


def magnifier(g, x, y, r, a=1.0, col=PARCH):
    g.circle(x, y, r); g.stroke(col, 8, a)
    g.ctx.move_to(x + r * .7, y + r * .7)
    g.ctx.line_to(x + r * 1.3, y + r * 1.3)
    g.stroke(col, 10, a)


def small_blob(g, x, y, s=1.0, a=1.0, col=LAND):
    with g.at(x, y, S(s), 0, a):
        g.poly([(-30, -20), (20, -26), (34, 10), (0, 30), (-30, 16)])
        g.fill(col)


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # nobody agrees how long
    canada_blob(g, CX, 900, .85, a=.9)
    g.qmark(CX + 180, 720, 80, PARCH, a=.4 + .25 * math.sin(I.t * 3))
    mascots.draw(g, 'atlas', CX - 220, 1020, 100, I.t, 'wow')


def s1(g, u, I):   # longest coastline on earth
    p = ease_out(prog(u, .1, 1.0))
    canada_blob(g, CX, 900, lerp(.5, .9, p))
    g.pill(CX, 680, 300, 48, OCEAN, 'LONGEST COASTLINE', PARCH, 15, a=clamp(p * 2))


def s2(g, u, I):   # 200,000 km, roughly
    canada_blob(g, CX, 920, .8, a=.5)
    p = ease_out(prog(u, .1, 1.2))
    with g.at(CX, 700, 1):
        g.counter(0, 0, 0, 200000, p, '{:.0f} KM', 30, PARCH)


def s3(g, u, I):   # different measure, different number
    canada_blob(g, CX, 950, .75, a=.4)
    p = ease_out(prog(u, .1, 1.3))
    val = lerp(202080, 243042, (math.sin(p * math.tau) * .5 + .5))
    with g.at(CX, 720, 1):
        g.counter(0, 0, 0, val, 1.0, '{:.0f} KM', 28, PARCH)


def s4(g, u, I):   # zoom in, length grows
    p = ease_out(prog(u, .1, 1.0))
    zigzag(g, CX - 220, CX + 220, 900, levels=lerp(1, 5, p))


def s5(g, u, I):   # the coastline paradox
    zigzag(g, CX - 220, CX + 220, 950, levels=4, a=.6)
    p = ease_out(out_back(prog(u, .1, 1.0)))
    with g.at(CX, 800, S(p)):
        magnifier(g, 0, 0, 70)


def s6(g, u, I):   # 40,000 km longer, officially
    canada_blob(g, CX, 950, .7, a=.4)
    p = ease_out(prog(u, .1, 1.2))
    with g.at(CX, 720, 1):
        g.counter(0, 0, 0, 40000, p, '+{:.0f} KM', 30, PARCH)


def s7(g, u, I):   # thanks to thousands of islands
    canada_blob(g, CX, 980, .75, a=.5)
    p = ease_out(prog(u, .1, 1.0))
    for i in range(8):
        a = clamp(p * 10 - i, 0, 1)
        ang = i * math.tau / 8
        g.circle(CX + math.cos(ang) * 190, 950 + math.sin(ang) * 110, 8)
        g.fill(PARCH, a)


def s8(g, u, I):   # 36,000+ arctic islands
    for i in range(8):
        ang = i * math.tau / 8
        g.circle(CX + math.cos(ang) * 190, 950 + math.sin(ang) * 110, 8)
        g.fill(PARCH, .5)
    p = ease_out(prog(u, .1, 1.3))
    with g.at(CX, 950, 1):
        g.counter(0, 0, 0, 36000, p, '{:.0f}+', 46, PARCH)


def s9(g, u, I):   # each adds extra shoreline
    small_blob(g, CX, 900, 2.2, a=.9)
    p = ease_out(prog(u, .1, 1.0))
    zigzag(g, CX - 150, CX + 150, 980, levels=lerp(1, 3, p), a=.8)


def s10(g, u, I):  # depends how closely you look
    lv = 2 + math.sin(I.t * 2) * 1.5
    zigzag(g, CX - 220, CX + 220, 900, levels=max(1, lv))


def s11(g, u, I):  # nobody else comes close
    canada_blob(g, CX - 40, 900, .9, a=.9)
    p = ease_out(prog(u, .1, 1.0))
    for i, dx in enumerate([180, 230]):
        a = clamp(p * 4 - i, 0, 1)
        small_blob(g, CX + dx, 1000, .8, a=a)


def s12(g, u, I):  # cta
    canada_blob(g, CX, 1020, .5, a=.3)
    mascots.draw(g, 'atlas', CX, 1000, 220, I.t, 'wave')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12])}
