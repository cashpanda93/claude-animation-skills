"""Strange But True pilot: Centralia, the town on fire. Visual zone y 520-1180, centre x 490. Never gory."""
import math
import random

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, wobble

CX = 490
GREEN = '#39FF88'
EMBER = '#FF7A1A'
HOUSE = ['#4A2590', '#5A2DA8', '#3E1F7A']


def house(g, x, y, w, h, col, lit=True, t=0.0, a=1.0):
    g.poly([(x - w / 2, y), (x - w / 2, y - h), (x, y - h - w * .45), (x + w / 2, y - h), (x + w / 2, y)])
    g.fill(col, a)
    if lit:
        for k, dx in enumerate((-w * .22, w * .22)):
            on = .55 + .45 * math.sin(t * 1.3 + x * .01 + k)
            g.rrect(x + dx - w * .1, y - h * .7, w * .2, h * .22, 4); g.fill('#FFD27A', a * on)


def town(g, t, y=900, a=1.0, n=7, lit=True):
    R = random.Random(3)
    for i in range(n):
        x = 110 + i * 120
        house(g, x, y, R.uniform(90, 120), R.uniform(90, 150), HOUSE[i % 3], lit, t, a)


def ground(g, y, t, burn=1.0, tunnels=0.0, depth=280):
    """Cross-section: soil, coal seam with glowing fire, optional tunnels."""
    g.rrect(60, y, 860, depth, 40)
    g.paint(g.vgrad(y, y + depth, [(0, '#3A2A3A'), (1, '#1A1020')]))
    seam = y + depth * .55
    g.rrect(80, seam - 34, 820, 68, 30); g.fill('#0F0A10')
    for k in range(12):
        x = 110 + k * 68
        f = .5 + .5 * math.sin(t * 3 + k * 1.7)
        g.glow(x, seam, 70, EMBER, .55 * burn * f)
        g.circle(x, seam + 6 * math.sin(k), 9); g.fill('#FFB347', burn * f)
    if tunnels:
        g.ctx.move_to(100, seam + 70)
        for k in range(8):
            g.ctx.line_to(140 + k * 100, seam + 70 + (30 if k % 2 else -10))
        g.stroke('#5A2A10', 26, a=tunnels)


def s0(g, u, I):     # poster: night town, glowing cracks, smoke, Hoot
    g.moon(800, 600, 46)
    for k, x in enumerate((220, 470, 720)):
        g.smoke(x, 1000, I.t + k, 1.1, '#9A8AB8', .5, seed=k)
    town(g, I.t, 1000)
    g.rrect(40, 1000, 900, 170, 30); g.fill('#1A0D2E')
    for k, (x0, x1) in enumerate(((120, 330), (420, 560), (640, 860))):
        g.ctx.move_to(x0, 1040 + k * 30)
        for j in range(6):
            g.ctx.line_to(lerp(x0, x1, (j + 1) / 6), 1040 + k * 30 + (14 if j % 2 else -14))
        g.stroke(EMBER, 8)
        g.glow((x0 + x1) / 2, 1040 + k * 30, 150, EMBER, .4 + .2 * math.sin(I.t * 3 + k))
    mascots.draw(g, 'hoot', 830, 840, 200, I.t, 'wow' if I.lt > 1.5 and I.line == 0 else 'idle', look=(-1, .3))


def s1(g, u, I):     # cross-section: houses above, fire below
    town(g, I.t, 800, n=7)
    ground(g, 810, I.t, burn=I.at('ground', .8) * .9 + .1, depth=360)
    p = I.at('ground', .5)
    g.arrow(CX, 760, CX, lerp(760, 960, p), GREEN, 10, 32, a=p)


def s2(g, u, I):     # map pin: Pennsylvania, coal layers
    g.card(120, 560, 740, 300, '#1E0B3F', 40, border='#6A3BC2')
    g.text(CX, 670, 'CENTRALIA', 74, '#FFFFFF')
    g.text(CX, 750, 'Pennsylvania, USA', 44, '#B9A5E8', which='body')
    p = I.at('coal', .6)
    for k in range(3):
        with g.at(0, (1 - p) * 60 * (k + 1), alpha=p):
            g.rrect(100, 900 + k * 90, 780, 70, 30); g.fill(['#2B1E2B', '#151015', '#2B1E2B'][k])
    if p > 0:
        g.text(CX, 1052, 'COAL', 60, '#F2E9FF', a=p)


def s3(g, u, I):     # the town dump fire
    g.rrect(140, 1000, 700, 120, 50); g.fill('#2A1A33')
    for k in range(9):
        g.rrect(180 + k * 70, 960 - (k % 3) * 30, 60, 50 + (k % 3) * 30, 10); g.fill(['#4B3A5A', '#3A2A48', '#5A4868'][k % 3])
    p = I.at('fire', .8)
    if p > 0:
        g.flame(CX, 1010, 1.4 * p, I.t)
        g.smoke(CX, 860, I.t, 1.2, '#9A8AB8', .5 * p)
    with g.at(CX, 640, out_back(I.at('may', .5))):
        g.pill(0, 0, 360, 96, '#2A1352', 'MAY 1962', GREEN, 50)


def s4(g, u, I):     # cause debated: three question cards
    labels = ['Trash burn?', 'Hot ash?', 'Old fire?']
    for k, lab in enumerate(labels):
        p = out_back(prog(u, .2 + k * .35, .6 + k * .35))
        with g.at(CX, 640 + k * 175, p):
            g.card(-330, -60, 660, 130, '#24104A', 40, border='#6A3BC2')
            g.text(0, 22, lab, 58, '#FFFFFF')
    mascots.draw(g, 'hoot', 860, 1110, 150, I.t, 'think')


def s5(g, u, I):     # the fire spreads through tunnels
    ground(g, 560, I.t, burn=1, tunnels=1, depth=560)
    seam = 560 + 560 * .55
    p = ease(prog(u, .2, 2.6))
    for k in range(int(8 * p) + 1):
        g.flame(140 + k * 100, seam + 70 + (30 if k % 2 else -10) + 10, .35, I.t + k)


def s6(g, u, I):     # cracked road, steam from backyards
    g.rrect(80, 840, 820, 200, 30); g.fill('#2D2433')
    for k in range(5):
        g.rrect(120 + k * 170, 930, 100, 16, 8); g.fill('#E8D27A', .8)
    p = I.at('crack', .8)
    g.ctx.move_to(120, 880)
    for j in range(12):
        g.ctx.line_to(120 + j * 64 * p, 880 + (40 if j % 2 else 0) + j * 8)
    g.stroke('#0A0610', 12)
    q = I.at('steam', .6)
    for k, x in enumerate((220, 500, 760)):
        g.smoke(x, 840, I.t + k * .7, 1.0, '#E8E0F5', .55 * q, seed=k + 4)
    town(g, I.t, 840, n=7, a=.6)
    with g.at(CX, 1150, out_back(q)):
        g.pill(0, 0, 420, 84, '#2A1352', 'STEAM FROM BELOW', GREEN, 38)


def s7(g, u, I):     # 1981 sinkhole opens in a backyard (non-graphic)
    g.rrect(60, 760, 860, 420, 40); g.fill('#2A1E2E')
    g.rrect(60, 760, 860, 40, 20); g.fill('#2F5A3A')
    house(g, 770, 765, 150, 120, HOUSE[1], lit=True, t=I.t)
    for k in range(9):
        g.rrect(90 + k * 52, 700, 16, 70, 4); g.fill('#6A5A7A')
    g.rrect(80, 715, 470, 12, 4); g.fill('#6A5A7A')
    p = I.at('open', 1.0)
    g.ellipse(CX, 820, 60 + 120 * p, 26 + 40 * p); g.fill('#05030A')
    g.glow(CX, 840, 160 * p + 1, EMBER, .35 * p)
    g.smoke(CX, 820, I.t, .9, '#BBAEDB', .4 * p)
    with g.at(CX, 640, out_back(I.at('1981', .5))):
        g.pill(0, 0, 260, 90, '#2A1352', '1981', GREEN, 52)


def s8(g, u, I):     # 150 ft deep, rescued
    g.rrect(60, 600, 860, 580, 40); g.fill('#2A1E2E')
    g.rrect(380, 600, 140, 580, 20); g.fill('#05030A')
    g.glow(450, 1160, 200, EMBER, .4)
    p = I.at('hundred', 1.4)
    x = 640
    g.ctx.move_to(x, 620); g.ctx.line_to(x, lerp(620, 1150, p)); g.stroke(GREEN, 8)
    for k in range(int(10 * p) + 1):
        g.ctx.move_to(x - 16, 620 + k * 53); g.ctx.line_to(x + 16, 620 + k * 53)
    g.stroke(GREEN, 5)
    with g.at(780, 900, out_back(prog(p, .5, 1))):
        g.pill(0, 0, 240, 84, GREEN, '~46 m', '#14062A', 44)
    q = I.at('cousin', .6)
    if q > 0:
        with g.at(260, 590, out_back(q)):
            g.circle(0, 0, 62); g.fill('#1E0B3F'); g.check(0, 4, 1.4, GREEN)
            g.text(0, 110, 'Rescued', 44, '#FFFFFF')


def s9(g, u, I):     # $42 million
    g.glow(CX, 820, 340, GREEN, .25)
    p = prog(u, .3, 2.2)
    g.counter(CX, 880, 0, 42, p, '${:.0f}M', 190, GREEN, outline='#14062A', ow=12)
    g.text(CX, 990, 'to move the town', 52, '#FFFFFF', which='body', a=clamp(p * 2))
    for k in range(8):
        ph = (u * .5 + k / 8) % 1
        g.text(150 + k * 100, 1150 - ph * 500, '$', 50, GREEN, a=.4 * math.sin(ph * math.pi))


def s10(g, u, I):    # houses bought out: grid fades
    p = I.at('bought', 1.4)
    for r in range(4):
        for c in range(6):
            k = r * 6 + c
            gone = clamp(p * 26 - k)
            house(g, 150 + c * 140, 700 + r * 140, 90, 70, HOUSE[k % 3], lit=False, a=1 - .85 * gone)
            if gone > .5:
                g.cross(150 + c * 140, 660 + r * 140, .6, '#FF5577')
    with g.at(CX, 1150, out_back(I.at('five', .5))):
        g.pill(0, 0, 300, 80, GREEN, '500+ bought', '#14062A', 40)


def s11(g, u, I):    # ZIP code gone
    with g.at(CX, 830, 1, rot=-.05):
        g.card(-300, -180, 600, 360, '#F3ECFF', 30)
        g.poly([(-300, -180), (0, 30), (300, -180)], close=False); g.stroke('#B9A5E8', 8)
        g.text(0, 120, 'ZIP 17927', 70, '#2A1352')
    p = I.at('lost', .5)
    if p > 0:
        g.ctx.move_to(CX - 260, 970 - 20); g.ctx.line_to(lerp(CX - 260, CX + 260, p), 930 - 20 - p * 20)
        g.stroke('#FF3B5C', 18)
        with g.at(CX, 620, out_back(p)):
            g.pill(0, 0, 300, 80, '#FF3B5C', 'CANCELLED', '#FFFFFF', 40)


def s12(g, u, I):    # empty town
    g.moon(780, 620, 40)
    town(g, I.t, 1000, n=7, lit=False, a=.45)
    g.rrect(40, 1000, 900, 170, 30); g.fill('#1A0D2E')
    g.ctx.move_to(240, 1000); g.ctx.line_to(240, 860); g.stroke('#8D7BB8', 10)
    g.rrect(160, 840, 160, 60, 10); g.fill('#3A2A5A')
    g.text(240, 882, 'CENTRALIA', 26, '#FFFFFF')
    g.smoke(700, 1020, I.t, .9, '#9A8AB8', .4, seed=9)


def s13(g, u, I):    # 250 more years
    ground(g, 900, I.t, burn=1, depth=270)
    p = prog(u, .3, 2.4)
    g.glow(CX, 720, 260, EMBER, .3)
    g.counter(CX, 780, 0, 250, p, '{:.0f}', 210, EMBER, outline='#14062A', ow=12)
    g.text(CX, 860, 'more years? (estimate)', 44, '#FFFFFF', which='body', a=clamp(p * 2))


def s14(g, u, I):    # question
    s0(g, u + 4, I)
    with g.at(CX, 700, out_back(prog(u, .3, .8))):
        g.qmark(0, 0, 200, GREEN, a=.85)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14])}
