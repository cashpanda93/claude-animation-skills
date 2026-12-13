"""Map Mysteries #3: Guess the Country by Its Outline (1): Chile, Italy, Norway, Japan.
Visual zone y 520-1180, centre x 490. Silhouettes are stylised, not literal coastlines."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, shade

CX = 490
PARCH = '#E8D7A8'
OCEAN = '#0E3E63'
GOLD = '#F2B84B'


def S(v):
    return max(.001, v)


def board(g, a=1.0):
    g.card(70, 540, 840, 640, PARCH, 36, a, border='#B89A5C')


def chile(g, x, y, s, col=GOLD):
    with g.at(x, y, s):
        g.smooth([(-14, -230), (14, -230), (22, -40), (16, 150), (6, 230), (-6, 230), (-16, 150), (-20, -40)], close=True)
        g.fill(col)


def italy(g, x, y, s, col=GOLD):
    with g.at(x, y, s):
        g.smooth([(-10, -210), (30, -210), (40, -60), (20, 40), (60, 120), (40, 190), (0, 150), (-10, 60), (-30, 20), (-20, -80)], close=True)
        g.fill(col)
        g.circle(58, 170, 16); g.fill(col)


def norway(g, x, y, s, col=GOLD):
    with g.at(x, y, s):
        pts = [(-20, -230)]
        for k in range(10):
            yy = -230 + k * 46
            xx = 10 + (18 if k % 2 else -4)
            pts.append((xx, yy))
        pts += [(30, 230), (-10, 230)]
        g.smooth(pts, close=True)
        g.fill(col)


def japan(g, x, y, s, col=GOLD):
    with g.at(x, y, s):
        for i, (dx, dy, r) in enumerate([(-10, -160, 30), (10, -90, 42), (0, -10, 50), (-16, 80, 40), (-30, 150, 24)]):
            g.ellipse(dx, dy, r, r * 1.6); g.fill(col)


SHAPES = {'chile': chile, 'italy': italy, 'norway': norway, 'japan': japan}


def countdown(g, u, I, word='three'):
    p = I.at(word, 2.0)
    n = clamp(1 - p) * 3
    k = 3 - int(p * 3 * .999)
    with g.at(CX, 900, S(out_back((p * 3) % 1 + .3))):
        g.circle(0, 0, 130); g.fill(OCEAN, .85)
        g.text(0, 30, str(max(1, k)), 150, PARCH)


def reveal(g, shape, name, u, I, word):
    board(g)
    SHAPES[shape](g, CX, 850, 1.0)
    p = I.at(word, .8)
    with g.at(CX, 1150, S(out_back(p))):
        g.pill(0, 0, 360, 90, OCEAN, name.upper(), PARCH, 46)


def s0(g, u, I):     # can you guess these four countries?
    board(g)
    for i, (shape, dx) in enumerate(zip(('chile', 'italy', 'norway', 'japan'), (-330, -110, 110, 330))):
        with g.at(CX + dx, 850, .42):
            SHAPES[shape](g, 0, 0, 1, col='#B89A5C')
        g.qmark(CX + dx, 1020, 70, OCEAN, a=.6 + .2 * math.sin(I.t * 3 + i))
    mascots.draw(g, 'atlas', CX, 1240, 170, I.t, 'point')


def s1(g, u, I):     # first one: 3, 2, 1
    board(g)
    countdown(g, u, I, 'three')


def s2(g, u, I):     # it's Chile
    reveal(g, 'chile', 'Chile', u, I, 'chile')


def s3(g, u, I):     # 4,270 km long, 177 wide
    board(g)
    chile(g, CX, 850, 1.0)
    p = ease_out(prog(u, .2, 1.6))
    q = ease_out(I.at('only', 1.2))
    with g.at(CX, 1150, 1, alpha=1 - q):
        g.rrect(-280, -60, 560, 120, 24); g.fill(OCEAN, .9)
        g.counter(0, 20, 0, 4270, p, '{:.0f} km long', 40, PARCH)
    with g.at(CX, 1150, S(out_back(q)), alpha=q):
        g.rrect(-260, -60, 520, 120, 24); g.fill('#D81E3A', .92)
        g.counter(0, 20, 0, 177, q, '{:.0f} km wide', 42, '#FFFFFF')


def s4(g, u, I):     # next one: 3, 2, 1
    board(g)
    countdown(g, u, I, 'three')


def s5(g, u, I):     # it's Italy
    reveal(g, 'italy', 'Italy', u, I, 'italy')


def s6(g, u, I):     # that ball is Sicily
    board(g)
    italy(g, CX, 850, 1.0)
    p = I.at('sicily', 1.0)
    with g.at(CX + 58, 1020, S(out_back(p))):
        g.pill(0, 0, 220, 60, '#D81E3A', 'SICILY', '#FFFFFF', 28)


def s7(g, u, I):     # next one: 3, 2, 1
    board(g)
    countdown(g, u, I, 'three')


def s8(g, u, I):     # it's Norway
    reveal(g, 'norway', 'Norway', u, I, 'norway')


def s9(g, u, I):     # over 100,000 km of coastline
    board(g)
    norway(g, CX, 850, 1.0)
    p = ease_out(prog(u, .2, 2.0))
    with g.at(CX, 1150, 1):
        g.rrect(-300, -60, 600, 120, 24); g.fill(OCEAN, .9)
        g.counter(0, 20, 0, 100, p, '{:.0f},000+ km coast', 36, PARCH)


def s10(g, u, I):    # last one: 3, 2, 1
    board(g)
    countdown(g, u, I, 'three')


def s11(g, u, I):    # it's Japan
    reveal(g, 'japan', 'Japan', u, I, 'japan')


def s12(g, u, I):    # 14,000+ islands found in 2023
    board(g)
    japan(g, CX, 850, 1.0)
    p = ease_out(prog(u, .2, 2.0))
    with g.at(CX, 1150, 1):
        g.rrect(-300, -60, 600, 120, 24); g.fill(OCEAN, .9)
        g.counter(0, 20, 0, 14, p, '{:.0f},000+ islands', 38, PARCH)


def s13(g, u, I):    # how many did you get right?
    board(g)
    for i, (shape, dx) in enumerate(zip(('chile', 'italy', 'norway', 'japan'), (-330, -110, 110, 330))):
        with g.at(CX + dx, 850, .42):
            SHAPES[shape](g, 0, 0, 1)
    with g.at(CX, 1240, S(out_back(prog(u, .3, .8)))):
        g.pill(0, 0, 440, 90, OCEAN, 'HOW MANY DID YOU GET?', PARCH, 34)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13])}
