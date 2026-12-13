"""Map Mysteries #9: One Country, 11 Different Times (Russia). Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
PARCH = '#E8D7A8'
OCEAN = '#0E3E63'
ACCENT = '#5CC8FF'
WARM = '#FFB347'


def S(v):
    return max(.001, v)


def strip(g, y=900, h=140, a=.9):
    g.rrect(70, y, 840, h, 24); g.fill(PARCH, a)


def clock(g, x, y, r, hour, col=OCEAN):
    g.circle(x, y, r); g.fill('#FFFFFF', .95)
    g.circle(x, y, r); g.stroke(col, 4)
    ang = (hour / 12) * math.tau - math.pi / 2
    g.ctx.move_to(x, y); g.ctx.line_to(x + math.cos(ang) * r * .6, y + math.sin(ang) * r * .6)
    g.stroke(col, 4)


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # poster
    strip(g, 900, 120)
    for i in range(11):
        x = 110 + i * 73
        clock(g, x, 900, 26, (i * 1.1) % 12)
    mascots.draw(g, 'atlas', CX, 1200, 170, I.t, 'wow')


def s1(g, u, I):   # widest country on Earth
    strip(g, 850, 160)
    p = ease_out(prog(u, .1, .8))
    with g.clip_rect(70, 850, int(840 * p), 160):
        strip(g, 850, 160, a=1)
    mascots.draw(g, 'atlas', CX, 1080, 190, I.t, 'wow')


def s2(g, u, I):   # 11 time zones total
    strip(g, 950, 110)
    p = ease_out(prog(u, .1, 1.2))
    n = int(p * 11)
    for i in range(n):
        x = 110 + i * 73
        clock(g, x, 950, 24, (i * 1.1) % 12)
    with g.at(CX, 720, 1):
        g.counter(0, 20, 0, 11, p, '{:.0f} time zones', 48, PARCH)


def s3(g, u, I):   # Kaliningrad to Kamchatka
    strip(g, 950, 110)
    for i in range(11):
        x = 110 + i * 73
        clock(g, x, 950, 20, (i * 1.1) % 12, col='#8A8578')
    p = ease_out(I.at('Kamchatka', 1.0))
    clock(g, 110, 950, S(26 * (1 + .2 * p)), 2, col='#D81E3A')
    clock(g, 870, 950, S(26 * (1 + .2 * p)), 12, col='#5CC8FF')
    g.pill(170, 780, 240, 60, OCEAN, 'KALININGRAD', PARCH, 18)
    g.pill(810, 1080, 240, 60, OCEAN, 'KAMCHATKA', PARCH, 18)


def s4(g, u, I):   # 10 hours apart
    p = ease_out(prog(u, .2, 1.6))
    with g.at(260, 850, 1):
        clock(g, 0, 0, 90, 2, col='#D81E3A')
    with g.at(720, 850, 1):
        clock(g, 0, 0, 90, 12, col='#5CC8FF')
    with g.at(CX, 1100, 1):
        g.counter(0, 20, 0, 10, p, '{:.0f} hours apart', 44, PARCH)


def s5(g, u, I):   # breakfast here, bedtime there
    with g.at(260, 850, 1):
        g.circle(0, 0, 70); g.fill(WARM, .85)
        g.text(0, 10, 'AM', 36, OCEAN)
    with g.at(720, 850, 1):
        g.circle(0, 0, 70); g.fill('#1E3A5F', .9)
        g.moon(0, 0, 40, PARCH)


def s6(g, u, I):   # 140+ degrees of longitude
    p = ease_out(prog(u, .2, 1.6))
    cx, cy, r = CX, 1000, 220
    g.ctx.arc(cx, cy, r, math.pi, math.pi + (142 / 180) * math.pi * p)
    g.stroke(ACCENT, 16, .8)
    g.circle(cx, cy, 10); g.fill(PARCH)
    with g.at(CX, 760, 1):
        g.counter(0, 20, 0, 140, p, '{:.0f} degrees', 46, PARCH)


def s7(g, u, I):   # a third of the globe
    g.circle(CX, 880, 220)
    g.paint(g.rgrad(CX - 60, 820, 300, [(0, '#5CC8FF'), (1, OCEAN)]))
    p = ease_out(prog(u, .2, 1.2))
    g.ctx.move_to(CX, 880)
    g.ctx.arc(CX, 880, 220, -math.pi / 2, -math.pi / 2 + (math.tau / 3) * p)
    g.ctx.close_path(); g.fill(PARCH, .7)


def s8(g, u, I):   # 2010, cut to nine zones
    p = I.at('2010', .6)
    with g.at(CX, 700, S(out_back(p))):
        g.rrect(-150, -50, 300, 100, 20); g.fill('#D81E3A')
        g.text(0, 16, '2010', 56, '#FFFFFF')
    strip(g, 950, 100)
    for i in range(9):
        x = 150 + i * 80
        clock(g, x, 950, 22, (i * 1.3) % 12, col='#8A8578')


def s9(g, u, I):   # 2014, eleven zones back
    p = I.at('back', .7)
    with g.at(CX, 700, S(out_back(p))):
        g.rrect(-150, -50, 300, 100, 20); g.fill('#1E8C5A')
        g.text(0, 16, '2014', 56, '#FFFFFF')
    strip(g, 950, 100)
    for i in range(11):
        x = 110 + i * 73
        clock(g, x, 950, 20, (i * 1.1) % 12)


def s10(g, u, I):  # France has more zones
    p = ease_out(prog(u, .2, 1.4))
    with g.at(CX, 850, 1):
        g.counter(0, 20, 0, 12, p, '{:.0f} zones (France)', 40, PARCH)


def s11(g, u, I):  # scattered across islands
    import random
    R = random.Random(9)
    for i in range(6):
        x = 150 + i * 130 + math.sin(I.t + i) * 10
        y = 850 + R.uniform(-80, 80)
        g.circle(x, y, 22 + R.uniform(0, 10)); g.fill(ACCENT, .7)


def s12(g, u, I):  # one unbroken mainland
    p = ease_out(I.at('unbroken', 1.0))
    with g.clip_rect(70, 880, int(840 * p), 140):
        strip(g, 880, 140, a=1)
    g.pill(CX, 1100, 380, 70, OCEAN, 'ONE UNBROKEN STRETCH', PARCH, 22)


def s13(g, u, I):  # could you schedule this?
    g.qmark(CX, 800, 180, PARCH, a=.3 + .2 * math.sin(I.t * 3))
    mascots.draw(g, 'atlas', CX, 1020, 210, I.t, 'think')


def s14(g, u, I):  # cta
    mascots.draw(g, 'atlas', CX, 900, 220, I.t, 'wave')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14])}
