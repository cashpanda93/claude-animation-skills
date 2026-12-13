"""MMA #4: The Flying Armbar That Made History (Demetrious Johnson sub Ray Borg, UFC 216). Visual zone y 520-1180, centre x 490."""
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


def belt(g, x, y, s, t=0.0):
    with g.at(x, y, S(s)):
        g.rrect(-100, -34, 200, 68, 20); g.fill(GOLD)
        g.rrect(-100, -34, 200, 68, 20); g.stroke(shade(GOLD, -.3), 6)
        g.circle(0, 0, 36); g.fill(shade(GOLD, -.15))
        g.circle(0, 0, 36); g.stroke(WHITE, 4)
        g.star(0, 0, 20, WHITE, .9, n=5)


def armlock(g, x, y, s, col=RED):
    with g.at(x, y, S(s)):
        g.rrect(-70, -18, 140, 36, 18); g.fill(shade(col, -.1))
        g.circle(-70, 0, 26); g.fill(col)
        g.circle(70, 0, 20); g.fill(col)
        g.circle(0, 0, 50); g.stroke(WHITE, 5, .6)


def tap(g, x, y, s, p):
    with g.at(x, y, S(s)):
        g.rrect(-40, -70, 80, 110, 24); g.fill('#E8B589')
        for i, dx in enumerate((-24, -8, 8, 24)):
            g.rrect(dx - 8, -140 + 20 * math.sin(p * 6 + i), 16, 80, 8); g.fill('#E8B589')
        g.glow(0, -60, 90 * p, WHITE, .5 * p)


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # flyweight champion, hardest to beat
    p = ease_out(prog(u, 0, .7))
    fighter(g, CX, 1050, 340, BLUE, a=lerp(.5, 1, p))
    belt(g, CX, 800, lerp(.6, .9, p), I.t)


def s1(g, u, I):   # UFC 216, eleventh straight defense
    mat(g, CX, 1080, 340, 90)
    fighter(g, CX - 150, 1050, 380, BLUE)
    fighter(g, CX + 150, 1050, 380, RED, skin='#E8B589')
    p = ease_out(I.at('time.', .9))
    with g.at(CX, 760, S(out_back(p))):
        g.counter(0, 0, 0, 11, p, '{:.0f}', 90, GOLD)
        g.text(0, 46, 'STRAIGHT DEFENSES', 24, WHITE)


def s2(g, u, I):   # broke Anderson Silva's record of 10
    p = ease_out(I.at('record', .8))
    with g.at(CX - 90, 880, 1):
        g.text(0, 0, '10', 70, WHITE, a=.5)
        g.ctx.move_to(-40, 20); g.ctx.line_to(40, -40); g.stroke(RED, 8, p)
    with g.at(CX + 110, 880, S(lerp(.8, 1.1, p))):
        g.text(0, 0, '11', 84, GOLD)


def s3(g, u, I):   # how he won became the real story
    mat(g, CX, 1080, 340, 90)
    fighter(g, CX - 150, 1050, 380, BLUE)
    fighter(g, CX + 150, 1050, 380, RED, skin='#E8B589')
    g.qmark(CX, 800, 90, WHITE, .8)


def s4(g, u, I):   # Johnson grabs Borg's back, suplexes him
    mat(g, CX, 1080, 340, 90)
    p = ease_out(I.at('air.', .9))
    fighter(g, CX - 150, 1050, 380, BLUE)
    with g.at(CX + 150, 1000, 1, rot=lerp(0, -math.pi * .9, p)):
        fighter(g, 0, -60, 300, RED, skin='#E8B589', pose='float')


def s5(g, u, I):   # mid-air, armbar locked in
    with g.at(CX + 60, 880, 1, rot=-.4):
        fighter(g, 0, 60, 300, RED, skin='#E8B589', pose='float')
    fighter(g, CX - 120, 1000, 360, BLUE)
    p = ease_out(I.at('armbar.', .7))
    if p > 0:
        armlock(g, CX + 40, 940, S(.5 + .6 * p), RED)


def s6(g, u, I):   # taps in round five
    p = ease_out(I.at('tapped', .8))
    tap(g, CX, 900, 1.1, p)
    g.pill(CX, 1050, 220, 50, DARK, 'ROUND 5', WHITE, 22, a=clamp(p * 2))


def s7(g, u, I):   # greatest submission in UFC history
    p = ease_out(prog(u, .1, 1.1))
    with g.at(CX, 870, lerp(.75, 1, out_back(p))):
        g.glow(0, 0, 180, GOLD, .4)
        g.circle(0, 0, 150); g.paint(g.rgrad(-30, -30, 220, [(0, shade(GOLD, .3)), (1, shade(GOLD, -.2))]))
        g.stroke(WHITE, 7)
        g.text(0, -6, 'GOAT', 60, DARK)
        g.text(0, 42, 'FLYWEIGHT', 20, DARK)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7])}
