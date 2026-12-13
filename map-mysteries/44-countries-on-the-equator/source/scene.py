"""Map Mysteries #44: Every Country the Equator Actually Runs Through. Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
PARCH = '#E8D7A8'
OCEAN = '#0E3E63'
ACCENT = '#5CC8FF'
GREEN = '#6FA85A'
WHITE = '#FFFFFF'


def S(v):
    return max(.001, v)


def globe(g, x, y, r, a=1.0, col='#13507D'):
    g.circle(x, y, r); g.fill(col, a)
    for i in range(1, 3):
        g.ellipse(x, y - r + i * r * .7, r * .9, r * .18)
        g.stroke(WHITE, 2, a * .15)


def equator_line(g, x, y, r, p=1.0, a=1.0, col=PARCH, w=6):
    with g.clip_rect(x - r, y - 6, S(r * 2 * p), 12):
        g.rrect(x - r, y - 3, r * 2, 6, 3); g.fill(col, a)


def dots_on_line(g, x, y, r, n, p=1.0, col=PARCH):
    for i in range(n):
        a = clamp(p * (n + 2) - i, 0, 1)
        dx = -r + (2 * r) * (i + .5) / n
        g.circle(x + dx, y, 7); g.fill(col, a)


def obelisk(g, x, y, s=1.0, a=1.0, col=PARCH):
    with g.at(x, y, S(s), 0, a):
        g.poly([(-16, 0), (16, 0), (8, -120), (-8, -120)])
        g.fill(col)
        g.poly([(0, -120), (-8, -140), (8, -140)])
        g.fill(col)


def footprint(g, x, y, s=1.0, a=1.0, col=PARCH):
    with g.at(x, y, S(s), 0, a):
        g.ellipse(0, 0, 18, 30); g.fill(col)
        g.ellipse(-16, -34, 7, 9); g.fill(col)
        g.ellipse(0, -40, 7, 9); g.fill(col)
        g.ellipse(16, -34, 7, 9); g.fill(col)


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # 13 countries, one line
    globe(g, CX, 850, 170, a=.9)
    p = ease_out(prog(u, .1, 1.0))
    equator_line(g, CX, 850, 170, p)
    dots_on_line(g, CX, 850, 170, 6, p)
    mascots.draw(g, 'atlas', CX + 220, 1040, 110, I.t, 'wow')


def s1(g, u, I):   # circles the widest point
    globe(g, CX, 870, 170, a=.9)
    equator_line(g, CX, 870, 170, 1.0, a=.6 + .3 * math.sin(I.t * 3))


def s2(g, u, I):   # 40,000 kilometers around
    globe(g, CX, 900, 150, a=.6)
    equator_line(g, CX, 900, 150, 1.0)
    p = ease_out(prog(u, .1, 1.3))
    with g.at(CX, 700, 1):
        g.counter(0, 0, 0, 40000, p, '{:.0f} KM', 34, PARCH)


def s3(g, u, I):   # Ecuador is named for it
    globe(g, CX, 870, 160, a=.85)
    equator_line(g, CX, 870, 160, 1.0)
    p = ease_out(prog(u, .1, 1.0))
    g.pill(CX, 680, 220, 50, OCEAN, 'ECUADOR', PARCH, 18, a=clamp(p * 2))
    g.circle(CX - 90, 870, 9); g.fill('#D81E3A', clamp(p * 2))


def s4(g, u, I):   # literally means equator
    globe(g, CX, 900, 150, a=.5)
    equator_line(g, CX, 900, 150, 1.0)
    p = ease_out(prog(u, .1, 1.0))
    g.pill(CX, 700, 280, 46, OCEAN, 'ECUADOR = EQUATOR', PARCH, 15, a=clamp(p * 2))


def s5(g, u, I):   # Quito is the closest capital
    globe(g, CX, 870, 160, a=.75)
    equator_line(g, CX, 870, 160, 1.0)
    p = ease_out(out_back(prog(u, .1, 1.0)))
    with g.at(CX - 90, 870, S(p)):
        g.star(0, -24, 18, PARCH)
    g.circle(CX - 90, 870, 8); g.fill('#D81E3A')


def s6(g, u, I):   # three continents crossed
    globe(g, CX, 870, 160, a=.85)
    equator_line(g, CX, 870, 160, 1.0)
    p = ease_out(prog(u, .1, 1.0))
    for i, dx in enumerate([-90, 10, 120]):
        aa = clamp(p * 5 - i, 0, 1)
        g.circle(CX + dx, 870, 11); g.fill(GREEN, aa)


def s7(g, u, I):   # through Amazon and Congo
    globe(g, CX, 900, 150, a=.6)
    equator_line(g, CX, 900, 150, 1.0)
    p = ease_out(prog(u, .1, 1.0))
    for i, dx in enumerate([-90, 30]):
        aa = clamp(p * 4 - i, 0, 1)
        g.circle(CX + dx, 900, 16); g.fill(GREEN, aa)
        g.circle(CX + dx - 10, 886, 10); g.fill(GREEN, aa * .8)


def s8(g, u, I):   # no stripe appears
    globe(g, CX, 870, 160, a=.9)
    p = clamp(1 - prog(u, .1, 1.0))
    equator_line(g, CX, 870, 160, 1.0, a=p)
    g.qmark(CX + 140, 760, 70, PARCH, a=.3 + .2 * math.sin(I.t * 3))


def s9(g, u, I):   # monuments mark the spot
    p = ease_out(prog(u, .1, 1.0))
    obelisk(g, CX, lerp(1050, 950, p), 1.0)
    equator_line(g, CX, 960, 160, 1.0, a=.5)


def s10(g, u, I):  # one foot in each hemisphere
    equator_line(g, CX, 920, 170, 1.0, a=.5)
    p = ease_out(out_back(prog(u, .1, 1.0)))
    with g.at(CX - 50, 920, S(p)):
        footprint(g, 0, 0, 1)
    with g.at(CX + 50, 920, S(p)):
        footprint(g, 0, 0, 1)


def s11(g, u, I):  # 13 countries, one world
    globe(g, CX, 870, 170, a=.9)
    equator_line(g, CX, 870, 170, 1.0)
    p = ease_out(prog(u, .1, 1.0))
    dots_on_line(g, CX, 870, 170, 8, 1.0)
    g.pill(CX, 680, 260, 48, OCEAN, '13 COUNTRIES', PARCH, 18, a=clamp(p * 2))


def s12(g, u, I):  # cta
    globe(g, CX, 980, 90, a=.3)
    mascots.draw(g, 'atlas', CX, 1000, 220, I.t, 'wave')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12])}
