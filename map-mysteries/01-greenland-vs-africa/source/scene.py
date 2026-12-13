"""Map Mysteries #1: Greenland vs Africa. Visual zone y 520-1180, centre x 490.
Shapes are stylised blobs (not literal coastlines), always labelled, so the comparison reads at a glance."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, shade

CX = 490
OCEAN = '#0E3E63'
PARCH = '#E8D7A8'
ICE = '#BFE3FF'
GOLD = '#F2B84B'


def S(v):
    return max(.001, v)


def parchment(g, x, y, w, h, r=36, a=1.0):
    g.card(x, y, w, h, PARCH, r, a, border='#B89A5C')


def greenland(g, x, y, s, col=ICE, a=1.0):
    """A stylised elongated island shape."""
    with g.at(x, y, s, alpha=a):
        g.smooth([(-50, -170), (10, -200), (60, -120), (40, 0), (70, 120), (10, 190), (-40, 120), (-30, 0), (-60, -80)], close=True)
        g.paint(g.rgrad(-10, -60, 220, [(0, '#FFFFFF'), (.5, col), (1, shade(col, -.25))]))
        g.stroke(shade(col, -.35), 5 / s)


def africa(g, x, y, s, col=GOLD, a=1.0):
    """A stylised wide continent shape."""
    with g.at(x, y, s, alpha=a):
        g.smooth([(-40, -220), (60, -210), (110, -120), (90, -20), (130, 90), (60, 230), (0, 210), (-20, 100),
                   (-90, 40), (-80, -60), (-110, -140)], close=True)
        g.paint(g.rgrad(-20, -100, 300, [(0, shade(col, .25)), (.55, col), (1, shade(col, -.3))]))
        g.stroke(shade(col, -.35), 5 / s)


def grid(g, y0, y1, rows, col='#FFFFFF', a=.18, bulge=0.0):
    """Horizontal grid lines that spread apart toward the top when bulge > 0 (pole distortion)."""
    for k in range(rows + 1):
        f = k / rows
        yy = lerp(y0, y1, f ** (1 - .6 * bulge))
        g.ctx.move_to(60, yy); g.ctx.line_to(920, yy)
    g.stroke(col, 2, a)


# ------------------------------------------------------------------ shots
def s0(g, u, I):     # poster: Greenland and Africa drawn the same size, a LYING stamp, Atlas shocked
    parchment(g, 70, 540, 820, 560)
    greenland(g, 290, 800, 1.0)
    africa(g, 690, 820, .62)
    g.text(290, 990, 'GREENLAND', 30, OCEAN, which='body')
    g.text(690, 1020, 'AFRICA', 30, OCEAN, which='body')
    p = I.at('lying', .6, line=0)
    if p > 0:
        with g.at(CX, 700, S(out_back(p)), rot=-.12):
            g.rrect(-220, -60, 440, 120, 16); g.fill('#D81E3A', .92)
            g.text(0, 14, 'LYING?', 64, '#FFFFFF')
    mascots.draw(g, 'atlas', 490, 1130, 190, I.t, 'wow' if p > .5 else 'idle', look=(0, -.3))


def s1(g, u, I):     # on most maps they look the same size
    parchment(g, 70, 560, 820, 520)
    greenland(g, 300, 790, .95)
    africa(g, 690, 800, .58)
    p = I.at('same', .5)
    with g.at(CX, 650, S(out_back(p))):
        g.pill(0, 0, 300, 76, OCEAN, 'SAME SIZE?', PARCH, 38)


def s2(g, u, I):     # but Africa is 14x bigger - the real scale reveal
    parchment(g, 70, 540, 820, 580)
    q = ease_out(I.at('fourteen', 1.0))
    greenland(g, 260, 950, lerp(.95, .4, q))
    africa(g, 620, 870 - 60 * q, lerp(.58, 1.05, q))
    with g.at(CX, 660, S(out_back(I.at('fourteen', .6)))):
        g.rrect(-180, -70, 360, 140, 28); g.fill('#D81E3A')
        g.text(0, 20, 'x14', 92, '#FFFFFF')


def s3(g, u, I):     # Africa: 30 million km2
    parchment(g, 70, 540, 820, 580)
    africa(g, CX, 870, 1.05)
    p = ease_out(prog(u, .25, 2.4))
    with g.at(CX, 1070, 1):
        g.rrect(-290, -60, 580, 120, 24); g.fill(OCEAN, .92)
        g.counter(0, 20, 0, 30, p, '{:.0f} million km2', 52, PARCH)


def s4(g, u, I):     # Greenland: only 2 million km2
    parchment(g, 70, 540, 820, 580)
    greenland(g, CX, 830, 1.1)
    p = ease_out(prog(u, .25, 1.6))
    with g.at(CX, 1120, 1):
        g.rrect(-290, -60, 580, 120, 24); g.fill(OCEAN, .92)
        g.counter(0, 20, 0, 2, p, '{:.0f} million km2', 52, PARCH)


def s5(g, u, I):     # so why do they look equal?
    g.glow(CX, 820, 420, '#5CC8FF', .3)
    g.qmark(CX, 850, 220, PARCH, a=.3 + .2 * math.sin(I.t * 3))
    mascots.draw(g, 'atlas', CX, 980, 240, I.t, 'think')


def s6(g, u, I):     # blame a map made in 1569
    parchment(g, 120, 560, 720, 560, r=18)
    p = ease(prog(u, .2, 1.6))
    with g.clip_rect(120, 560, 720 * p, 560, 18):
        for k in range(6):
            g.ctx.move_to(120, 600 + k * 90); g.ctx.line_to(840, 600 + k * 90)
        g.stroke('#B89A5C', 2, .5)
    with g.at(CX, 800, S(out_back(I.at('fifteen', .6)))):
        g.text(0, 20, '1569', 140, OCEAN)
    g.text(CX, 1000, 'Gerardus Mercator\'s map', 34, OCEAN, which='body')


def s7(g, u, I):     # Mercator stretched the poles to keep compass lines straight
    grid(g, 560, 1140, 7, col=OCEAN, a=.5, bulge=I.at('poles', 1.2))
    with g.at(CX, 870, S(out_back(I.at('gerardus', .5)))):
        g.circle(0, 0, 90); g.paint(g.rgrad(-20, -20, 140, [(0, '#FFE8C0'), (1, '#C9A06A')]))
        g.text(0, 10, 'GM', 50, OCEAN)
    g.text(CX, 1000, 'stretches land near the poles', 34, OCEAN, which='body')


def s8(g, u, I):     # perfect for sailing, not comparing countries
    g.ctx.move_to(140, 1000); g.ctx.line_to(840, 700); g.stroke(OCEAN, 5, .6, dash=[16, 10])
    p = prog(I.t, I.word('sailing'), I.word('sailing') + 1.6)
    with g.at(lerp(200, 760, p), lerp(970, 740, p), 1, rot=-.33):
        g.poly([(-70, 30), (70, 30), (40, -40), (-40, -40)]); g.fill('#F2F2F2')
        g.poly([(-10, -40), (-10, -170), (90, -40)]); g.fill(OCEAN, .85)
        g.rrect(-14, 30, 28, 60, 8); g.fill('#8A6A3A')
    g.pill(CX, 1150, 420, 78, '#D81E3A', 'GREAT MAP FOR SAILORS', '#FFFFFF', 32)


def s9(g, u, I):     # near the equator, sizes are almost true
    grid(g, 560, 1140, 7, col=OCEAN, a=.35)
    with g.at(CX, 850, S(out_back(I.at('equator', .5)))):
        g.rrect(-420, -40, 840, 80, 40); g.fill('#5CC8FF', .4)
        g.text(0, 14, 'EQUATOR: TRUE SIZE', 40, OCEAN)


def s10(g, u, I):    # far from it, everything balloons
    q = ease_out(I.at('balloons', 1.2))
    for k in range(4):
        y0, y1 = 560 + k * 40, 620 + k * 40 + q * k * 50
        g.ctx.move_to(100, y0); g.ctx.line_to(880, y0)
    grid(g, 560, 1140, 7, col=OCEAN, a=.5, bulge=q)
    with g.at(CX, 950, S(out_back(q * .9))):
        g.pill(0, 0, 320, 80, '#D81E3A', 'BALLOONS HERE', '#FFFFFF', 34)


def s11(g, u, I):    # Alaska and Russia look oversized too
    with g.at(300, 820, lerp(.6, 1.3, I.at('alaska', 1)), alpha=1):
        g.blob(0, 0, 120, '#8FD8FF')
        g.text(0, 170, 'ALASKA', 28, OCEAN, which='body')
    with g.at(720, 850, lerp(.6, 1.4, I.at('russia', 1)), alpha=1):
        g.blob(0, 0, 150, '#B89A5C')
        g.text(0, 200, 'RUSSIA', 28, OCEAN, which='body')


def s12(g, u, I):    # the real Africa fits the US, China, India and Japan inside it
    africa(g, CX, 850, 1.3)
    labels = [('US', -90, -40, .55), ('CHINA', 10, -90, .5), ('INDIA', 60, 30, .45), ('JAPAN', -40, 90, .3)]
    p = I.at('fit', 1.4)
    for i, (name, dx, dy, sc) in enumerate(labels):
        q = ease_out(clamp(p * 4 - i))
        with g.at(CX + dx * q, 850 + dy * q, S(sc * q)):
            g.rrect(-70, -36, 140, 72, 16); g.fill(OCEAN, .85)
            g.text(0, 10, name, 26, PARCH)


def s13(g, u, I):    # and still room left over
    africa(g, CX, 850, 1.3)
    labels = [('US', -90, -40, .55), ('CHINA', 10, -90, .5), ('INDIA', 60, 30, .45), ('JAPAN', -40, 90, .3)]
    for name, dx, dy, sc in labels:
        with g.at(CX + dx, 850 + dy, sc):
            g.rrect(-70, -36, 140, 72, 16); g.fill(OCEAN, .85)
            g.text(0, 10, name, 26, PARCH)
    p = I.at('room', 1.0)
    g.ellipse(CX + 20, 970, 170 * (1 + .1 * p), 100 * (1 + .1 * p))
    g.stroke('#D81E3A', 6, .7 + .3 * p, dash=[14, 10])
    with g.at(CX, 1180, S(out_back(p))):
        g.text(0, 0, 'ROOM TO SPARE', 38, '#D81E3A')


def s14(g, u, I):    # which map have you been trusting?
    parchment(g, 70, 560, 820, 520)
    greenland(g, 300, 790, .95)
    africa(g, 690, 800, .58)
    with g.at(CX, 650, S(out_back(prog(u, .3, .8)))):
        g.pill(0, 0, 540, 90, OCEAN, 'WHICH MAP DO YOU TRUST?', PARCH, 38)
    mascots.draw(g, 'atlas', 490, 1130, 190, I.t, 'point', look=(.3, -.2))


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14])}
