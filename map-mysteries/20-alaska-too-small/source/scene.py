"""Map Mysteries #20: The State That's Always Drawn Too Small (Alaska). Visual zone y 520-1180, centre x 490."""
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


def us_box(g, x, y, w, h, col=PARCH, a=.5):
    g.rrect(x - w / 2, y - h / 2, w, h, 16)
    g.fill(col, a)


def alaska_blob(g, x, y, scale=1.0, col=GOLD, a=1.0):
    pts = [(-120, -40), (-60, -90), (20, -70), (90, -100), (130, -30),
           (80, 40), (100, 90), (20, 70), (-50, 100), (-110, 50)]
    pts = [(x + px * scale, y + py * scale) for px, py in pts]
    g.ctx.move_to(pts[0][0], pts[0][1])
    for px, py in pts:
        g.ctx.line_to(px, py)
    g.ctx.close_path()
    g.fill(col, a)


def inset_box(g, x, y, a=1.0):
    g.rrect(x - 70, y - 50, 140, 100, 10)
    g.fill(OCEAN, a)
    g.ctx.rectangle(x - 70, y - 50, 140, 100)
    g.stroke(PARCH, 2, .8 * a, dash=[6, 5])
    g.text(x, y + 6, 'ALASKA', 16, PARCH, a=a)


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # Alaska is probably drawn too small (hook)
    us_box(g, CX, 870, 700, 260, PARCH, .3)
    p = ease_out(I.at('small.', .8))
    inset_box(g, CX - 260, 1040, clamp(.3 + .7 * p, 0, 1))
    mascots.draw(g, 'atlas', CX + 150, 1060, 120, I.t, 'look')


def s1(g, u, I):   # tiny box, off by itself
    p = ease_out(out_back(prog(u, .1, 1.0)))
    with g.at(CX, 870, S(.6 + .4 * p)):
        inset_box(g, 0, 0)


def s2(g, u, I):   # looks smaller than Texas
    inset_box(g, CX - 150, 870)
    g.rrect(CX + 60, 820, 160, 120, 12); g.fill(ACCENT, .6)
    g.text(CX + 140, 1000, 'TEXAS', 18, PARCH)
    p = ease_out(I.at('Texas.', .8))
    g.qmark(CX - 150, 790, 36, PARCH, a=.6 * p)


def s3(g, u, I):   # squeezed next to Hawaii
    inset_box(g, CX - 100, 870)
    p = ease_out(I.at('too.', .8))
    with g.at(CX + 140, 920, S(out_back(p))):
        g.circle(0, 0, 24); g.fill(PARCH, .8)
        g.text(0, 48, 'HAWAII', 16, PARCH)


def s4(g, u, I):   # actually bigger than Texas
    g.rrect(CX - 100, 840, 160, 120, 12); g.fill(ACCENT, .5)
    p = ease_out(I.at('Texas.', 1.0))
    alaska_blob(g, CX + 20, 870, S(.4 + .5 * p), GOLD, .9)
    g.text(CX - 100, 980, 'TEXAS', 16, PARCH)


def s5(g, u, I):   # 2.5x bigger, in fact
    alaska_blob(g, CX, 870, .9, GOLD, .9)
    p = ease_out(prog(u, .2, 1.4))
    with g.at(CX, 1080, 1):
        g.counter(0, 0, 0, 2.5, p, '{:.1f}x', 44, PARCH)


def s6(g, u, I):   # bigger than 3 states combined
    g.rrect(CX - 150, 800, 110, 80, 10); g.fill(ACCENT, .55)
    g.rrect(CX - 30, 830, 90, 70, 10); g.fill('#7FD48C', .55)
    g.rrect(CX + 70, 810, 90, 90, 10); g.fill('#D81E3A', .5)
    p = ease_out(I.at('combined.', 1.0))
    alaska_blob(g, CX, 1000, S(.5 + .4 * p), GOLD, .9)


def s7(g, u, I):   # drop it onto the lower 48
    us_box(g, CX, 870, 700, 260, PARCH, .3)
    p = ease_out(prog(u, .1, 1.2))
    alaska_blob(g, lerp(CX - 300, CX, p), 870, .8, GOLD, .9)


def s8(g, u, I):   # stretches coast to coast
    us_box(g, CX, 870, 700, 260, PARCH, .3)
    p = ease_out(prog(u, .1, 1.2))
    alaska_blob(g, CX, 870, S(.5 + .6 * p), GOLD, .85)


def s9(g, u, I):   # why shrink it at all
    inset_box(g, CX, 870)
    p = ease_out(I.at('small?', .8))
    g.qmark(CX, 790, 70, PARCH, a=.3 + .2 * p + .1 * math.sin(I.t * 3))


def s10(g, u, I):  # too wide to fit at full scale
    us_box(g, CX, 870, 760, 120, PARCH, .35)
    p = ease_out(prog(u, .1, 1.2))
    g.ctx.move_to(130, 870); g.ctx.line_to(lerp(130, 850, p), 870)
    g.stroke(ACCENT, 5, .8)


def s11(g, u, I):  # shrunk and tucked into a corner
    p = ease_out(prog(u, .1, 1.2))
    alaska_blob(g, CX, 870, S(.9 - .5 * p), GOLD, .9)
    if p > .5:
        inset_box(g, CX - 250, 1060, clamp((p - .5) * 2, 0, 1))


def s12(g, u, I):  # underestimated, to say the least
    alaska_blob(g, CX, 870, .8, GOLD, .9)
    g.glow(CX, 870, S(140 + 20 * math.sin(I.t * 3)), GOLD, .3)


def s13(g, u, I):  # remember what's really there
    p = ease_out(I.at('there.', 1.0))
    inset_box(g, CX, 870, 1 - p)
    alaska_blob(g, CX, 870, S(.4 + .5 * p), GOLD, p)


def s14(g, u, I):  # cta
    mascots.draw(g, 'atlas', CX, 900, 220, I.t, 'wave')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14])}
