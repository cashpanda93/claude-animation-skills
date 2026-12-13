"""Map Mysteries #40: Why Every Flat Map Is "Wrong" (map projections). Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
PARCH = '#E8D7A8'
OCEAN = '#0E3E63'
ACCENT = '#5CC8FF'
SPHERE = '#D9803A'
WHITE = '#FFFFFF'


def S(v):
    return max(.001, v)


def globe(g, x, y, r, a=1.0, col=SPHERE):
    g.circle(x, y, r); g.fill(col, a)
    for i in range(1, 4):
        ang = i * math.pi / 4
        g.ctx.save()
        g.ctx.translate(x, y)
        g.ctx.scale(math.sin(ang), 1)
        g.ctx.arc(0, 0, r, 0, math.tau)
        g.ctx.restore()
        g.stroke(PARCH, 2, a * .4)


def flat_map(g, x, y, w, h, bulge, a=1.0, col=ACCENT):
    g.ctx.move_to(x - w / 2, y - h / 2 - bulge)
    g.ctx.line_to(x + w / 2, y - h / 2 - bulge)
    g.ctx.line_to(x + w / 2, y + h / 2 + bulge)
    g.ctx.line_to(x - w / 2, y + h / 2 + bulge)
    g.ctx.close_path()
    g.fill(col, a)


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # every map is wrong
    globe(g, CX - 160, 850, 150)
    flat_map(g, CX + 190, 850, 220, 220, 60, a=.7)
    mascots.draw(g, 'atlas', CX, 650, 110, I.t, 'wow')


def s1(g, u, I):   # flat maps lie a little
    p = (math.sin(I.t * 3) + 1) / 2
    globe(g, CX, 850, 170, a=.9)
    g.glow(CX, 850, 180 + 10 * p, WHITE, .15)


def s2(g, u, I):   # spheres don't flatten cleanly
    p = ease_out(prog(u, .1, 1.0))
    globe(g, CX, 850, lerp(170, 120, p))
    flat_map(g, CX, lerp(850, 980, p), lerp(0, 420, p), lerp(0, 160, p), 40 * p, a=.5)


def s3(g, u, I):   # peel an orange and flatten
    globe(g, CX, 850, 150)
    p = ease_out(prog(u, .1, 1.0))
    for i in range(4):
        ang = -math.pi / 2 + i * math.pi / 2
        x2 = CX + math.cos(ang) * 150 * (1 + p)
        y2 = 850 + math.sin(ang) * 150 * (1 + p)
        g.ctx.move_to(CX + math.cos(ang) * 150, 850 + math.sin(ang) * 150)
        g.ctx.line_to(x2, y2)
        g.stroke(PARCH, 3, .6)


def s4(g, u, I):   # it tears and stretches
    p = ease_out(prog(u, .1, 1.0))
    flat_map(g, CX, 900, 500, 260, 60 * p, a=.7)
    g.ctx.move_to(CX - 60, 900 - 130 - 60 * p); g.ctx.line_to(CX - 20, 900 - 60)
    g.stroke('#111111', 3, .5 * clamp(p * 2))


def s5(g, u, I):   # mapmakers face the same problem
    flat_map(g, CX, 900, 500, 260, 50, a=.6)
    g.qmark(CX, 720, 90, PARCH, a=.4 + .2 * math.sin(I.t * 3))


def s6(g, u, I):   # something always gets distorted
    p = ease_out(prog(u, .1, 1.0))
    flat_map(g, CX, 900, 500, 260, lerp(20, 80, p), a=.7)


def s7(g, u, I):   # size, shape, or distance
    p = ease_out(prog(u, .1, 1.0))
    labels = ['SIZE', 'SHAPE', 'DISTANCE']
    for i, lab in enumerate(labels):
        a = clamp(p * 4 - i, 0, 1)
        g.pill(CX - 220 + i * 220, 850, 190, 46, OCEAN, lab, PARCH, 16, a=a)


def s8(g, u, I):   # blows up land near poles
    p = ease_out(prog(u, .1, 1.0))
    flat_map(g, CX, 900, 460, 200, lerp(10, 100, p), a=.7)
    g.pill(CX, 650, 180, 44, OCEAN, 'POLES', PARCH, 18, a=clamp(p * 2))


def s9(g, u, I):   # Greenland looks huge because
    p = ease_out(I.at('maps.', .8))
    with g.at(CX - 140, 850, S(lerp(.6, 1.3, p))):
        g.rrect(-50, -60, 100, 120, 10); g.fill(PARCH)
    with g.at(CX + 140, 900, S(.9)):
        g.rrect(-60, -50, 120, 100, 10); g.fill('#A86C4A')


def s10(g, u, I):  # no perfect fix, just trade-offs
    globe(g, CX - 150, 850, 130, a=.6)
    flat_map(g, CX + 160, 850, 220, 200, 50, a=.6)
    p = ease_out(prog(u, .1, 1.0))
    g.ctx.move_to(CX - 20, 850); g.ctx.line_to(CX + 30, 850)
    g.stroke(PARCH, 2, .4 * clamp(p * 2), dash=[8, 8])


def s11(g, u, I):  # a little wrong, on purpose
    flat_map(g, CX, 900, 500, 260, 60, a=.7)
    p = ease_out(prog(u, .1, 1.0))
    g.pill(CX, 680, 280, 48, OCEAN, 'WRONG ON PURPOSE', PARCH, 16, a=clamp(p * 2))


def s12(g, u, I):  # cta
    globe(g, CX, 950, 100, a=.3)
    mascots.draw(g, 'atlas', CX, 1000, 220, I.t, 'wave')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12])}
