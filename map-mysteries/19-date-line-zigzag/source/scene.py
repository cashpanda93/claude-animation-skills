"""Map Mysteries #19: The Line That Zigzags Across the Pacific (International Date Line). Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
PARCH = '#E8D7A8'
OCEAN = '#0E3E63'
ACCENT = '#5CC8FF'
GOLD = '#FFD54A'


def S(v):
    return max(.001, v)


def sea(g, a=.25):
    g.rrect(60, 600, 860, 500, 0)
    g.fill(ACCENT, a)


def zigzag(g, pts, col=PARCH, w=4, a=.9, dash=True):
    g.ctx.move_to(pts[0][0], pts[0][1])
    for px, py in pts[1:]:
        g.ctx.line_to(px, py)
    if dash:
        g.stroke(col, w, a, dash=[12, 8])
    else:
        g.stroke(col, w, a)


def island(g, x, y, r=14, col=PARCH, a=1.0):
    g.circle(x, y, S(r)); g.fill(col, a)


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # poster
    sea(g, .22)
    zigzag(g, [(CX, 600), (CX, 750), (CX + 90, 820), (CX, 900), (CX, 1100)])
    g.pill(CX - 180, 700, 160, 50, OCEAN, 'TODAY', PARCH, 20)
    g.pill(CX + 180, 1000, 200, 50, OCEAN, 'TOMORROW', PARCH, 18)
    mascots.draw(g, 'atlas', CX, 1150, 130, I.t, 'point')


def s1(g, u, I):   # today becomes tomorrow
    sea(g, .22)
    zigzag(g, [(CX, 600), (CX, 1100)])
    p = ease_out(I.at('tomorrow.', .8))
    g.pill(CX - 190, 800, 160, 50, OCEAN, 'TODAY', PARCH, 20, a=p)
    g.pill(CX + 190, 800, 200, 50, OCEAN, 'TOMORROW', PARCH, 18, a=p)


def s2(g, u, I):   # Date Line zigzags
    sea(g, .22)
    p = ease_out(prog(u, .1, 1.1))
    pts = [(CX, 600), (CX, 740), (CX + 90, 800), (CX - 60, 880),
           (CX + 40, 960), (CX, 1020), (CX, 1100)]
    n = max(2, int(len(pts) * p))
    zigzag(g, pts[:n])


def s3(g, u, I):   # 180th meridian
    sea(g, .22)
    zigzag(g, [(CX, 600), (CX, 1100)], a=.5)
    p = ease_out(I.at('meridian.', .7))
    g.pill(CX, 870, 280, 60, OCEAN, '180°', PARCH, 28, a=p)


def s4(g, u, I):   # bends around land, one date
    sea(g, .22)
    g.rrect(CX + 30, 780, 160, 180, 20); g.fill(PARCH, .5)
    zigzag(g, [(CX, 600), (CX, 760), (CX + 210, 870), (CX, 980), (CX, 1100)])


def s5(g, u, I):   # Kiribati moved line east, 1995
    sea(g, .22)
    p = ease_out(I.at('east.', 1.0))
    zigzag(g, [(CX, 600), (CX, 760), (lerp(CX, CX + 260, p), 870), (CX, 980), (CX, 1100)])
    island(g, lerp(CX + 60, CX + 300, p), 870, 16, GOLD)
    g.pill(CX, 1130, 200, 50, OCEAN, '1995', PARCH, 22, a=p)


def s6(g, u, I):   # first to see each new day
    sea(g, .22)
    island(g, CX + 240, 850, 20, GOLD)
    g.glow(CX + 240, 850, 70, GOLD, .4 + .2 * math.sin(I.t * 3))
    g.text(CX + 240, 950, 'DAY 1', 20, PARCH)


def s7(g, u, I):   # Samoa did the opposite, 2011
    sea(g, .22)
    p = ease_out(I.at('opposite.', .8))
    island(g, lerp(CX + 200, CX - 200, p), 870, 18, PARCH)
    zigzag(g, [(CX, 600), (CX, 1100)], a=.5)
    g.pill(CX, 1130, 200, 50, OCEAN, '2011', PARCH, 22, a=p)


def s8(g, u, I):   # skipped a whole day
    g.rrect(CX - 90, 800, 180, 160, 16); g.fill(PARCH, .9)
    g.text(CX, 850, 'DEC', 22, OCEAN)
    g.text(CX, 910, '30', 44, OCEAN)
    p = (math.sin(I.t * 4) + 1) / 2
    g.ctx.move_to(CX - 70, 820); g.ctx.line_to(CX + 70, 940)
    g.stroke('#D81E3A', S(6 + 2 * p), .9)


def s9(g, u, I):   # trade with Australia, NZ
    island(g, CX - 180, 870, 18, PARCH)
    island(g, CX + 180, 870, 18, ACCENT)
    p = ease_out(I.at('Australia', .8))
    g.ctx.move_to(CX - 160, 870); g.ctx.line_to(lerp(CX - 160, CX + 160, p), 870)
    g.stroke(GOLD, 4, .8)


def s10(g, u, I):  # lost an entire Friday
    g.rrect(CX - 90, 800, 180, 160, 16); g.fill(PARCH, .9)
    g.text(CX, 890, 'FRI', 40, OCEAN)
    p = ease_out(I.at('Friday.', .8))
    g.ctx.move_to(CX - 70, 870); g.ctx.line_to(CX + 70, 870)
    g.stroke('#D81E3A', S(6 * p), .9)


def s11(g, u, I):  # zigzags near Alaska, Russia
    sea(g, .22)
    island(g, CX - 160, 820, 24, ACCENT)
    island(g, CX + 160, 820, 24, PARCH)
    zigzag(g, [(CX - 40, 650), (CX, 760), (CX - 20, 870), (CX + 10, 980), (CX - 10, 1100)])
    g.text(CX - 160, 920, 'ALASKA', 16, PARCH)
    g.text(CX + 160, 920, 'RUSSIA', 16, PARCH)


def s12(g, u, I):  # a day apart, miles away
    island(g, CX - 80, 870, 22, ACCENT)
    island(g, CX + 80, 870, 22, PARCH)
    p = ease_out(I.at('away.', .8))
    with g.at(CX + 80, 980, S(out_back(p))):
        g.pill(0, 0, 160, 48, OCEAN, '+1 DAY', PARCH, 18)


def s13(g, u, I):  # not official law at all
    sea(g, .22)
    zigzag(g, [(CX, 600), (CX, 760), (CX + 90, 870), (CX, 980), (CX, 1100)], a=.6)
    g.qmark(CX, 870, 90, PARCH, a=.3 + .2 * math.sin(I.t * 3))


def s14(g, u, I):  # cta
    mascots.draw(g, 'atlas', CX, 900, 220, I.t, 'wave')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14])}
