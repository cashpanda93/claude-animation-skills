"""MMA #1: The Kick Nobody Saw Coming (Silva front kick KO of Belfort, UFC 126). Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, shade

CX = 490
RED = '#E10600'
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


def kick_leg(g, x, y, h, col, lift):
    """A raised front leg pivoting near the hip, for the kicking fighter."""
    s = h / 600
    with g.at(x + 10 * s, y - 150 * s, 1, rot=lerp(-.1, -1.55, lift)):
        g.rrect(-26 * s, 0, 52 * s, 240 * s, 26 * s); g.fill(shade(col, -.3))
        g.circle(0, 244 * s, 28 * s); g.fill(col)


def impact(g, x, y, s, col=WHITE, a=1.0):
    g.glow(x, y, 150 * s, col, .6 * a)
    for i in range(8):
        ang = i * math.pi / 4
        g.ctx.move_to(x + math.cos(ang) * 44 * s, y + math.sin(ang) * 44 * s)
        g.ctx.line_to(x + math.cos(ang) * 104 * s, y + math.sin(ang) * 104 * s)
    g.stroke(col, 9 * s, a)


def badge(g, x, y, r, label, sub, t=0.0):
    g.glow(x, y, r * 1.6, GOLD, .4)
    g.circle(x, y, r)
    g.paint(g.rgrad(x - r * .3, y - r * .3, r * 1.4, [(0, shade(GOLD, .3)), (1, shade(GOLD, -.2))]))
    g.stroke(WHITE, 7)
    g.text(x, y - 4, label, 46, DARK)
    g.text(x, y + 38, sub, 20, DARK)


def trophy(g, x, y, s, t=0.0):
    with g.at(x, y, S(s)):
        g.rrect(-50, -10, 100, 70, 14); g.fill(GOLD)
        g.rrect(-70, -40, 140, 40, 20); g.fill(shade(GOLD, .15))
        for side in (-1, 1):
            g.ctx.arc(side * 72, -20, 34, math.pi * (.3 if side > 0 else .2), math.pi * (1.2 if side > 0 else 1.7))
            g.stroke(GOLD, 14)
        g.rrect(-18, 56, 36, 30, 8); g.fill(shade(GOLD, -.1))
        g.rrect(-46, 84, 92, 18, 8); g.fill(shade(GOLD, -.2))
        for i in range(10):
            ang = -math.pi / 2 + i * .18 - .9
            g.circle(math.cos(ang) * 120 + 0, -40 + math.sin(ang) * 120, 4 + 3 * ((t + i) % 2))
            g.fill(WHITE, .5)


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # UFC 126, Silva vs Belfort, middleweight title
    mat(g, CX, 1080, 340, 90)
    p = ease_out(prog(u, 0, .6))
    fighter(g, CX - 150, 1050, 380 * lerp(.85, 1, p), RED)
    fighter(g, CX + 150, 1050, 380 * lerp(.85, 1, p), WHITE, skin='#E8B589')
    g.pill(CX, 700, 320, 60, DARK, 'UFC 126', WHITE, 26)
    q = ease_out(I.at('Belfort', .7))
    if q > 0:
        with g.at(CX, 950, S(lerp(.6, 1, q))):
            g.glow(0, 0, 90, GOLD, .5 * q)
            g.text(0, 14, 'VS', 44, GOLD)


def s1(g, u, I):   # slow tense start, circling
    mat(g, CX, 1080, 340, 90)
    sway = math.sin(I.t * 2.4) * 26
    fighter(g, CX - 150 + sway, 1050, 380, RED)
    fighter(g, CX + 150 - sway, 1050, 380, WHITE, skin='#E8B589')


def s2(g, u, I):   # then silva struck (kick windup)
    mat(g, CX, 1080, 340, 90)
    p = ease_out(I.at('kick', .9))
    fighter(g, CX - 150, 1050, 380, RED)
    kick_leg(g, CX - 150, 1050, 380, RED, p)
    fighter(g, CX + 150, 1050, 380, WHITE, skin='#E8B589')
    if p > .3:
        g.glow(CX - 20, 920, 100 * p, RED, .3 * p)


def s3(g, u, I):   # front kick lands on the chin
    mat(g, CX, 1080, 340, 90)
    fighter(g, CX - 150, 1050, 380, RED)
    kick_leg(g, CX - 150, 1050, 380, RED, 1.0)
    fighter(g, CX + 150, 1050, 380, WHITE, skin='#E8B589')
    p = ease_out(I.at('chin.', .6))
    if p > 0:
        impact(g, CX + 60, 870, S(.6 + .6 * p), WHITE, p)


def s4(g, u, I):   # down in an instant
    p = ease_out(I.at('dropped', .7))
    fighter(g, CX + 140, 1060, 300, WHITE, skin='#E8B589', pose='lie')
    fighter(g, CX - 150, 1000, 380, RED)
    for i in range(5):
        a = clamp(p * 6 - i, 0, 1)
        ang = -math.pi / 2 + (i - 2) * .5
        g.star(CX + 170 + math.cos(ang) * 90, 920 + math.sin(ang) * 60, 14, GOLD, a * .9, n=4, inner=.3)


def s5(g, u, I):   # ref stopped it before belfort could answer
    fighter(g, CX + 140, 1070, 280, WHITE, skin='#E8B589', pose='lie')
    p = ease_out(prog(u, .1, .9))
    fighter(g, CX - 40, 980 - 20 * p, 340, '#2B3A55', skin='#C98A5B')
    with g.at(CX - 40 + 60, 900 - 20 * p, 1, rot=lerp(0, -.6, p)):
        g.rrect(-18, -100, 36, 160, 18); g.fill('#2B3A55')


def s6(g, u, I):   # first front kick knockout in UFC history
    p = ease_out(I.at('first', .8))
    with g.at(CX, 880, S(out_back(p))):
        badge(g, 0, 0, 160, '1st', 'FRONT KICK KO', I.t)


def s7(g, u, I):   # fans still call it one of the greatest ever
    p = ease_out(prog(u, .1, 1.1))
    trophy(g, CX, 920, lerp(.75, 1, p), I.t)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7])}
