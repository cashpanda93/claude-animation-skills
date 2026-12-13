"""Map Mysteries #29: Mars Has Ice Caps You Can See From Earth. Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
PARCH = '#E8D7A8'
OCEAN = '#0E3E63'
ACCENT = '#5CC8FF'
MARS = '#C1440E'
MARS_D = '#7A2A08'
ICE = '#F4F7FA'
WHITE = '#FFFFFF'


def S(v):
    return max(.001, v)


def mars_sky(g, a=.25):
    g.rrect(60, 560, 860, 560, 0); g.fill(MARS, a)


def planet(g, x, y, r, north=.2, south=.2, col=MARS, a=1.0):
    g.circle(x, y, r); g.fill(col, a)
    g.ctx.save()
    g.circle(x, y, r); g.ctx.clip()
    if north > 0:
        g.circle(x, y - r + r * north * 1.4, r * north * 1.6); g.fill(ICE, a)
    if south > 0:
        g.circle(x, y + r - r * south * 1.4, r * south * 1.6); g.fill(ICE, a)
    g.ctx.restore()


def telescope(g, x, y, s=1.0, a=1.0):
    with g.at(x, y, S(s), -.5, a):
        g.rrect(-10, -70, 20, 140, 8); g.fill('#3A4A5A')
        g.circle(0, -70, 16); g.fill('#5A6A7A')
        g.rrect(-28, 50, 56, 14, 6); g.fill('#3A4A5A')


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # poster: ice caps you can see
    mars_sky(g, .2)
    planet(g, CX, 850, 220)
    telescope(g, CX - 300, 1080, 1.1)
    mascots.draw(g, 'atlas', CX + 260, 1080, 130, I.t, 'wow')


def s1(g, u, I):   # spot them with a telescope
    mars_sky(g, .2)
    planet(g, CX + 140, 820, 190)
    p = ease_out(prog(u, .1, 1.0))
    telescope(g, CX - 220, 1050, lerp(.6, 1.1, p))
    g.ctx.move_to(CX - 200, 970); g.ctx.line_to(CX + 60, 850)
    g.stroke(ACCENT, 3, .5 * clamp(p * 2), dash=[8, 8])


def s2(g, u, I):   # mostly water ice and dust
    mars_sky(g, .2)
    planet(g, CX, 850, 220, north=.22, south=.22)
    p = ease_out(prog(u, .1, 1.0))
    g.pill(CX, 650, 280, 54, OCEAN, 'WATER ICE + DUST', PARCH, 18, a=clamp(p * 2))


def s3(g, u, I):   # frozen CO2 forms on top
    mars_sky(g, .2)
    p = ease_out(I.at('top.', .9))
    planet(g, CX, 850, 220, north=lerp(.1, .3, p), south=.2)
    g.pill(CX, 1100, 220, 50, OCEAN, 'FROZEN CO2', PARCH, 20, a=clamp(p * 2))


def s4(g, u, I):   # that's frozen dry ice
    mars_sky(g, .22)
    planet(g, CX, 850, 220, north=.3, south=.22)
    p = (math.sin(I.t * 3) + 1) / 2
    g.glow(CX, 650, 50 + 16 * p, ICE, .3)


def s5(g, u, I):   # a quarter of the air
    mars_sky(g, .2)
    planet(g, CX - 160, 850, 180, north=.26, south=.22, a=.6)
    p = ease_out(prog(u, .1, 1.2))
    with g.at(CX + 180, 820, 1):
        g.counter(0, 0, 0, 25, p, '{:.0f}%', 50, PARCH)
    g.pill(CX + 180, 900, 200, 44, OCEAN, 'OF THE AIR', PARCH, 18, a=clamp(p * 2))


def s6(g, u, I):   # spring turns it to gas
    mars_sky(g, .2)
    p = ease_out(I.at('gas.', .8))
    planet(g, CX, 850, 220, north=lerp(.3, .08, p), south=.22)
    for i in range(5):
        a = clamp(p * 6 - i, 0, 1)
        ang = -math.pi / 2 - .3 + i * .15
        g.circle(CX + math.cos(ang) * (230 + 40 * p), 650 - math.sin(ang) * 10 - 60 * p, 8)
        g.fill(ICE, a * .8)


def s7(g, u, I):   # shrink then grow again
    mars_sky(g, .2)
    p = prog(u, 0, 1.0)
    cyc = (math.sin(p * math.tau - math.pi / 2) + 1) / 2
    planet(g, CX, 850, 220, north=lerp(.08, .3, cyc), south=.22)
    g.arrow(CX - 320, 1130, CX - 100, 1130, PARCH, 5, 18, clamp(p * 2))
    g.arrow(CX + 100, 1130, CX + 320, 1130, PARCH, 5, 18, clamp(p * 2 - 1))


def s8(g, u, I):   # north and south differ
    mars_sky(g, .2)
    p = ease_out(prog(u, .1, 1.0))
    planet(g, CX, 850, 220, north=lerp(.1, .14, p), south=lerp(.1, .3, p))
    g.ctx.move_to(CX - 300, 850); g.ctx.line_to(CX + 300, 850)
    g.stroke(PARCH, 2, .35 * clamp(p * 2), dash=[10, 8])


def s9(g, u, I):   # over a century of watching
    mars_sky(g, .2)
    planet(g, CX + 150, 800, 160, north=.22, south=.22, a=.7)
    p = ease_out(prog(u, .1, 1.2))
    telescope(g, CX - 220, 1040, 1.0)
    with g.at(CX - 220, 870, 1):
        g.counter(0, 0, 0, 100, p, '{:.0f}+ YRS', 34, PARCH)


def s10(g, u, I):  # alien weather you can watch
    mars_sky(g, .2)
    planet(g, CX, 850, 220, north=.24, south=.24)
    g.qmark(CX + 260, 650, 90, PARCH, a=.3 + .2 * math.sin(I.t * 3))


def s11(g, u, I):  # another planet, its own seasons
    mars_sky(g, .2)
    p = ease_out(prog(u, .1, 1.0))
    planet(g, CX, 850, 220, north=.22, south=.22, a=clamp(p * 2))
    g.pill(CX, 1100, 260, 50, OCEAN, 'ANOTHER WORLD\'S SEASONS', PARCH, 16, a=clamp(p * 2))


def s12(g, u, I):  # cta
    mars_sky(g, .18)
    mascots.draw(g, 'atlas', CX, 1000, 220, I.t, 'wave')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12])}
