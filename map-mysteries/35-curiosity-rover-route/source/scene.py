"""Map Mysteries #35: Where Curiosity Has Driven on Mars. Visual zone y 520-1180, centre x 490."""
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


def mars_sky(g, a=.25):
    g.rrect(60, 560, 860, 560, 0); g.fill(MARS, a)


def crater(g, x, y, w, h, a=.5):
    g.ellipse(x, y, w, h); g.fill(MARS_D, a)


def mountain(g, x, y, w, h, col=MARS, a=1.0, layers=0):
    g.poly([(x - w / 2, y), (x, y - h), (x + w / 2, y)]); g.fill(col, a)
    if layers:
        for i in range(layers):
            yy = y - h * (i + 1) / (layers + 1)
            ww = w * (1 - (i + 1) / (layers + 1.4))
            g.ctx.move_to(x - ww / 2, yy); g.ctx.line_to(x + ww / 2, yy)
            g.stroke(MARS_D, 2, a * .5)


def rover(g, x, y, s=1.0, a=1.0):
    with g.at(x, y, S(s), 0, a):
        g.rrect(-24, -14, 48, 24, 6); g.fill(PARCH)
        g.circle(-16, 14, 8); g.fill('#5A3A2A')
        g.circle(16, 14, 8); g.fill('#5A3A2A')


def trail(g, pts, p, col=PARCH, a=.8):
    n = int(len(pts) * clamp(p))
    if n < 2:
        return
    g.ctx.move_to(*pts[0])
    for pt in pts[1:n]:
        g.ctx.line_to(*pt)
    g.stroke(col, 4, a, dash=[10, 8])


TRAIL = [(CX - 260, 1150), (CX - 140, 1080), (CX - 60, 1000), (CX + 20, 920),
         (CX + 60, 840), (CX + 20, 760), (CX - 40, 700)]


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # curiosity's mars road trip
    mars_sky(g, .2)
    crater(g, CX, 1150, 760, 160)
    mountain(g, CX, 1150, 500, 450, layers=5)
    trail(g, TRAIL, 1.0)
    rover(g, *TRAIL[-1], 1.1)
    mascots.draw(g, 'atlas', CX + 260, 700, 110, I.t, 'wow')


def s1(g, u, I):   # landed in Gale Crater, 2012
    mars_sky(g, .2)
    p = ease_out(prog(u, .1, 1.0))
    crater(g, CX, 1150, lerp(300, 760, p), lerp(70, 160, p))
    rover(g, CX, 1100, 1.2)


def s2(g, u, I):   # 38 kilometers so far
    mars_sky(g, .2)
    crater(g, CX, 1150, 760, 160, a=.3)
    mountain(g, CX, 1150, 500, 400, a=.4)
    p = ease_out(prog(u, .1, 1.2))
    with g.at(CX, 720, 1):
        g.counter(0, 0, 0, 38, p, '{:.0f} KM', 48, PARCH)


def s3(g, u, I):   # a marathon, and then some
    mars_sky(g, .2)
    p = ease_out(prog(u, .1, 1.0))
    trail(g, TRAIL, p)
    rover(g, *TRAIL[int(clamp(p) * (len(TRAIL) - 1))], 1.0)


def s4(g, u, I):   # one crater, the whole time
    mars_sky(g, .2)
    p = ease_out(prog(u, .1, 1.0))
    crater(g, CX, 1150, 760, 160, a=.6)
    g.ctx.save()
    g.ellipse(CX, 1150, 760, 160); g.ctx.clip()
    g.ctx.rectangle(60, 560, 860 * p, 620); g.fill(ACCENT, .15)
    g.ctx.restore()


def s5(g, u, I):   # climbing Mount Sharp
    mars_sky(g, .2)
    crater(g, CX, 1150, 760, 160, a=.4)
    p = ease_out(prog(u, .1, 1.1))
    mountain(g, CX, 1150, lerp(200, 500, p), lerp(180, 450, p), layers=5)


def s6(g, u, I):   # over 1 kilometer higher
    mars_sky(g, .2)
    mountain(g, CX, 1150, 500, 450, layers=5, a=.7)
    p = ease_out(I.at('far.', .8))
    rover(g, lerp(CX - 240, CX - 20, p), lerp(1150, 740, p), 1.0)


def s7(g, u, I):   # each layer tells a story
    mars_sky(g, .2)
    p = ease_out(prog(u, .1, 1.0))
    mountain(g, CX, 1150, 500, 450, layers=int(p * 5))


def s8(g, u, I):   # hunting ancient lakes and rivers
    mars_sky(g, .2)
    mountain(g, CX, 1150, 500, 450, layers=5, a=.4)
    g.qmark(CX, 720, 90, PARCH, a=.4 + .2 * math.sin(I.t * 3))


def s9(g, u, I):   # one layer at a time
    mars_sky(g, .2)
    p = ease_out(prog(u, .1, 1.0))
    mountain(g, CX, 1150, 500, 450, layers=5, a=.5)
    yy = lerp(1140, 760, p)
    g.ctx.move_to(CX - 240, yy); g.ctx.line_to(CX + 240, yy)
    g.stroke(ACCENT, 3, .7)


def s10(g, u, I):  # a decade in, still climbing
    mars_sky(g, .2)
    mountain(g, CX, 1150, 500, 450, layers=5, a=.6)
    p = ease_out(prog(u, .1, 1.1))
    with g.at(CX, 720, 1):
        g.counter(0, 0, 0, 10, p, '{:.0f}+ YRS', 44, PARCH)


def s11(g, u, I):  # one patient road trip
    mars_sky(g, .2)
    crater(g, CX, 1150, 760, 160, a=.5)
    mountain(g, CX, 1150, 500, 450, layers=5, a=.8)
    trail(g, TRAIL, 1.0)
    rover(g, *TRAIL[-1], 1.0)


def s12(g, u, I):  # cta
    mars_sky(g, .18)
    mascots.draw(g, 'atlas', CX, 1000, 220, I.t, 'wave')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12])}
