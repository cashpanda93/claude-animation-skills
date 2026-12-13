"""Map Mysteries #10: The Country Trapped Inside Another Country (Lesotho). Visual zone y 520-1180, centre x 490."""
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


def sa_land(g, a=.55):
    g.rrect(70, 560, 840, 620, 40); g.fill(ACCENT, a)


def lesotho_blob(g, x, y, scale=1.0, col=GOLD, a=1.0):
    pts = [(-60, -40), (0, -70), (60, -30), (70, 30), (10, 70), (-50, 50), (-80, 0)]
    pts = [(x + px * scale, y + py * scale) for px, py in pts]
    g.smooth(pts, close=True)
    g.fill(col, a)


def mountain(g, x, y, w, h, col=PARCH):
    g.poly([(x - w / 2, y), (x, y - h), (x + w / 2, y)])
    g.fill(col, .9)


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # poster
    sa_land(g)
    g.text(CX, 620, 'SOUTH AFRICA', 28, OCEAN)
    lesotho_blob(g, CX, 920, 1.3)
    g.text(CX, 920, 'LESOTHO', 22, OCEAN)
    mascots.draw(g, 'atlas', CX, 1180, 160, I.t, 'point')


def s1(g, u, I):   # Lesotho, surrounded
    sa_land(g)
    p = ease_out(I.at('Lesotho', .8))
    lesotho_blob(g, CX, 870, S(1.2 + .3 * p), a=.9 + .1 * p)
    g.pill(CX, 1100, 360, 70, OCEAN, 'SURROUNDED', PARCH, 24)


def s2(g, u, I):   # every road crosses south africa
    sa_land(g)
    lesotho_blob(g, CX, 870, 1.1)
    for ang in range(0, 360, 45):
        a = math.radians(ang)
        p = ease_out(prog(u, .1 + (ang / 360) * .4, .8))
        x2 = CX + math.cos(a) * 280 * p
        y2 = 870 + math.sin(a) * 280 * p
        g.ctx.move_to(CX, 870); g.ctx.line_to(x2, y2)
    g.stroke(OCEAN, 4, .6, dash=[10, 8])


def s3(g, u, I):   # only 3 enclaved countries
    p = ease_out(prog(u, .2, 1.4))
    with g.at(CX, 750, 1):
        g.counter(0, 20, 0, 3, p, '{:.0f} enclaves', 50, PARCH)
    for i, dx in enumerate((-180, 0, 180)):
        a = clamp(p * 3 - i, 0, 1)
        with g.at(CX + dx, 1000, S(out_back(a))):
            g.circle(0, 0, 36); g.fill(GOLD if i == 0 else PARCH, .9)


def s4(g, u, I):   # Vatican and San Marino, inside Italy
    g.rrect(190, 650, 600, 420, 40); g.fill('#7FD48C', .4)
    g.text(CX, 700, 'ITALY', 28, PARCH)
    p = ease_out(prog(u, .2, 1.2))
    with g.at(CX - 120, 900, S(out_back(p))):
        g.circle(0, 0, 30); g.fill(GOLD)
        g.text(0, 50, 'VATICAN', 18, PARCH)
    with g.at(CX + 120, 1000, S(out_back(p))):
        g.circle(0, 0, 30); g.fill(GOLD)
        g.text(0, 50, 'SAN MARINO', 18, PARCH)


def s5(g, u, I):   # incredibly high up
    mountain(g, CX, 1100, 500, 420)
    mascots.draw(g, 'atlas', CX, 1150, 160, I.t, 'wow')


def s6(g, u, I):   # entirely above 1000m
    g.rrect(380, 560, 220, 560, 0); g.fill('#071F33', .5)
    p = ease_out(prog(u, .2, 1.4))
    with g.clip_rect(380, 560, 220, int(560 * p)):
        mountain(g, 490, 1120, 320, 500)
    g.ctx.move_to(70, 950); g.ctx.line_to(910, 950); g.stroke(GOLD, 4, .8, dash=[14, 8])
    g.text(CX, 1150, '1,000m LINE', 24, PARCH)


def s7(g, u, I):   # 80% above 1800m
    p = ease_out(prog(u, .2, 1.6))
    with g.at(CX, 850, 1):
        g.counter(0, 20, 0, 80, p, '{:.0f}% above 1800m', 38, PARCH)
    mountain(g, CX, 1150, 400, 260)


def s8(g, u, I):   # peak 3482m
    mountain(g, CX, 1150, 420, 420)
    p1 = ease_out(prog(u, 0, 1.6))
    with g.at(CX, 700, S(out_back(p1))):
        g.pill(0, 0, 420, 76, OCEAN, 'THABANA NTLENYANA', PARCH, 20)
    p2 = ease_out(prog(u, 1.8, 1.4))
    if p2 > 0:
        with g.at(CX, 850, 1):
            g.counter(0, 20, 0, 3482, p2, '{:.0f}m peak', 42, PARCH)


def s9(g, u, I):   # lowest point beats most peaks
    g.rrect(260, 760, 60, 340, 0); g.fill(GOLD, .9)
    g.text(260 + 30, 740, 'LESOTHO LOW', 20, PARCH)
    g.rrect(720, 900, 60, 200, 0); g.fill('#8A8578', .9)
    g.text(720 + 30, 880, 'OTHER HIGH', 20, PARCH)


def s10(g, u, I):  # kingdom in the sky
    p = I.at('Kingdom', .8)
    mountain(g, CX, 1150, 460, 420)
    with g.at(CX, 700, S(out_back(p))):
        g.pill(0, 0, 420, 86, OCEAN, 'KINGDOM IN THE SKY', PARCH, 24)


def s11(g, u, I):  # altitude means water
    mountain(g, CX, 1150, 420, 380)
    p = (I.t * .4) % 1.0
    g.circle(CX, lerp(820, 1100, p), 14); g.fill(ACCENT, .8)


def s12(g, u, I):  # supplies south africa's cities
    sa_land(g, a=.4)
    lesotho_blob(g, 260, 780, 1.0)
    p = ease_out(I.at('sends', 1.0))
    g.ctx.move_to(260, 780); g.ctx.curve_to(450, 850, 600, 900, 760, 950)
    g.stroke(ACCENT, 8, .7)
    with g.at(lerp(260, 760, p), lerp(780, 950, p), 1):
        g.circle(0, 0, 12); g.fill(ACCENT)
    g.rrect(700, 950, 160, 120, 10); g.fill(PARCH, .85)


def s13(g, u, I):  # surrounded but holding the tap
    g.qmark(CX, 800, 170, PARCH, a=.3 + .2 * math.sin(I.t * 3))
    mascots.draw(g, 'atlas', CX, 1010, 200, I.t, 'think')


def s14(g, u, I):  # cta
    mascots.draw(g, 'atlas', CX, 900, 220, I.t, 'wave')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14])}
