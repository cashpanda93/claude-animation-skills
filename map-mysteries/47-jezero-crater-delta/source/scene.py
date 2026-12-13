"""Map Mysteries #47: The Spot on Mars Where an Ancient River Built a Delta (Jezero Crater). Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
PARCH = '#E8D7A8'
OCEAN = '#0E3E63'
ACCENT = '#5CC8FF'
MARS = '#C1440E'
MARS_D = '#7A2A08'
WHITE = '#FFFFFF'


def S(v):
    return max(.001, v)


def mars_sky(g, a=.2):
    g.rrect(60, 560, 860, 560, 0); g.fill(MARS, a)


def crater_rim(g, x, y, w, h, a=.6):
    g.ellipse(x, y, w, h); g.fill(MARS_D, a)


def delta_fan(g, x, y, s=1.0, a=1.0, col=MARS_D):
    with g.at(x, y, S(s), 0, a):
        g.poly([(0, -140), (-120, 70), (-40, 90), (0, 40), (40, 90), (120, 70)])
        g.fill(col)


def river_line(g, x0, y0, x1, y1, p=1.0, a=1.0, col=ACCENT, w=10):
    xx = lerp(x0, x1, clamp(p))
    yy = lerp(y0, y1, clamp(p))
    g.ctx.move_to(x0, y0); g.ctx.line_to(xx, yy)
    g.stroke(col, w, a)


def rover(g, x, y, s=1.0, a=1.0):
    with g.at(x, y, S(s), 0, a):
        g.rrect(-24, -14, 48, 24, 6); g.fill(PARCH)
        g.circle(-16, 14, 8); g.fill('#5A3A2A')
        g.circle(16, 14, 8); g.fill('#5A3A2A')


def tube(g, x, y, s=1.0, a=1.0, col=ACCENT):
    with g.at(x, y, S(s), 0, a):
        g.rrect(-10, -40, 20, 70, 8); g.fill(col)


def boulder(g, x, y, r, a=1.0, col='#8A8578'):
    g.circle(x, y, r); g.fill(col, a)


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # river delta on mars?
    mars_sky(g)
    crater_rim(g, CX, 1120, 740, 170, a=.5)
    delta_fan(g, CX, 980, .9, a=.9)
    mascots.draw(g, 'atlas', CX + 230, 700, 110, I.t, 'wow')


def s1(g, u, I):   # Jezero Crater was a lake
    mars_sky(g)
    crater_rim(g, CX, 1120, 740, 170, a=.6)
    p = ease_out(prog(u, .1, 1.0))
    with g.clip_rect(60, 560, 860, 620):
        g.ellipse(CX, 1050, lerp(50, 360, p), lerp(20, 120, p)); g.fill(ACCENT, .35)


def s2(g, u, I):   # a river fed this crater
    mars_sky(g)
    crater_rim(g, CX, 1120, 740, 170, a=.5)
    p = ease_out(prog(u, .1, 1.0))
    river_line(g, CX - 20, 600, CX, 950, p)


def s3(g, u, I):   # sediment built a fan
    mars_sky(g)
    crater_rim(g, CX, 1120, 740, 170, a=.4)
    p = ease_out(prog(u, .1, 1.0))
    delta_fan(g, CX, 980, lerp(.2, .95, p))


def s4(g, u, I):   # looks just like Earth's
    mars_sky(g)
    delta_fan(g, CX, 980, .9, a=.85)
    p = ease_out(prog(u, .1, 1.0))
    g.pill(CX, 700, 280, 46, OCEAN, 'LIKE EARTH DELTAS', PARCH, 15, a=clamp(p * 2))


def s5(g, u, I):   # Perseverance rover came to check
    mars_sky(g)
    delta_fan(g, CX, 1000, .85, a=.6)
    p = ease_out(prog(u, .1, 1.0))
    rover(g, lerp(CX - 240, CX - 40, p), 920, 1.1)


def s6(g, u, I):   # water level rose and fell
    mars_sky(g)
    crater_rim(g, CX, 1120, 740, 170, a=.5)
    yy = 1000 + math.sin(I.t * 2) * 40
    with g.clip_rect(60, 560, 860, 620):
        g.ellipse(CX, yy, 300, 100); g.fill(ACCENT, .4)


def s7(g, u, I):   # then it dried up completely
    mars_sky(g)
    crater_rim(g, CX, 1120, 740, 170, a=.6)
    p = clamp(1 - prog(u, .1, 1.0))
    with g.clip_rect(60, 560, 860, 620):
        g.ellipse(CX, 1020, 300, 100); g.fill(ACCENT, .4 * p)
    delta_fan(g, CX, 980, .9, a=.9)


def s8(g, u, I):   # flash floods dumped boulders
    mars_sky(g)
    delta_fan(g, CX, 980, .9, a=.7)
    p = ease_out(prog(u, .1, 1.0))
    for i, (dx, dy, r) in enumerate([(-60, 20, 20), (40, -10, 16), (10, 60, 22), (90, 30, 14)]):
        a = clamp(p * 5 - i, 0, 1)
        boulder(g, CX + dx, 980 + dy, r, a)


def s9(g, u, I):   # could hold signs of life
    mars_sky(g)
    delta_fan(g, CX, 980, .9, a=.6)
    g.qmark(CX + 140, 760, 80, PARCH, a=.4 + .25 * math.sin(I.t * 3))


def s10(g, u, I):  # drilling rock samples now
    mars_sky(g)
    delta_fan(g, CX, 1000, .8, a=.5)
    rover(g, CX - 60, 920, 1.1)
    p = ease_out(prog(u, .1, 1.0))
    tube(g, CX + 60, lerp(840, 900, p), .8, a=clamp(p * 2))


def s11(g, u, I):  # samples could return to Earth
    tube(g, CX, 950, 1.0)
    p = ease_out(prog(u, .1, 1.0))
    g.arrow(CX, 900, CX, lerp(900, 700, p), ACCENT, 8, 20, a=clamp(p * 2))


def s12(g, u, I):  # cta
    mars_sky(g, .15)
    mascots.draw(g, 'atlas', CX, 1000, 220, I.t, 'wave')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12])}
