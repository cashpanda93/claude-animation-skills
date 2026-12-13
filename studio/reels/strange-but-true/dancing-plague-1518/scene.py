"""Strange But True #3: the dancing plague of 1518, Strasbourg. Visual zone y 520-1180, centre x 490.
People are stylised silhouettes in tunics and dresses. Deaths are told with a candle, never shown."""
import math
import random

import mascots
from core.gfx import ease, out_back, prog, lerp, clamp, shade

CX = 490
GREEN = '#39FF88'
WALL = ['#6A4A7A', '#7A5A8A', '#5A3E6E']
BEAM = '#2A1838'
CLOTH = ['#B45A8A', '#5A8AC8', '#C8A04A', '#8A5AC8', '#4AB48A', '#C86A4A']
SKIN = '#E9C8A8'


# ------------------------------------------------------------------ helpers
def limb(g, x0, y0, ang, ln, w, col):
    x1, y1 = x0 + math.cos(ang) * ln, y0 + math.sin(ang) * ln
    g.ctx.move_to(x0, y0); g.ctx.line_to(x1, y1); g.stroke(col, w)
    return x1, y1


def dancer(g, x, y, h, col, t, ph=0.0, dress=False, a=1.0, energy=1.0, still=False):
    """Rounded silhouette dancer, (x, y) = feet. Arms raised and swinging."""
    s = h / 300
    e = 0 if still else energy
    sw = math.sin(t * 6 + ph) * e
    bob = -abs(math.sin(t * 6 + ph)) * 10 * e
    with g.at(x, y + bob * s, s, alpha=a):
        g.shadow(0, -bob, 60, 10, .25)
        dark = shade(col, -.35)
        # legs
        limb(g, -12, -110, math.pi / 2 + .35 * sw, 110, 22, dark)
        limb(g, 12, -110, math.pi / 2 - .35 * sw, 110, 22, dark)
        # body
        if dress:
            g.poly([(-26, -200), (26, -200), (62, -80), (-62, -80)])
        else:
            g.rrect(-34, -210, 68, 110, 26)
        g.paint(g.lgrad(-60, 0, 60, 0, [(0, shade(col, .15)), (1, shade(col, -.2))]))
        g.rrect(-34, -110, 68, 14, 6); g.fill(dark)
        # arms up and swinging
        for side in (-1, 1):
            ang = -math.pi / 2 + side * (.6 + .45 * math.sin(t * 6 + ph + side)) * (1 if e else .2) + (0 if e else side * .9)
            ex, ey = limb(g, side * 30, -196, ang, 62, 18, shade(col, -.05))
            limb(g, ex, ey, ang - side * .5, 52, 16, shade(col, -.05))
        g.circle(0, -238, 30); g.fill(SKIN)
        if dress:
            g.ctx.arc(0, -244, 33, math.pi, 2 * math.pi)
            g.ctx.close_path(); g.fill('#F2E9FF')
        else:
            g.ctx.arc(0, -248, 31, math.pi * 1.05, math.pi * 1.95); g.ctx.close_path(); g.fill('#3B2A20')


def house(g, x, y, w, h, col, t=0.0, lit=True, a=1.0):
    """Timber-framed house, (x, y) = bottom centre."""
    with g.at(0, 0, 1, alpha=a):
        g.rrect(x - w / 2, y - h, w, h, 6); g.fill(col)
        g.poly([(x - w / 2 - 14, y - h), (x, y - h - w * .7), (x + w / 2 + 14, y - h)]); g.fill(shade(col, -.35))
        for k in range(3):
            yy = y - h + k * h / 3
            g.ctx.move_to(x - w / 2, yy); g.ctx.line_to(x + w / 2, yy)
        g.ctx.move_to(x - w / 2, y - h); g.ctx.line_to(x, y - h * .66); g.ctx.line_to(x + w / 2, y - h)
        g.ctx.move_to(x - w / 2, y); g.ctx.line_to(x - w / 2, y - h); g.ctx.move_to(x + w / 2, y); g.ctx.line_to(x + w / 2, y - h)
        g.stroke(BEAM, 8)
        if lit:
            on = .6 + .4 * math.sin(t * 1.2 + x * .02)
            g.rrect(x - w * .22, y - h * .5, w * .16, h * .16, 4); g.fill('#FFD27A', on)
            g.rrect(x + w * .06, y - h * .5, w * .16, h * .16, 4); g.fill('#FFD27A', on * .8)


def street(g, t, y=1060, n=6, lit=True):
    R = random.Random(7)
    g.poly([(300, 560), (330, 420), (360, 560)]); g.fill('#2E1A4A')     # cathedral spire behind
    g.rrect(270, 560, 120, 200, 6); g.fill('#2E1A4A')
    for i in range(n):
        x = 100 + i * (780 / (n - 1))
        house(g, x, y, R.uniform(120, 150), R.uniform(200, 280), WALL[i % 3], t, lit)
    g.rrect(40, y, 900, 140, 20); g.paint(g.vgrad(y, y + 140, [(0, '#3A2A4A'), (1, '#1E1230')]))
    for k in range(18):
        g.ellipse(70 + (k * 53) % 860, y + 30 + (k % 3) * 34, 22, 9); g.fill('#4A3A5A', .8)


def lantern(g, x, y, t, a=1.0):
    g.glow(x, y, 120, '#FFB347', .35 * a)
    g.rrect(x - 16, y - 24, 32, 48, 8); g.fill('#FFD27A', a)
    g.ctx.move_to(x, y - 24); g.ctx.line_to(x, y - 60); g.stroke('#2A1838', 5, a=a)


def note(g, x, y, s, col=GREEN, a=1.0):
    with g.at(x, y, s, alpha=a):
        g.ellipse(0, 0, 18, 13); g.fill(col)
        g.ctx.move_to(16, 0); g.ctx.line_to(16, -60); g.ctx.line_to(40, -48); g.stroke(col, 7)


# ------------------------------------------------------------------ shots
def s0(g, u, I):     # poster: night street, a ring of dancers, Hoot
    g.moon(780, 600, 40)
    street(g, I.t)
    lantern(g, 160, 860, I.t)
    p = I.at('hundreds', 1.0, line=0)
    for k in range(7):
        x = 150 + k * 95
        a = 1 if k in (2, 3, 4) else clamp(p * 3 - abs(k - 3) * .4)
        dancer(g, x, 1150 - (k % 2) * 30, 290 if k % 2 else 330, CLOTH[k % 6], I.t, ph=k * 1.3, dress=k % 2 == 0, a=a)
    mascots.draw(g, 'hoot', 830, 870, 170, I.t, 'wow' if p > .5 and I.line == 0 else 'idle', look=(-1, .4))


def s1(g, u, I):     # Strasbourg, July 1518: map card with the cathedral
    g.card(120, 560, 740, 600, '#1E0B3F', 40, border='#6A3BC2')
    g.ctx.move_to(560, 580); g.ctx.curve_to(520, 760, 640, 900, 580, 1140); g.stroke('#3A6AB0', 26)
    g.text(640, 620, 'Rhine', 30, '#8FB6FF', which='body')
    p = I.at('strasbourg', .6)
    with g.at(380, 900, out_back(I.at('began', .5))):
        g.glow(0, -40, 200 * p + 1, '#FFD27A', .3 * p)
        g.rrect(-70, -40, 140, 140, 8); g.fill('#B9A5E8')
        g.poly([(-30, -40), (0, -240), (30, -40)]); g.fill('#B9A5E8')
        g.circle(0, 20, 30); g.fill('#3B1470'); g.circle(0, 20, 22); g.fill('#FFD27A', .8)
    with g.at(380, 1080, out_back(p)):
        g.pill(0, 0, 360, 80, '#2A1352', 'STRASBOURG', GREEN, 42)
    with g.at(690, 820, out_back(I.at('july', .5))):
        g.card(-120, -100, 240, 220, '#F3ECFF', 24)
        g.rrect(-120, -100, 240, 60, 24); g.fill('#FF3B5C')
        g.text(0, -55, 'JULY', 40, '#FFFFFF')
        g.text(0, 70, '1518', 64, '#2A1352')


def s2(g, u, I):     # one woman steps into the street and starts to dance
    street(g, I.t, y=1080, n=5)
    g.glow(CX, 900, 340, '#FFF2C0', .3)
    p = I.at('dance', .6)
    dancer(g, CX, 1150, 360, '#C84A7A', I.t, dress=True, energy=p, still=p < .05)


def s3(g, u, I):     # day after day: sun and moon circle, day counter
    g.card(140, 560, 700, 620, '#1E0B3F', 40, border='#6A3BC2')
    ang = u * 2.2
    for k, (col, off) in enumerate((('#FFD24A', 0), ('#F4F1DE', math.pi))):
        x, y = CX + math.cos(ang + off) * 230, 820 + math.sin(ang + off) * 150
        if k == 0:
            g.sun(x, y, 40, I.t)
        else:
            g.moon(x, y, 36)
    dancer(g, CX, 1080, 230, '#C84A7A', I.t, dress=True)
    d = 1 + min(5, int(prog(u, .2, 2.4) * 6))
    with g.at(CX, 640):
        g.pill(0, 0, 280, 80, '#2A1352', f'DAY {d}', GREEN, 44)


def s4(g, u, I):     # 30+ join: grid of dancers filling in
    p = ease(prog(I.t, I.word('more'), I.word('joined') + .5))
    n = int(lerp(4, 30, p))
    for k in range(30):
        r, c = divmod(k, 6)
        if k < max(1, n):
            dancer(g, 150 + c * 140, 860 + r * 75, 110, CLOTH[k % 6], I.t, ph=k, dress=k % 2 == 0, energy=.6)
    with g.at(CX, 1120):
        g.rrect(-170, -60, 340, 110, 55); g.fill('#1E0B3F', .9)
        g.counter(0, 30, 4, 30, p, '{:.0f}+', 90, GREEN)


def s5(g, u, I):     # a chronicle: about 400 within a month
    with g.at(CX, 860, 1, rot=-.03):
        g.card(-360, -250, 720, 500, '#E9DCC0', 24)
        g.ctx.move_to(0, -240); g.ctx.line_to(0, 240); g.stroke('#B8A47E', 6)
        for k in range(7):
            g.ctx.move_to(-320, -170 + k * 48); g.ctx.line_to(-50 - (k % 3) * 40, -170 + k * 48)
            g.stroke('#8A7A5A', 6, a=.5)
        p = ease(prog(I.t, I.word('says'), I.word('month')))
        g.counter(180, 30, 30, 400, p, '~{:.0f}', 100, '#7A1E3A')
        g.text(180, 100, 'people', 40, '#5A4A3A', which='body')
        R = random.Random(3)
        for k in range(int(60 * p)):
            g.circle(R.uniform(60, 320), R.uniform(140, 220), 7); g.fill('#7A1E3A', .6)
    with g.at(CX, 610, out_back(I.at('chronicle', .5))):
        g.pill(0, 0, 360, 70, '#2A1352', 'ONE CHRONICLE', GREEN, 36)


def s6(g, u, I):     # council decides: more dancing
    g.rrect(100, 920, 780, 60, 20); g.fill('#5A3A2A')
    for k, x in enumerate((250, 490, 730)):
        with g.at(x, 920):
            g.poly([(-80, 0), (-60, -200), (60, -200), (80, 0)]); g.fill(['#3A2A6A', '#6A1E3A', '#2A4A6A'][k])
            g.circle(0, -240, 44); g.fill(SKIN)
            g.rrect(-50, -300, 100, 40, 14); g.fill('#1A1028')
    with g.at(CX, 1060, out_back(I.at('cure', .5))):
        g.rrect(-200, -60, 400, 120, 20); g.fill('#E9DCC0')
        g.text(0, 18, 'DECREE', 48, '#6A1E3A')
    q = I.at('more', .6)
    for k in range(5):
        ph = (I.t * .5 + k / 5) % 1
        note(g, 200 + k * 150, 760 - ph * 160, 1, GREEN, q * math.sin(ph * math.pi))


def s7(g, u, I):     # halls, a stage, paid musicians
    p = I.at('halls', .5)
    with g.at(0, 0, 1, alpha=p):
        house(g, 230, 860, 300, 220, WALL[1], I.t)
    q = I.at('stage', .5)
    with g.at(CX, 1080, out_back(q)):
        g.rrect(-360, -40, 720, 80, 10); g.paint(g.vgrad(-40, 40, [(0, '#9A6A3A'), (1, '#5A3A1A')]))
        for k in range(5):
            g.rrect(-340 + k * 160, 40, 20, 80, 4); g.fill('#5A3A1A')
    r = I.at('musicians', .6)
    with g.at(0, 0, 1, alpha=r):
        for k, (x, inst) in enumerate(((620, 'drum'), (780, 'pipe'))):
            g.poly([(x - 50, 1040), (x - 40, 900), (x + 40, 900), (x + 50, 1040)]); g.fill(['#3A6A4A', '#6A3A6A'][k])
            g.circle(x, 870, 34); g.fill(SKIN)
            if inst == 'drum':
                g.ellipse(x, 980, 60, 40); g.fill('#C8A04A'); g.ellipse(x, 960, 60, 18); g.fill('#F3E6C8')
            else:
                g.ctx.move_to(x + 20, 880); g.ctx.line_to(x + 110, 960); g.stroke('#C8A04A', 12)
        for k in range(4):
            ph = (I.t * .6 + k / 4) % 1
            note(g, 600 + k * 80, 820 - ph * 200, .9, GREEN, r * math.sin(ph * math.pi))
    dancer(g, 300, 1040, 190, CLOTH[0], I.t, dress=True, a=q)
    dancer(g, 420, 1040, 200, CLOTH[1], I.t, ph=2, a=q)


def s8(g, u, I):     # dance it out: it only made things worse
    p = I.at('worse', 1.0)
    n = 3 + int(9 * p)
    for k in range(n):
        x = 160 + (k * 97) % 640
        dancer(g, x, 1000 + (k % 3) * 60, 170, CLOTH[k % 6], I.t, ph=k, dress=k % 2 == 0)
    g.ctx.move_to(150, 760)
    for j in range(9):
        jj = j / 8
        g.ctx.line_to(150 + jj * 620 * max(.15, p), 760 - (jj * p) ** 1.6 * 170 + 15 * math.sin(j * 2))
    g.stroke('#FF3B5C', 12)
    with g.at(780, 600, out_back(p)):
        g.pill(0, 0, 220, 76, '#FF3B5C', 'WORSE', '#FFFFFF', 40)


def s9(g, u, I):     # some collapsed: an empty street, one shoe, a candle (no bodies)
    street(g, I.t, y=1000, n=5, lit=False)
    p = I.at('collapsed', .6)
    with g.at(380, 1100, 1, rot=-.2, alpha=p):
        g.smooth([(-60, 0), (-60, -30), (10, -34), (60, -10), (60, 8), (-60, 8)], close=True); g.fill('#6A4A3A')
    q = I.at('died', .8)
    with g.at(620, 1110, lerp(.6, 1, q), alpha=q):
        g.rrect(-22, -110, 44, 110, 8); g.fill('#F3ECFF')
        g.flame(0, -112, .35, I.t)


def s10(g, u, I):    # historians debate how many: a balance with question marks
    g.rrect(CX - 12, 700, 24, 380, 8); g.fill('#B9A5E8')
    g.rrect(CX - 140, 1070, 280, 30, 12); g.fill('#B9A5E8')
    tilt = .18 * math.sin(I.t * 1.5)
    with g.at(CX, 720, 1, rot=tilt):
        g.rrect(-320, -10, 640, 20, 8); g.fill('#D9C9FF')
        for side in (-1, 1):
            g.ctx.move_to(side * 300, 0); g.ctx.line_to(side * 240, 180); g.ctx.move_to(side * 300, 0); g.ctx.line_to(side * 360, 180)
            g.stroke('#D9C9FF', 4)
            g.ellipse(side * 300, 185, 90, 22); g.fill('#8A6AC8')
    with g.at(0, 0, 1, alpha=I.at('debate', .5)):
        g.qmark(CX - 300 * math.cos(tilt), 870 - 300 * math.sin(tilt) * 1, 110, GREEN)
        g.qmark(CX + 300 * math.cos(tilt), 870 + 300 * math.sin(tilt) * 1, 110, GREEN)
    with g.at(CX, 1150, out_back(I.at('historians', .5))):
        g.pill(0, 0, 320, 70, '#2A1352', 'STILL DEBATED', GREEN, 34)


def s11(g, u, I):    # a shrine in the hills, pilgrims walking up
    g.moon(800, 590, 36)
    g.smooth([(40, 1180), (120, 900), (300, 760), (480, 700), (650, 780), (860, 920), (940, 1180)], close=True)
    g.paint(g.vgrad(700, 1180, [(0, '#3A2A6A'), (1, '#1A0D2E')]))
    with g.at(480, 700, out_back(I.at('finally', .6))):
        g.glow(0, -60, 160 + 120 * I.at('shrine', .8), '#FFD27A', .35)
        g.rrect(-60, -110, 120, 110, 6); g.fill('#D9C9FF')
        g.poly([(-75, -110), (0, -180), (75, -110)]); g.fill('#8A6AC8')
        g.rrect(-8, -230, 16, 60, 3); g.fill('#D9C9FF'); g.rrect(-24, -210, 48, 14, 3); g.fill('#D9C9FF')
        g.rrect(-18, -60, 36, 60, 18); g.fill('#FFD27A')
    g.ctx.move_to(200, 1150); g.ctx.curve_to(260, 950, 380, 860, 470, 720); g.stroke('#B9A5E8', 6, a=.4, dash=[14, 14])
    p = prog(u, .2, 3.0)
    for k in range(4):
        f = clamp(p - k * .12)
        x, y = lerp(200, 440, f), lerp(1150, 760, f)
        dancer(g, x, y, 80, CLOTH[k], I.t, still=True)
    with g.at(700, 1080, out_back(I.at('saint', .5))):
        g.pill(0, 0, 300, 70, '#2A1352', 'ST. VITUS', GREEN, 38)


def s12(g, u, I):    # red shoes and prayers; slowly, it faded
    p = I.at('red', .6)
    for k, side in enumerate((-1, 1)):
        with g.at(CX + side * 110, 900, lerp(.6, 1, out_back(p)), sx=side * lerp(.6, 1, out_back(p)), alpha=p):
            g.glow(0, 0, 160, '#FF3B5C', .3)
            g.smooth([(-110, 30), (-100, -20), (-30, -40), (30, -80), (90, -70), (110, 10), (100, 40), (-110, 40)], close=True)
            g.paint(g.vgrad(-80, 40, [(0, '#FF5A6A'), (1, '#A01A2A')]))
            g.rrect(-110, 34, 220, 14, 6); g.fill('#5A0A1A')
    f = I.at('faded', 1.2)
    for k in range(5):
        dancer(g, 150 + k * 170, 1150, 120, CLOTH[k], I.t, ph=k, a=.7 * (1 - f) + .15, energy=1 - f)
    q = I.at('prayed', .6)
    g.glow(CX, 640, 260, '#FFF2C0', .25 * q)


def s13(g, u, I):    # mass hysteria? stress after famine and disease
    with g.at(380, 900):
        g.smooth([(-90, 200), (-100, 40), (-120, -60), (-60, -170), (40, -180), (110, -100), (120, 0), (90, 40), (60, 120), (40, 200)], close=True)
        g.paint(g.lgrad(-120, 0, 120, 0, [(0, '#6A4AB0'), (1, '#3A2272')]))
        for k in range(3):
            r = 50 + k * 30 + 10 * math.sin(I.t * 3 + k)
            g.ctx.arc(-10, -60, r, I.t * 2 + k, I.t * 2 + k + 4.2); g.stroke(GREEN, 6, a=.7)
    with g.at(380, 1150, out_back(I.at('mass', .5))):
        g.pill(0, 0, 340, 72, GREEN, 'MASS HYSTERIA?', '#14062A', 34)
    with g.at(720, 700, out_back(I.at('famine', .5))):
        g.card(-110, -90, 220, 180, '#1E0B3F', 24, border='#6A3BC2')
        g.ellipse(0, 10, 70, 30); g.fill('#B9A5E8'); g.ellipse(0, 0, 60, 18); g.fill('#3A2A5A')
        g.text(0, 75, 'famine', 32, '#FFFFFF', which='body')
    with g.at(720, 960, out_back(I.at('disease', .5))):
        g.card(-110, -90, 220, 180, '#1E0B3F', 24, border='#6A3BC2')
        g.circle(0, -5, 34); g.fill('#FF5A7A')
        for k in range(8):
            a = k * math.tau / 8
            g.ctx.move_to(math.cos(a) * 34, -5 + math.sin(a) * 34); g.ctx.line_to(math.cos(a) * 52, -5 + math.sin(a) * 52)
        g.stroke('#FF5A7A', 7)
        g.text(0, 75, 'disease', 32, '#FFFFFF', which='body')


def s14(g, u, I):    # toxic mold on bread? the evidence has holes
    with g.at(CX, 880):
        g.smooth([(-260, 60), (-250, -60), (-150, -150), (0, -170), (150, -150), (250, -60), (260, 60)], close=True)
        g.paint(g.vgrad(-170, 60, [(0, '#B8834A'), (1, '#7A4A22')]))
        for k in range(4):
            g.ctx.move_to(-150 + k * 100, -130); g.ctx.line_to(-110 + k * 100, -60); g.stroke('#5A3416', 10)
        p = I.at('mold', .8)
        R = random.Random(5)
        for k in range(int(14 * p)):
            g.circle(R.uniform(-220, 220), R.uniform(-120, 40), R.uniform(10, 22)); g.fill('#7AB86A', .85)
    q = I.at('holes', .5)
    with g.at(CX, 1100, out_back(q), rot=-.05):
        g.pill(0, 0, 320, 84, '#FF3B5C', 'UNLIKELY', '#FFFFFF', 44)
    with g.at(CX, 640, out_back(I.at('toxic', .5))):
        g.pill(0, 0, 300, 70, '#2A1352', 'ERGOT?', GREEN, 38)


def s15(g, u, I):    # question: back to the poster
    s0(g, u + 4, I)
    with g.at(CX, 700, out_back(prog(u, .3, .8))):
        g.qmark(0, 0, 200, GREEN, a=.85)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15])}
