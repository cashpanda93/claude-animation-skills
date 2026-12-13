"""Map Mysteries #24: The Land No Country Wants (Bir Tawil). Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
PARCH = '#E8D7A8'
OCEAN = '#0E3E63'
ACCENT = '#5CC8FF'
EGYPT = '#5A9BD4'
SUDAN = '#7FD48C'
SAND = '#D8B873'
GREY = '#8A8578'
RED = '#D81E3A'
GOLD = '#FFD54A'


def S(v):
    return max(.001, v)


def neighbor(g, x, y, w, h, col, label=None, a=1.0):
    g.rrect(x - w / 2, y - h / 2, w, h, 20); g.fill(col, .7 * a)
    if label:
        g.text(x, y + 8, label, 22, OCEAN, a=a)


def patch(g, x, y, scale=1.0, col=SAND, a=1.0):
    with g.at(x, y, S(scale), 0, a):
        g.poly([(-70, -40), (70, -40), (50, 50), (-50, 50)]); g.fill(col)
        g.poly([(-70, -40), (70, -40), (50, 50), (-50, 50)]); g.stroke(PARCH, 3, .8)


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # poster: nobody claims this land
    neighbor(g, 220, 870, 300, 380, EGYPT, 'EGYPT')
    neighbor(g, 760, 870, 300, 380, SUDAN, 'SUDAN')
    patch(g, CX, 870, 1.0, GREY)
    mascots.draw(g, 'atlas', CX, 1180, 150, I.t, 'think')


def s1(g, u, I):   # meet Bir Tawil
    neighbor(g, 220, 870, 300, 380, EGYPT, 'EGYPT')
    neighbor(g, 760, 870, 300, 380, SUDAN, 'SUDAN')
    p = ease_out(I.at('Tawil,', .8))
    patch(g, CX, 870, S(1.0 + .2 * p), GREY)
    g.pill(CX, 650, 280, 56, OCEAN, 'BIR TAWIL', PARCH, 22, a=clamp(p * 2))


def s2(g, u, I):   # a strange map mistake
    patch(g, CX, 920, 1.3, GREY)
    p = ease_out(prog(u, .1, 1.0))
    with g.at(CX, 700, lerp(.8, 1, out_back(p))):
        g.circle(0, 0, 70); g.stroke(PARCH, 6, .8)
        g.text(0, 10, '?', 44, PARCH)


def s3(g, u, I):   # two borders, drawn by Britain
    p1 = ease_out(I.at('1899', .8))
    p2 = ease_out(I.at('1902.', .8))
    g.ctx.move_to(CX, 700); g.ctx.line_to(lerp(CX, 250, clamp(p1 * 2)), 1100)
    g.stroke(PARCH, 4, .8, dash=[10, 8])
    g.ctx.move_to(CX, 700); g.ctx.line_to(lerp(CX, 730, clamp(p2 * 2)), 1100)
    g.stroke(ACCENT, 4, .8, dash=[10, 8])
    patch(g, CX, 920, 1.0, GREY, a=.6)
    if p1 > 0:
        g.pill(260, 1130, 150, 46, OCEAN, '1899', PARCH, 18, a=clamp(p1 * 2))
    if p2 > 0:
        g.pill(720, 1130, 150, 46, OCEAN, '1902', PARCH, 18, a=clamp(p2 * 2))


def s4(g, u, I):   # 1899: Sudan gets it
    neighbor(g, 220, 870, 300, 380, EGYPT, 'EGYPT', a=.6)
    neighbor(g, 760, 870, 300, 380, SUDAN, 'SUDAN')
    p = ease_out(I.at('Sudan.', .8))
    patch(g, CX, 870, S(1.0 + .15 * p), SUDAN)
    g.pill(CX, 650, 180, 50, OCEAN, '1899', PARCH, 24, a=clamp(p * 2))


def s5(g, u, I):   # 1902: Egypt gets it, Halaib to Sudan
    neighbor(g, 220, 870, 300, 380, EGYPT, 'EGYPT')
    neighbor(g, 760, 870, 300, 380, SUDAN, 'SUDAN', a=.6)
    p = ease_out(I.at('Sudan.', .8))
    patch(g, CX, 870, 1.0, EGYPT)
    patch(g, 820, 650, S(.7 + .3 * p), SUDAN, a=clamp(p * 2))
    g.pill(CX, 650, 180, 50, OCEAN, '1902', PARCH, 24)


def s6(g, u, I):   # both want Halaib, not this
    patch(g, 820, 650, .9, '#C97A3A')
    p = (math.sin(I.t * 4) + 1) / 2
    g.glow(820, 650, 100 + 20 * p, GOLD, .4)
    patch(g, CX, 920, 1.0, GREY, a=.5)


def s7(g, u, I):   # claiming it means losing more
    p = ease_out(prog(u, .1, 1.0))
    ang = lerp(-.15, .15, p)
    with g.at(CX, 760, 1, ang):
        g.ctx.move_to(-180, 0); g.ctx.line_to(180, 0)
        g.stroke(PARCH, 6, .8)
        g.circle(-180, 40, 30); g.fill(GREY, .8)
        g.circle(180, -40, 44); g.fill('#C97A3A', .9)
    patch(g, CX, 1020, .6, GREY)


def s8(g, u, I):   # stuck in legal limbo
    patch(g, CX, 920, 1.3, GREY)
    g.qmark(CX, 700, 110, PARCH, a=.4 + .2 * math.sin(I.t * 3))


def s9(g, u, I):   # self-proclaimed kings have tried
    patch(g, CX, 950, 1.1, GREY)
    p = ease_out(I.at('king.', .8))
    with g.at(CX, 760, S(out_back(p))):
        g.poly([(-40, 20), (-28, -20), (-10, 0), (0, -30), (10, 0), (28, -20), (40, 20)])
        g.fill(GOLD)


def s10(g, u, I):  # no government recognizes them
    patch(g, CX, 950, 1.1, GREY)
    p = ease_out(I.at('government.', .8))
    g.cross(CX, 760, S(.8 + .3 * p), RED)


def s11(g, u, I):  # truly belongs to no one
    patch(g, CX, 920, 1.3, GREY)
    p = ease_out(prog(u, .1, 1.1))
    with g.at(CX, 700, lerp(.8, 1, out_back(p))):
        g.pill(0, 0, 260, 60, OCEAN, 'NO ONE', PARCH, 26)


def s12(g, u, I):  # cta
    mascots.draw(g, 'atlas', CX, 900, 220, I.t, 'wave')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12])}
