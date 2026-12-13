"""Mindblown Minute #8: Sound is faster underwater. Visual zone y 520-1180, centre x 490."""
import math
import random

import mascots
from core.gfx import ease, out_back, prog, lerp, clamp, shade, mix

CX = 490
Y = '#FFD700'
BLUE = '#5CE1FF'
GREEN = '#5CFF9D'
RED = '#FF4D6D'
PINK = '#FF6B86'
SEA = '#0A7FD8'
SEA_D = '#06306E'
NAVY = '#0A1A40'
STEEL = '#B8C4D6'
SKIN = '#F2C9A0'


def sat(g, x=0, y=0, s=1.0, **kw):
    """g.at with the scale kept off zero (a zero scale makes cairo's matrix singular)."""
    return g.at(x, y, s if abs(s) > .002 else .002, **kw)


# ------------------------------------------------------------------ helpers
def panel(g, x, y, w, h, top, bot, r=36, border=None):
    g.rrect(x, y, w, h, r); g.paint(g.vgrad(y, y + h, [(0, top), (1, bot)]))
    if border:
        g.rrect(x, y, w, h, r); g.stroke(border, 6)


def water_box(g, x, y, w, h, t, r=36, surface=True):
    """A sea panel with a wavy surface line and light rays."""
    g.ctx.save(); g.rrect(x, y, w, h, r); g.ctx.clip()
    g.rrect(x, y, w, h, r); g.paint(g.vgrad(y, y + h, [(0, '#2EA8F0'), (1, SEA_D)]))
    for k in range(4):
        x0 = x + 60 + k * w / 4
        g.ctx.move_to(x0, y); g.ctx.line_to(x0 + 60, y); g.ctx.line_to(x0 - 40, y + h); g.ctx.line_to(x0 - 120, y + h)
        g.ctx.close_path(); g.fill('#FFFFFF', .05)
    if surface:
        g.ctx.move_to(x, y + 14)
        for i in range(0, int(w) + 20, 20):
            g.ctx.line_to(x + i, y + 14 + 7 * math.sin(i * .03 + t * 3))
        g.stroke('#BFF3FF', 6, .8)
    R = random.Random(4)
    for k in range(10):
        bx = x + R.uniform(20, w - 20); sp = R.uniform(.15, .3)
        f = (t * sp + R.random()) % 1
        g.circle(bx + 6 * math.sin(t * 2 + k), lerp(y + h, y + 20, f), 4 + 4 * R.random()); g.stroke('#DFF8FF', 3, .7 * (1 - f))
    g.ctx.restore()


def rings(g, x, y, t, rate, maxr, col, n=4, w=8, a=1.0, sx=1.0, start=0.0, clip=None):
    """Expanding sound rings; rate = rings per second spreading speed. clip = (x, y, w, h) box."""
    if clip:
        g.ctx.save(); g.rrect(*clip, 36); g.ctx.clip()
    _rings(g, x, y, t, rate, maxr, col, n, w, a, sx, start)
    if clip:
        g.ctx.restore()


def _rings(g, x, y, t, rate, maxr, col, n, w, a, sx, start):
    for k in range(n):
        f = ((t - start) * rate + k / n) % 1
        if t < start:
            continue
        with sat(g, x, y, 1, sx=sx, sy=1):
            g.circle(0, 0, 10 + maxr * f); g.stroke(col, w, a * (1 - f))


def speaker(g, x, y, s):
    with sat(g, x, y, s):
        g.rrect(-50, -40, 50, 80, 10); g.fill('#3A4A7A')
        g.poly([(0, -40), (60, -90), (60, 90), (0, 40)]); g.fill('#5A6AA0')
        g.circle(-24, 0, 12); g.fill(Y)


def whale(g, x, y, s, t, d=1):
    with sat(g, x, y, 1, sx=s * d, sy=s):
        tail = math.sin(t * 2) * .2
        g.smooth([(-200, -10), (-120, -70), (40, -80), (170, -40), (210, 10), (160, 50), (0, 60), (-150, 30)], close=True)
        g.paint(g.vgrad(-80, 60, [(0, '#4D7FC4'), (1, '#2B4F8A')]))
        g.smooth([(-150, 20), (-60, 50), (60, 58), (160, 44), (120, 30), (0, 30), (-110, 12)], close=True)
        g.fill('#BFD8F2')
        with sat(g, -200, -10, 1, rot=tail):
            g.poly([(0, 0), (-60, -60), (-30, 0), (-60, 50)]); g.fill('#2B4F8A')
        g.ellipse(40, 30, 40, 14); g.fill('#2B4F8A')
        g.circle(140, -10, 8); g.fill('#0A1A40')
        g.circle(143, -13, 3); g.fill('#FFFFFF')


def gauge(g, x, y, r, p, label, value, col):
    """A speedometer card: needle sweeps with p."""
    g.card(x - r - 30, y - r - 30, 2 * r + 60, 2 * r + 110, '#FFFFFF', 30)
    g.ctx.new_sub_path(); g.ctx.arc(x, y + 20, r, math.pi, 2 * math.pi); g.stroke('#D8E2F2', 22)
    g.ctx.new_sub_path(); g.ctx.arc(x, y + 20, r, math.pi, math.pi + math.pi * clamp(p)); g.stroke(col, 22)
    a = math.pi + math.pi * clamp(p)
    g.ctx.move_to(x, y + 20); g.ctx.line_to(x + math.cos(a) * (r - 30), y + 20 + math.sin(a) * (r - 30)); g.stroke(NAVY, 9)
    g.circle(x, y + 20, 12); g.fill(NAVY)
    g.text(x, y + 82, value, 46, NAVY)
    g.text(x, y + 120, label, 26, '#5A6A8A', which='body')


def head(g, x, y, s, under=False):
    """Side-view head silhouette (faceless), two ear marks shown from above as dots."""
    with sat(g, x, y, s):
        g.circle(0, 0, 110); g.fill('#E9B98E' if not under else '#C9A07E')
        g.ellipse(-112, 0, 22, 40); g.fill('#D9A47A')
        g.ellipse(112, 0, 22, 40); g.fill('#D9A47A')
        g.ellipse(0, -60, 100, 56); g.fill('#4A3428')
        if under:
            g.rrect(-90, -30, 180, 60, 26); g.fill('#5CE1FF', .5)
            g.rrect(-90, -30, 180, 60, 26); g.stroke('#1F2E55', 8)


def label(g, x, y, text, p, w=320, col=Y, tcol=NAVY, size=36):
    if p <= 0:
        return
    with sat(g, x, y, out_back(p)):
        g.pill(0, 0, w, 72, col, text, tcol, size)


def ball_row(g, x, y, n, gap, r, t, p, col, loose=False):
    """A row of particles; a push travels along it with progress p (0..1)."""
    R = random.Random(2)
    for k in range(n):
        f = k / (n - 1)
        push = math.exp(-((f - p) / .08) ** 2) if 0 < p < 1.05 else 0
        jx = R.uniform(-8, 8) if loose else 0
        jy = R.uniform(-30, 30) if loose else 0
        g.circle(x + k * gap + jx + push * 18, y + jy, r); g.fill(mix(col, '#FFFFFF', push * .6))
        g.circle(x + k * gap + jx + push * 18 - r * .3, y + jy - r * .3, r * .3); g.fill('#FFFFFF', .5)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: air above with slow rings, sea below with fast rings and a whale
    panel(g, 90, 560, 800, 230, '#9BDCFF', '#D9F2FF', r=36)
    water_box(g, 90, 790, 800, 390, I.t, r=36)
    g.rrect(90, 780, 800, 30, 0); g.fill('#2EA8F0')
    g.ctx.move_to(90, 795)
    for i in range(0, 801, 20):
        g.ctx.line_to(90 + i, 795 + 8 * math.sin(i * .03 + I.t * 3))
    g.stroke('#BFF3FF', 6)
    speaker(g, 200, 680, .8)
    rings(g, 260, 680, I.t, .35, 200, '#3A6AB0', n=3, w=7, sx=1.4, clip=(90, 560, 800, 225))
    rings(g, 460, 990, I.t, 1.4, 520, '#FFFFFF', n=5, w=9, sx=1.5, clip=(90, 800, 800, 380))
    whale(g, 330, 1030, .95, I.t)
    with sat(g, 740, 970, 1 + .06 * math.sin(I.t * 4)):
        g.circle(0, 0, 92); g.fill(Y)
        g.circle(0, 0, 92); g.stroke(NAVY, 8)
        g.text(0, 30, '4x', 84, NAVY)
    mascots.draw(g, 'spark', 760, 650, 170, I.t, 'wow')
    with sat(g, 760, 620, 1):
        g.rrect(-62, -24, 124, 50, 22); g.fill('#5CE1FF', .55)
        g.rrect(-62, -24, 124, 50, 22); g.stroke('#1F2E55', 7)


def s1(g, u, I):          # air: a speaker and a gauge at 1,100 ft/s
    panel(g, 90, 560, 800, 300, '#9BDCFF', '#D9F2FF', r=36)
    speaker(g, 220, 710, 1.0)
    rings(g, 290, 710, I.t, .5, 420, '#3A6AB0', n=4, w=8, sx=1.4, clip=(90, 560, 800, 300))
    g.cloud(700, 640, .7, '#FFFFFF', .9)
    p = ease(prog(I.t, I.word('about'), I.word('every')))
    gauge(g, CX, 980, 140, .22 * p, 'feet per second', f'{1100 * p:,.0f}' if p < 1 else '~1,100', '#3A6AB0')
    label(g, 800, 1140, 'AIR', I.at('air', .5), 160, '#FFFFFF')


def s2(g, u, I):          # sea: a gauge pushes to 4,900 ft/s
    water_box(g, 90, 560, 800, 300, I.t)
    whale(g, 300, 730, .7, I.t)
    rings(g, 420, 720, I.t, 1.4, 480, '#FFFFFF', n=5, w=7, sx=1.5, clip=(90, 560, 800, 300))
    p = ease(prog(I.t, I.word('almost'), I.word('second')))
    gauge(g, CX, 980, 140, .22 + .78 * p, 'feet per second', f'{lerp(1100, 4900, p):,.0f}' if p < 1 else '~4,900', SEA)
    label(g, 800, 1140, 'WATER', I.at('seawater', .5), 200, BLUE)


def s3(g, u, I):          # a mile-long ruler crossed in about one second
    water_box(g, 70, 640, 840, 260, I.t)
    p = ease(prog(I.t, I.word('mile'), I.word('second') + .3))
    g.rrect(110, 940, 760, 50, 14); g.fill('#FFFFFF')
    for k in range(11):
        x = 120 + k * 74
        g.ctx.move_to(x, 940); g.ctx.line_to(x, 960 if k % 5 else 980); g.stroke(NAVY, 4)
    g.text(130, 1030, '0', 34, '#FFFFFF', align='l')
    g.text(860, 1030, '1 MILE', 34, '#FFFFFF', align='r')
    x = lerp(140, 840, p)
    whale(g, 200, 800, .45, I.t)
    for k in range(3):
        g.ctx.new_sub_path(); g.ctx.arc(x - k * 30, 770, 90 + k * 30, -.8, .8); g.stroke('#FFFFFF', 11 - 3 * k, a=1 - k * .3)
    g.glow(x, 770, 120, '#FFFFFF', .35)
    with sat(g, 760, 1120, out_back(I.at('one', .4))):
        g.circle(0, 0, 54); g.fill(Y)
        g.circle(0, 0, 54); g.stroke(NAVY, 7)
        g.rrect(-10, -74, 20, 18, 4); g.fill(NAVY)
        g.text(0, 14, '~1 s', 30, NAVY)


def s4(g, u, I):          # isn't water heavier? a bucket of water vs a balloon of air on a scale
    with sat(g, CX, 900, 1.25, rot=-.12 * I.at('denser', .6)):
        g.rrect(-320, -10, 640, 22, 10); g.fill('#D8E2F2')
        with sat(g, -230, -10, 1):
            g.ctx.move_to(-70, -130); g.ctx.line_to(70, -130); g.ctx.line_to(55, 0); g.ctx.line_to(-55, 0); g.ctx.close_path()
            g.paint(g.vgrad(-130, 0, [(0, '#3BB4F5'), (1, SEA)]))
            g.ctx.move_to(-70, -130); g.ctx.line_to(70, -130); g.stroke('#FFFFFF', 6)
            g.text(0, -50, 'WATER', 30, '#FFFFFF')
        with sat(g, 230, -10, 1):
            g.ellipse(0, -110, 80, 95); g.fill('#FFFFFF', .85)
            g.ctx.move_to(0, -15); g.ctx.line_to(0, 0); g.stroke('#FFFFFF', 4)
            g.text(0, -100, 'AIR', 34, '#3A6AB0')
    g.poly([(CX - 60, 1070), (CX, 910), (CX + 60, 1070)]); g.fill('#8FA3C7')
    q = I.at('slow', .5)
    label(g, CX, 1140, 'SLOWER?', q, 260, '#FFFFFF')
    mascots.draw(g, 'spark', 170, 620, 130, I.t, 'think')


def s5(g, u, I):          # tug of war: density drags, stiffness pulls harder
    p = I.at('stiffness', .9)
    shift = 80 * ease(p) - 40 * I.at('denser', .5)
    g.ctx.move_to(120, 860); g.ctx.line_to(860, 860); g.stroke('#C9A06A', 16)
    g.rrect(CX - 10 + shift, 810, 20, 100, 6); g.fill(RED)
    g.ctx.move_to(CX, 740); g.ctx.line_to(CX, 980); g.stroke('#FFFFFF', 5, .6, dash=[12, 10])
    with sat(g, 270 + shift, 860, 1):
        g.rrect(-130, -110, 220, 220, 30); g.paint(g.vgrad(-110, 110, [(0, '#5A6AA0'), (1, '#2A3A6A')]))
        g.text(-20, -6, 'DENSITY', 36, '#FFFFFF')
        g.text(-20, 44, 'slows', 30, '#C9D6F2', which='body')
    with sat(g, 680 + shift, 860, 1 + .06 * p):
        g.rrect(-90, -110, 220, 220, 30); g.fill(Y)
        g.ctx.move_to(-60, -60)
        for k in range(9):
            g.ctx.line_to(-60 + k * 20, -60 if k % 2 == 0 else -20)
        g.stroke(NAVY, 7)
        g.text(20, 30, 'STIFFNESS', 30, NAVY)
        g.text(20, 76, 'speeds', 28, '#5A4A00', which='body')
    label(g, CX, 1110, 'STIFFNESS WINS', p, 380)


def s6(g, u, I):          # air is squishy: a piston squeezes loose particles easily
    panel(g, 140, 600, 700, 420, '#1A3A8A', '#0F2560', r=30, border='#4A6AD0')
    sq = .5 + .5 * math.sin(I.t * 2.4)
    sq *= I.at('squeeze', .5) if I.word('squeeze') <= I.t else .2
    wx = lerp(180, 460, sq)
    g.ctx.save(); g.rrect(140, 600, 700, 420, 30); g.ctx.clip()
    g.rrect(wx - 30, 620, 30, 380, 8); g.fill('#D8E2F2')
    g.rrect(wx - 200, 790, 170, 40, 8); g.fill('#D8E2F2')
    R = random.Random(7)
    for k in range(18):
        fx, fy = R.random(), R.random()
        x = lerp(wx + 20, 810, fx)
        y = 640 + fy * 340 + 6 * math.sin(I.t * 3 + k)
        g.circle(x, y, 16); g.fill(BLUE, .85)
    g.ctx.restore()
    label(g, CX, 1100, 'EASY TO SQUEEZE', I.at('squishy', .5), 380, '#FFFFFF')


def s7(g, u, I):          # water barely squeezes: a packed row passes the push along fast
    panel(g, 90, 600, 800, 200, '#1A3A8A', '#0F2560', r=30, border='#4A6AD0')
    panel(g, 90, 860, 800, 200, '#0F5AA8', SEA_D, r=30, border=BLUE)
    g.text(120, 650, 'AIR', 30, '#FFFFFF', align='l')
    g.text(120, 910, 'WATER', 30, BLUE, align='l')
    pa = prog(I.t, I.word('passes'), I.word('passes') + 3.0)
    pw = prog(I.t, I.word('passes'), I.word('passes') + .7)
    ball_row(g, 150, 720, 12, 64, 14, I.t, pa, '#9DB4E8', loose=True)
    ball_row(g, 160, 980, 15, 47, 22, I.t, pw, BLUE)
    with sat(g, 820, 1110, out_back(I.at('fast', .4))):
        g.pill(0, 0, 200, 70, Y, 'FAST!', NAVY, 36)


def s8(g, u, I):          # steel rail: the wave zips along, 15x+
    g.rrect(80, 860, 820, 40, 10); g.paint(g.vgrad(860, 900, [(0, '#E6EDF7'), (1, '#8C9AB2')]))
    for k in range(9):
        g.rrect(100 + k * 95, 900, 60, 130, 8); g.fill('#7A5A3A')
    g.rrect(80, 1000, 820, 40, 10); g.paint(g.vgrad(1000, 1040, [(0, '#E6EDF7'), (1, '#8C9AB2')]))
    f = (I.t * 1.2) % 1
    x = lerp(100, 880, f)
    g.glow(x, 880, 80, Y, .5)
    g.ctx.move_to(x - 120, 880); g.ctx.line_to(x, 880); g.stroke(Y, 12, .8)
    with sat(g, CX, 700, out_back(I.at('fifteen', .5))):
        g.rrect(-200, -80, 400, 160, 40); g.fill('#FFFFFF')
        g.text(0, 22, '15x+', 96, NAVY)
    label(g, CX, 1120, 'STEEL', I.at('steel', .5), 200, STEEL)


def s9(g, u, I):          # two ears: the sound hits the near ear first
    head(g, CX, 860, 1.25)
    p = prog(I.t, I.word('when'), I.word('ear') + .3)
    src = 130
    g.circle(src, 860, 26); g.fill(Y)
    for k in range(3):
        r = 80 + 260 * ((p + k * .2) % 1)
        g.ctx.new_sub_path(); g.ctx.arc(src, 860, r, -.7, .7); g.stroke(Y, 7, .8 * (1 - ((p + k * .2) % 1)))
    l1 = I.at('hits', .4)
    l2 = I.at('each', .4)
    with sat(g, CX - 140, 860, out_back(l1)):
        g.circle(0, 0, 28); g.fill(GREEN)
        g.text(0, 12, '1', 32, NAVY)
    with sat(g, CX + 140, 860, out_back(l2)):
        g.circle(0, 0, 28); g.fill(PINK)
        g.text(0, 12, '2', 32, NAVY)
    label(g, CX, 1120, 'TIMING GAP', I.at('ear', .5), 300)


def s10(g, u, I):         # underwater, both ears at once
    water_box(g, 90, 580, 800, 600, I.t)
    head(g, CX, 860, 1.1, under=True)
    p = I.at('both', .5)
    for k in range(3):
        f = (I.t * .9 + k / 3) % 1
        g.circle(CX, 860, 140 + 280 * f); g.stroke('#FFFFFF', 7, .6 * (1 - f))
    for x in (CX - 122, CX + 122):
        with sat(g, x, 860, out_back(p)):
            g.circle(0, 0, 26); g.fill(GREEN)
            g.check(0, 0, .5, NAVY)
    label(g, CX, 1120, 'SAME TIME', I.at('once', .5), 280)


def s11(g, u, I):         # sounds seem to come from everywhere
    water_box(g, 90, 580, 800, 600, I.t)
    head(g, CX, 880, .9, under=True)
    p = I.at('everywhere', .8)
    for k in range(8):
        a = k * math.tau / 8 + I.t * .3
        r = 270 - 20 * math.sin(I.t * 3 + k)
        g.qmark(CX + math.cos(a) * r, 880 + math.sin(a) * r * .9 + 20, 64, Y, a=.6 + .4 * p)


def s12(g, u, I):         # the deep sound channel carries sound thousands of miles
    water_box(g, 70, 580, 840, 600, I.t)
    g.rrect(70, 820, 840, 120, 0); g.fill('#FFFFFF', .08)
    g.text(890, 810, 'SOUND CHANNEL', 26, '#BFF3FF', align='r')
    p = ease(prog(u, .2, I.word('miles') - I.t + u + .3))
    g.ctx.move_to(110, 880)
    n = int(60 * p) + 1
    for k in range(n):
        x = 110 + k * 13
        g.ctx.line_to(x, 880 + 50 * math.sin(k * .35))
    g.stroke(Y, 7)
    whale(g, 200, 1080, .42, I.t)
    whale(g, 800, 700, .32, I.t + 1, -1)
    with sat(g, 640, 1100, out_back(I.at('thousands', .5))):
        g.pill(0, 0, 360, 76, Y, '1,000s OF MILES', NAVY, 34)


def s13(g, u, I):         # question: ever tried to talk underwater?
    water_box(g, 90, 580, 800, 600, I.t)
    mascots.draw(g, 'spark', 330, 900, 230, I.t, 'think')
    with sat(g, 330, 840, 1):
        g.rrect(-80, -30, 160, 64, 26); g.fill('#5CE1FF', .5)
        g.rrect(-80, -30, 160, 64, 26); g.stroke('#1F2E55', 8)
    for k in range(5):
        f = (I.t * .4 + k / 5) % 1
        g.circle(420 + 20 * math.sin(I.t * 2 + k), lerp(900, 600, f), 10 + 6 * k % 3); g.stroke('#FFFFFF', 4, 1 - f)
    with sat(g, 690, 780, out_back(prog(u, .3, .8))):
        g.rrect(-140, -90, 280, 180, 40); g.fill('#FFFFFF')
        g.poly([(-110, 60), (-170, 120), (-60, 80)]); g.fill('#FFFFFF')
        g.text(0, 22, 'blub?', 64, NAVY)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13])}
