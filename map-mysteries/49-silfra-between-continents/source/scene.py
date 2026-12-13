"""Map Mysteries #49: The Spot Where You Can Swim Between Two Continents (Silfra, Iceland). Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
PARCH = '#E8D7A8'
OCEAN = '#0E3E63'
ACCENT = '#5CC8FF'
ROCK = '#5C5347'
WATER = '#3FD6D6'
WHITE = '#FFFFFF'


def S(v):
    return max(.001, v)


def rock_wall(g, x, y, w=140, h=320, a=1.0, flip=1, col=ROCK):
    with g.at(x, y, 1, 0, a, sx=flip):
        g.poly([(0, -h / 2), (w, -h / 2 + 20), (w, h / 2 - 20), (0, h / 2)])
        g.fill(col)


def fissure_water(g, x, gap, y, h=320, a=1.0, col=WATER):
    g.rrect(x - gap / 2, y - h / 2, gap, h, 8); g.fill(col, a)


def snorkeler(g, x, y, s=1.0, a=1.0, col=PARCH):
    with g.at(x, y, S(s), 0, a):
        g.circle(0, -20, 14); g.fill(col)
        g.ellipse(0, 10, 12, 30); g.fill(col)


def glacier(g, x, y, s=1.0, a=1.0, col=WHITE):
    with g.at(x, y, S(s), 0, a):
        g.poly([(-60, 30), (-10, -50), (30, -20), (60, 30)])
        g.fill(col)


def thermometer(g, x, y, level=0.2, a=1.0, col=ACCENT):
    g.rrect(x - 10, y - 90, 20, 100, 10); g.stroke(PARCH, 4, a)
    g.circle(x, y + 14, 16); g.fill(col, a)
    h = 90 * clamp(level)
    g.rrect(x - 6, y - 10 - h, 12, h, 6); g.fill(col, a)


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # snorkel between continents
    rock_wall(g, CX - 150, 900, a=.9)
    rock_wall(g, CX + 150, 900, a=.9, flip=-1)
    fissure_water(g, CX, 160, 900)
    mascots.draw(g, 'atlas', CX + 230, 700, 100, I.t, 'wow')


def s1(g, u, I):   # Silfra, a glacier crack
    rock_wall(g, CX - 150, 900, a=.8)
    rock_wall(g, CX + 150, 900, a=.8, flip=-1)
    p = ease_out(prog(u, .1, 1.0))
    fissure_water(g, CX, lerp(40, 160, p), 900)
    g.pill(CX, 680, 200, 48, OCEAN, 'SILFRA', PARCH, 18, a=clamp(p * 2))


def s2(g, u, I):   # two plates pulling apart
    p = ease_out(prog(u, .1, 1.0))
    rock_wall(g, lerp(CX - 100, CX - 170, p), 900, a=.9)
    rock_wall(g, lerp(CX + 100, CX + 170, p), 900, a=.9, flip=-1)
    fissure_water(g, CX, lerp(90, 190, p), 900)


def s3(g, u, I):   # 2 centimeters a year
    rock_wall(g, CX - 150, 920, a=.5)
    rock_wall(g, CX + 150, 920, a=.5, flip=-1)
    p = ease_out(prog(u, .1, 1.2))
    with g.at(CX, 700, 1):
        g.counter(0, 0, 0, 2, p, '{:.0f} CM/YR', 36, PARCH)


def s4(g, u, I):   # snowmelt from a glacier
    glacier(g, CX, 780, 1.1)
    rock_wall(g, CX - 150, 980, a=.4)
    rock_wall(g, CX + 150, 980, a=.4, flip=-1)


def s5(g, u, I):   # decades filtering underground
    p = ease_out(prog(u, .1, 1.0))
    for i in range(4):
        a = clamp(p * 5 - i, 0, 1)
        g.circle(CX - 90 + i * 60, lerp(760, 1000, (i + 1) / 5), 10)
        g.fill(ACCENT, a * .8)


def s6(g, u, I):   # clearest water on earth
    rock_wall(g, CX - 150, 900, a=.9)
    rock_wall(g, CX + 150, 900, a=.9, flip=-1)
    fissure_water(g, CX, 170, 900, a=.9)
    for i in range(3):
        g.sparkle(CX - 30 + i * 30, 850 + i * 20, 12, WHITE, .6 + .3 * math.sin(I.t * 3 + i))


def s7(g, u, I):   # 300+ feet of visibility
    fissure_water(g, CX, 220, 900, a=.5)
    p = ease_out(prog(u, .1, 1.2))
    with g.at(CX, 700, 1):
        g.counter(0, 0, 0, 300, p, '{:.0f}+ FT', 38, PARCH)


def s8(g, u, I):   # freezing, just above zero
    thermometer(g, CX, 900, level=.08)


def s9(g, u, I):   # thousands snorkel here yearly
    rock_wall(g, CX - 150, 950, a=.5)
    rock_wall(g, CX + 150, 950, a=.5, flip=-1)
    p = ease_out(prog(u, .1, 1.0))
    for i in range(4):
        a = clamp(p * 5 - i, 0, 1)
        snorkeler(g, CX - 90 + i * 60, 900, .8, a)


def s10(g, u, I):  # one hand on each continent
    rock_wall(g, CX - 140, 900, a=.9)
    rock_wall(g, CX + 140, 900, a=.9, flip=-1)
    p = ease_out(out_back(prog(u, .1, 1.0)))
    with g.at(CX, 900, S(p)):
        snorkeler(g, 0, 0, 1.1)


def s11(g, u, I):  # two continents, one crack
    rock_wall(g, CX - 150, 900, a=.9)
    rock_wall(g, CX + 150, 900, a=.9, flip=-1)
    fissure_water(g, CX, 170, 900, a=.9)
    p = ease_out(prog(u, .1, 1.0))
    g.pill(CX, 680, 300, 46, OCEAN, 'TWO CONTINENTS, ONE CRACK', PARCH, 13, a=clamp(p * 2))


def s12(g, u, I):  # cta
    fissure_water(g, CX, 100, 980, h=200, a=.4)
    mascots.draw(g, 'atlas', CX, 1000, 220, I.t, 'wave')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12])}
