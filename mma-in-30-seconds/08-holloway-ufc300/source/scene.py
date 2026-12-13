"""MMA #8: The Knockout With One Second Left (Holloway KOs Gaethje, UFC 300). Visual zone y 520-1180, centre x 490."""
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


def clockface(g, x, y, r, label, col=WHITE):
    g.circle(x, y, r); g.stroke(col, 8)
    g.text(x, y + 10, label, r * .6, col)


def impact(g, x, y, s, col=WHITE, a=1.0):
    g.glow(x, y, 150 * s, col, .6 * a)
    for i in range(8):
        ang = i * math.pi / 4
        g.ctx.move_to(x + math.cos(ang) * 44 * s, y + math.sin(ang) * 44 * s)
        g.ctx.line_to(x + math.cos(ang) * 104 * s, y + math.sin(ang) * 104 * s)
    g.stroke(col, 9 * s, a)


def speech(g, x, y, w, h, text):
    g.rrect(x - w / 2, y - h / 2, w, h, 20); g.fill(WHITE, .95)
    g.poly([(x - 20, y + h / 2 - 4), (x + 10, y + h / 2 - 4), (x - 6, y + h / 2 + 34)]); g.fill(WHITE, .95)
    g.text(x, y + 8, text, 24, DARK)


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # Holloway vs Gaethje, BMF title
    mat(g, CX, 1080, 340, 90)
    fighter(g, CX - 150, 1050, 380, RED, skin='#E8B589')
    fighter(g, CX + 150, 1050, 380, BLUE)
    g.pill(CX, 720, 220, 56, DARK, 'BMF TITLE', GOLD, 24)


def s1(g, u, I):   # Gaethje drops Holloway, round four
    mat(g, CX, 1080, 340, 90)
    p = ease_out(I.at('knockdown.', .7))
    fighter(g, CX - 150, 1070, 280, RED, skin='#E8B589', pose='lie')
    fighter(g, CX + 120, 1000, 360, BLUE)
    g.pill(CX, 760, 200, 46, DARK, 'ROUND 4', WHITE, 22, a=clamp(p * 2))


def s2(g, u, I):   # ten seconds left, both point to the center
    mat(g, CX, 1080, 340, 90)
    fighter(g, CX - 150, 1050, 380, RED, skin='#E8B589')
    fighter(g, CX + 150, 1050, 380, BLUE)
    p = ease_out(prog(u, .1, 1.0))
    clockface(g, CX, 740, 50 * lerp(.8, 1, p), '10')


def s3(g, u, I):   # toe to toe, no defense
    mat(g, CX, 1080, 340, 90)
    fighter(g, CX - 80, 1050, 380, RED, skin='#E8B589')
    fighter(g, CX + 80, 1050, 380, BLUE)
    p = (math.sin(I.t * 10) + 1) / 2
    impact(g, CX - 20, 900, S(.3 + .2 * p), WHITE, .6)


def s4(g, u, I):   # one second left, clean right hand
    mat(g, CX, 1080, 340, 90)
    fighter(g, CX - 80, 1050, 380, RED, skin='#E8B589')
    fighter(g, CX + 80, 1050, 380, BLUE)
    p = ease_out(I.at('hand.', .6))
    clockface(g, CX, 720, 44, '0:01')
    if p > 0:
        impact(g, CX + 20, 890, S(.6 + .6 * p), GOLD, p)


def s5(g, u, I):   # Gaethje collapses face first
    fighter(g, CX + 130, 1080, 260, BLUE, pose='lie')
    fighter(g, CX - 110, 1000, 380, RED, skin='#E8B589')
    p = ease_out(I.at('octagon.', .7))
    for i in range(5):
        a = clamp(p * 6 - i, 0, 1)
        ang = -math.pi / 2 + (i - 2) * .5
        g.star(CX + 160 + math.cos(ang) * 80, 920 + math.sin(ang) * 50, 12, GOLD, a * .9, n=4, inner=.3)


def s6(g, u, I):   # greatest knockout ever, said Rogan
    p = ease_out(prog(u, .1, 1.1))
    with g.at(CX, 850, lerp(.8, 1, out_back(p))):
        speech(g, 0, 0, 340, 150, 'GREATEST EVER')


def s7(g, u, I):   # Holloway takes BMF title, calls out champion
    p = ease_out(prog(u, .1, 1.1))
    with g.at(CX, 820, lerp(.8, 1, out_back(p))):
        g.glow(0, 0, 160, GOLD, .35)
        g.rrect(-110, -40, 220, 80, 24); g.fill(GOLD)
        g.circle(0, 0, 40); g.fill(shade(GOLD, -.15))
        g.star(0, 0, 22, WHITE, .9, n=5)
    g.arrow(CX, 960, CX + 160, 960, WHITE, 8, 24, p)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7])}
