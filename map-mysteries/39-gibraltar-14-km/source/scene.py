"""Map Mysteries #39: Europe and Africa Are Just 14 Kilometers Apart (Strait of Gibraltar). Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
PARCH = '#E8D7A8'
OCEAN = '#0E3E63'
ACCENT = '#5CC8FF'
EUROPE = '#C9A86C'
AFRICA = '#A86C4A'
WHITE = '#FFFFFF'


def S(v):
    return max(.001, v)


def strait(g, a=.3):
    g.rrect(60, 800, 860, 280, 16); g.fill(ACCENT, a)


def land_mass(g, x, y, w, h, col, a=1.0, flip=False):
    sign = -1 if flip else 1
    with g.at(x, y, S(1), 0, a):
        g.poly([(sign * -w / 2, -h / 2), (sign * w / 2, -h / 2 + 10),
                (sign * w / 2 + sign * 30, h / 2), (sign * -w / 2, h / 2)])
        g.fill(col)


def current_arrow(g, y, dirn, p, col, a=.8):
    x0, x1 = (120, 860) if dirn > 0 else (860, 120)
    xx = lerp(x0, x1, p)
    g.arrow(x0, y, xx, y, col, 5, 16, 1.0)


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # 14 km apart
    strait(g, .25)
    land_mass(g, CX - 260, 780, 320, 260, EUROPE)
    land_mass(g, CX + 260, 940, 320, 260, AFRICA, flip=True)
    mascots.draw(g, 'atlas', CX, 650, 120, I.t, 'wow')


def s1(g, u, I):   # continents almost touch
    strait(g, .3)
    p = ease_out(prog(u, .1, 1.0))
    land_mass(g, lerp(CX - 400, CX - 260, p), 780, 320, 260, EUROPE)
    land_mass(g, lerp(CX + 400, CX + 260, p), 940, 320, 260, AFRICA, flip=True)


def s2(g, u, I):   # Spain and Morocco
    strait(g, .25)
    land_mass(g, CX - 260, 780, 320, 260, EUROPE)
    land_mass(g, CX + 260, 940, 320, 260, AFRICA, flip=True)
    p = ease_out(I.at('Africa.', .8))
    g.pill(CX - 260, 650, 180, 44, OCEAN, 'SPAIN', PARCH, 18, a=clamp(p * 2))
    g.pill(CX + 260, 1120, 200, 44, OCEAN, 'MOROCCO', PARCH, 18, a=clamp(p * 2))


def s3(g, u, I):   # 14 kilometers across
    strait(g, .3)
    land_mass(g, CX - 260, 780, 320, 260, EUROPE, a=.6)
    land_mass(g, CX + 260, 940, 320, 260, AFRICA, a=.6, flip=True)
    p = ease_out(prog(u, .1, 1.2))
    with g.at(CX, 900, 1):
        g.counter(0, 0, 0, 14, p, '{:.0f} KM', 44, PARCH)


def s4(g, u, I):   # see the other continent
    strait(g, .3)
    land_mass(g, CX - 260, 780, 320, 260, EUROPE)
    land_mass(g, CX + 260, 940, 320, 260, AFRICA, flip=True)
    p = (math.sin(I.t * 3) + 1) / 2
    g.glow(CX, 900, 60 + 16 * p, WHITE, .2)


def s5(g, u, I):   # two layers, opposite directions
    strait(g, .25)
    land_mass(g, CX - 260, 780, 320, 260, EUROPE, a=.4)
    land_mass(g, CX + 260, 940, 320, 260, AFRICA, a=.4, flip=True)
    p = ease_out(prog(u, .1, 1.0))
    current_arrow(g, 860, 1, p, ACCENT)
    current_arrow(g, 960, -1, p, '#2B6CF6')


def s6(g, u, I):   # Atlantic rushes in
    strait(g, .25)
    land_mass(g, CX - 260, 780, 320, 260, EUROPE, a=.4)
    land_mass(g, CX + 260, 940, 320, 260, AFRICA, a=.4, flip=True)
    p = ease_out(prog(u, .1, 1.0))
    current_arrow(g, 860, 1, p, ACCENT)


def s7(g, u, I):   # Mediterranean sinks and exits
    strait(g, .25)
    land_mass(g, CX - 260, 780, 320, 260, EUROPE, a=.4)
    land_mass(g, CX + 260, 940, 320, 260, AFRICA, a=.4, flip=True)
    p = ease_out(prog(u, .1, 1.0))
    current_arrow(g, 960, -1, p, '#2B6CF6')


def s8(g, u, I):   # puzzled sailors for centuries
    strait(g, .3)
    land_mass(g, CX - 260, 780, 320, 260, EUROPE, a=.5)
    land_mass(g, CX + 260, 940, 320, 260, AFRICA, a=.5, flip=True)
    g.qmark(CX, 900, 90, PARCH, a=.4 + .2 * math.sin(I.t * 3))


def s9(g, u, I):   # people have swum across
    strait(g, .3)
    land_mass(g, CX - 260, 780, 320, 260, EUROPE, a=.5)
    land_mass(g, CX + 260, 940, 320, 260, AFRICA, a=.5, flip=True)
    p = ease_out(prog(u, .1, 1.0))
    with g.at(lerp(CX - 180, CX + 180, p), 900, 1):
        g.circle(0, 0, 18); g.fill(PARCH)


def s10(g, u, I):  # a proposed tunnel between them
    strait(g, .3)
    land_mass(g, CX - 260, 780, 320, 260, EUROPE, a=.6)
    land_mass(g, CX + 260, 940, 320, 260, AFRICA, a=.6, flip=True)
    p = ease_out(prog(u, .1, 1.0))
    g.ctx.move_to(CX - 200, 920); g.ctx.line_to(CX + 200, 920)
    g.stroke(PARCH, 4, .6 * clamp(p * 2), dash=[12, 10])


def s11(g, u, I):  # 14 km, a new continent
    strait(g, .25)
    land_mass(g, CX - 260, 780, 320, 260, EUROPE)
    land_mass(g, CX + 260, 940, 320, 260, AFRICA, flip=True)
    p = ease_out(prog(u, .1, 1.0))
    g.pill(CX, 650, 260, 48, OCEAN, 'NEW CONTINENT', PARCH, 18, a=clamp(p * 2))


def s12(g, u, I):  # cta
    strait(g, .2)
    mascots.draw(g, 'atlas', CX, 1000, 220, I.t, 'wave')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12])}
