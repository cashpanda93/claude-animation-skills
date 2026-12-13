"""MMA #2: The Fighter Who Finally Beat the Unbeatable (Weidman KO of Silva, UFC 162). Visual zone y 520-1180, centre x 490."""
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


def crown(g, x, y, s, col):
    with g.at(x, y, S(s)):
        g.poly([(-60, 20), (-60, -10), (-30, -40), (0, -10), (30, -40), (60, -10), (60, 20)])
        g.fill(col)
        g.rrect(-60, 20, 120, 20, 6); g.fill(shade(col, -.15))
        g.circle(-30, -40, 9); g.fill(GOLD)
        g.circle(0, -10, 9); g.fill(GOLD)
        g.circle(30, -40, 9); g.fill(GOLD)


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
def s0(g, u, I):   # Silva hadn't lost in almost seven years
    mat(g, CX, 1080, 340, 90)
    fighter(g, CX - 150, 1050, 380, RED)
    fighter(g, CX + 150, 1050, 380, BLUE, skin='#E8B589')
    p = ease_out(I.at('years.', .9))
    with g.at(CX, 760, S(out_back(p))):
        g.counter(0, 20, 0, 7, p, '{:.0f} YEARS UNBEATEN', 30, GOLD)


def s1(g, u, I):   # Weidman steps into the cage
    mat(g, CX, 1080, 340, 90)
    p = ease_out(prog(u, 0, .7))
    fighter(g, CX - 150, 1050, 380, RED)
    fighter(g, CX + 150, 1050, 380 * lerp(.85, 1, p), BLUE, skin='#E8B589')
    g.pill(CX + 150, 760, 260, 50, DARK, 'UNDEFEATED', GOLD, 20, a=p)


def s2(g, u, I):   # Silva drops hands, starts taunting
    mat(g, CX, 1080, 340, 90)
    fighter(g, CX - 150, 1050, 380, RED)
    fighter(g, CX + 150, 1050, 380, BLUE, skin='#E8B589')
    p = ease_out(I.at('taunting', .8))
    for i in range(3):
        a = clamp(p * 4 - i, 0, 1)
        g.ctx.move_to(CX - 150 + 60 + i * 18, 900 - i * 10)
        g.ctx.line_to(CX - 150 + 110 + i * 18, 900 - i * 10)
        g.stroke(GOLD, 6, .6 * a)


def s3(g, u, I):   # waves him forward
    mat(g, CX, 1080, 340, 90)
    fighter(g, CX - 150, 1050, 380, RED)
    fighter(g, CX + 150, 1050, 380, BLUE, skin='#E8B589')
    p = ease_out(prog(u, .1, 1.0))
    g.arrow(CX - 10, 880, CX - 90, 880, GOLD, 10 * lerp(.6, 1, p), 26, p)


def s4(g, u, I):   # Weidman answers with a left hook
    mat(g, CX, 1080, 340, 90)
    fighter(g, CX - 150, 1050, 380, RED)
    fighter(g, CX + 150, 1050, 380, BLUE, skin='#E8B589')
    p = ease_out(I.at('hook,', .6))
    if p > 0:
        impact(g, CX - 60, 870, S(.6 + .6 * p), WHITE, p)


def s5(g, u, I):   # Silva collapses, ref stops it in round two
    p = ease_out(I.at('collapsed,', .7))
    fighter(g, CX - 150, 1060, 300, RED, pose='lie')
    fighter(g, CX + 140, 1000, 380, BLUE, skin='#E8B589')
    g.pill(CX, 780, 220, 54, DARK, 'ROUND 2', WHITE, 22, a=clamp(p * 2))


def s6(g, u, I):   # ended 7-year reign, 17-fight streak
    p = ease_out(prog(u, .1, 1.2))
    with g.at(CX, 850, lerp(.7, 1, out_back(p))):
        crown(g, 0, -40, 1.0, GOLD)
        g.ctx.move_to(-80, -20); g.ctx.line_to(80, 40); g.stroke(RED, 10, p)
    g.text(CX, 980, '17-0 STREAK', 30, WHITE)


def s7(g, u, I):   # Weidman champion, biggest shocks ever
    p = ease_out(prog(u, .1, 1.1))
    belt(g, CX, 900, lerp(.75, 1, p), I.t)
    for i in range(6):
        ang = i * math.pi / 3 + I.t
        g.sparkle(CX + math.cos(ang) * 150, 900 + math.sin(ang) * 90, 10, GOLD, .7)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7])}
