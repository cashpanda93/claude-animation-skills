"""Map Mysteries #14: Two Islands, 21 Hours Apart (Diomede Islands). Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
PARCH = '#E8D7A8'
OCEAN = '#0E3E63'
ACCENT = '#5CC8FF'
USA = '#5CC8FF'
RUS = '#D81E3A'
NIGHT = '#152B52'
DAY = '#F4C96B'


def S(v):
    return max(.001, v)


def island(g, x, y, r, col, label=None):
    g.circle(x, y, r)
    g.fill(col, .85)
    g.circle(x, y, r)
    g.stroke(PARCH, 3, .5)
    if label:
        g.text(x, y + r + 34, label, 20, PARCH)


def wave_strip(g, y, h, a=.3):
    g.rrect(60, y, 860, h, 0)
    g.fill(ACCENT, a)


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # poster
    wave_strip(g, 760, 320, .22)
    island(g, 330, 900, 90, USA)
    island(g, 650, 900, 90, RUS)
    g.ctx.move_to(490, 760); g.ctx.line_to(490, 1080)
    g.stroke(PARCH, 4, .6, dash=[12, 10])
    mascots.draw(g, 'atlas', CX, 650, 150, I.t, 'point')


def s1(g, u, I):   # between Alaska and Russia
    wave_strip(g, 760, 320, .22)
    p = ease_out(I.at('islands', 1.0))
    island(g, 330, 900, S(70 * p), USA)
    island(g, 650, 900, S(70 * p), RUS)
    g.pill(CX, 650, 300, 56, OCEAN, 'BERING STRAIT', PARCH, 20)


def s2(g, u, I):   # one US, one Russia
    wave_strip(g, 760, 320, .22)
    island(g, 330, 900, 80, USA, 'USA')
    island(g, 650, 900, 80, RUS, 'RUSSIA')


def s3(g, u, I):   # 2.4 miles apart
    wave_strip(g, 760, 320, .22)
    island(g, 330, 900, 70, USA)
    island(g, 650, 900, 70, RUS)
    p = ease_out(I.at('apart', .8))
    with g.at(CX, 860, S(out_back(p))):
        g.pill(0, 0, 260, 64, OCEAN, '2.4 MILES', PARCH, 24)


def s4(g, u, I):   # date line runs between them
    wave_strip(g, 760, 320, .22)
    island(g, 330, 900, 70, USA)
    island(g, 650, 900, 70, RUS)
    p = ease_out(I.at('them', .9))
    g.ctx.move_to(490, 700 + 60 * (1 - p)); g.ctx.line_to(490, 1080)
    g.stroke(PARCH, 5, .9 * p, dash=[14, 10])
    g.text(490, 690, 'DATE LINE', 20, PARCH, a=p)


def s5(g, u, I):   # 21 hours ahead
    g.rrect(60, 760, 400, 320, 0); g.fill(NIGHT, .5)
    g.rrect(520, 760, 400, 320, 0); g.fill(DAY, .35)
    island(g, 330, 900, 70, RUS)
    island(g, 650, 900, 70, USA)
    p = ease_out(I.at('ahead', .8))
    with g.at(330, 1000, S(out_back(p))):
        g.pill(0, 0, 220, 54, OCEAN, '+21 HRS', PARCH, 22)


def s6(g, u, I):   # Tomorrow Island, Yesterday Island
    g.rrect(60, 760, 400, 320, 0); g.fill(NIGHT, .5)
    g.rrect(520, 760, 400, 320, 0); g.fill(DAY, .35)
    island(g, 330, 900, 70, RUS)
    island(g, 650, 900, 70, USA)
    p = ease_out(I.at('Island', .7))
    with g.at(330, 1030, S(out_back(p))):
        g.pill(0, 0, 230, 52, OCEAN, 'TOMORROW', PARCH, 20)
    with g.at(650, 1030, S(out_back(p))):
        g.pill(0, 0, 230, 52, OCEAN, 'YESTERDAY', PARCH, 20)


def s7(g, u, I):   # families crossed freely until 1948
    wave_strip(g, 760, 320, .22)
    island(g, 330, 900, 70, USA)
    island(g, 650, 900, 70, RUS)
    p = (math.sin(I.t * 3) + 1) / 2
    with g.at(lerp(380, 600, p), 900 - 20 * math.sin(p * math.pi)):
        g.circle(0, 0, 14); g.fill(PARCH, .9)


def s8(g, u, I):   # one community split by the Cold War
    island(g, 490, 870, 90, '#8A8578')
    p = ease_out(I.at('Cold', .8))
    with g.at(CX, 1060, S(out_back(p))):
        g.pill(0, 0, 300, 60, OCEAN, 'ONE PEOPLE', PARCH, 22)
    mascots.draw(g, 'atlas', CX, 650, 140, I.t, 'think')


def s9(g, u, I):   # Soviet Union sealed the border
    island(g, 330, 900, 70, USA)
    island(g, 650, 900, 70, RUS)
    p = ease_out(I.at('good', 1.0))
    g.ctx.move_to(490, 760); g.ctx.line_to(490, 1080)
    g.stroke(RUS, S(3 + 7 * p), .9)


def s10(g, u, I):  # today only a military post
    island(g, 650, 900, 80, RUS)
    p = ease_out(I.at('post', .8))
    with g.at(650, 780, S(out_back(p))):
        g.poly([(-50, 30), (0, -40), (50, 30)])
        g.fill('#6B6B6B')
    g.text(650, 1020, 'NO CIVILIANS', 20, PARCH)


def s11(g, u, I):  # 80 people, frozen solid
    island(g, 330, 900, 80, USA)
    p = ease_out(I.at('80', .6))
    with g.at(330, 780, S(out_back(p))):
        g.pill(0, 0, 220, 56, OCEAN, '~80 PEOPLE', PARCH, 22)
    g.rrect(60, 960, 860, 140, 0); g.fill('#CFE8F5', .35)


def s12(g, u, I):  # swim between two different days
    wave_strip(g, 760, 320, .3)
    island(g, 330, 900, 70, USA)
    island(g, 650, 900, 70, RUS)
    p = ease_out(I.at('days', 1.0))
    with g.at(lerp(380, 600, p), 900):
        g.ellipse(0, 0, 30, 14)
        g.fill('#FFFFFF', .85)


def s13(g, u, I):  # tomorrow already next door
    g.rrect(60, 760, 400, 320, 0); g.fill(DAY, .35)
    g.rrect(520, 760, 400, 320, 0); g.fill(NIGHT, .5)
    island(g, 330, 900, 70, USA)
    island(g, 650, 900, 70, RUS)
    p = ease_out(I.at('door', .7))
    with g.at(650, 1030, S(out_back(p))):
        g.pill(0, 0, 260, 56, OCEAN, 'TOMORROW', PARCH, 22)


def s14(g, u, I):  # cta
    mascots.draw(g, 'atlas', CX, 900, 220, I.t, 'wave')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14])}
