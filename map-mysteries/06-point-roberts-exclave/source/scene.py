"""Map Mysteries #6: The US Town You Reach Through Canada. Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
PARCH = '#E8D7A8'
OCEAN = '#0E3E63'
ACCENT = '#5CC8FF'
US = '#5CC8FF'
CA = '#D81E3A'


def S(v):
    return max(.001, v)


PENINSULA = [
    (-160, -200), (120, -210), (170, -120), (150, -30), (40, 60),
    (10, 140), (-30, 150), (-60, 70), (-140, 20), (-190, -80),
]


def coastline(g, x, y, scale=1.0):
    pts = [(x + px * scale, y + py * scale) for px, py in PENINSULA]
    g.smooth(pts, close=True)
    g.fill(CA, .85)


def gate(g, x, y, s=1.0):
    g.rrect(x - 50 * s, y - 10 * s, 100 * s, 20 * s, 6 * s); g.fill('#8A8578')
    g.rrect(x - 6 * s, y - 70 * s, 12 * s, 70 * s, 4 * s); g.fill('#D81E3A')
    g.rrect(x - 50 * s, y - 70 * s, 100 * s, 14 * s, 4 * s); g.fill('#FFFFFF')


def car(g, x, y, s=1.0, col='#E8D7A8'):
    g.rrect(x - 36 * s, y - 14 * s, 72 * s, 24 * s, 8 * s); g.fill(col)
    g.rrect(x - 18 * s, y - 26 * s, 38 * s, 16 * s, 6 * s); g.fill(col)
    g.circle(x - 20 * s, y + 12 * s, 9 * s); g.fill('#071F33')
    g.circle(x + 20 * s, y + 12 * s, 9 * s); g.fill('#071F33')


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # poster
    coastline(g, CX, 850, 1.1)
    with g.clip_rect(70, 940, 840, 300):
        coastline(g, CX, 850, 1.1)
    g.rrect(70, 935, 840, 6, 0); g.fill(US, .9)
    for i in range(14):
        xx = 70 + i * 60
        g.ctx.move_to(xx, 935); g.ctx.line_to(xx + 30, 935)
    g.stroke(PARCH, 4, .8, dash=[16, 10])
    mascots.draw(g, 'atlas', CX, 1230, 170, I.t, 'point')


def s1(g, u, I):   # must cross canada first
    coastline(g, CX, 870, 1.0)
    gate(g, CX, 650, 1.1)
    p = ease_out(I.at('cross', 1.0))
    with g.at(lerp(250, CX, p), 650, 1):
        car(g, 0, 0, 1.0)


def s2(g, u, I):   # Point Roberts, Washington
    coastline(g, CX, 870, 1.0)
    p = ease_out(prog(u, .2, .9))
    with g.at(CX, 1180, S(out_back(p))):
        g.pill(0, 0, 440, 86, OCEAN, 'POINT ROBERTS, WA', PARCH, 30)


def s3(g, u, I):   # 1846, 49th parallel
    p = I.at('1846', .6)
    with g.at(CX, 650, S(out_back(p))):
        g.rrect(-180, -55, 360, 110, 22); g.fill('#D81E3A')
        g.text(0, 18, '1846', 64, '#FFFFFF')
    q = ease_out(I.at('parallel', .9))
    g.ctx.move_to(70, 950); g.ctx.line_to(lerp(70, 910, q), 950); g.stroke(PARCH, 5, .85)
    if q > .05:
        g.pill(CX, 1100, 360, 70, OCEAN, '49TH PARALLEL', PARCH, 26)


def s4(g, u, I):   # drawn without checking the coast
    coastline(g, CX, 900, .9, )
    g.ctx.move_to(70, 950); g.ctx.line_to(910, 950); g.stroke(PARCH, 5, .85)
    p = (math.sin(I.t * 3) + 1) / 2
    g.circle(70 + p * 840, 950, 10); g.fill('#FFFFFF', .8)


def s5(g, u, I):   # sliced a peninsula
    coastline(g, CX, 870, 1.0)
    p = ease_out(prog(u, .2, 1.2))
    with g.clip_rect(70, 950, 840, int(60 + 200 * p)):
        g.rrect(70, 950, 840, 260, 0); g.fill(US, .85)
    g.ctx.move_to(70, 950); g.ctx.line_to(910, 950); g.stroke(PARCH, 5, .9)


def s6(g, u, I):   # US land, Canadian soil
    coastline(g, CX, 870, 1.0)
    with g.clip_rect(70, 950, 840, 260):
        g.rrect(70, 950, 840, 260, 0); g.fill(US, .85)
    g.ctx.move_to(70, 950); g.ctx.line_to(910, 950); g.stroke(PARCH, 5, .9)
    g.pill(CX - 160, 1060, 220, 60, US, 'US LAND', OCEAN, 22)
    g.pill(CX + 180, 780, 240, 60, CA, 'CANADIAN SOIL', '#FFFFFF', 20)


def s7(g, u, I):   # 1300 people
    coastline(g, CX, 900, .8)
    p = ease_out(prog(u, .2, 1.6))
    with g.at(CX, 680, 1):
        g.counter(0, 20, 0, 1300, p, '{:.0f} people', 50, PARCH)


def s8(g, u, I):   # kids cross border to school
    coastline(g, CX, 900, .9)
    gate(g, CX, 700, 1.0)
    p = ease_out(I.at('school', 1.0))
    with g.at(lerp(220, CX, p), 700, .9):
        g.rrect(-40, -20, 80, 36, 8); g.fill('#FFD54A')
        g.rrect(-28, -32, 56, 18, 6); g.fill('#FFD54A')


def s9(g, u, I):   # passport check
    p = I.at('passport', .6)
    with g.at(CX, 850, 1):
        g.rrect(-110, -150, 220, 300, 18); g.fill('#1E3A5F')
        g.rrect(-80, -110, 160, 100, 8); g.fill(PARCH, .9)
    with g.at(CX, 850, S(out_back(p))):
        g.circle(0, 0, 70); g.stroke('#D81E3A', 8, .85)
        g.text(0, 10, 'CHECK', 26, '#D81E3A')


def s10(g, u, I):  # 25 miles away
    p = ease_out(prog(u, .2, 1.6))
    with g.at(CX, 850, 1):
        g.counter(0, 20, 0, 25, p, '{:.0f} miles away', 46, PARCH)


def s11(g, u, I):  # drive through another country
    coastline(g, CX, 950, .7)
    p = (I.t * .3) % 1.0
    path = [(150, 650), (450, 600), (700, 700), (850, 600)]
    idx = min(int(p * (len(path) - 1)), len(path) - 2)
    local = p * (len(path) - 1) - idx
    x = lerp(path[idx][0], path[idx + 1][0], local)
    y = lerp(path[idx][1], path[idx + 1][1], local)
    g.smooth(path); g.stroke(PARCH, 4, .5, dash=[10, 10])
    car(g, x, y, 1.0)


def s12(g, u, I):  # pene-exclave
    p = I.at('exclave', .6)
    with g.at(CX, 850, S(out_back(p))):
        g.pill(0, 0, 460, 96, OCEAN, 'PENE-EXCLAVE', PARCH, 32)
    mascots.draw(g, 'atlas', CX, 1050, 190, I.t, 'think')


def s13(g, u, I):  # one line, one stranded town
    coastline(g, CX, 820, .9, )
    g.qmark(CX + 150, 700, 120, PARCH, a=.3 + .2 * math.sin(I.t * 3))


def s14(g, u, I):  # cta
    coastline(g, CX, 780, .8)
    mascots.draw(g, 'atlas', CX, 1160, 170, I.t, 'wave')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14])}
