"""MMA #3: The Four-Year Comeback That Won a Second Belt (GSP sub Bisping, UFC 217). Visual zone y 520-1180, centre x 490."""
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


def clock(g, x, y, r, col, p=1.0):
    g.circle(x, y, r); g.stroke(col, 8)
    g.ctx.move_to(x, y); g.ctx.line_to(x, y - r * .6 * p); g.stroke(col, 7)
    g.ctx.move_to(x, y); g.ctx.line_to(x + r * .4 * p, y + r * .2); g.stroke(col, 6)


def scale_icon(g, x, y, w, col):
    g.ctx.move_to(x, y - 70); g.ctx.line_to(x, y); g.stroke(col, 8)
    g.ctx.move_to(x - w / 2, y + 20); g.ctx.line_to(x + w / 2, y - 10); g.stroke(col, 7)
    g.circle(x - w / 2, y + 44, 24); g.stroke(col, 6)
    g.circle(x + w / 2, y + 14, 30); g.stroke(col, 6)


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
def s0(g, u, I):   # GSP walked away from the UFC in 2013
    p = ease_out(prog(u, 0, .7))
    fighter(g, CX, 1050, 400, BLUE, a=lerp(.5, 1, p))
    clock(g, CX + 120, 820, 60, GOLD, p)
    g.text(CX + 120, 900, '2013', 26, GOLD)


def s1(g, u, I):   # four years later, faced Bisping
    mat(g, CX, 1080, 340, 90)
    fighter(g, CX - 150, 1050, 380, BLUE)
    fighter(g, CX + 150, 1050, 380, RED, skin='#E8B589')
    p = ease_out(I.at('Bisping.', .8))
    with g.at(CX, 760, S(out_back(p))):
        g.counter(0, 20, 0, 4, p, '{:.0f} YEARS AWAY', 26, GOLD)


def s2(g, u, I):   # moved up a weight class
    p = ease_out(prog(u, .1, 1.0))
    scale_icon(g, CX, 870, 220 * lerp(.6, 1, p), WHITE)
    g.pill(CX, 1020, 280, 50, DARK, 'NEW WEIGHT CLASS', GOLD, 18, a=p)


def s3(g, u, I):   # Bisping hurt him early
    mat(g, CX, 1080, 340, 90)
    fighter(g, CX - 150, 1050, 380, BLUE)
    fighter(g, CX + 150, 1050, 380, RED, skin='#E8B589')
    p = ease_out(I.at('early,', .6))
    if p > 0:
        impact(g, CX - 60, 870, S(.5 + .5 * p), RED, p)


def s4(g, u, I):   # GSP settled in, started landing shots
    mat(g, CX, 1080, 340, 90)
    sway = math.sin(I.t * 3) * 14
    fighter(g, CX - 150, 1050, 380, BLUE)
    fighter(g, CX + 150 - sway, 1050, 380, RED, skin='#E8B589')


def s5(g, u, I):   # left hook drops Bisping, GSP sinks in a choke
    p = ease_out(I.at('choke.', .8))
    fighter(g, CX + 140, 1070, 280, RED, skin='#E8B589', pose='lie')
    with g.at(CX - 20, 950, 1, rot=lerp(0, -.25, p)):
        fighter(g, 0, 60, 320, BLUE)
    if p > 0:
        impact(g, CX + 80, 960, S(.5 + .4 * p), WHITE, p)


def s6(g, u, I):   # ref calls it, champion again
    p = ease_out(I.at('champion', .8))
    with g.at(CX, 870, lerp(.75, 1, out_back(p))):
        belt(g, 0, 0, 1.0, I.t)


def s7(g, u, I):   # fourth fighter in UFC history with titles in two divisions
    p = ease_out(prog(u, .1, 1.1))
    with g.at(CX, 850, lerp(.7, 1, out_back(p))):
        g.counter(0, 0, 0, 4, p, '{:.0f}th', 140, GOLD)
    g.text(CX, 1020, 'TWO-DIVISION CHAMP', 26, WHITE, a=p)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7])}
