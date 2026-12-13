"""MMA #6: The Fight Decided by a Single Point (Zhang vs Jedrzejczyk, UFC 248). Visual zone y 520-1180, centre x 490."""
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


def card(g, x, y, s, text, col=WHITE):
    with g.at(x, y, S(s)):
        g.rrect(-54, -72, 108, 144, 12); g.fill(col)
        g.stroke(DARK, 4, .4)
        g.text(0, 10, text, 28, DARK)


def bar(g, x, y, w, h, p, col):
    g.rrect(x, y - h, w * clamp(p), h, 6); g.fill(col)
    g.rrect(x, y - h, w, h, 6); g.stroke(WHITE, 2, .3)


def cross(g, x, y, s, col=WHITE):
    with g.at(x, y, S(s)):
        g.rrect(-50, -16, 100, 32, 8); g.fill(col)
        g.rrect(-16, -50, 32, 100, 8); g.fill(col)


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # UFC 248, Zhang defends strawweight title
    mat(g, CX, 1080, 340, 90)
    fighter(g, CX - 150, 1050, 380, RED, skin='#E8B589')
    fighter(g, CX + 150, 1050, 380, BLUE, skin='#E8B589')
    g.pill(CX, 700, 320, 60, DARK, 'UFC 248', WHITE, 26)


def s1(g, u, I):   # five full rounds of exchanges
    p = ease_out(I.at('exchanges.', .9))
    with g.at(CX, 850, S(out_back(p))):
        g.counter(0, 0, 0, 5, p, '{:.0f}', 90, GOLD)
        g.text(0, 46, 'FULL ROUNDS', 24, WHITE)


def s2(g, u, I):   # Jedrzejczyk's hematoma, kept swinging
    mat(g, CX, 1080, 340, 90)
    fighter(g, CX - 150, 1050, 380, RED, skin='#E8B589')
    fighter(g, CX + 150, 1050, 380, BLUE, skin='#E8B589')
    p = ease_out(I.at('hematoma', .7))
    if p > 0:
        g.circle(CX + 130, 900, S(14 + 10 * p)); g.fill('#8A2BE2', .7 * p)
        g.glow(CX + 130, 900, 60 * p, '#8A2BE2', .5 * p)


def s3(g, u, I):   # Jedrzejczyk landed more total strikes
    p = ease_out(prog(u, .1, 1.1))
    bar(g, CX - 150, 980, 90, 220 * p, 191 / 220, RED)
    bar(g, CX + 60, 980, 90, 220 * p, 170 / 220, BLUE)
    g.text(CX - 105, 1010, '191', 26, WHITE, a=p)
    g.text(CX + 105, 1010, '170', 26, WHITE, a=p)


def s4(g, u, I):   # two judges for Zhang by one point, third disagreed
    p = ease_out(I.at('point,', .8))
    card(g, CX - 160, 880, lerp(.8, 1, p), '48-47', RED)
    card(g, CX, 880, lerp(.8, 1, p), '48-47', RED)
    card(g, CX + 160, 880, lerp(.8, 1, p), '47-48', BLUE)


def s5(g, u, I):   # split decision, closest margin
    p = ease_out(I.at('margin.', .8))
    with g.at(CX, 870, S(lerp(.8, 1, p))):
        g.circle(0, 0, 130)
        g.paint(g.lgrad(-130, 0, 130, 0, [(0, RED), (.5, RED), (.5, BLUE), (1, BLUE)]))
        g.stroke(WHITE, 6)
        g.text(0, 10, '1 PT', 46, WHITE)


def s6(g, u, I):   # both went to the hospital
    p = ease_out(prog(u, .1, 1.0))
    cross(g, CX, 870, lerp(.75, 1, p), '#E8E8E8')
    g.pill(CX, 1010, 260, 50, DARK, 'NO SERIOUS INJURY', WHITE, 16, a=p)


def s7(g, u, I):   # called the greatest ever
    p = ease_out(prog(u, .1, 1.1))
    with g.at(CX, 870, lerp(.75, 1, out_back(p))):
        g.glow(0, 0, 180, GOLD, .4)
        g.circle(0, 0, 150); g.paint(g.rgrad(-30, -30, 220, [(0, shade(GOLD, .3)), (1, shade(GOLD, -.2))]))
        g.stroke(WHITE, 7)
        g.text(0, -6, 'GREATEST', 36, DARK)
        g.text(0, 34, 'EVER', 30, DARK)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7])}
