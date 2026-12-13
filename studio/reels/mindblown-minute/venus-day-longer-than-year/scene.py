"""Mindblown Minute #10: A day on Venus is longer than its year. Visual zone y 520-1180, centre x 490."""
import math
import random

import mascots
from core.gfx import ease, out_back, prog, lerp, clamp, shade, mix

CX = 490
Y = '#FFD700'
BLUE = '#5CE1FF'
GREEN = '#5CFF9D'
RED = '#FF4D6D'
HOT = '#FF8A3C'
NAVY = '#0A1A40'
VENUS = '#F2C46A'
VENUS_D = '#C8863A'
EARTH = '#3A8AE8'
LAND = '#5CC87A'
ACID = '#C8E86A'


def sat(g, x=0, y=0, s=1.0, **kw):
    """g.at with the scale kept off zero (a zero scale makes cairo's matrix singular)."""
    return g.at(x, y, s if abs(s) > .002 else .002, **kw)


# ------------------------------------------------------------------ helpers
def space_box(g, x=90, y=560, w=800, h=620, r=36, seed=9):
    g.rrect(x, y, w, h, r); g.paint(g.vgrad(y, y + h, [(0, '#120A3A'), (1, '#05021A')]))
    R = random.Random(seed)
    g.ctx.save(); g.rrect(x, y, w, h, r); g.ctx.clip()
    for k in range(34):
        g.circle(x + R.uniform(10, w - 10), y + R.uniform(10, h - 10), R.uniform(1.5, 3.5)); g.fill('#FFFFFF', R.uniform(.4, .9))
    g.ctx.restore()


def venus(g, x, y, r, t=0.0, spin=0.0, marker=False):
    """Creamy-gold cloud-wrapped planet; bands drift with spin; optional surface marker at angle spin."""
    g.glow(x, y, r * 1.6, VENUS, .35)
    g.circle(x, y, r); g.paint(g.rgrad(x - r * .35, y - r * .35, r * 1.3, [(0, '#FFF1C8'), (.55, VENUS), (1, VENUS_D)]))
    g.ctx.save(); g.circle(x, y, r); g.ctx.clip()
    for k in range(6):
        yy = y - r + (k + .5) * 2 * r / 6
        off = (spin * 120 + k * 40) % (2 * r)
        g.ctx.move_to(x - r * 1.5 + off, yy)
        g.ctx.curve_to(x - r * .5 + off, yy - 16, x + off, yy + 16, x + r * 1.5 + off, yy - 4)
        g.stroke('#FFFFFF' if k % 2 else '#E0A050', 10, .3)
    if marker:
        a = spin * math.tau
        mx = x + math.sin(a) * r * .8
        vis = math.cos(a)
        if vis > 0:
            g.circle(mx, y + r * .15, 16 * (.5 + .5 * vis)); g.fill(RED)
    g.ctx.restore()
    g.circle(x, y, r); g.stroke('#FFE9B0', 4, .5)


def earth(g, x, y, r, spin=0.0):
    g.glow(x, y, r * 1.5, EARTH, .3)
    g.circle(x, y, r); g.paint(g.rgrad(x - r * .3, y - r * .3, r * 1.3, [(0, '#7CC0FF'), (1, '#1A4AA8')]))
    g.ctx.save(); g.circle(x, y, r); g.ctx.clip()
    for k, (dx, dy, rr) in enumerate(((-.3, -.2, .35), (.35, .25, .3), (-.1, .45, .22))):
        ox = ((dx + spin * 2 + 1) % 2.4 - 1.2) * r
        g.ellipse(x + ox, y + dy * r, rr * r * 1.3, rr * r); g.fill(LAND)
    g.ctx.restore()


def sun(g, x, y, r, t):
    g.sun(x, y, r, t, '#FFC83A')


def spin_arrow(g, x, y, r, a0, sweep, col=Y, w=10, a=1.0):
    g.ctx.new_sub_path(); g.ctx.arc(x, y, r, a0, a0 + sweep); g.stroke(col, w, a)
    ex, ey = x + math.cos(a0 + sweep) * r, y + math.sin(a0 + sweep) * r
    d = 1 if sweep > 0 else -1
    tang = a0 + sweep + d * math.pi / 2
    g.poly([(ex + math.cos(tang) * 26, ey + math.sin(tang) * 26),
            (ex + math.cos(tang + 2.4) * 22, ey + math.sin(tang + 2.4) * 22),
            (ex + math.cos(tang - 2.4) * 22, ey + math.sin(tang - 2.4) * 22)]); g.fill(col, a)


def cal(g, x, y, top, big, small, col, p=1.0, w=220):
    if p <= 0:
        return
    with sat(g, x, y, out_back(p)):
        g.card(-w / 2, -130, w, 260, '#FFFFFF', 26)
        g.rrect(-w / 2, -130, w, 66, 26); g.fill(col)
        g.rrect(-w / 2, -90, w, 26, 0); g.fill(col)
        g.text(0, -84, top, 32, '#FFFFFF' if col != Y else NAVY)
        g.text(0, 40, big, 84, NAVY)
        g.text(0, 98, small, 26, '#5A6A8A', which='body')


def label(g, x, y, text, p, w=320, col=Y, tcol=NAVY, size=36):
    if p <= 0:
        return
    with sat(g, x, y, out_back(p)):
        g.pill(0, 0, w, 72, col, text, tcol, size)


def bar(g, x, y, w, h, f, col, lab, val):
    g.rrect(x, y, w, h, h / 2); g.fill('#FFFFFF', .15)
    if f > 0:
        g.rrect(x, y, max(h, w * clamp(f)), h, h / 2); g.fill(col)
    g.text(x, y - 18, lab, 32, '#FFFFFF', align='l')
    g.text(x + w, y - 18, val, 32, col, align='r')


def acid_cloud(g, x, y, s, t, a=1.0):
    with sat(g, x + 8 * math.sin(t * .7), y, s):
        for dx, dy, r in ((-90, 10, 60), (-30, -30, 80), (50, -20, 70), (100, 15, 55), (0, 25, 70)):
            g.circle(dx, dy, r); g.fill('#E8E0A0', a)
        g.ellipse(-20, -60, 50, 18); g.fill('#FFFFFF', .3 * a)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: big Venus, DAY 243 > YEAR 225
    space_box(g)
    venus(g, 300, 800, 185, I.t, I.t * .02)
    spin_arrow(g, 300, 800, 225, -2.4, 1.4, Y, 9)
    cal(g, 660, 730, 'DAY', '243', 'Earth days', HOT, 1, 200)
    with sat(g, 660, 900, 1):
        g.text(0, 30, '>', 90, Y)
    cal(g, 660, 1050, 'YEAR', '225', 'Earth days', BLUE, 1, 200)
    mascots.draw(g, 'spark', 180, 1080, 130, I.t, 'wow')


def s1(g, u, I):          # a slow spin: a snail-paced marker crawls round
    space_box(g)
    venus(g, CX, 860, 240, I.t, I.t * .03, marker=True)
    spin_arrow(g, CX, 860, 285, -2.6, .8 + .2 * math.sin(I.t), Y, 10)
    with sat(g, 790, 1090, out_back(I.at('slowly', .5))):
        g.ellipse(0, 10, 70, 22); g.fill('#9AA8C8')
        g.ctx.arc(10, -20, 46, 0, math.tau); g.fill('#C8863A')
        g.ctx.new_sub_path(); g.ctx.arc(10, -20, 26, 0, math.tau); g.stroke('#8A5A2A', 8)
        g.ctx.move_to(-50, 0); g.ctx.line_to(-66, -40); g.stroke('#9AA8C8', 6)
        g.circle(-66, -42, 6); g.fill(NAVY)
    label(g, 300, 1120, 'SO SLOW', I.at('incredibly', .5), 220)


def s2(g, u, I):          # one spin = 243 Earth days (counter)
    space_box(g)
    p = ease(prog(I.t, I.word('full'), I.word('earth')))
    venus(g, 330, 860, 200, I.t, p, marker=True)
    spin_arrow(g, 330, 860, 240, -math.pi / 2, math.tau * .98 * p + .01, Y, 10)
    cal(g, 720, 860, 'ONE SPIN', f'{243 * p:.0f}', 'Earth days', HOT, I.at('turn', .5), 230)


def s3(g, u, I):          # one orbit = 225 Earth days
    space_box(g)
    sun(g, 350, 860, 70, I.t)
    p = ease(prog(I.t, I.word('circles'), I.word('twenty')))
    g.ellipse(350, 860, 240, 200); g.stroke('#FFFFFF', 3, .35, dash=[10, 10])
    a = -math.pi / 2 + math.tau * p
    venus(g, 350 + math.cos(a) * 240, 860 + math.sin(a) * 200, 50, I.t)
    cal(g, 740, 860, 'ONE ORBIT', f'{225 * p:.0f}', 'Earth days', BLUE, I.at('circles', .5), 230)


def s4(g, u, I):          # the year finishes before the day
    space_box(g)
    p = prog(I.t, I.word('year') - .3, I.word('does') + .2)
    fy = min(clamp(p), 225 / 243)
    fd = clamp(p)
    bar(g, 160, 760, 620, 56, fy, BLUE, 'YEAR', '225 days')
    bar(g, 160, 950, 620, 56, fd, HOT, 'DAY', '243 days')
    x = 160 + 620 * 225 / 243
    g.ctx.move_to(x, 700); g.ctx.line_to(x, 1030); g.stroke(Y, 4, .7, dash=[10, 8])
    with sat(g, 820, 790, out_back(I.at('before', .5))):
        g.rrect(-6, -70, 8, 110, 3); g.fill('#FFFFFF')
        for k in range(3):
            for j in range(2):
                g.rrect(2 + j * 22, -70 + k * 18, 22, 18, 0); g.fill(NAVY if (k + j) % 2 else '#FFFFFF')
    label(g, CX, 1120, 'YEAR FINISHES FIRST', I.at('before', .5), 440)


def s5(g, u, I):          # Venus spins backward compared to Earth
    space_box(g)
    earth(g, 290, 850, 150, I.t * .25)
    venus(g, 690, 850, 145, I.t, -I.t * .05)
    spin_arrow(g, 290, 850, 190, -2.3, 1.5, GREEN, 9)
    q = I.at('backward', .6)
    spin_arrow(g, 690, 850, 190, -.84, -1.5 * q - .01, RED, 9, a=max(.05, q))
    g.text(290, 1100, 'EARTH', 34, '#FFFFFF')
    g.text(690, 1100, 'VENUS', 34, VENUS)


def s6(g, u, I):          # on Venus the Sun rises in the west
    g.rrect(90, 560, 800, 620, 36); g.paint(g.vgrad(560, 1180, [(0, '#5A3A1A'), (.6, '#C8863A'), (1, '#F2C46A')]))
    g.ctx.save(); g.rrect(90, 560, 800, 620, 36); g.ctx.clip()
    p = ease(prog(I.t, I.word('rises') - .3, I.word('sets')))
    q = ease(prog(I.t, I.word('sets'), I.word('east') + .6))
    sx = lerp(200, 780, q)
    sy = lerp(1050, 760, p) if q == 0 else 760 - 140 * math.sin(q * math.pi) + 160 * q * q
    sun(g, sx, sy, 60, I.t)
    g.ctx.move_to(90, 1040); g.ctx.curve_to(300, 990, 600, 1060, 890, 1010)
    g.ctx.line_to(890, 1180); g.ctx.line_to(90, 1180); g.ctx.close_path()
    g.paint(g.vgrad(990, 1180, [(0, '#7A4A2A'), (1, '#3A2010')]))
    g.ctx.restore()
    for x, t, w in ((190, 'W', 'west'), (790, 'E', 'east')):
        with sat(g, x, 1110, out_back(I.at(w, .5))):
            g.circle(0, 0, 44); g.fill(Y if t == 'W' else '#FFFFFF')
            g.text(0, 16, t, 44, NAVY)


def s7(g, u, I):          # nearly the same size as Earth
    space_box(g)
    p = I.at('nearly', .6)
    earth(g, 300, 840, 190, I.t * .2)
    venus(g, 690, 840, 190 * .949 * max(.01, p), I.t)
    g.ctx.move_to(110, 1060); g.ctx.line_to(490, 1060); g.stroke('#FFFFFF', 4, .6)
    g.ctx.move_to(510, 1060); g.ctx.line_to(870, 1060); g.stroke('#FFFFFF', 4, .6)
    g.text(300, 1120, 'EARTH 100%', 32, '#FFFFFF')
    g.text(690, 1120, 'VENUS ~95%', 32, VENUS)


def s8(g, u, I):          # but you'd never want to live there: a warning sign
    space_box(g)
    g.ctx.save(); g.rrect(90, 560, 800, 620, 36); g.ctx.clip()
    venus(g, 330, 1000, 300, I.t)
    g.ctx.restore()
    with sat(g, 640, 820, out_back(I.at('never', .5)), rot=.06 * math.sin(I.t * 2)):
        g.rrect(-8, 60, 16, 240, 6); g.fill('#8A93A6')
        g.poly([(0, -170), (170, 120), (-170, 120)]); g.fill(Y)
        g.poly([(0, -170), (170, 120), (-170, 120)]); g.stroke(NAVY, 10)
        g.rrect(-12, -70, 24, 110, 10); g.fill(NAVY)
        g.circle(0, 80, 14); g.fill(NAVY)
    label(g, 640, 1130, 'NO VISITORS', I.at('live', .5), 300, RED, '#FFFFFF')


def s9(g, u, I):          # around 900 F: a thermometer
    g.rrect(90, 560, 800, 620, 36); g.paint(g.vgrad(560, 1180, [(0, '#6A2A10'), (1, '#2A0A05')]))
    g.glow(330, 900, 300, HOT, .45)
    venus(g, 330, 900, 190, I.t)
    p = ease(prog(I.t, I.word('around'), I.word('degrees') + .3))
    x, y0, y1 = 720, 620, 1010
    g.rrect(x - 35, y0, 70, y1 - y0 + 20, 35); g.fill('#FFFFFF')
    g.circle(x, y1 + 40, 60); g.fill('#FFFFFF')
    top = lerp(y1, y0 + 18, p)
    g.rrect(x - 19, top, 38, y1 + 30 - top, 19); g.fill(RED)
    g.circle(x, y1 + 40, 44); g.fill(RED)
    g.text(x, 1150, f'{900 * p:.0f}°F' if p < 1 else '~900°F', 46, Y)


def s10(g, u, I):         # hot enough to melt lead: a metal bar slumps into a puddle
    g.rrect(90, 560, 800, 620, 36); g.paint(g.vgrad(560, 1180, [(0, '#6A2A10'), (1, '#2A0A05')]))
    m = ease(prog(I.t, I.word('melt') - .2, I.word('lead') + .6))
    g.ellipse(CX, 1060, 300, 40); g.fill('#3A1A10')
    h = lerp(260, 30, m); w = lerp(200, 520, m)
    g.rrect(CX - w / 2, 1060 - h, w, h, lerp(14, 30, m)); g.paint(g.vgrad(1060 - h, 1060, [(0, '#D8DCE6'), (1, '#7A8294')]))
    if m < .6:
        g.text(CX, 1060 - h / 2 + 18, 'Pb', 60 * (1 - m), NAVY)
    for k in range(5):
        f = (I.t * .6 + k / 5) % 1
        g.ctx.move_to(CX - 200 + k * 100, 1000 - f * 300)
        g.ctx.curve_to(CX - 180 + k * 100, 960 - f * 300, CX - 220 + k * 100, 930 - f * 300, CX - 200 + k * 100, 900 - f * 300)
        g.stroke(HOT, 5, .5 * (1 - f))
    label(g, CX, 660, 'LEAD MELTS', I.at('lead', .5), 300, HOT, '#FFFFFF')


def s11(g, u, I):         # thick clouds trap heat: a runaway greenhouse
    g.rrect(90, 560, 800, 620, 36); g.paint(g.vgrad(560, 1180, [(0, '#3A2A10'), (1, '#8A3A10')]))
    g.ctx.save(); g.rrect(90, 560, 800, 620, 36); g.ctx.clip()
    g.rrect(90, 640, 800, 120, 0); g.fill('#E8D8A0', .75)
    for k in range(9):
        g.circle(110 + k * 100, 650 + 30 * (k % 2), 70); g.fill('#F2E6B8', .8)
    sun(g, 820, 600, 50, I.t)
    p = I.at('trap', .6)
    for k in range(5):
        x0 = 190 + k * 140
        f = (I.t * .7 + k / 5) % 1
        y = lerp(800, 1120, f) if int(I.t * .7 + k / 5) % 2 == 0 else lerp(1120, 800, f)
        g.circle(x0, y, 14); g.fill(RED, .9)
        g.glow(x0, y, 40, HOT, .4)
    g.ctx.move_to(90, 1120); g.ctx.line_to(890, 1120); g.stroke('#5A2A10', 40)
    g.ctx.restore()
    label(g, CX, 870, 'HEAT CAN\'T ESCAPE', p, 420)
    label(g, CX, 1040, 'GREENHOUSE', I.at('greenhouse', .5), 300, '#FFFFFF')


def s12(g, u, I):         # clouds of sulfuric acid
    space_box(g)
    acid_cloud(g, 330, 760, 1.4, I.t)
    acid_cloud(g, 680, 820, 1.1, I.t + 2)
    p = I.at('sulfuric', .5)
    for k in range(10):
        f = (I.t * .8 + k / 10) % 1
        x = 230 + k * 60
        g.droplet(x, lerp(880, 1080, f), 12, ACID, p * (1 - f))
    with sat(g, CX, 1120, out_back(p)):
        g.pill(0, 0, 360, 76, ACID, 'SULFURIC ACID', NAVY, 34)


def s13(g, u, I):         # question: how would you spend a day longer than a year?
    space_box(g)
    venus(g, 680, 820, 170, I.t, I.t * .02)
    mascots.draw(g, 'spark', 290, 960, 220, I.t, 'think')
    with sat(g, 680, 1080, out_back(prog(u, .3, .8))):
        g.pill(0, 0, 330, 80, Y, '243-DAY DAY?', NAVY, 36)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13])}
