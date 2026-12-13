"""Strange But True #7: Tunguska, 1908. Visual zone y 520-1180, centre x 490.
Estimates (energy, size) are labelled as estimates; the comet-or-asteroid question stays open."""
import math
import random

import mascots
from core.gfx import ease, out_back, prog, lerp, clamp, shade

CX = 490
GREEN = '#39FF88'
FIRE = '#FF9A3D'
PINE = ['#1E4A3A', '#2A5A44', '#163A2E']


# ------------------------------------------------------------------ helpers
def S(v):
    """Keep a scale above zero: cairo cannot draw through a zero-scale matrix."""
    return max(.001, v)


def pine(g, x, y, h, fall=0.0, col=PINE[0], a=1.0):
    """Conifer pivoting at its base; fall in radians (positive = falls to the right)."""
    with g.at(x, y, 1, rot=fall, alpha=a):
        g.rrect(-5, -h * .25, 10, h * .25, 3); g.fill('#3A2418')
        for k in range(3):
            w = h * (.32 - k * .08)
            g.poly([(-w, -h * .2 - k * h * .22), (0, -h * .55 - k * h * .22), (w, -h * .2 - k * h * .22)]); g.fill(col)


def forest(g, y, t, cx=CX, flat=0.0, n=16, x0=60, x1=920, h=110, blast_x=None):
    """A row of pines; flat 0..1 knocks them over, away from blast_x."""
    bx = cx if blast_x is None else blast_x
    R = random.Random(11)
    for k in range(n):
        x = lerp(x0, x1, k / (n - 1)) + R.uniform(-14, 14)
        d = x - bx
        near = clamp(1 - abs(d) / 520)
        ang = (1.35 if d >= 0 else -1.35) * clamp(flat * (near + .25))
        if abs(d) < 40:
            ang *= .2
        pine(g, x, y + R.uniform(-6, 6), h * R.uniform(.8, 1.2), ang, PINE[k % 3])


def fireball(g, x, y, r, t, a=1.0, trail=(0, 0)):
    tx, ty = trail
    if tx or ty:
        for k in range(14):
            f = k / 14
            g.glow(x - tx * f, y - ty * f, r * (1.2 - f * .7), FIRE, .35 * a * (1 - f))
    g.glow(x, y, r * 2.8, '#FFB347', .5 * a)
    g.circle(x, y, r); g.fill('#FFF2C0', a)


def ground(g, y=1060, col='#2A1E3A'):
    g.rrect(40, y, 900, 1180 - y, 24); g.paint(g.vgrad(y, 1180, [(0, shade(col, .1)), (1, shade(col, -.3))]))


def rock(g, x, y, r, rot=0.0, a=1.0):
    with g.at(x, y, 1, rot=rot, alpha=a):
        g.smooth([(-r, -r * .2), (-r * .6, -r * .9), (r * .2, -r), (r, -r * .4), (r * .8, r * .6), (-r * .1, r), (-r * .8, r * .6)], close=True)
        g.paint(g.rgrad(-r * .3, -r * .4, r * 1.6, [(0, '#9A8A9A'), (1, '#3A2E40')]))
        for k, (cx, cy, cr) in enumerate(((-r * .3, -r * .2, r * .2), (r * .35, r * .25, r * .15), (r * .1, -r * .55, r * .1))):
            g.circle(cx, cy, cr); g.fill('#2A2030', .6)


# ------------------------------------------------------------------ shots
def s0(g, u, I):     # poster: fireball over the taiga, trees flattened below, Hoot
    g.moon(180, 590, 34)
    ground(g, 1040)
    p = I.at('blast', .6, line=0)
    f = I.at('flattened', 1.0, line=0)
    bx, by = 470, 760
    g.glow(lerp(560, bx, p), lerp(640, by, p), 260, '#FF9A3D', .35)
    fireball(g, lerp(560, bx, p), lerp(640, by, p), 62, I.t, trail=(260, -200))
    if p > 0:
        g.glow(bx, by, 420 * p, '#FFD27A', .35 * p * (1 - .5 * f))
    forest(g, 1060, I.t, flat=.35 + .65 * f, blast_x=bx)
    forest(g, 1130, I.t, flat=.35 + .65 * f, n=12, x0=90, x1=880, h=90, blast_x=bx)
    mascots.draw(g, 'hoot', 820, 800, 170, I.t, 'wow' if p > .5 and I.line == 0 else 'idle', look=(-1, .2))


def s1(g, u, I):     # June 30 morning, a remote Siberian river
    g.rrect(40, 560, 900, 620, 30); g.paint(g.vgrad(560, 1180, [(0, '#6A4AA8'), (.5, '#C87A8A'), (1, '#2A3A3A')]))
    g.sun(760, 860, 50, I.t)
    g.rrect(40, 900, 900, 280, 24); g.fill('#1E3A2E')
    g.ctx.move_to(40, 1150); g.ctx.curve_to(300, 1000, 500, 1120, 940, 960); g.stroke('#6A9AD8', 26)
    forest(g, 930, I.t, n=18, h=80)
    with g.at(250, 720, S(out_back(I.at('june', .5)))):
        g.card(-120, -110, 240, 230, '#F3ECFF', 24)
        g.rrect(-120, -110, 240, 60, 24); g.fill('#FF7A3A')
        g.text(0, -66, 'JUNE', 40, '#FFFFFF')
        g.text(0, 40, '30', 90, '#2A1352')
        g.text(0, 95, '1908', 34, '#6A5A8A')
    with g.at(650, 1130, S(out_back(I.at('siberian', .5)))):
        g.pill(0, 0, 260, 60, '#2A1352', 'SIBERIA', GREEN, 32)


def s2(g, u, I):     # a fireball streaks across the sky; witnesses' huts
    ground(g, 1060)
    for x in (200, 330):
        g.poly([(x - 60, 1060), (x - 60, 990), (x, 950), (x + 60, 990), (x + 60, 1060)]); g.fill('#5A3A2A')
        g.rrect(x - 14, 1010, 28, 50, 4); g.fill('#FFD27A', .8)
    forest(g, 1060, I.t, n=7, x0=480, x1=900, h=90)
    p = ease(prog(I.t, I.word('fireball'), I.word('sky') + .6))
    fireball(g, lerp(880, 300, p), lerp(580, 820, p), 36, I.t, trail=(-260, -100))


def s3(g, u, I):     # miles above the forest, it blew apart
    ground(g, 1080)
    forest(g, 1090, I.t, n=14, h=80)
    q = I.at('blew', .9)
    if q < .05:
        fireball(g, CX, 720, 34, I.t, trail=(-160, -120))
    else:
        g.glow(CX, 720, 500 * q, '#FFF2C0', .55 * (1.1 - q))
        for k in range(3):
            g.circle(CX, 720, 120 * q + k * 90 * q); g.stroke('#FFD27A', 8, a=.6 * (1 - q) + .1)
    g.ctx.move_to(170, 1080); g.ctx.line_to(170, 720); g.stroke(GREEN, 6, dash=[14, 10])
    with g.at(200, 640, S(out_back(I.at('miles', .5)))):
        g.pill(0, 0, 290, 64, '#2A1352', '6 TO 9 MILES UP', GREEN, 30)


def s4(g, u, I):     # 10 to 30 megatons (NASA estimate)
    for k in range(4):
        r = ((I.t * 120 + k * 110) % 440)
        g.circle(CX, 860, r); g.stroke('#FFB347', 10, a=.5 * (1 - r / 440))
    g.glow(CX, 860, 300, '#FF9A3D', .25)
    p = ease(prog(u, .3, 2.4))
    lo = lerp(0, 10, p); hi = lerp(0, 30, p)
    g.text(CX, 880, f'{lo:.0f} to {hi:.0f}', 130, '#FFF2C0', outline='#14062A', ow=12)
    g.text(CX, 960, 'megatons', 54, '#FFFFFF', which='body')
    with g.at(CX, 1110, S(out_back(I.at('estimates', .5)))):
        g.pill(0, 0, 300, 64, '#2A1352', 'NASA ESTIMATE', GREEN, 32)


def s5(g, u, I):     # about 830 square miles
    g.card(100, 560, 780, 600, '#1E2A2A', 40, border='#3A6A5A')
    R = random.Random(3)
    for k in range(70):
        x, y = R.uniform(140, 840), R.uniform(600, 1120)
        pine(g, x, y, 34, 0, PINE[k % 3])
    p = ease(prog(I.t, I.word('trees'), I.word('miles') + .4))
    with g.at(CX, 860, S(p)):
        g.smooth([(0, -40), (160, -190), (300, -120), (260, 40), (100, 60), (0, 30), (-100, 60), (-260, 40), (-300, -120), (-160, -190)], close=True)
        g.fill('#5A3A2A', .85)
        g.smooth([(0, -40), (160, -190), (300, -120), (260, 40), (100, 60), (0, 30), (-100, 60), (-260, 40), (-300, -120), (-160, -190)], close=True)
        g.stroke(FIRE, 6)
    with g.at(CX, 1080):
        g.rrect(-250, -50, 500, 90, 45); g.fill('#14062A', .9)
        g.counter(0, 22, 0, 830, p, '{:.0f} sq mi', 56, GREEN)


def s6(g, u, I):     # from above: fallen trees point away from the centre, a butterfly shape
    g.card(100, 560, 780, 600, '#1E2A2A', 40, border='#3A6A5A')
    cx, cy = CX, 860
    p = I.at('butterfly', 1.0)
    for k in range(64):
        a = k * math.tau / 64
        wing = .3 + .9 * abs(math.cos(a)) ** 1.5 - .1 * math.sin(a)
        for j in range(3):
            r0 = 60 + j * 70
            if r0 > 230 * wing:
                continue
            x, y = cx + math.cos(a) * r0, cy + math.sin(a) * r0 * .8
            g.ctx.move_to(x, y); g.ctx.line_to(x + math.cos(a) * 34, y + math.sin(a) * 28); g.stroke(PINE[j], 7)
    g.circle(cx, cy, 14); g.fill(FIRE)
    if p > 0:
        pts = []
        for k in range(48):
            a = k * math.tau / 48
            wing = .3 + .9 * abs(math.cos(a)) ** 1.5 - .1 * math.sin(a)
            pts.append((cx + math.cos(a) * 270 * wing, cy + math.sin(a) * 216 * wing))
        g.smooth(pts, close=True); g.stroke(GREEN, 6, a=p, dash=[16, 12])


def s7(g, u, I):     # almost 40 miles away, a man thrown off his porch
    ground(g, 1060)
    with g.at(640, 1060):
        g.rrect(-160, -200, 320, 200, 6); g.fill('#6A4A3A')
        g.poly([(-190, -200), (0, -300), (190, -200)]); g.fill('#4A2E22')
        g.rrect(-220, -20, 120, 20, 4); g.fill('#8A6A4A')
        g.rrect(-40, -130, 70, 60, 6); g.fill('#FFD27A', .8)
    q = I.at('thrown', 1.0)
    with g.at(lerp(440, 270, q), lerp(1040, 1070, q) - 120 * math.sin(math.pi * q), .26, rot=-.6 * q):
        g.person(0, 0, 600, '#4A6A9A', t=I.t)
    for k in range(5):
        g.ctx.move_to(40, 760 + k * 40); g.ctx.line_to(lerp(40, 900, I.at('away', .8)), 760 + k * 40); g.stroke('#FFD27A', 5, a=.4)
    with g.at(300, 640, S(out_back(I.at('forty', .5)))):
        g.pill(0, 0, 280, 70, '#2A1352', '~40 MILES', GREEN, 36)


def s8(g, u, I):     # instruments as far as England recorded the shock
    g.card(100, 560, 780, 320, '#1A2458', 30, border='#4A5AB0')
    g.text(220, 630, 'England', 30, '#FFFFFF', which='body')
    g.text(760, 630, 'Siberia', 30, '#FFFFFF', which='body')
    g.circle(220, 700, 12); g.fill(GREEN); g.circle(760, 700, 12); g.fill(FIRE)
    p = I.at('england', 1.0)
    g.ctx.move_to(760, 700); g.ctx.curve_to(600, 600, 380, 600, lerp(760, 220, p), 700); g.stroke(FIRE, 6, dash=[14, 10])
    with g.at(CX, 1040):
        g.rrect(-330, -110, 660, 220, 24); g.fill('#EDE6D6')
        q = ease(prog(u, .2, 3.0))
        g.ctx.move_to(-300, 0)
        for k in range(60):
            x = -300 + k * 10 * max(.05, q)
            spike = 70 * math.exp(-((k - 35) / 4) ** 2) * math.sin(k * 2.3)
            g.ctx.line_to(x, spike + 3 * math.sin(k))
        g.stroke('#2A1352', 4)


def s9(g, u, I):     # so remote: few people hurt; reindeer herds lost
    g.rrect(40, 600, 900, 580, 30); g.paint(g.vgrad(600, 1180, [(0, '#3A3A6A'), (1, '#1E2A2A')]))
    forest(g, 760, I.t, n=22, h=60)
    forest(g, 840, I.t, n=20, h=70, x0=80, x1=900)
    g.poly([(430, 1000), (430, 960), (470, 935), (510, 960), (510, 1000)]); g.fill('#5A3A2A')
    q = I.at('reindeer', .8)
    for k in range(4):
        x, y = 640 + k * 70, 1080 - (k % 2) * 20
        with g.at(x, y, 1, alpha=.85 - .55 * q):
            g.ellipse(0, -40, 38, 20); g.fill('#8A6A5A')
            for dx in (-24, -12, 14, 26):
                g.rrect(dx - 3, -26, 6, 30, 3); g.fill('#6A4A3A')
            g.circle(40, -62, 12); g.fill('#8A6A5A')
            g.ctx.move_to(40, -72); g.ctx.line_to(30, -100); g.ctx.move_to(44, -72); g.ctx.line_to(58, -100); g.stroke('#C8A87A', 4)
    with g.at(CX, 660, S(out_back(I.at('remote', .5)))):
        g.pill(0, 0, 300, 70, '#2A1352', 'VERY REMOTE', GREEN, 36)


def s10(g, u, I):    # 1927: the first expedition walks in among fallen trees
    ground(g, 1000, '#2A2A2A')
    R = random.Random(5)
    for k in range(9):
        x = 100 + k * 100
        pine(g, x, 1000 + R.uniform(0, 140), 120, 1.45 if k % 2 else -1.4, PINE[k % 3])
    p = prog(u, .2, 3.0)
    with g.at(lerp(140, 520, p), 1110, .3):
        g.person(0, 0, 600, '#7A6A3A', t=I.t)
        g.rrect(-130, -480, 70, 160, 20); g.fill('#5A4A2A')
    with g.at(CX, 680, S(out_back(I.at('nineteen', .5)))):
        g.pill(0, 0, 260, 90, GREEN, '1927', '#14062A', 54)


def s11(g, u, I):    # no crater
    ground(g, 900, '#2A2A2A')
    R = random.Random(8)
    for k in range(10):
        a = k * math.tau / 10
        pine(g, CX + math.cos(a) * 330, 1040 + math.sin(a) * 100, 90, a - math.pi / 2 + 1.57 * (1 if math.cos(a) > 0 else -1) * 0 + (1.4 if math.cos(a) > 0 else -1.4), PINE[k % 3])
    p = I.at('crater', .6)
    g.ellipse(CX, 1040, 200, 70); g.stroke(GREEN, 6, a=.4 + .6 * p, dash=[16, 12])
    with g.at(CX, 1040, S(out_back(p))):
        g.cross(0, 0, 1.6, '#FF3B5C')
    with g.at(CX, 700, S(out_back(p))):
        g.pill(0, 0, 300, 84, '#2A1352', 'NO CRATER', GREEN, 44)


def s12(g, u, I):    # a space rock burst in the air
    ground(g, 1080)
    forest(g, 1090, I.t, n=14, h=80, flat=I.at('burst', 1.2), blast_x=CX)
    p = I.at('burst', 1.0)
    if p < .05:
        q = prog(u, 0, 2)
        x, y = lerp(820, CX, q), lerp(580, 780, q)
        for k in range(10):
            g.glow(x + k * 30, y - k * 12, 70 - k * 5, FIRE, .3 * (1 - k / 10))
        rock(g, x, y, 100, I.t * .5)
    else:
        g.glow(CX, 780, 340 * p, '#FFD27A', .45 * (1 - p) + .1)
        for k in range(9):
            a = k * math.tau / 9
            rock(g, CX + math.cos(a) * 280 * p, 780 + math.sin(a) * 180 * p, 40 * (1 - .4 * p), a + I.t, a=max(0, 1 - .8 * p))
    with g.at(CX, 1150, S(out_back(I.at('space', .5)))):
        g.pill(0, 0, 300, 70, '#2A1352', 'AIRBURST', GREEN, 38)


def s13(g, u, I):    # perhaps 160 to 260 feet wide (estimate)
    ground(g, 1100)
    rock(g, 360, 860, 160, .2)
    g.ctx.move_to(200, 1060); g.ctx.line_to(520, 1060); g.stroke(GREEN, 6)
    for x in (200, 520):
        g.ctx.move_to(x, 1040); g.ctx.line_to(x, 1080); g.stroke(GREEN, 6)
    for k in range(4):
        g.rrect(650 + k * 50, 1100 - (120 + k * 30), 40, 120 + k * 30, 4); g.fill('#5A4A7A')
    with g.at(700, 700, S(out_back(I.at('one', .5)))):
        g.rrect(-190, -70, 380, 140, 30); g.fill('#1E0B3F', .9)
        g.text(0, -6, '160 to 260 ft', 50, GREEN)
        g.text(0, 46, 'estimate', 30, '#FFFFFF', which='body')


def s14(g, u, I):    # some argue it was a comet
    p = I.at('comet', .8)
    with g.at(lerp(820, 600, p), 820, 1):
        for k in range(12):
            g.glow(k * 34, -k * 16, 90 - k * 5, '#9BE1FF', .3 * (1 - k / 12))
        g.circle(0, 0, 46); g.fill('#DFF3FF')
    rock(g, 270, 840, 90, I.t * .3, a=1 - .5 * p)
    g.text(270, 1000, 'asteroid?', 40, '#FFFFFF', which='body', a=1 - .5 * p)
    g.text(640, 1000, 'comet?', 40, '#FFFFFF', which='body', a=p)


def s15(g, u, I):    # question: back to the poster
    s0(g, u + 4, I)
    with g.at(CX, 640, S(out_back(prog(u, .3, .8)))):
        g.pill(0, 0, 520, 90, '#2A1352', 'COMET OR ASTEROID?', GREEN, 42)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15])}
