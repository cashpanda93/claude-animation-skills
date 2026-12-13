"""Map Mysteries #7: Farther North Than You Think. Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
PARCH = '#E8D7A8'
OCEAN = '#0E3E63'
ACCENT = '#5CC8FF'
WIN = '#7FD48C'
LOSE = '#8A8578'


def S(v):
    return max(.001, v)


def latline(g, y, a=.5):
    g.ctx.move_to(70, y); g.ctx.line_to(910, y)
    g.stroke(ACCENT, 2, a, dash=[14, 10])


def pin(g, x, y, label, col=PARCH, scale=1.0):
    s = scale
    g.droplet(x, y, 34 * s, col)
    g.circle(x, y - 10 * s, 12 * s); g.fill(OCEAN)
    g.text(x, y + 56 * s, label, 26 * s, PARCH)


def vs_badge(g, x, y, p=1.0):
    with g.at(x, y, S(out_back(p))):
        g.circle(0, 0, 54); g.fill('#D81E3A')
        g.text(0, 10, 'VS', 44, '#FFFFFF')


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # poster
    for i, y in enumerate((680, 850, 1020)):
        latline(g, y, .4)
    pin(g, 260, 650, 'LONDON')
    pin(g, 720, 650, 'CALGARY')
    pin(g, 260, 850, 'WINNIPEG')
    pin(g, 720, 850, 'PARIS')
    pin(g, 260, 1020, 'ROME')
    pin(g, 720, 1020, 'CHICAGO')
    vs_badge(g, CX, 850, 1)
    mascots.draw(g, 'atlas', CX, 1250, 150, I.t, 'think')


def s1(g, u, I):   # London or Calgary?
    latline(g, 850)
    p = ease_out(prog(u, 0, .9))
    with g.at(lerp(CX, 260, p), 850, 1):
        pin(g, 0, 0, 'LONDON', scale=1.3)
    with g.at(lerp(CX, 720, p), 850, 1):
        pin(g, 0, 0, 'CALGARY', scale=1.3)
    vs_badge(g, CX, 850, ease_out(I.at('Calgary', .6)))


def s2(g, u, I):   # feels colder, more arctic
    latline(g, 850)
    pin(g, 260, 850, 'LONDON', scale=1.1)
    pin(g, 720, 850, 'CALGARY', scale=1.3)
    p = (math.sin(I.t * 4) + 1) / 2
    g.circle(720, 740, 22 + 4 * p); g.fill(ACCENT, .5 + .3 * p)


def s3(g, u, I):   # London wins, barely
    latline(g, 850)
    p = ease_out(I.at('Wrong', .7))
    pin(g, 260, 850, 'LONDON', col=WIN if p > .3 else PARCH, scale=1.3)
    pin(g, 720, 850, 'CALGARY', col=LOSE if p > .3 else PARCH, scale=1.1)
    if p > .3:
        g.check(260, 770, 1.1, WIN)
        g.pill(CX, 1130, 300, 64, OCEAN, 'LONDON, BARELY', PARCH, 24)


def s4(g, u, I):   # Winnipeg or Paris?
    latline(g, 850)
    p = ease_out(prog(u, 0, .9))
    with g.at(lerp(CX, 260, p), 850, 1):
        pin(g, 0, 0, 'WINNIPEG', scale=1.3)
    with g.at(lerp(CX, 720, p), 850, 1):
        pin(g, 0, 0, 'PARIS', scale=1.3)
    vs_badge(g, CX, 850, ease_out(I.at('Paris', .6)))


def s5(g, u, I):   # Winnipeg wins again
    latline(g, 850)
    p = ease_out(I.at('wins', .7))
    pin(g, 260, 850, 'WINNIPEG', col=WIN if p > .3 else PARCH, scale=1.3)
    pin(g, 720, 850, 'PARIS', col=LOSE if p > .3 else PARCH, scale=1.1)
    if p > .3:
        g.check(260, 770, 1.1, WIN)


def s6(g, u, I):   # Rome or Chicago?
    latline(g, 850)
    p = ease_out(prog(u, 0, .9))
    with g.at(lerp(CX, 260, p), 850, 1):
        pin(g, 0, 0, 'ROME', scale=1.3)
    with g.at(lerp(CX, 720, p), 850, 1):
        pin(g, 0, 0, 'CHICAGO', scale=1.3)
    vs_badge(g, CX, 850, ease_out(I.at('Chicago', .6)))


def s7(g, u, I):   # basically a tie
    latline(g, 850)
    pin(g, 260, 850, 'ROME', col=WIN, scale=1.2)
    pin(g, 720, 850, 'CHICAGO', col=WIN, scale=1.2)
    p = ease_out(prog(u, .2, .9))
    with g.at(CX, 1100, S(out_back(p))):
        g.pill(0, 0, 260, 72, OCEAN, 'TIE', PARCH, 34)


def s8(g, u, I):   # why does London feel milder
    p = ease_out(prog(u, .2, 1.4))
    with g.at(260, 850, 1):
        g.rrect(-22, -90, 44, 180, 20); g.fill('#071F33', .6)
        g.counter(0, 50, 0, 47, p, '{:.0f}F', 32, ACCENT)
        g.text(0, -110, 'LONDON', 22, PARCH)
    with g.at(720, 850, 1):
        g.rrect(-22, -90, 44, 180, 20); g.fill('#071F33', .6)
        g.counter(0, 50, 0, 31, p, '{:.0f}F', 32, '#D81E3A')
        g.text(0, -110, 'CALGARY', 22, PARCH)
    mascots.draw(g, 'atlas', CX, 1080, 170, I.t, 'think')


def s9(g, u, I):   # ocean currents carry warmth
    g.ctx.move_to(130, 950); g.ctx.curve_to(400, 800, 600, 1000, 870, 820)
    g.stroke(ACCENT, 10, .6)
    p = (I.t * .4) % 1.0
    tx = lerp(130, 870, p)
    ty = 950 + math.sin(p * math.pi * 2) * 60
    g.circle(tx, ty, 14); g.fill('#FFFFFF', .85)
    g.pill(CX, 680, 360, 70, OCEAN, 'WARM ATLANTIC CURRENT', PARCH, 22)


def s10(g, u, I):  # plus 20 degrees in january
    p = ease_out(prog(u, .2, 1.6))
    with g.at(CX, 850, 1):
        g.counter(0, 20, 0, 20, p, '+{:.0f}F', 60, PARCH)
    g.text(CX, 1000, 'warmer in January', 34, PARCH, which='body')


def s11(g, u, I):  # latitude vs currents
    with g.at(260, 850, 1):
        g.sun(0, 0, 60, I.t, PARCH)
        g.text(0, 110, 'LATITUDE', 24, PARCH)
    with g.at(720, 850, 1):
        for i in range(3):
            g.ctx.move_to(-50, -20 + i * 20); g.ctx.line_to(50, -20 + i * 20)
        g.stroke(ACCENT, 6, .8)
        g.text(0, 110, 'CURRENTS', 24, PARCH)
    vs_badge(g, CX, 850, 1)


def s12(g, u, I):  # same line, different winters
    for i, y in enumerate((700, 850, 1000)):
        latline(g, y, .4)
    pin(g, 260, 700, 'LONDON', col=WIN, scale=.9)
    pin(g, 720, 700, 'CALGARY', col=LOSE, scale=.9)
    pin(g, 260, 850, 'WINNIPEG', col=WIN, scale=.9)
    pin(g, 720, 850, 'PARIS', col=LOSE, scale=.9)
    pin(g, 260, 1000, 'ROME', col=WIN, scale=.9)
    pin(g, 720, 1000, 'CHICAGO', col=WIN, scale=.9)


def s13(g, u, I):  # how many did you guess
    g.qmark(CX, 820, 200, PARCH, a=.3 + .2 * math.sin(I.t * 3))
    mascots.draw(g, 'atlas', CX, 1020, 220, I.t, 'point')


def s14(g, u, I):  # cta
    mascots.draw(g, 'atlas', CX, 900, 220, I.t, 'wave')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14])}
