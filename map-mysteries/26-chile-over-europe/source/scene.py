"""Map Mysteries #26: Chile Laid Over Europe. Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
PARCH = '#E8D7A8'
OCEAN = '#0E3E63'
ACCENT = '#5CC8FF'
RED = '#D81E3A'
SAND = '#E8A878'
SNOW = '#FFFFFF'
GREEN = '#7FD48C'


def S(v):
    return max(.001, v)


def chile(g, x, top, length, width=36, col=RED, a=1.0):
    g.rrect(x - width / 2, top, width, length, width * .3); g.fill(col, a)


def europe_blob(g, x, y, scale=1.0, a=.35):
    pts = [(-220, -200), (-80, -260), (120, -220), (230, -90), (200, 60),
           (100, 180), (-60, 220), (-200, 120), (-250, -40)]
    pts = [(x + px * scale, y + py * scale) for px, py in pts]
    g.smooth(pts, close=True)
    g.fill(PARCH, a)


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # poster: Chile, long and thin
    europe_blob(g, CX, 850, 1.0, .25)
    chile(g, CX, 630, 440)
    mascots.draw(g, 'atlas', CX + 220, 1120, 150, I.t, 'wow')


def s1(g, u, I):   # 4,270 km north to south
    p = ease_out(prog(u, .1, 1.3))
    chile(g, CX, 660, lerp(100, 420, p))
    with g.at(CX, 620, 1):
        g.counter(0, 0, 0, 4270, p, '{:.0f} KM', 42, PARCH)


def s2(g, u, I):   # only 177 km wide
    chile(g, CX, 660, 420, width=36)
    p = ease_out(I.at('kilometers.', .8))
    g.ctx.move_to(CX - 120, 900); g.ctx.line_to(CX + 120, 900)
    g.stroke(PARCH, 4, .7 * clamp(p * 2))
    g.pill(CX, 960, 220, 50, OCEAN, '177 KM', PARCH, 22, a=clamp(p * 2))


def s3(g, u, I):   # under 100 km at narrowest
    chile(g, CX, 660, 420, width=22)
    p = ease_out(prog(u, .1, 1.0))
    g.pill(CX, 960, 260, 50, OCEAN, 'UNDER 100 KM', PARCH, 20, a=clamp(p * 2))


def s4(g, u, I):   # lay it over Europe?
    chile(g, CX, 700, 380, a=.5)
    g.qmark(CX + 180, 800, 90, PARCH, a=.4 + .2 * math.sin(I.t * 3))


def s5(g, u, I):   # from Norway's far north
    europe_blob(g, CX, 850, 1.0, .35)
    p = ease_out(I.at('Norway.', .8))
    chile(g, CX, 630, lerp(80, 300, p))
    g.pill(CX, 600, 220, 46, OCEAN, 'NORWAY', PARCH, 20, a=clamp(p * 2))


def s6(g, u, I):   # down to the Sahara
    europe_blob(g, CX, 850, 1.0, .35)
    p = ease_out(I.at('desert.', .8))
    chile(g, CX, 630, lerp(300, 540, p))
    g.pill(CX, 1180, 220, 46, OCEAN, 'SAHARA', PARCH, 20, a=clamp(p * 2))


def s7(g, u, I):   # as long as all of Europe
    europe_blob(g, CX, 850, 1.0, .4)
    chile(g, CX, 620, 540)
    p = ease_out(prog(u, .1, 1.1))
    with g.at(CX, 900, lerp(.8, 1, out_back(p))):
        g.pill(0, 0, 260, 56, OCEAN, '= ALL OF EUROPE', PARCH, 18)


def s8(g, u, I):   # squeezed between Andes, ocean
    chile(g, CX, 700, 400, width=30)
    p = ease_out(prog(u, .1, 1.0))
    for i in range(4):
        a = clamp(p * 5 - i, 0, 1)
        y = 760 + i * 80
        g.poly([(CX - 90, y), (CX - 60, y - 40), (CX - 30, y)]); g.fill('#8A7A5A', a)
    g.ctx.rectangle(CX + 40, 700, 80, 400); g.fill(ACCENT, .3 * clamp(p * 2))


def s9(g, u, I):   # why it's so long
    chile(g, CX, 700, 400, a=.6)
    g.qmark(CX, 650, 90, PARCH, a=.4 + .2 * math.sin(I.t * 3))


def s10(g, u, I):  # wild climate differences
    chile(g, CX, 650, 440, width=34)
    p = (math.sin(I.t * 3) + 1) / 2
    g.glow(CX, 700, 50 + 10 * p, SAND, .4)
    g.glow(CX, 1040, 50 + 10 * p, ACCENT, .4)


def s11(g, u, I):  # desert to glaciers, one country
    chile(g, CX, 650, 440, width=34)
    p = ease_out(I.at('country.', .8))
    with g.at(CX, 700, S(.7 + .3 * p)):
        g.sun(0, 0, 36, I.t, SAND)
    with g.at(CX, 1040, S(.7 + .3 * p)):
        g.circle(0, 0, 32); g.fill(SNOW)


def s12(g, u, I):  # cta
    mascots.draw(g, 'atlas', CX, 900, 220, I.t, 'wave')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12])}
