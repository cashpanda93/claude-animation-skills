"""Map Mysteries #31: China Spans Five Time Zones but Uses One. Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
PARCH = '#E8D7A8'
OCEAN = '#0E3E63'
ACCENT = '#5CC8FF'
RED = '#D81E3A'
WHITE = '#FFFFFF'


def S(v):
    return max(.001, v)


def block(g, x=70, y=900, w=840, h=160, col=PARCH, a=1.0):
    g.rrect(x, y, w, h, 20); g.fill(col, a)


def stripes(g, n, x=70, y=900, w=840, h=160, a=.4, highlight=-1):
    seg = w / n
    for i in range(n):
        col = ACCENT if i == highlight else OCEAN
        aa = 1.0 if i == highlight else a
        g.rrect(x + i * seg + 2, y, seg - 4, h, 6); g.fill(col, aa)


def clock(g, x, y, r, hour, col=OCEAN, a=1.0):
    g.circle(x, y, r); g.fill('#FFFFFF', .95 * a)
    g.circle(x, y, r); g.stroke(col, 3, a)
    ang = (hour / 12) * math.tau - math.pi / 2
    g.ctx.move_to(x, y); g.ctx.line_to(x + math.cos(ang) * r * .6, y + math.sin(ang) * r * .6)
    g.stroke(col, 3, a)


def sun(g, x, y, r, t, col='#FFD24A', a=1.0):
    g.circle(x, y, r); g.fill(col, a)
    for i in range(10):
        ang = i * math.tau / 10 + t * .4
        x1, y1 = x + math.cos(ang) * r * 1.2, y + math.sin(ang) * r * 1.2
        x2, y2 = x + math.cos(ang) * r * 1.6, y + math.sin(ang) * r * 1.6
        g.ctx.move_to(x1, y1); g.ctx.line_to(x2, y2)
        g.stroke(col, 4, a)


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # poster: one time zone for China
    block(g, a=.3)
    stripes(g, 5, a=.25)
    clock(g, CX, 980, 60, 3)
    mascots.draw(g, 'atlas', CX, 680, 150, I.t, 'wow')


def s1(g, u, I):   # as wide as the US
    p = ease_out(prog(u, .1, 1.0))
    with g.clip_rect(70, 850, int(840 * p), 100):
        block(g, y=850, h=100, a=.9)
    g.pill(CX, 1050, 260, 46, OCEAN, 'US-SIZED WIDTH', PARCH, 18, a=clamp(p * 2))


def s2(g, u, I):   # should span five time zones
    block(g, y=850, h=100, a=.3)
    p = ease_out(prog(u, .1, 1.2))
    n = int(p * 5)
    stripes(g, n if n > 0 else 1, y=850, h=100, a=.7)
    with g.at(CX, 700, 1):
        g.counter(0, 0, 0, 5, p, '{:.0f} ZONES', 44, PARCH)


def s3(g, u, I):   # one clock, whole country
    block(g, a=.9)
    p = ease_out(I.at('clock.', .8))
    clock(g, CX, 980, lerp(40, 70, p), 3)


def s4(g, u, I):   # official since 1949
    block(g, a=.5)
    clock(g, CX, 980, 60, 3)
    p = ease_out(prog(u, .1, 1.2))
    with g.at(CX, 760, 1):
        g.counter(0, 0, 1900, 1949, p, '{:.0f}', 46, PARCH)


def s5(g, u, I):   # keep the nation in sync
    block(g, a=.5)
    p = ease_out(prog(u, .1, 1.0))
    for i, dx in enumerate([-260, 0, 260]):
        a = clamp(p * 4 - i, 0, 1)
        clock(g, CX + dx, 980, 44, 3, a=a)


def s6(g, u, I):   # geography doesn't care
    block(g, a=.4)
    g.qmark(CX, 800, 110, PARCH, a=.3 + .2 * math.sin(I.t * 3))


def s7(g, u, I):   # 10am sunrise out west
    block(g, a=.5)
    p = ease_out(I.at('clock.', .9))
    sun(g, CX - 260, lerp(1050, 850, p), 46, I.t)
    clock(g, CX + 200, 950, 60, lerp(6, 10, p))


def s8(g, u, I):   # schedules shift hours later
    block(g, a=.4)
    p = ease_out(prog(u, .1, 1.0))
    clock(g, CX, 950, 60, lerp(8, 10, p))
    g.arrow(CX - 180, 1080, CX + 180, 1080, PARCH, 5, 18, p)


def s9(g, u, I):   # shops open around ten
    block(g, a=.9)
    p = ease_out(prog(u, .1, 1.0))
    g.pill(CX, 950, 260, 54, OCEAN, '10 AM - 7 PM', PARCH, 22, a=clamp(p * 2))


def s10(g, u, I):  # russia uses eleven zones
    block(g, y=850, h=100, a=.2)
    p = ease_out(prog(u, .1, 1.2))
    stripes(g, 11, y=850, h=100, a=.75)
    with g.at(CX, 700, 1):
        g.counter(0, 0, 0, 11, p, '{:.0f} ZONES', 42, PARCH)


def s11(g, u, I):  # one clock, one stretched morning
    block(g, a=.9)
    p = ease_out(prog(u, .1, 1.0))
    clock(g, CX, 980, 70, 3, a=clamp(p * 2))
    g.pill(CX, 790, 300, 48, OCEAN, 'ONE COUNTRY, ONE CLOCK', PARCH, 16, a=clamp(p * 2))


def s12(g, u, I):  # cta
    block(g, a=.2)
    mascots.draw(g, 'atlas', CX, 1000, 220, I.t, 'wave')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12])}
