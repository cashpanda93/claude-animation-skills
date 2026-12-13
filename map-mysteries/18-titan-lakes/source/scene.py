"""Map Mysteries #18: The Moon Where Lakes Are Made of Liquid Gas (Titan). Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
PARCH = '#E8D7A8'
OCEAN = '#0E3E63'
ACCENT = '#5CC8FF'
HAZE = '#D9A15C'
HAZE_D = '#8B5A2B'
SEA = '#1B2A3D'
MERCURY = '#9C9C9C'


def S(v):
    return max(.001, v)


def titan_disc(g, x, y, r, a=1.0):
    g.glow(x, y, r * 1.5, HAZE, .3 * a)
    g.circle(x, y, r)
    g.paint(g.rgrad(x - r * .3, y - r * .3, r * 1.6, [(0, '#F0C080'), (.6, HAZE), (1, HAZE_D)]))


def sea_blob(g, x, y, w, h, col=SEA, a=1.0):
    g.ellipse(x, y, S(w), S(h))
    g.fill(col, a)


def lander(g, x, y, s=1.0, a=1.0):
    with g.at(x, y, S(s), 0, a):
        g.poly([(-16, 14), (0, -20), (16, 14)])
        g.fill('#C7CDD6')
        g.rrect(-6, 0, 12, 16, 3); g.fill('#8A8D99')


def raindrop(g, x, y, s=1.0, a=.8):
    g.ellipse(x, y, S(4 * s), S(10 * s))
    g.fill(ACCENT, a)


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # it rains on this moon (hook)
    titan_disc(g, CX, 900, 180)
    sea_blob(g, CX - 40, 870, 90, 40, SEA, .9)
    sea_blob(g, CX + 60, 940, 60, 28, SEA, .9)
    for i in range(5):
        t = (I.t * 2 + i * .5) % 3
        raindrop(g, CX - 150 + i * 70, 680 + t * 60, 1, .6)
    mascots.draw(g, 'atlas', CX, 1130, 130, I.t, 'look')


def s1(g, u, I):   # it's Titan, bigger than Mercury
    titan_disc(g, 320, 880, 150)
    g.circle(730, 920, 90)
    g.fill(MERCURY, .9)
    p = ease_out(I.at('Mercury.', .8))
    g.pill(320, 1060, 180, 50, OCEAN, 'TITAN', PARCH, 20, a=p)
    g.pill(730, 1040, 200, 50, OCEAN, 'MERCURY', PARCH, 18, a=p)


def s2(g, u, I):   # only moon with a thick atmosphere
    titan_disc(g, CX, 870, 170)
    p = (math.sin(I.t * 3) + 1) / 2
    g.circle(CX, 870, S(190 + 10 * p))
    g.stroke(HAZE, 6, .5 + .2 * p)


def s3(g, u, I):   # nearly 200 below zero
    titan_disc(g, CX, 870, 150, a=.6)
    p = ease_out(I.at('zero.', .8))
    with g.at(CX, 1080, S(out_back(p))):
        g.pill(0, 0, 260, 60, OCEAN, '-290°F', PARCH, 26)


def s4(g, u, I):   # water ice is solid rock
    with g.at(CX, 870, 1.0):
        g.rrect(-70, -60, 140, 120, 14)
        g.fill('#C7CDD6')
    p = ease_out(I.at('rock.', .8))
    g.pill(CX, 1050, 220, 54, OCEAN, 'ICE = ROCK', PARCH, 20, a=p)


def s5(g, u, I):   # methane stays liquid
    g.circle(CX, 870, S(90 + 10 * math.sin(I.t * 3)))
    g.fill(ACCENT, .7)
    p = ease_out(I.at('temperature.', .8))
    g.pill(CX, 1050, 260, 54, OCEAN, 'STILL LIQUID', PARCH, 20, a=p)


def s6(g, u, I):   # Titan has entire seas of liquid gas
    titan_disc(g, CX, 870, 170)
    p = ease_out(I.at('gas.', .8))
    sea_blob(g, CX - 30, 850, S(100 * p), S(45 * p), SEA, .95)
    sea_blob(g, CX + 70, 920, S(70 * p), S(32 * p), SEA, .95)


def s7(g, u, I):   # Kraken Mare, 1000+ km
    titan_disc(g, CX, 870, 170)
    sea_blob(g, CX - 20, 850, 120, 55, SEA, .95)
    p = ease_out(prog(u, .2, 1.4))
    with g.at(CX, 1070, 1):
        g.counter(0, 20, 0, 1200, p, '{:.0f} km', 34, PARCH)


def s8(g, u, I):   # Ligeia Mare, 500+ ft deep
    titan_disc(g, CX, 870, 170)
    sea_blob(g, CX + 60, 920, 70, 32, SEA, .95)
    p = ease_out(I.at('deep.', .8))
    g.ctx.move_to(CX + 60, 920); g.ctx.line_to(CX + 60, lerp(920, 1080, p))
    g.stroke(ACCENT, 3, .7, dash=[6, 5])
    g.pill(CX + 60, 1110, 220, 48, OCEAN, '500+ FT', PARCH, 18, a=p)


def s9(g, u, I):   # methane rain cycle
    g.circle(CX - 180, 740, 40); g.fill('#E8D7A8', .7)
    p1 = (math.sin(I.t * 3) + 1) / 2
    raindrop(g, CX - 180, 800 + p1 * 30, 1.2, .7)
    g.ctx.move_to(CX - 120, 900); g.ctx.line_to(CX + 60, 980)
    g.stroke(ACCENT, 4, .6)
    sea_blob(g, CX + 120, 1020, 70, 30, SEA, .9)


def s10(g, u, I):  # Earth's water cycle, with gas
    g.circle(260, 870, 80); g.fill('#3A7CC8', .8)
    g.text(260, 1000, 'EARTH', 20, PARCH)
    titan_disc(g, 720, 870, 80)
    g.text(720, 1000, 'TITAN', 20, PARCH)


def s11(g, u, I):  # Huygens landed there, 2005
    titan_disc(g, CX, 920, 160)
    p = ease_out(I.at('Huygens', .8))
    lander(g, CX, lerp(650, 800, p), 1.3)
    g.pill(CX, 1110, 220, 50, OCEAN, '2005', PARCH, 22, a=p)


def s12(g, u, I):  # farthest landing ever
    lander(g, CX, 850, 1.4)
    p = ease_out(prog(u, .2, 1.2))
    g.ctx.move_to(CX, 1080); g.ctx.line_to(CX, lerp(1080, 900, p))
    g.stroke(ACCENT, 3, .7, dash=[8, 6])
    g.text(CX, 1130, '1.2 BILLION KM', 20, PARCH, a=p)


def s13(g, u, I):  # it might be raining now
    titan_disc(g, CX, 900, 170)
    sea_blob(g, CX - 30, 880, 90, 40, SEA, .9)
    p = ease_out(I.at('now.', .8))
    for i in range(6):
        t = (I.t * 2.5 + i * .4) % 2.5
        raindrop(g, CX - 180 + i * 70, 650 + t * 80, 1, .5 + .3 * p)


def s14(g, u, I):  # cta
    mascots.draw(g, 'atlas', CX, 900, 220, I.t, 'wave')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14])}
