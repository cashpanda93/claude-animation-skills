"""MMA #5: The Fight That Ended in a Brawl (Khabib vs McGregor, UFC 229). Visual zone y 520-1180, centre x 490."""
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


def fence(g, y0, y1, a=.5):
    for x in range(60, 930, 50):
        g.ctx.move_to(x, y0); g.ctx.line_to(x, y1)
    g.stroke(WHITE, 2, a * .3)


def impact(g, x, y, s, col=WHITE, a=1.0):
    g.glow(x, y, 150 * s, col, .6 * a)
    for i in range(8):
        ang = i * math.pi / 4
        g.ctx.move_to(x + math.cos(ang) * 44 * s, y + math.sin(ang) * 44 * s)
        g.ctx.line_to(x + math.cos(ang) * 104 * s, y + math.sin(ang) * 104 * s)
    g.stroke(col, 9 * s, a)


def tap(g, x, y, s, p):
    with g.at(x, y, S(s)):
        g.rrect(-40, -70, 80, 110, 24); g.fill('#E8B589')
        for i, dx in enumerate((-24, -8, 8, 24)):
            g.rrect(dx - 8, -140 + 20 * math.sin(p * 6 + i), 16, 80, 8); g.fill('#E8B589')
        g.glow(0, -60, 90 * p, WHITE, .5 * p)


def cash(g, x, y, s, crossed=0.0):
    with g.at(x, y, S(s)):
        g.rrect(-70, -44, 140, 88, 14); g.fill('#2E8B57')
        g.circle(0, 0, 30); g.stroke(WHITE, 5, .8)
        g.text(0, 10, '$', 34, WHITE)
        if crossed > 0:
            g.ctx.move_to(-80, -56); g.ctx.line_to(80, 56); g.stroke(RED, 10, crossed)


def newspaper(g, x, y, w, h):
    g.rrect(x - w / 2, y - h / 2, w, h, 10); g.fill(WHITE, .9)
    g.rrect(x - w / 2 + 14, y - h / 2 + 16, w - 28, h * .3, 4); g.fill(DARK, .15)
    for i in range(4):
        g.ctx.move_to(x - w / 2 + 14, y - h * .1 + i * 20); g.ctx.line_to(x + w / 2 - 14, y - h * .1 + i * 20)
    g.stroke(DARK, 3, .3)


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # the most hyped rivalry in the UFC
    mat(g, CX, 1080, 340, 90)
    p = ease_out(prog(u, 0, .6))
    fighter(g, CX - 150, 1050, 380 * lerp(.85, 1, p), BLUE)
    fighter(g, CX + 150, 1050, 380 * lerp(.85, 1, p), RED, skin='#E8B589')
    g.glow(CX, 780, 200, GOLD, .25)
    q = ease_out(I.at('McGregor', .7))
    if q > 0:
        with g.at(CX, 900, S(lerp(.6, 1, q))):
            g.glow(0, 0, 90, GOLD, .5 * q)
            g.text(0, 14, 'VS', 44, GOLD)


def s1(g, u, I):   # nearly 2.5 million pay-per-view buys
    p = ease_out(I.at('buys.', .9))
    with g.at(CX, 850, S(out_back(p))):
        g.text(0, -10, '2.4M', 94, GOLD)
        g.text(0, 46, 'PPV BUYS', 24, WHITE)


def s2(g, u, I):   # Khabib dominates, repeated takedowns
    fence(g, 700, 1150)
    fighter(g, CX + 120, 1070, 280, RED, skin='#E8B589', pose='lie')
    fighter(g, CX - 60, 980, 380, BLUE)
    g.pill(CX, 760, 260, 50, DARK, 'GROUND CONTROL', WHITE, 18)


def s3(g, u, I):   # round four, rear-naked choke, tap
    fence(g, 700, 1150)
    p = ease_out(I.at('tapped.', .7))
    fighter(g, CX + 120, 1070, 280, RED, skin='#E8B589', pose='lie')
    fighter(g, CX - 60, 980, 380, BLUE)
    tap(g, CX + 200, 880, .6, p)
    g.pill(CX, 760, 200, 46, DARK, 'ROUND 4', WHITE, 20)


def s4(g, u, I):   # Khabib jumps the cage
    fence(g, 650, 1150, .7)
    p = ease_out(I.at('cage', .9))
    fighter(g, CX, 1050 - 120 * p, 360, BLUE)
    g.ctx.move_to(60, 700); g.ctx.line_to(930, 700); g.stroke(WHITE, 6, .6)


def s5(g, u, I):   # brawl, teammate strikes McGregor
    fence(g, 650, 1150, .6)
    fighter(g, CX - 100, 1060, 320, RED, skin='#E8B589', pose='lie')
    fighter(g, CX + 100, 980, 340, '#8A2BE2')
    p = ease_out(I.at('struck', .7))
    if p > 0:
        impact(g, CX + 20, 920, S(.5 + .5 * p), RED, p)


def s6(g, u, I):   # officials withheld pay, investigation
    p = ease_out(prog(u, .1, 1.1))
    cash(g, CX, 870, lerp(.75, 1, p), crossed=p)
    g.text(CX, 1000, 'PAY WITHHELD', 26, WHITE, a=p)


def s7(g, u, I):   # still one of the wildest nights in UFC history
    p = ease_out(prog(u, .1, 1.1))
    with g.at(CX, 870, lerp(.8, 1, out_back(p))):
        newspaper(g, 0, 0, 280, 220)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7])}
