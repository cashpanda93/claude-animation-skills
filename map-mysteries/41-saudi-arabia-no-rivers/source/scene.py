"""Map Mysteries #41: The Huge Country With No Permanent Rivers (Saudi Arabia). Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
PARCH = '#E8D7A8'
OCEAN = '#0E3E63'
ACCENT = '#5CC8FF'
SAND = '#D9A86C'
SAND_DARK = '#B9854C'
WHITE = '#FFFFFF'


def S(v):
    return max(.001, v)


def country_shape(g, x, y, s=1.0, a=1.0, col=SAND):
    with g.at(x, y, S(s), 0, a):
        g.poly([(-180, -130), (-30, -170), (140, -110), (190, 10),
                (120, 120), (-20, 150), (-150, 90), (-200, -20)])
        g.fill(col)


def wadi_path(g, x, y, s=1.0, a=1.0, col=ACCENT, w=10, dash=None):
    pts = [(-200, -60), (-110, 10), (-20, -30), (70, 40), (150, 10), (220, 70)]
    pts = [(x + px * s, y + py * s) for px, py in pts]
    g.poly(pts, close=False)
    g.stroke(col, w, a, dash=dash)


def aquifer(g, x, y, w=360, h=90, a=1.0, col=ACCENT):
    g.rrect(x - w / 2, y, w, h, 14)
    g.fill(col, a)


def plant_block(g, x, y, s=1.0, a=1.0):
    with g.at(x, y, S(s), 0, a):
        g.rrect(-70, -60, 140, 100, 10); g.fill('#4A6A8A')
        g.rrect(-30, -100, 60, 40, 6); g.fill('#4A6A8A')


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # zero permanent rivers
    country_shape(g, CX, 850, 1.0, a=.8)
    g.qmark(CX + 60, 780, 80, PARCH, a=.5 + .2 * math.sin(I.t * 3))
    mascots.draw(g, 'atlas', CX - 220, 1020, 120, I.t, 'wow')


def s1(g, u, I):   # Saudi Arabia has none
    p = ease_out(prog(u, .1, 1.0))
    country_shape(g, CX, 850, lerp(.5, 1.0, p))
    g.pill(CX, 660, 260, 50, OCEAN, 'SAUDI ARABIA', PARCH, 18, a=clamp(p * 2))


def s2(g, u, I):   # only two inches of rain
    country_shape(g, CX, 900, 1.0, a=.5)
    p = ease_out(prog(u, .1, 1.2))
    for i in range(4):
        dp = clamp(p * 3 - i * .4, 0, 1)
        g.droplet(CX - 150 + i * 100, lerp(680, 820, dp), 16, ACCENT, a=1 - dp * .7)
    with g.at(CX, 700, 1):
        g.counter(0, 0, 0, 2, p, '{:.0f}" RAIN', 40, PARCH)


def s3(g, u, I):   # wadis fill after rain
    country_shape(g, CX, 900, 1.0, a=.4)
    p = ease_out(prog(u, .1, 1.0))
    wadi_path(g, CX, 850, lerp(.3, 1.0, p), col=ACCENT, w=14)


def s4(g, u, I):   # 600 kilometers long
    country_shape(g, CX, 900, 1.0, a=.3)
    wadi_path(g, CX, 850, 1.0, col=ACCENT, w=12)
    p = ease_out(prog(u, .1, 1.2))
    with g.at(CX, 680, 1):
        g.counter(0, 0, 0, 600, p, '{:.0f} KM', 42, PARCH)


def s5(g, u, I):   # dry most of the year
    country_shape(g, CX, 900, 1.0, a=.4)
    p = clamp(1 - prog(u, .1, 1.0))
    wadi_path(g, CX, 850, 1.0, col=ACCENT, a=p, w=12)
    wadi_path(g, CX, 850, 1.0, col=SAND_DARK, a=1 - p, w=14, dash=[18, 14])


def s6(g, u, I):   # where's the water come from
    country_shape(g, CX, 900, 1.0, a=.5)
    g.qmark(CX, 680, 100, PARCH, a=.4 + .25 * math.sin(I.t * 3))


def s7(g, u, I):   # ancient water underground
    country_shape(g, CX, 780, .9, a=.4)
    p = ease_out(prog(u, .1, 1.0))
    aquifer(g, CX, lerp(1000, 900, p), 360, 90, a=clamp(p * 2))
    aquifer(g, CX, lerp(1080, 1010, p), 300, 70, a=clamp(p * 2) * .7)


def s8(g, u, I):   # desalination turns the tide
    plant_block(g, CX - 100, 880)
    p = ease_out(prog(u, .1, 1.0))
    with g.at(CX + 120, lerp(900, 800, p), S(1)):
        g.droplet(0, 0, 36, ACCENT)
    g.arrow(CX - 20, 880, CX + 80, lerp(880, 820, p), ACCENT, 8, 20, a=clamp(p * 2))


def s9(g, u, I):   # one-fifth of world's supply
    plant_block(g, CX, 900, 1.2, a=.6)
    p = ease_out(prog(u, .1, 1.2))
    with g.at(CX, 700, 1):
        g.counter(0, 0, 0, 20, p, '{:.0f}%', 50, PARCH)


def s10(g, u, I):  # no rivers, no lakes
    country_shape(g, CX, 900, 1.0, a=.6)
    p = ease_out(prog(u, .1, 1.0))
    a1 = clamp(p * 3)
    if a1 > .02:
        g.cross(CX + 60, 760, 1.3 * a1, '#D81E3A')


def s11(g, u, I):  # one of the driest places
    country_shape(g, CX, 900, 1.0, a=.85)
    p = ease_out(prog(u, .1, 1.0))
    g.sun(CX + 150, 650, lerp(40, 70, p), I.t)


def s12(g, u, I):  # cta
    country_shape(g, CX, 950, .75, a=.3)
    mascots.draw(g, 'atlas', CX, 1000, 220, I.t, 'wave')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12])}
