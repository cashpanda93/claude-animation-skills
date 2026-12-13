"""Map Mysteries #28: The Island That Changes Country Every Six Months (Pheasant Island). Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
PARCH = '#E8D7A8'
OCEAN = '#0E3E63'
ACCENT = '#5CC8FF'
SPAIN = '#D8232A'
SPAIN2 = '#F0C419'
FRANCE = '#2B6CF6'
FRANCE2 = '#FFFFFF'
GOLD = '#FFD54A'


def S(v):
    return max(.001, v)


def river(g, a=.25):
    g.rrect(60, 760, 860, 220, 0); g.fill(ACCENT, a)


def island(g, x, y, scale=1.0, split=.5, a=1.0):
    with g.at(x, y, S(scale), 0, a):
        g.ellipse(0, 0, 150, 70)
        with g.clip_rect(-150, -70, int(300 * split), 140):
            g.ellipse(0, 0, 150, 70); g.fill(SPAIN2)
        with g.clip_rect(-150 + int(300 * split), -70, 300 - int(300 * split), 140):
            g.ellipse(0, 0, 150, 70); g.fill(FRANCE)


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # tiny island, two countries
    river(g, .3)
    island(g, CX, 870, 1.0)
    mascots.draw(g, 'atlas', CX, 1150, 150, I.t, 'wow')


def s1(g, u, I):   # meet Pheasant Island
    river(g, .3)
    p = ease_out(I.at('Island,', .8))
    island(g, CX, 870, S(1.0 + .15 * p))
    g.pill(CX, 680, 300, 56, OCEAN, 'PHEASANT ISLAND', PARCH, 20, a=clamp(p * 2))


def s2(g, u, I):   # not at the same time
    river(g, .3)
    island(g, CX, 870, 1.0)
    g.qmark(CX, 720, 90, PARCH, a=.4 + .2 * math.sin(I.t * 3))


def s3(g, u, I):   # Spain governs for 6 months
    river(g, .3)
    p = ease_out(I.at('it.', .8))
    island(g, CX, 870, 1.0, split=lerp(.5, 1.0, p))
    g.pill(CX, 680, 220, 50, OCEAN, 'SPAIN', PARCH, 24, a=clamp(p * 2))


def s4(g, u, I):   # then France takes over
    river(g, .3)
    p = ease_out(I.at('France.', .8))
    island(g, CX, 870, 1.0, split=lerp(1.0, 0.0, p))
    g.pill(CX, 680, 220, 50, OCEAN, 'FRANCE', PARCH, 24, a=clamp(p * 2))


def s5(g, u, I):   # since 1659, without a break
    river(g, .3)
    island(g, CX, 870, 1.0)
    p = ease_out(prog(u, .1, 1.1))
    with g.at(CX, 680, lerp(.8, 1, out_back(p))):
        g.pill(0, 0, 220, 56, OCEAN, '1659', PARCH, 26)


def s6(g, u, I):   # a treaty signed right there
    island(g, CX, 1000, .8)
    p = ease_out(I.at('island.', .8))
    with g.at(CX, 760, S(out_back(p))):
        g.rrect(-70, -90, 140, 180, 10); g.fill(PARCH)
        for i in range(4):
            g.ctx.move_to(-45, -60 + i * 35); g.ctx.line_to(45, -60 + i * 35)
        g.stroke(OCEAN, 3, .5)


def s7(g, u, I):   # ended decades of war
    island(g, CX, 1000, .8, a=.5)
    p = ease_out(prog(u, .1, 1.0))
    g.cross(CX, 760, S(.6 + .4 * clamp(p * 2)), '#8A2A2A')


def s8(g, u, I):   # handover day: papers exchanged
    island(g, CX, 1000, .8, a=.5)
    p = ease_out(I.at('papers.', .8))
    g.ctx.move_to(CX - 120, 780); g.ctx.line_to(CX + 120, 780)
    g.stroke(PARCH, 4, .7 * clamp(p * 2))
    g.rrect(CX - 30, 740, 60, 80, 6); g.fill(PARCH, clamp(p * 2))


def s9(g, u, I):   # smaller than a soccer field
    island(g, CX, 1000, .9)
    p = ease_out(prog(u, .1, 1.0))
    g.ctx.rectangle(CX - 160, 720, 320 * p, 120)
    g.stroke(PARCH, 3, .6, dash=[10, 8])


def s10(g, u, I):  # nobody lives there
    island(g, CX, 1000, .9, a=.6)
    g.qmark(CX, 760, 80, PARCH, a=.3 + .2 * math.sin(I.t * 3))


def s11(g, u, I):  # sovereignty like clockwork
    island(g, CX, 1050, .8, a=.5)
    p = I.t
    with g.at(CX, 780, 1, p * .6):
        g.circle(0, 0, 70); g.stroke(PARCH, 6, .8)
        g.ctx.move_to(0, 0); g.ctx.line_to(0, -50)
        g.stroke(PARCH, 5, .9)


def s12(g, u, I):  # cta
    mascots.draw(g, 'atlas', CX, 900, 220, I.t, 'wave')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12])}
