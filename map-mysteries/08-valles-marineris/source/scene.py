"""Map Mysteries #8: The Scar That Could Swallow a Continent (Mars). Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
PARCH = '#E8D7A8'
OCEAN = '#0E3E63'
ACCENT = '#5CC8FF'
MARS = '#C1440E'
MARS_D = '#7A2A08'
DUST = '#E8A878'


def S(v):
    return max(.001, v)


def mars_disc(g, x, y, r):
    g.glow(x, y, r * 1.6, MARS, .35)
    g.circle(x, y, r)
    g.paint(g.rgrad(x - r * .3, y - r * .3, r * 1.6, [(0, DUST), (.6, MARS), (1, MARS_D)]))


def canyon(g, x0, y, w, depth_scale=1.0, col=MARS_D):
    jag = [(0, 0), (.08, .2), (.18, .05), (.3, .4), (.42, .15), (.55, .55),
           (.68, .2), (.8, .35), (.92, .1), (1.0, 0)]
    pts = [(x0 + jx * w, y) for jx, jy in jag]
    g.ctx.move_to(pts[0][0], pts[0][1])
    for i, (jx, jy) in enumerate(jag):
        g.ctx.line_to(x0 + jx * w, y + jy * 320 * depth_scale)
    g.ctx.line_to(x0 + w, y)
    g.ctx.close_path()
    g.fill(col, .9)


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # poster
    g.rrect(70, 560, 840, 350, 0); g.fill(MARS, .25)
    canyon(g, 150, 760, 680, 1.0)
    g.rrect(440, 820, 26, 16, 4); g.fill(PARCH)
    mascots.draw(g, 'atlas', CX, 1180, 170, I.t, 'wow')


def s1(g, u, I):   # Valles Marineris
    mars_disc(g, CX, 780, 180)
    p = ease_out(I.at('Marineris', .8))
    with g.at(CX, 1080, S(out_back(p))):
        g.pill(0, 0, 440, 86, OCEAN, 'VALLES MARINERIS', PARCH, 26)


def s2(g, u, I):   # coast to coast across the US
    g.rrect(140, 780, 700, 140, 20); g.fill('#3A5F7A', .5)
    p = ease_out(I.at('coast', 1.2))
    with g.clip_rect(140, 780, int(700 * p), 140):
        canyon(g, 140, 850, 700, .35)
    g.text(CX, 700, 'COAST TO COAST', 30, PARCH)


def s3(g, u, I):   # 2500 miles long
    canyon(g, 150, 950, 680, .4)
    p = ease_out(prog(u, .2, 1.6))
    with g.at(CX, 700, 1):
        g.counter(0, 20, 0, 2500, p, '{:.0f} miles', 52, PARCH)


def s4(g, u, I):   # 4 miles deep
    g.rrect(380, 560, 220, 500, 0); g.fill(MARS, .3)
    p = ease_out(prog(u, .2, 1.4))
    with g.clip_rect(380, 560, 220, int(500 * p)):
        g.rrect(380, 560, 220, 500, 0); g.fill(MARS_D, .9)
    with g.at(CX, 1130, 1):
        g.counter(0, 20, 0, 4, p, '{:.0f} miles deep', 40, PARCH)


def s5(g, u, I):   # crack in a sidewalk
    canyon(g, 100, 1000, 780, 1.0)
    g.rrect(400, 880, 80, 14, 4); g.fill(PARCH, .9)
    g.text(CX, 820, 'GRAND CANYON', 24, PARCH)


def s6(g, u, I):   # 10x longer/deeper, 20x wider
    p1 = ease_out(prog(u, .1, .7))
    p2 = ease_out(prog(u, .5, .7))
    with g.at(CX - 180, 750, S(out_back(p1))):
        g.pill(0, 0, 220, 76, OCEAN, '10x LONGER', PARCH, 24)
    with g.at(CX + 180, 850, S(out_back(p1))):
        g.pill(0, 0, 220, 76, OCEAN, '10x DEEPER', PARCH, 24)
    with g.at(CX, 980, S(out_back(p2))):
        g.pill(0, 0, 260, 76, OCEAN, '20x WIDER', PARCH, 24)


def s7(g, u, I):   # no river carved this
    g.droplet(CX, 780, 60, ACCENT)
    g.cross(CX, 780, 1.2, '#D81E3A')
    canyon(g, 150, 1000, 680, .6)


def s8(g, u, I):   # crust began to stretch
    p = ease_out(I.at('stretch', 1.0))
    g.rrect(lerp(300, 150, p), 850, 260, 180, 16); g.fill(MARS, .85)
    g.rrect(lerp(580, 730, p), 850, 260, 180, 16); g.fill(MARS, .85)


def s9(g, u, I):   # Tharsis pulled apart
    p = ease_out(I.at('pulled', 1.0))
    with g.at(CX, 700, S(.6 + .5 * p)):
        g.circle(0, 0, 150); g.paint(g.rgrad(-40, -40, 220, [(0, DUST), (1, MARS_D)]))
    canyon(g, 150, 1050, 680, .4)


def s10(g, u, I):  # kept cracking
    for i in range(6):
        t = (I.t * .6 + i / 6) % 1.0
        xx = CX + math.sin(i * 2.1) * 300
        g.ctx.move_to(xx, 650); g.ctx.line_to(xx + math.sin(i) * 40, 650 + t * 400)
    g.stroke(MARS_D, 6, .7)
    canyon(g, 150, 1050, 680, .5)


def s11(g, u, I):  # a continent could fit inside
    canyon(g, 100, 900, 780, 1.1)
    p = ease_out(I.at('continent', .9))
    with g.at(CX, lerp(600, 820, p), S(.5 + .5 * p)):
        g.rrect(-120, -70, 240, 140, 30); g.fill(PARCH, .9)


def s12(g, u, I):  # just a rover and a drop
    canyon(g, 100, 1050, 780, 1.1)
    p = ease_out(prog(u, .2, 1.4))
    with g.at(CX, lerp(620, 900, p), 1):
        g.rrect(-30, -16, 60, 32, 8); g.fill(PARCH)
        g.circle(-18, 18, 10); g.fill(OCEAN)
        g.circle(18, 18, 10); g.fill(OCEAN)


def s13(g, u, I):  # stand at the edge?
    canyon(g, 100, 1000, 780, 1.0)
    g.qmark(CX, 720, 160, PARCH, a=.3 + .2 * math.sin(I.t * 3))
    mascots.draw(g, 'atlas', CX - 200, 950, 160, I.t, 'wow')


def s14(g, u, I):  # cta
    mars_disc(g, CX, 780, 140)
    mascots.draw(g, 'atlas', CX, 1080, 190, I.t, 'wave')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14])}
