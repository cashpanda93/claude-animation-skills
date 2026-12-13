"""Strange But True #6: Dyatlov Pass, 1959. Visual zone y 520-1180, centre x 490.
Respectful: nine lives are marked with nine stars; injuries are named, never shown; theories are labelled as rumors."""
import math
import random

import mascots
from core.gfx import ease, out_back, prog, lerp, clamp, shade

CX = 490
GREEN = '#39FF88'
SNOW = ['#E8ECFF', '#AEB6E0']
TENT = '#C86A3A'
COAT = ['#4A6A9A', '#8A4A5A', '#5A8A6A', '#9A8A4A', '#6A5A9A']


# ------------------------------------------------------------------ helpers
def slope(g, y0=860, y1=1180, t=0.0):
    g.smooth([(40, y0 + 40), (300, y0 - 20), (600, y0 + 60), (940, y0 + 160), (940, y1), (40, y1)], close=True)
    g.paint(g.vgrad(y0 - 20, y1, [(0, SNOW[0]), (1, SNOW[1])]))


def peaks(g, y=860, a=1.0):
    with g.at(0, 0, 1, alpha=a):
        for x, h, w in ((180, 240, 200), (420, 320, 240), (700, 260, 220), (880, 200, 160)):
            g.poly([(x - w, y), (x, y - h), (x + w, y)]); g.fill('#3A2A6A')
            g.poly([(x - w * .3, y - h * .7), (x, y - h), (x + w * .3, y - h * .7), (x + w * .1, y - h * .62), (x - w * .1, y - h * .66)])
            g.fill('#D9DEFF')


def tent(g, x, y, s, t, slash=0.0, shake=0.0, glow=True):
    with g.at(x + shake * 6 * math.sin(t * 30), y, s):
        if glow:
            g.glow(0, -60, 200, '#FFB347', .25)
        g.poly([(-170, 0), (0, -150), (170, 0)])
        g.paint(g.lgrad(-170, 0, 170, 0, [(0, shade(TENT, .1)), (.5, TENT), (.51, shade(TENT, -.25)), (1, shade(TENT, -.35))]))
        g.ctx.move_to(0, -150); g.ctx.line_to(0, 0); g.stroke('#5A2A10', 4)
        g.ctx.move_to(-190, 6); g.ctx.line_to(190, 6); g.stroke('#5A2A10', 6)
        if slash > 0:
            g.ctx.move_to(60, -110); g.ctx.line_to(lerp(60, 130, slash), lerp(-110, -24, slash)); g.stroke('#14062A', 12)


def footprints(g, pts, p, col='#5A6AA8', s=1.0):
    n = len(pts)
    for k, (x, y) in enumerate(pts):
        if k / n <= p:
            side = 1 if k % 2 else -1
            g.ellipse(x + side * 10 * s, y, 10 * s, 6 * s); g.fill(col, .8)


def skier(g, x, y, h, col, t=0.0, a=1.0, flip=1):
    s = h / 200
    with g.at(x, y, s, sx=s * flip, sy=s, alpha=a):
        g.ctx.move_to(-60, 0); g.ctx.line_to(70, 0); g.stroke('#2A1838', 8)
        g.rrect(-18, -70, 14, 70, 6); g.fill(shade(col, -.3)); g.rrect(4, -70, 14, 70, 6); g.fill(shade(col, -.3))
        g.rrect(-30, -150, 60, 90, 24); g.fill(col)
        g.rrect(-24, -90, 48, 30, 10); g.fill('#3A2A4A')
        g.circle(0, -172, 24); g.fill('#E9C8A8')
        g.ctx.arc(0, -178, 26, math.pi, 2 * math.pi); g.ctx.close_path(); g.fill(shade(col, -.2))
        g.ctx.move_to(30, -120); g.ctx.line_to(60, 0); g.stroke('#6A5A7A', 5)


def cedar(g, x, y, h, a=1.0):
    with g.at(0, 0, 1, alpha=a):
        g.rrect(x - 8, y - h * .2, 16, h * .2, 4); g.fill('#2A1838')
        for k in range(4):
            w = (4 - k) * h * .09
            g.poly([(x - w, y - h * .15 - k * h * .2), (x, y - h * .5 - k * h * .2), (x + w, y - h * .15 - k * h * .2)])
            g.fill('#1E3A3A')


def snowfall(g, t, n=40, a=1.0):
    R = random.Random(2)
    for k in range(n):
        x0, sp = R.uniform(40, 940), R.uniform(30, 70)
        y = 540 + (R.uniform(0, 640) + t * sp) % 640
        g.circle(x0 + 10 * math.sin(t + k), y, R.uniform(2, 4)); g.fill('#FFFFFF', .6 * a)


def card(g, x, y, w, h, border='#6A3BC2'):
    g.card(x - w / 2, y - h / 2, w, h, '#1E0B3F', 30, border=border)


# ------------------------------------------------------------------ shots
def s0(g, u, I):     # poster: moonlit snowy slope, a lone torn tent, footprints into the dark
    g.moon(790, 590, 44)
    peaks(g, 880)
    slope(g, 880)
    for x, h in ((640, 170), (720, 220), (800, 180), (880, 210)):
        cedar(g, x, 1120, h)
    tent(g, 270, 980, 1.25, I.t, slash=1.0)
    p = I.at('fled', 1.6, line=0)
    pts = [(370 + k * 30, 1010 + k * 10 + 6 * math.sin(k)) for k in range(13)]
    footprints(g, pts, .35 + .65 * p, '#4A5A98', 1.4)
    snowfall(g, I.t, 30)
    mascots.draw(g, 'hoot', 830, 780, 160, I.t, 'wow' if p > .4 and I.line == 0 else 'idle', look=(-1, .5))


def s1(g, u, I):     # winter ski trek, Ural Mountains
    peaks(g, 920)
    slope(g, 920)
    p = prog(u, 0, 3.5)
    for k in range(5):
        skier(g, lerp(-60, 900, (p * .5 + k * .12) % 1.1), 1060 - k * 4, 150, COAT[k], I.t)
    with g.at(CX, 620, out_back(I.at('ural', .5))):
        g.pill(0, 0, 420, 80, '#2A1352', 'URAL MOUNTAINS', GREEN, 40)
    snowfall(g, I.t, 25)


def s2(g, u, I):     # ten set out, one turned back
    slope(g, 940)
    q = I.at('turned', 1.4)
    for k in range(10):
        x = 120 + k * 80
        if k == 0:
            skier(g, x - 160 * q, 1060, 170, COAT[k % 5], I.t, a=1 - .6 * q, flip=-1 if q > .05 else 1)
        else:
            skier(g, x, 1060, 170, COAT[k % 5], I.t)
    with g.at(CX, 700, out_back(I.at('ten', .5))):
        g.pill(0, 0, 260, 90, GREEN, '10', '#14062A', 56)
    with g.at(200, 820, out_back(q)):
        g.pill(0, 0, 280, 64, '#2A1352', 'TURNED BACK', GREEN, 30)


def s3(g, u, I):     # night of February 1: something drove them out
    g.moon(800, 600, 36)
    slope(g, 900)
    q = I.at('drove', .5)
    tent(g, 560, 1020, 1.0, I.t, shake=q * (1 - prog(I.t, I.word('drove') + 1, I.word('drove') + 1.6)))
    for k in range(6):
        ph = (I.t * .8 + k / 6) % 1
        g.ctx.move_to(80 + ph * 800, 760 + k * 30); g.ctx.line_to(200 + ph * 800, 760 + k * 30); g.stroke('#FFFFFF', 4, a=.4 * q)
    with g.at(230, 720, out_back(I.at('night', .5))):
        g.card(-120, -110, 240, 230, '#F3ECFF', 24)
        g.rrect(-120, -110, 240, 60, 24); g.fill('#3A6AB0')
        g.text(0, -66, 'FEB', 40, '#FFFFFF')
        g.text(0, 40, '1', 90, '#2A1352')
        g.text(0, 95, '1959', 34, '#6A5A8A')


def s4(g, u, I):     # the tent was slashed, as if from the inside
    slope(g, 960)
    p = I.at('slashed', .8)
    tent(g, CX, 1120, 2.4, I.t, slash=p, glow=False)
    q = I.at('inside', .6)
    for k in range(3):
        g.arrow(560, 900 + k * 50, lerp(560, 720, q), 870 + k * 50, GREEN, 8, 26, a=q)
    with g.at(CX, 620, out_back(q)):
        g.pill(0, 0, 360, 74, '#2A1352', 'FROM INSIDE?', GREEN, 38)


def s5(g, u, I):     # footprints: socks or barefoot
    slope(g, 600, 1180)
    p = ease(prog(u, .1, 3.0))
    pts = [(200 + k * 38, 1140 - k * 26 + 14 * math.sin(k * .7)) for k in range(16)]
    footprints(g, pts, p, '#4A5A98', 2.2)
    pts2 = [(380 + k * 34, 1150 - k * 22) for k in range(14)]
    footprints(g, pts2, p * .9, '#4A5A98', 2.0)
    with g.at(760, 700, out_back(I.at('socks', .5))):
        g.rrect(-40, -90, 70, 130, 20); g.fill('#B9A5E8')
        g.rrect(-40, 10, 130, 60, 30); g.fill('#B9A5E8')
        g.rrect(-40, -90, 70, 26, 10); g.fill('#8A6AC8')
    with g.at(760, 870, out_back(I.at('barefoot', .5))):
        g.pill(0, 0, 260, 64, '#2A1352', 'BAREFOOT', GREEN, 32)


def s6(g, u, I):     # none of the nine survived: nine stars over the mountains
    peaks(g, 1100, a=.8)
    g.rrect(40, 1100, 900, 80, 20); g.fill('#AEB6E0', .5)
    p = ease(prog(u, .1, 2.0))
    for k in range(9):
        x = 190 + (k % 5) * 150 + (75 if k >= 5 else 0)
        y = 650 + (k // 5) * 130
        a = clamp(p * 9 - k)
        g.sparkle(x, y, 22, '#F3ECFF', a * (.8 + .2 * math.sin(I.t * 2 + k)))


def s7(g, u, I):     # several had serious injuries (named, not shown)
    card(g, CX, 850, 560, 460)
    with g.at(CX, 790, out_back(I.at('several', .5))):
        g.rrect(-40, -110, 80, 220, 16); g.fill('#FF5A7A')
        g.rrect(-110, -40, 220, 80, 16); g.fill('#FF5A7A')
    with g.at(CX, 1010, out_back(I.at('injuries', .5))):
        g.text(0, 0, 'unexplained at the time', 38, '#FFFFFF', which='body')


def s8(g, u, I):     # case closed: a compelling natural force
    with g.at(370, 860, 1, rot=-.05):
        g.rrect(-220, -230, 440, 460, 20); g.fill('#C8A87A')
        g.rrect(-220, -270, 180, 60, 16); g.fill('#B8986A')
        for k in range(5):
            g.ctx.move_to(-170, -120 + k * 50); g.ctx.line_to(170, -120 + k * 50); g.stroke('#8A7050', 6)
    with g.at(370, 860, out_back(I.at('closed', .5)), rot=-.2):
        g.rrect(-180, -50, 360, 100, 12); g.stroke('#B01E3A', 10)
        g.text(0, 22, 'CLOSED', 64, '#B01E3A')
    q = I.at('natural', .6)
    with g.at(750, 760, out_back(q)):
        for k in range(3):
            g.ctx.arc(0, 0, 40 + k * 30, I.t * 2 + k, I.t * 2 + k + 4); g.stroke('#D9DEFF', 8)
    with g.at(750, 1000, out_back(q)):
        g.pill(0, 0, 300, 64, '#2A1352', 'NATURAL FORCE', GREEN, 30)


def s9(g, u, I):     # rumors: aliens, secret weapons, a yeti
    labels = (('aliens', 'ALIENS?'), ('weapons', 'WEAPONS?'), ('yeti', 'YETI?'))
    for k, (stem, lab) in enumerate(labels):
        p = I.at(stem, .5)
        x = 200 + k * 290
        with g.at(x, 860, out_back(p), rot=(k - 1) * .06):
            card(g, 0, 0, 250, 340)
            if k == 0:
                g.ellipse(0, -30, 90, 30); g.fill('#9AF0C0'); g.ellipse(0, -55, 44, 30); g.fill('#D9F8E8')
                g.poly([(-50, -10), (50, -10), (80, 90), (-80, 90)]); g.fill('#9AF0C0', .25)
            elif k == 1:
                g.rrect(-24, -110, 48, 160, 20); g.fill('#D9DEFF')
                g.poly([(-24, 30), (-56, 70), (-24, 50)]); g.fill('#FF5A7A'); g.poly([(24, 30), (56, 70), (24, 50)]); g.fill('#FF5A7A')
                g.flame(0, 64, .35, I.t)
            else:
                g.ellipse(0, -20, 50, 80); g.fill('#D9DEFF')
                for j in range(5):
                    g.circle(-36 + j * 18, -110 + abs(j - 2) * 8, 13); g.fill('#D9DEFF')
            g.text(0, 140, lab, 32, '#FFFFFF')
    with g.at(CX, 1130, out_back(I.at('rumors', .5))):
        g.pill(0, 0, 260, 60, '#FF3B5C', 'RUMORS', '#FFFFFF', 32)


def s10(g, u, I):    # 2019: case reopened, pointing to an avalanche
    with g.at(300, 860, 1, rot=-.05):
        g.rrect(-180, -200, 360, 400, 20); g.fill('#C8A87A')
        g.rrect(-180, -240, 150, 60, 16); g.fill('#B8986A')
        g.text(0, 20, '2019', 70, '#5A4030')
    with g.at(300, 1090, out_back(I.at('reopened', .5))):
        g.pill(0, 0, 280, 64, GREEN, 'REOPENED', '#14062A', 34)
    q = I.at('avalanche', .8)
    with g.at(690, 860, out_back(I.at('pointed', .5))):
        g.poly([(-160, 160), (120, -160), (160, 160)]); g.fill('#D9DEFF')
        for k in range(5):
            r = 20 + 6 * k
            g.circle(lerp(80, -90, q) + k * 14, lerp(-100, 120, q) - k * 10, r * q); g.fill('#FFFFFF')
    with g.at(690, 1090, out_back(q)):
        g.pill(0, 0, 280, 64, '#2A1352', 'AVALANCHE?', GREEN, 32)


def s11(g, u, I):    # 2021: computer models
    with g.at(CX, 860, out_back(I.at('twenty', .5))):
        g.rrect(-320, -220, 640, 400, 30); g.fill('#2A2238')
        g.rrect(-290, -190, 580, 340, 16); g.fill('#0E1A2A')
        g.rrect(-60, 180, 120, 60, 10); g.fill('#2A2238'); g.rrect(-140, 230, 280, 20, 10); g.fill('#2A2238')
        p = I.at('computer', 1.2)
        for k in range(12):
            g.ctx.move_to(-270 + k * 48, 120 - k * 26 * p); g.ctx.line_to(-270 + (k + 1) * 48, 120 - (k + 1) * 26 * p)
            g.stroke(GREEN, 4)
        for r in range(5):
            for c in range(12):
                g.circle(-270 + c * 48, 120 - c * 26 * p - r * 14, 3); g.fill('#9BE1FF', .7)
    with g.at(CX, 620, out_back(I.at('scientists', .5))):
        g.pill(0, 0, 320, 70, '#2A1352', '2021 STUDY', GREEN, 36)


def s12(g, u, I):    # the cut for the tent weakened the slope
    p = I.at('cut', .8)
    g.poly([(60, 1160), (60, 760), (900, 1100), (900, 1160)]); g.paint(g.vgrad(760, 1160, [(0, SNOW[0]), (1, SNOW[1])]))
    nx, ny = 480, 760 + (480 - 60) / 840 * 340
    if p > 0:
        g.poly([(nx - 120, ny - 48), (nx + 40, ny - 48 + 20 * p), (nx + 80, ny + 16)]); g.fill('#3A2A6A', .9 * p)
    tent(g, nx - 30, ny - 30, .45, I.t, glow=False)
    q = I.at('weakened', .8)
    g.ctx.move_to(nx - 140, ny - 60)
    for k in range(6):
        g.ctx.line_to(nx - 140 - k * 50 * q, ny - 60 - k * 22 * q + (10 if k % 2 else -10))
    g.stroke('#FF3B5C', 8, a=q)
    with g.at(CX, 640, out_back(q)):
        g.pill(0, 0, 320, 70, '#2A1352', 'WEAKER SLOPE', GREEN, 34)


def s13(g, u, I):    # hours later, wind-piled snow slides as a small slab
    g.poly([(60, 1160), (60, 760), (900, 1100), (900, 1160)]); g.paint(g.vgrad(760, 1160, [(0, SNOW[0]), (1, SNOW[1])]))
    tent(g, 450, 920, .45, I.t, glow=False)
    w = I.at('wind', .6)
    for k in range(5):
        ph = (I.t * .9 + k / 5) % 1
        g.ctx.move_to(80 + ph * 500, 600 + k * 24); g.ctx.line_to(200 + ph * 500, 610 + k * 24); g.stroke('#FFFFFF', 5, a=.5 * w)
    q = I.at('slid', 1.4)
    with g.at(lerp(0, 150, q), lerp(0, 60, q), 1, rot=.38):
        g.rrect(150, 640, 240, 60, 10); g.fill('#FFFFFF', .2 + .8 * w)
    with g.at(780, 700, out_back(I.at('hours', .5))):
        g.circle(0, 0, 80); g.fill('#F3ECFF'); g.circle(0, 0, 80); g.stroke('#6A3BC2', 8)
        g.ctx.move_to(0, 0); g.ctx.line_to(0, -55); g.ctx.move_to(0, 0); g.ctx.line_to(40, 20); g.stroke('#14062A', 9)
        g.text(0, 130, '9+ hours', 36, '#FFFFFF', which='body')


def s14(g, u, I):    # animation code borrowed from a famous animated film
    with g.at(CX, 840, out_back(I.at('borrowed', .5))):
        g.rrect(-320, -200, 640, 380, 30); g.fill('#1E0B3F')
        for k in range(8):
            g.rrect(-300 + k * 80, -190, 40, 30, 6); g.fill('#6A3BC2'); g.rrect(-300 + k * 80, 140, 40, 30, 6); g.fill('#6A3BC2')
        g.text(-140, 50, '{ }', 120, GREEN)
        with g.at(150, 0, 1, rot=I.t * .5):
            for k in range(6):
                a = k * math.pi / 3
                g.ctx.move_to(0, 0); g.ctx.line_to(math.cos(a) * 90, math.sin(a) * 90)
                g.ctx.move_to(math.cos(a) * 55 - math.sin(a) * 20, math.sin(a) * 55 + math.cos(a) * 20)
                g.ctx.line_to(math.cos(a) * 70, math.sin(a) * 70)
            g.stroke('#DFF3FF', 9)
    with g.at(CX, 1130, out_back(I.at('film', .5))):
        g.pill(0, 0, 380, 64, '#2A1352', 'SNOW SIMULATION', GREEN, 32)


def s15(g, u, I):    # not fully solved: a puzzle with one piece missing
    for r in range(3):
        for c in range(4):
            if (r, c) == (1, 2):
                continue
            x, y = 230 + c * 175, 700 + r * 160
            g.rrect(x - 80, y - 70, 160, 140, 18); g.fill(['#4A2A8A', '#5A3AA8', '#3E2278'][(r + c) % 3])
    q = I.at('solved', .6)
    with g.at(lerp(820, 580, 1 - q * 0), lerp(560, 860, 1 - q), 1, rot=.3 * q):
        pass
    g.rrect(580 - 80, 860 - 70, 160, 140, 18); g.stroke(GREEN, 6, dash=[14, 10])
    with g.at(580, 860, out_back(q)):
        g.qmark(0, 0, 120, GREEN)


def s16(g, u, I):    # question: back to the poster
    s0(g, u + 4, I)
    with g.at(CX, 700, out_back(prog(u, .3, .8))):
        g.qmark(0, 0, 200, GREEN, a=.85)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16])}
