"""MMA #7: The Rival Who Already Had His Number (Pereira TKOs Adesanya, UFC 281). Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, shade

CX = 490
RED = '#E10600'
BLUE = '#2B6CF6'
WHITE = '#FFFFFF'
DARK = '#1A0000'
GOLD = '#FFC857'


def S(v):
    return max(.001, v)


def mat(g, cx, cy, w, h, a=.9):
    g.ellipse(cx, cy, w, h); g.fill(DARK, a)
    g.ellipse(cx, cy, w, h); g.stroke(WHITE, 5, .35)


def fighter(g, x, y, h, col, skin='#C98A5B', pose='stand', t=0.0, a=1.0):
    g.person(x, y, h, col, skin=skin, t=t, pose=pose, hair='#1A1008', a=a)


def ring_ropes(g, y0, y1, a=.5):
    for dy in (0, 40, 80):
        g.ctx.move_to(70, y0 + dy); g.ctx.line_to(910, y0 + dy)
    g.stroke(WHITE, 3, a * .5)
    g.ctx.move_to(70, y0); g.ctx.line_to(70, y1); g.stroke(WHITE, 5, a * .4)
    g.ctx.move_to(910, y0); g.ctx.line_to(910, y1); g.stroke(WHITE, 5, a * .4)


def impact(g, x, y, s, col=WHITE, a=1.0):
    g.glow(x, y, 150 * s, col, .6 * a)
    for i in range(8):
        ang = i * math.pi / 4
        g.ctx.move_to(x + math.cos(ang) * 44 * s, y + math.sin(ang) * 44 * s)
        g.ctx.line_to(x + math.cos(ang) * 104 * s, y + math.sin(ang) * 104 * s)
    g.stroke(col, 9 * s, a)


def belt(g, x, y, s, t=0.0):
    with g.at(x, y, S(s)):
        g.rrect(-100, -34, 200, 68, 20); g.fill(GOLD)
        g.rrect(-100, -34, 200, 68, 20); g.stroke(shade(GOLD, -.3), 6)
        g.circle(0, 0, 36); g.fill(shade(GOLD, -.15))
        g.circle(0, 0, 36); g.stroke(WHITE, 4)
        g.star(0, 0, 20, WHITE, .9, n=5)


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # Pereira already KO'd Adesanya once, in kickboxing
    ring_ropes(g, 740, 1140)
    p = ease_out(prog(u, 0, .6))
    fighter(g, CX - 150, 1050, 380 * lerp(.85, 1, p), '#8A2BE2')
    fighter(g, CX + 150, 1050, 380 * lerp(.85, 1, p), BLUE, skin='#E8B589')


def s1(g, u, I):   # 2017, only time Adesanya has ever been finished
    ring_ropes(g, 740, 1140, .4)
    fighter(g, CX - 150, 1060, 300, BLUE, skin='#E8B589', pose='lie')
    fighter(g, CX + 120, 1000, 360, '#8A2BE2')
    p = ease_out(I.at('finished.', .7))
    if p > 0:
        impact(g, CX - 60, 900, S(.5 + .5 * p), WHITE, p)
    g.pill(CX, 780, 180, 46, DARK, '2017', WHITE, 22)


def s2(g, u, I):   # years later, UFC middleweight title
    mat(g, CX, 1080, 340, 90)
    fighter(g, CX - 150, 1050, 380, BLUE, skin='#E8B589')
    fighter(g, CX + 150, 1050, 380, '#8A2BE2')
    belt(g, CX, 740, .55, I.t)


def s3(g, u, I):   # Adesanya controlling, hurt Pereira twice
    mat(g, CX, 1080, 340, 90)
    sway = math.sin(I.t * 3) * 14
    fighter(g, CX - 150, 1050, 380, BLUE, skin='#E8B589')
    fighter(g, CX + 150 + sway, 1050, 380, '#8A2BE2')
    g.pill(CX, 760, 220, 46, DARK, '4 ROUNDS UP', WHITE, 18)


def s4(g, u, I):   # round five, the combination that changed everything
    mat(g, CX, 1080, 340, 90)
    fighter(g, CX - 150, 1050, 380, BLUE, skin='#E8B589')
    fighter(g, CX + 150, 1050, 380, '#8A2BE2')
    p = ease_out(I.at('everything.', .7))
    if p > 0:
        impact(g, CX - 60, 880, S(.6 + .6 * p), RED, p)


def s5(g, u, I):   # TKO, Pereira becomes champion
    p = ease_out(I.at('champion.', .8))
    fighter(g, CX - 130, 1070, 280, BLUE, skin='#E8B589', pose='lie')
    fighter(g, CX + 110, 980, 380, '#8A2BE2')
    with g.at(CX, 760, S(lerp(.8, 1, p))):
        belt(g, 0, 0, 1.0, I.t)


def s6(g, u, I):   # the same kickboxing nightmare followed him
    fighter(g, CX, 1050, 380, BLUE, skin='#E8B589')
    p = (math.sin(I.t * 2) + 1) / 2
    with g.at(CX + 130, 880, 1):
        g.circle(0, 0, S(70 + 6 * p)); g.fill('#8A2BE2', .25 + .1 * p)
        g.stroke(WHITE, 3, .4)


def s7(g, u, I):   # fans counting down to the rematch
    p = ease_out(prog(u, .1, 1.1))
    with g.at(CX, 870, lerp(.75, 1, out_back(p))):
        g.glow(0, 0, 160, GOLD, .35)
        g.pill(0, 0, 320, 90, DARK, 'REMATCH', GOLD, 36)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7])}
