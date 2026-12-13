"""Map Mysteries #30: The Country With the Most Time Zones (France). Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
PARCH = '#E8D7A8'
OCEAN = '#0E3E63'
ACCENT = '#5CC8FF'
BLUE = '#2B6CF6'
WHITE = '#FFFFFF'

# rough world-strip positions for France's scattered territories
PINS = [
    ('Guiana', 330, 950), ('Tahiti', 700, 870), ('Caribbean', 260, 870),
    ('Indian Ocean', 620, 1000), ('Antarctica', 490, 1120),
]


def S(v):
    return max(.001, v)


def world(g, a=.22):
    g.rrect(60, 760, 860, 400, 28); g.fill(BLUE, a)


def pin(g, x, y, s=1.0, a=1.0, label=None):
    with g.at(x, y, S(s), 0, a):
        g.circle(0, 0, 14); g.fill(ACCENT)
        g.circle(0, 0, 14); g.stroke(PARCH, 2)
    if label:
        g.pill(x, y - 46, 30 + len(label) * 11, 36, OCEAN, label.upper(), PARCH, 14, a=a)


def clock(g, x, y, r, hour, col=OCEAN, a=1.0):
    g.circle(x, y, r); g.fill('#FFFFFF', .95 * a)
    g.circle(x, y, r); g.stroke(col, 3, a)
    ang = (hour / 12) * math.tau - math.pi / 2
    g.ctx.move_to(x, y); g.ctx.line_to(x + math.cos(ang) * r * .6, y + math.sin(ang) * r * .6)
    g.stroke(col, 3, a)


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # poster: most time zones on earth
    world(g, .2)
    for i, (_, x, y) in enumerate(PINS):
        pin(g, x, y, 1.0)
    mascots.draw(g, 'atlas', CX, 650, 150, I.t, 'wow')


def s1(g, u, I):   # 12 time zones total
    world(g, .2)
    p = ease_out(prog(u, .1, 1.2))
    for i in range(12):
        x = 110 + (i % 6) * 140
        y = 870 if i < 6 else 1010
        a = clamp(p * 13 - i, 0, 1)
        clock(g, x, y, 24, (i * 1.1) % 12, a=a)
    with g.at(CX, 700, 1):
        g.counter(0, 0, 0, 12, p, '{:.0f} ZONES', 44, PARCH)


def s2(g, u, I):   # not Russia, not the US
    world(g, .2)
    p = ease_out(prog(u, .1, 1.0))
    a1 = clamp(p * 3)
    if a1 > .02:
        g.cross(CX - 180, 820, 1.2 * a1, '#D81E3A')
    g.pill(CX - 180, 900, 180, 44, OCEAN, 'RUSSIA', PARCH, 18, a=a1)
    a2 = clamp(p * 3 - 1)
    if a2 > .02:
        g.cross(CX + 180, 820, 1.2 * a2, '#D81E3A')
    g.pill(CX + 180, 900, 180, 44, OCEAN, 'THE U.S.', PARCH, 18, a=a2)


def s3(g, u, I):   # mainland France: just one zone
    world(g, .18)
    p = ease_out(prog(u, .1, 1.0))
    with g.at(CX, 880, lerp(.6, 1, p)):
        g.rrect(-60, -40, 120, 80, 14); g.fill(ACCENT, .9)
    clock(g, CX, 1000, 34, 1, a=clamp(p * 2))


def s4(g, u, I):   # thanks to overseas territories
    world(g, .24)
    p = ease_out(prog(u, .1, 1.0))
    for i, (_, x, y) in enumerate(PINS):
        a = clamp(p * 6 - i, 0, 1)
        pin(g, x, y, lerp(.4, 1, a), a)


def s5(g, u, I):   # French Guiana keeps its time
    world(g, .2)
    for _, x, y in PINS:
        pin(g, x, y, 1.0, .35)
    p = ease_out(I.at('time.', .8))
    pin(g, 330, 950, lerp(.8, 1.3, p), 1.0, 'Guiana')


def s6(g, u, I):   # Tahiti in the Pacific
    world(g, .2)
    for _, x, y in PINS:
        pin(g, x, y, 1.0, .35)
    p = ease_out(I.at('Ocean.', .8))
    pin(g, 700, 870, lerp(.8, 1.3, p), 1.0, 'Tahiti')


def s7(g, u, I):   # plus Caribbean and Indian Ocean
    world(g, .2)
    for _, x, y in PINS:
        pin(g, x, y, 1.0, .35)
    p = ease_out(prog(u, .1, 1.0))
    pin(g, 260, 870, lerp(.8, 1.3, clamp(p * 2)), 1.0, 'Caribbean')
    pin(g, 620, 1000, lerp(.8, 1.3, clamp(p * 2 - 1)), 1.0, 'Indian Ocean')


def s8(g, u, I):   # even a slice near Antarctica
    world(g, .2)
    for _, x, y in PINS:
        pin(g, x, y, 1.0, .35)
    p = ease_out(prog(u, .1, 1.0))
    pin(g, 490, 1120, lerp(.8, 1.3, p), 1.0, 'Antarctica')
    g.rrect(410, 1150, 160, 20, 10); g.fill(WHITE, .5 * clamp(p * 2))


def s9(g, u, I):   # 13 zones counting Antarctica
    world(g, .2)
    for _, x, y in PINS:
        pin(g, x, y, 1.0, .6)
    p = ease_out(prog(u, .1, 1.2))
    with g.at(CX, 700, lerp(.8, 1, out_back(p))):
        g.counter(0, 0, 0, 13, p, '{:.0f}', 56, PARCH)


def s10(g, u, I):  # Russia and the US: eleven
    world(g, .2)
    p = ease_out(prog(u, .1, 1.2))
    with g.at(CX - 180, 820, 1):
        g.counter(0, 0, 0, 11, p, '{:.0f}', 46, PARCH)
    g.pill(CX - 180, 900, 180, 44, OCEAN, 'RUSSIA', PARCH, 16, a=clamp(p * 2))
    with g.at(CX + 180, 820, 1):
        g.counter(0, 0, 0, 11, p, '{:.0f}', 46, PARCH)
    g.pill(CX + 180, 900, 180, 44, OCEAN, 'THE U.S.', PARCH, 16, a=clamp(p * 2))


def s11(g, u, I):  # one country, nearly every zone
    world(g, .24)
    p = ease_out(prog(u, .1, 1.0))
    for i, (_, x, y) in enumerate(PINS):
        a = clamp(p * 6 - i, 0, 1)
        pin(g, x, y, 1.0, a)
    g.pill(CX, 650, 280, 50, OCEAN, 'ONE COUNTRY', PARCH, 20, a=clamp(p * 2))


def s12(g, u, I):  # cta
    world(g, .18)
    mascots.draw(g, 'atlas', CX, 1000, 220, I.t, 'wave')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12])}
