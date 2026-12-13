"""Map Mysteries #5: Africa Swallows the Map. Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
PARCH = '#E8D7A8'
OCEAN = '#0E3E63'
ACCENT = '#5CC8FF'


def S(v):
    return max(.001, v)


AFRICA_PTS = [
    (0, -270), (70, -250), (120, -190), (150, -120), (130, -40),
    (150, 30), (110, 110), (90, 190), (40, 260), (-10, 230),
    (-30, 150), (-80, 110), (-110, 40), (-90, -40), (-120, -110),
    (-90, -190), (-40, -250),
]


def africa(g, x, y, scale=1.0, fill=PARCH, a=1.0):
    pts = [(x + px * scale, y + py * scale) for px, py in AFRICA_PTS]
    g.smooth(pts, close=True)
    g.fill(fill, a)


def greenland(g, x, y, scale=1.0):
    pts = [(-70, -90), (40, -100), (70, -30), (50, 60), (0, 95), (-55, 60), (-80, -20)]
    pts = [(x + px * scale, y + py * scale) for px, py in pts]
    g.smooth(pts, close=True)
    g.fill('#D8D0C0', .9)


def blob(g, x, y, w, h, col, a=.92, label=None):
    g.rrect(x - w / 2, y - h / 2, w, h, min(w, h) * .18)
    g.fill(col, a)
    if label:
        g.text(x, y + 10, label, 26, OCEAN)


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # poster
    africa(g, CX, 850, 1.3)
    for dx, dy, w, h, c, lb in [(-60, -40, 170, 90, '#5CC8FF', 'US'), (90, -60, 110, 70, '#D81E3A', 'CHINA'),
                                 (10, 60, 90, 60, '#FF9A6B', 'INDIA'), (-110, 90, 40, 30, '#8A8578', 'JPN')]:
        blob(g, CX + dx, 850 + dy, w, h, c, .88, lb)
    mascots.draw(g, 'atlas', CX, 1230, 170, I.t, 'wow')


def s1(g, u, I):   # Greenland comparison
    p = ease_out(I.at('maps', .8))
    africa(g, CX, 850, lerp(1.3, .55, p))
    with g.at(CX, 700, 1):
        greenland(g, 0, 0, 1.1)


def s2(g, u, I):   # 14 times bigger
    p = ease_out(prog(u, .2, 1.6))
    africa(g, CX - 10, 900, .75)
    with g.at(CX, 650, 1):
        g.counter(0, 20, 0, 14, p, '{:.0f}x bigger', 56, PARCH)


def s3(g, u, I):   # the map is lying
    for lat in (-150, -80, 0, 80, 150):
        g.ctx.move_to(70, 850 + lat); g.ctx.line_to(910, 850 + lat)
    g.stroke(ACCENT, 2, .18)
    africa(g, CX, 850, 1.2, a=.5 + .3 * math.sin(I.t * 4))


def s4(g, u, I):   # Kai Krause tried something
    africa(g, CX, 870, 1.0)
    mascots.draw(g, 'atlas', CX, 1150, 190, I.t, 'think')


def s5(g, u, I):   # cut real countries to scale
    p = prog(u, .2, 1.2)
    with g.at(CX - 150, 750, S(p)):
        blob(g, 0, 0, 170, 90, '#5CC8FF', .9)
    with g.at(CX + 150, 950, S(p)):
        blob(g, 0, 0, 110, 70, '#D81E3A', .9)


def s6(g, u, I):   # dropped onto Africa outline
    africa(g, CX, 850, 1.3, a=.35)
    p = ease_out(I.at('dropped', .8))
    with g.at(CX - 60, lerp(400, 790, p), 1):
        blob(g, 0, 0, 170, 90, '#5CC8FF', .9)


def s7(g, u, I):   # United States slides in
    africa(g, CX, 850, 1.3, a=.35)
    p = ease_out(prog(u, 0, .9))
    with g.at(lerp(200, CX - 60, p), 790, 1):
        blob(g, 0, 0, 170, 90, '#5CC8FF', .92, 'US')


def s8(g, u, I):   # China fits next to it
    africa(g, CX, 850, 1.3, a=.35)
    blob(g, CX - 60, 790, 170, 90, '#5CC8FF', .92, 'US')
    p = ease_out(prog(u, 0, .9))
    with g.at(lerp(800, CX + 100, p), 740, 1):
        blob(g, 0, 0, 110, 70, '#D81E3A', .92, 'CHN')


def s9(g, u, I):   # India tucks into a corner
    africa(g, CX, 850, 1.3, a=.35)
    blob(g, CX - 60, 790, 170, 90, '#5CC8FF', .92, 'US')
    blob(g, CX + 100, 740, 110, 70, '#D81E3A', .92, 'CHN')
    p = ease_out(prog(u, 0, .9))
    with g.at(lerp(200, CX + 20, p), lerp(1100, 950, p), 1):
        blob(g, 0, 0, 90, 60, '#FF9A6B', .92, 'IND')


def s10(g, u, I):  # Japan is a speck
    africa(g, CX, 850, 1.3, a=.35)
    for dx, dy, w, h, c, lb in [(-60, -60, 170, 90, '#5CC8FF', 'US'), (100, -110, 110, 70, '#D81E3A', 'CHN'),
                                 (20, 100, 90, 60, '#FF9A6B', 'IND')]:
        blob(g, CX + dx, 850 + dy, w, h, c, .92, lb)
    p = ease_out(prog(u, 0, .9))
    with g.at(lerp(820, CX - 130, p), 1000, S(.3 + .7 * p)):
        blob(g, 0, 0, 40, 30, '#8A8578', .92)


def s11(g, u, I):  # plus most of Europe
    africa(g, CX, 850, 1.3, a=.35)
    for dx, dy, w, h, c in [(-60, -60, 170, 90, '#5CC8FF'), (100, -110, 110, 70, '#D81E3A'),
                             (20, 100, 90, 60, '#FF9A6B'), (-130, 120, 40, 30, '#8A8578')]:
        blob(g, CX + dx, 850 + dy, w, h, c, .92)
    p = ease_out(I.at('Europe', .8))
    with g.at(CX + 60, 1000, S(p)):
        blob(g, 0, 0, 130, 70, '#7FD4C8', .9, 'EU')


def s12(g, u, I):  # 6 countries, still not full
    africa(g, CX, 850, 1.3, a=.5)
    for dx, dy, w, h, c in [(-60, -60, 170, 90, '#5CC8FF'), (100, -110, 110, 70, '#D81E3A'),
                             (20, 100, 90, 60, '#FF9A6B'), (-130, 120, 40, 30, '#8A8578'),
                             (60, 20, 130, 70, '#7FD4C8')]:
        blob(g, CX + dx, 850 + dy, w, h, c, .9)
    p = ease_out(prog(u, .2, 1.4))
    with g.at(CX, 1170, 1):
        g.counter(0, 18, 0, 6, p, '{:.0f} countries', 44, PARCH)


def s13(g, u, I):  # why get this backwards
    g.qmark(CX, 820, 200, PARCH, a=.3 + .2 * math.sin(I.t * 3))
    mascots.draw(g, 'atlas', CX, 1020, 220, I.t, 'point')


def s14(g, u, I):  # cta line, favorite shrunk country
    africa(g, CX, 780, .9)
    mascots.draw(g, 'atlas', CX, 1160, 170, I.t, 'wave')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14])}
