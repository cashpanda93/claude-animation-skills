"""Mindblown Minute #9: Lightning is hotter than the Sun's surface. Visual zone y 520-1180, centre x 490."""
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
STORM = '#1B1F4A'
STORM_D = '#0B0D26'
CLOUD = '#4A4F7A'
CLOUD_D = '#2E3258'
BOLT = '#FFFBE6'
BOLT_GLOW = '#9FD8FF'
SAND = '#E8C27A'
SAND_D = '#B8863F'


def sat(g, x=0, y=0, s=1.0, **kw):
    """g.at with the scale kept off zero (a zero scale makes cairo's matrix singular)."""
    return g.at(x, y, s if abs(s) > .002 else .002, **kw)


# ------------------------------------------------------------------ helpers
def panel(g, x, y, w, h, top, bot, r=36, border=None):
    g.rrect(x, y, w, h, r); g.paint(g.vgrad(y, y + h, [(0, top), (1, bot)]))
    if border:
        g.rrect(x, y, w, h, r); g.stroke(border, 6)


def storm_box(g, x, y, w, h, t, r=36, rain=True):
    """A dark stormy sky panel with soft rain."""
    panel(g, x, y, w, h, STORM, STORM_D, r)
    if rain:
        g.ctx.save(); g.rrect(x, y, w, h, r); g.ctx.clip()
        R = random.Random(3)
        for k in range(26):
            rx = x + R.uniform(0, w); sp = R.uniform(.6, 1.0)
            f = (t * sp + R.random()) % 1
            ry = y + f * (h + 60) - 30
            g.ctx.move_to(rx, ry); g.ctx.line_to(rx - 8, ry + 30); g.stroke('#9FB4FF', 3, .35)
        g.ctx.restore()


def space_box(g, x, y, w, h, r=36):
    panel(g, x, y, w, h, '#120A3A', '#05021A', r)
    R = random.Random(9)
    g.ctx.save(); g.rrect(x, y, w, h, r); g.ctx.clip()
    for k in range(30):
        g.circle(x + R.uniform(10, w - 10), y + R.uniform(10, h - 10), R.uniform(1.5, 3.5)); g.fill('#FFFFFF', R.uniform(.4, .9))
    g.ctx.restore()


def storm_cloud(g, x, y, s, t=0.0, col=CLOUD, dark=CLOUD_D):
    with sat(g, x + 6 * math.sin(t * .8), y, s):
        for dx, dy, r in ((-150, 20, 80), (-70, -30, 105), (40, -50, 115), (140, 0, 90), (0, 30, 100), (-100, 45, 70), (110, 45, 75)):
            g.circle(dx, dy + 10, r); g.fill(dark)
        for dx, dy, r in ((-150, 10, 76), (-70, -40, 100), (40, -60, 110), (140, -10, 84), (0, 18, 94)):
            g.circle(dx, dy, r); g.fill(col)
        g.ellipse(-40, -80, 70, 26); g.fill('#FFFFFF', .12)


def bolt_pts(x0, y0, x1, y1, n=9, amp=40, seed=1):
    R = random.Random(seed)
    pts = []
    for k in range(n + 1):
        f = k / n
        off = R.uniform(-amp, amp) if 0 < k < n else 0
        pts.append((lerp(x0, x1, f) + off, lerp(y0, y1, f)))
    return pts


def draw_bolt(g, pts, p=1.0, w=14, a=1.0, branches=True, seed=1):
    """A glowing zigzag bolt drawn down to fraction p of its length."""
    if p <= 0:
        return
    n = len(pts) - 1
    m = p * n
    path = pts[:int(m) + 1]
    if int(m) < n:
        k = int(m); f = m - k
        path = path + [(lerp(pts[k][0], pts[k + 1][0], f), lerp(pts[k][1], pts[k + 1][1], f))]
    for (x, y) in path[::2]:
        g.glow(x, y, 90 * w / 14, BOLT_GLOW, .22 * a)
    for width, col, al in ((w * 2.6, BOLT_GLOW, .35), (w * 1.4, '#CFEFFF', .8), (w * .7, BOLT, 1.0)):
        g.ctx.move_to(*path[0])
        for q in path[1:]:
            g.ctx.line_to(*q)
        g.stroke(col, width, al * a)
    if branches and p > .4:
        R = random.Random(seed + 10)
        for k in (2, 4, 6):
            if k < len(path) - 1 and k < n:
                bx, by = path[k]
                d = R.choice((-1, 1))
                bp = [(bx, by), (bx + d * 40, by + 40), (bx + d * 60, by + 70), (bx + d * 95, by + 95)]
                g.ctx.move_to(*bp[0])
                for q in bp[1:]:
                    g.ctx.line_to(*q)
                g.stroke(BOLT_GLOW, w * .9, .5 * a)
                g.ctx.move_to(*bp[0])
                for q in bp[1:]:
                    g.ctx.line_to(*q)
                g.stroke(BOLT, w * .35, .9 * a)


def thermo(g, x, y0, y1, f, col, w=70):
    """A thermometer: tube from y0 to y1, bulb below y1, filled to fraction f."""
    g.shadow(x, y1 + 100, 70, 14, .3)
    g.rrect(x - w / 2, y0, w, y1 - y0 + 20, w / 2); g.fill('#FFFFFF')
    g.circle(x, y1 + 40, w * .85); g.fill('#FFFFFF')
    top = lerp(y1, y0 + 18, clamp(f))
    g.rrect(x - w * .27, top, w * .54, y1 + 30 - top, w * .27); g.fill(col)
    g.circle(x, y1 + 40, w * .62); g.fill(col)
    g.circle(x - w * .2, y1 + 24, w * .16); g.fill('#FFFFFF', .5)
    for k in range(1, 6):
        yy = lerp(y1, y0 + 18, k / 5)
        g.ctx.move_to(x + w / 2 + 6, yy); g.ctx.line_to(x + w / 2 + 26, yy); g.stroke('#FFFFFF', 4, .7)


def stopwatch(g, x, y, r, hand, face='#FFFFFF'):
    g.shadow(x, y + r + 16, r * .8, 16, .3)
    g.rrect(x - 22, y - r - 46, 44, 34, 8); g.fill('#C9D3E6')
    g.circle(x, y, r + 14); g.fill('#C9D3E6')
    g.circle(x, y, r); g.fill(face)
    for k in range(12):
        a = k * math.tau / 12
        g.ctx.move_to(x + math.cos(a) * r * .82, y + math.sin(a) * r * .82)
        g.ctx.line_to(x + math.cos(a) * r * .94, y + math.sin(a) * r * .94)
        g.stroke(NAVY, 6)
    a = -math.pi / 2 + hand * math.tau
    g.ctx.move_to(x, y); g.ctx.line_to(x + math.cos(a) * r * .78, y + math.sin(a) * r * .78); g.stroke(RED, 9)
    g.circle(x, y, 12); g.fill(NAVY)


def label(g, x, y, text, p, w=320, col=Y, tcol=NAVY, size=36):
    if p <= 0:
        return
    with sat(g, x, y, out_back(p)):
        g.pill(0, 0, w, 72, col, text, tcol, size)


def badge(g, x, y, r, text, p, size=70, col=Y):
    if p <= 0:
        return
    with sat(g, x, y, out_back(p)):
        g.circle(0, 0, r); g.fill(col)
        g.circle(0, 0, r); g.stroke(NAVY, 8)
        g.text(0, size * .36, text, size, NAVY)


def house(g, x, y, s):
    with sat(g, x, y, s):
        g.rrect(-90, -80, 180, 120, 8); g.fill('#F2E3C6')
        g.poly([(-115, -76), (0, -170), (115, -76)]); g.fill('#C8553D')
        g.rrect(-24, -10, 48, 50, 6); g.fill('#7A4A2A')
        g.rrect(40, -56, 38, 34, 4); g.fill(Y)
        g.rrect(-78, -56, 38, 34, 4); g.fill(Y)


def ground(g, x, y, w, h, col='#2F5A3A', col2='#1E3A26', r=0):
    g.rrect(x, y, w, h, r); g.paint(g.vgrad(y, y + h, [(0, col), (1, col2)]))


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: storm panel with a bolt (50,000) beside a space panel with the Sun (10,000)
    storm_box(g, 90, 560, 440, 620, I.t)
    g.ctx.save(); g.rrect(90, 560, 440, 620, 36); g.ctx.clip()
    ground(g, 90, 1110, 440, 80)
    storm_cloud(g, 300, 650, .85, I.t)
    fl = .85 + .15 * math.sin(I.t * 17) * math.sin(I.t * 5)
    draw_bolt(g, bolt_pts(300, 700, 270, 1115, 9, 45, 4), 1, 16, fl, seed=4)
    g.glow(270, 1115, 120, '#FFFFFF', .5 * fl)
    g.ctx.restore()
    space_box(g, 550, 560, 340, 620)
    g.ctx.save(); g.rrect(550, 560, 340, 620, 36); g.ctx.clip()
    g.sun(720, 760, 78, I.t, '#FFB43A')
    g.ctx.restore()
    with sat(g, 300, 1040, 1):
        g.pill(0, 0, 250, 76, Y, '50,000°F', NAVY, 40)
    with sat(g, 720, 900, 1):
        g.pill(0, 0, 230, 70, '#FFFFFF', '10,000°F', NAVY, 36)
    badge(g, 540, 620, 74, '5x', 1, 74)
    mascots.draw(g, 'spark', 760, 1060, 150, I.t, 'wow')


def s1(g, u, I):          # the Sun's surface: about 10,000 F on a thermometer
    space_box(g, 90, 560, 800, 620)
    g.ctx.save(); g.rrect(90, 560, 800, 620, 36); g.ctx.clip()
    g.sun(360, 850, 150, I.t, '#FFB43A')
    g.ctx.restore()
    p = ease(prog(I.t, I.word('about'), I.word('degrees') + .2))
    thermo(g, 740, 620, 1010, .2 * p, '#FFB43A')
    g.text(740, 1140, f'{10000 * p:,.0f}°F' if p < 1 else '~10,000°F', 44, '#FFFFFF')
    label(g, 360, 1090, "SUN'S SURFACE", I.at('surface', .5), 330, '#FFFFFF')


def s2(g, u, I):          # lightning: the thermometer shoots to 50,000, five Sun-sized steps
    storm_box(g, 90, 560, 800, 620, I.t)
    g.ctx.save(); g.rrect(90, 560, 800, 620, 36); g.ctx.clip()
    draw_bolt(g, bolt_pts(260, 560, 230, 1180, 9, 50, 7), 1, 14, .8 + .2 * math.sin(I.t * 15), seed=7)
    g.ctx.restore()
    p = ease(prog(I.t, I.word('much'), I.word('degrees') + .2))
    # five stacked blocks, one per Sun-surface's worth of heat
    for k in range(5):
        q = clamp(p * 5 - k)
        if q <= 0:
            continue
        with sat(g, 520, 1090 - k * 95, out_back(q)):
            g.rrect(-80, -40, 160, 80, 18); g.fill(mix('#FFB43A', '#FFFFFF', k * .15))
            g.circle(-44, 0, 22); g.fill('#FFE066')
            g.text(18, 13, '10k', 34, NAVY)
    thermo(g, 760, 620, 1010, .2 + .8 * p, '#FFFFFF')
    g.glow(760, 1050, 140, BOLT_GLOW, .3 * p)
    g.text(760, 1140, f'{lerp(10000, 50000, p):,.0f}°F' if p < 1 else '50,000°F', 44, Y)
    badge(g, 380, 640, 58, '5x', I.at('degrees', .5), 56)


def s3(g, u, I):          # a few millionths of a second: the stopwatch hand barely moves, the heat is already there
    storm_box(g, 90, 560, 800, 620, I.t, rain=False)
    hand = .002 * prog(I.t, I.word('few'), I.word('second'))
    stopwatch(g, 320, 870, 190, hand)
    flash = I.at('does', .25)
    thermo(g, 740, 640, 1000, flash, Y)
    g.glow(740, 1040, 160, '#FFFFFF', .35 * flash)
    with sat(g, CX, 1120, out_back(I.at('millionths', .45))):
        g.pill(0, 0, 480, 80, '#FFFFFF', 'FASTER THAN A BLINK', NAVY, 36)


def s4(g, u, I):          # a storm cloud builds up charge
    storm_box(g, 90, 560, 800, 620, I.t)
    storm_cloud(g, CX, 760, 1.4, I.t)
    p = prog(I.t, I.word('builds'), I.word('charge') + .4)
    R = random.Random(5)
    n = int(14 * p)
    for k in range(14):
        x = CX - 260 + (k % 7) * 87 + R.uniform(-12, 12); y = 815 + (k // 7) * 56 + R.uniform(-8, 8)
        if k < n:
            g.circle(x, y, 22); g.fill(BLUE)
            g.rrect(x - 12, y - 3, 24, 6, 3); g.fill(NAVY)
    for k in range(5):
        x = CX - 220 + k * 110
        g.circle(x, 660, 18); g.fill(RED, .8)
        g.rrect(x - 10, 657, 20, 6, 3); g.fill('#FFFFFF')
        g.rrect(x - 3, 650, 6, 20, 3); g.fill('#FFFFFF')
    ground(g, 90, 1100, 800, 80, r=0)
    with sat(g, CX, 1050, out_back(I.at('huge', .5))):
        g.pill(0, 0, 470, 76, Y, '~100 MILLION VOLTS', NAVY, 34)


def s5(g, u, I):          # the bolt jumps down; current rushes through it
    storm_box(g, 90, 560, 800, 620, I.t)
    g.ctx.save(); g.rrect(90, 560, 800, 620, 36); g.ctx.clip()
    ground(g, 90, 1110, 800, 80)
    storm_cloud(g, CX, 650, 1.1, I.t)
    pts = bolt_pts(CX, 720, CX - 40, 1115, 10, 55, 11)
    p = ease(prog(I.t, I.word('jumps') - .3, I.word('ground')))
    draw_bolt(g, pts, p, 18, .85 + .15 * math.sin(I.t * 19), seed=11)
    if p >= 1:
        g.glow(CX - 40, 1115, 160, '#FFFFFF', .55)
    q = prog(I.t, I.word('rushes') - .2, I.word('rushes') + .2)
    if q > 0:
        for k in range(6):
            f = (I.t * 1.6 + k / 6) % 1
            idx = f * (len(pts) - 1)
            i0 = int(idx); fr = idx - i0
            x = lerp(pts[i0][0], pts[min(i0 + 1, len(pts) - 1)][0], fr)
            y = lerp(pts[i0][1], pts[min(i0 + 1, len(pts) - 1)][1], fr)
            g.poly([(x - 18, y - 14), (x, y + 8), (x + 18, y - 14)], close=False); g.stroke(Y, 8, q)
    g.ctx.restore()
    label(g, 740, 1040, 'CURRENT', I.at('current', .5), 230)


def s6(g, u, I):          # a magnifier on the channel: air resists, particles heat up
    storm_box(g, 90, 560, 800, 620, I.t, rain=False)
    draw_bolt(g, bolt_pts(200, 570, 180, 1170, 8, 30, 3), 1, 10, .6, branches=False)
    g.ctx.move_to(220, 800); g.ctx.line_to(330, 760); g.stroke('#FFFFFF', 5, .6)
    cx, cy, r = 560, 850, 270
    g.circle(cx, cy, r + 16); g.fill('#C9D3E6')
    g.circle(cx, cy, r); g.fill('#0E1440')
    g.ctx.save(); g.circle(cx, cy, r); g.ctx.clip()
    heat = I.at('heat', .8) * .7 + .3 * I.at('resists', .6)
    R = random.Random(8)
    for k in range(22):
        ox, oy = R.uniform(-240, 240), R.uniform(-240, 240)
        j = 4 + 14 * heat
        x = cx + ox + j * math.sin(I.t * 23 + k * 1.7)
        y = cy + oy + j * math.cos(I.t * 19 + k * 2.3)
        col = mix(BLUE, HOT, heat)
        g.glow(x, y, 50, HOT, .35 * heat)
        g.circle(x, y, 22); g.fill(col)
        g.circle(x - 7, y - 7, 7); g.fill('#FFFFFF', .5)
    for k in range(9):
        f = (I.t * .9 + k / 9) % 1
        x = lerp(cx - 260, cx + 260, f); y = cy - 120 + (k % 3) * 120 + 20 * math.sin(f * 12)
        g.circle(x, y, 10); g.fill(Y)
    g.ctx.restore()
    label(g, 560, 1140, 'RESISTANCE = HEAT', I.at('turns', .5), 440)


def s7(g, u, I):          # the hot channel blasts the air outward: shock rings
    storm_box(g, 90, 560, 800, 620, I.t, rain=False)
    g.ctx.save(); g.rrect(90, 560, 800, 620, 36); g.ctx.clip()
    s = I.word('blasts') - .2
    for k in range(4):
        f = ((I.t - s) * .9 + k / 4) % 1 if I.t > s else 0
        if I.t > s:
            with sat(g, CX, 870, 1, sx=1.0, sy=1.7):
                g.circle(0, 0, 40 + 380 * f); g.stroke('#FFFFFF', 10, .8 * (1 - f))
    draw_bolt(g, bolt_pts(CX, 560, CX + 10, 1180, 8, 18, 2), 1, 16, .9, branches=False)
    g.glow(CX, 870, 220, HOT, .25)
    g.ctx.restore()
    for side in (-1, 1):
        q = I.at('outward', .5)
        if q > 0:
            g.arrow(CX + side * 110, 870, CX + side * (110 + 190 * q), 870, Y, 12, 34, q)
    label(g, CX, 1120, 'SHOCK WAVE', I.at('shock', .5), 300)


def s8(g, u, I):          # BOOM: thunder rolls toward a house
    storm_box(g, 90, 560, 800, 620, I.t)
    g.ctx.save(); g.rrect(90, 560, 800, 620, 36); g.ctx.clip()
    ground(g, 90, 1090, 800, 100)
    storm_cloud(g, 270, 650, .8, I.t)
    draw_bolt(g, bolt_pts(270, 700, 240, 1092, 8, 35, 6), 1, 12, .7, seed=6)
    for k in range(4):
        f = (I.t * .7 + k / 4) % 1
        g.ctx.new_sub_path(); g.ctx.arc(270, 900, 80 + 520 * f, -.5, .5); g.stroke('#FFFFFF', 8, .7 * (1 - f))
    house(g, 760, 1080, 1.0)
    g.ctx.restore()
    p = I.at('boom', .5)
    if p > 0:
        with sat(g, 600, 760, out_back(p) * (1 + .04 * math.sin(I.t * 9))):
            g.star(0, 0, 150, Y, n=12, inner=.72)
            g.text(0, 21, 'BOOM!', 56, NAVY)
    label(g, 300, 1130, 'THUNDER', I.at('thunder', .5), 260, '#FFFFFF')


def s9(g, u, I):          # count the seconds: flash, then 1..5, then divide by 5
    storm_box(g, 90, 560, 800, 620, I.t, rain=False)
    fl = 1 - prog(I.t, I.word('flash'), I.word('flash') + .5)
    if I.t >= I.word('flash') - .1:
        g.glow(230, 700, 180, '#FFFFFF', .7 * fl)
    draw_bolt(g, bolt_pts(230, 580, 210, 860, 5, 30, 9), 1, 10, .4 + .6 * fl, branches=False)
    stopwatch(g, 610, 830, 170, (I.t - I.word('seconds')) / 6 if I.t > I.word('seconds') else 0)
    c = 1 + int(4.99 * prog(I.t, I.word('seconds'), I.word('divide')))
    if I.t >= I.word('seconds'):
        g.text(610, 860, str(c), 110, NAVY)
    with sat(g, 300, 1060, out_back(I.at('divide', .5))):
        g.pill(0, 0, 320, 90, Y, '÷ 5 = miles', NAVY, 42)


def s10(g, u, I):         # five seconds = one mile
    storm_box(g, 90, 560, 800, 620, I.t)
    g.ctx.save(); g.rrect(90, 560, 800, 620, 36); g.ctx.clip()
    ground(g, 90, 1030, 800, 160)
    storm_cloud(g, 230, 660, .6, I.t)
    draw_bolt(g, bolt_pts(230, 700, 210, 1032, 7, 28, 5), 1, 10, .8, seed=5)
    house(g, 780, 1030, .8)
    g.ctx.restore()
    p = ease(prog(I.t, I.word('roughly') - .2, I.word('miles')))
    x1 = lerp(220, 760, p)
    g.rrect(220, 1090, x1 - 220 + 1, 24, 10); g.fill('#FFFFFF')
    for k in range(6):
        x = 220 + k * 108
        if x <= x1 + 1:
            g.ctx.move_to(x, 1080); g.ctx.line_to(x, 1124); g.stroke(NAVY if k % 5 else Y, 6)
    with sat(g, CX, 830, out_back(I.at('miles', .5))):
        g.rrect(-220, -70, 440, 140, 36); g.fill('#FFFFFF')
        g.text(0, 22, '5 s = 1 mile', 60, NAVY)


def s11(g, u, I):         # lightning hits sand; a glassy tube (fulgurite) is revealed underground
    panel(g, 90, 560, 800, 300, STORM, '#3A3F72', 36)
    g.ctx.save(); g.rrect(90, 560, 800, 620, 36); g.ctx.clip()
    g.rrect(90, 840, 800, 340, 0); g.paint(g.vgrad(840, 1180, [(0, SAND), (1, SAND_D)]))
    g.ctx.move_to(90, 850)
    for i in range(0, 801, 20):
        g.ctx.line_to(90 + i, 845 + 10 * math.sin(i * .02))
    g.ctx.line_to(890, 870); g.ctx.line_to(90, 870); g.ctx.close_path(); g.fill(SAND)
    hit = I.word('melt')
    fl = 1 - prog(I.t, hit, hit + .8)
    if I.t >= hit - .4:
        draw_bolt(g, bolt_pts(420, 560, 400, 850, 6, 30, 12), 1, 14, fl, branches=False)
        g.glow(400, 850, 200, HOT, .6 * fl + .2)
    reveal = ease(prog(I.t, I.word('glass') - .3, I.word('fulgurites') + .2))
    if reveal > 0:
        R = random.Random(13)
        pts = [(400, 860)]
        for k in range(6):
            x, y = pts[-1]
            pts.append((x + R.uniform(-30, 30), y + 48))
        n = 1 + int(reveal * (len(pts) - 1))
        for width, col, al in ((44, '#6A5A3A', .6), (30, '#D9F1EC', .95), (12, '#FFFFFF', .7)):
            g.ctx.move_to(*pts[0])
            for q in pts[1:n + 1]:
                g.ctx.line_to(*q)
            g.stroke(col, width, al)
        for k, (x, y) in enumerate(pts[1:n], 1):
            d = 1 if k % 2 else -1
            g.ctx.move_to(x, y); g.ctx.line_to(x + d * 50, y + 30); g.stroke('#D9F1EC', 14, .9)
    g.ctx.restore()
    with sat(g, 690, 1080, out_back(I.at('fulgurites', .5))):
        g.pill(0, 0, 300, 76, Y, 'FULGURITE', NAVY, 36)
    mascots.draw(g, 'spark', 760, 720, 130, I.t, 'wow')


def s12(g, u, I):         # question: have you counted the gap?
    storm_box(g, 90, 560, 800, 620, I.t)
    g.ctx.save(); g.rrect(90, 560, 800, 620, 36); g.ctx.clip()
    storm_cloud(g, 700, 650, .75, I.t)
    fl = (I.t * .5) % 1
    a = 1 - prog(fl, .0, .25)
    draw_bolt(g, bolt_pts(700, 700, 680, 1000, 6, 30, 14), 1, 11, .3 + .7 * a, branches=False)
    g.ctx.restore()
    mascots.draw(g, 'spark', 300, 980, 230, I.t, 'think')
    p = prog(u, .25, .9)
    nums = ['1...', '2...', '3...']
    for k, s in enumerate(nums):
        q = clamp(p * 3 - k)
        if q > 0:
            with sat(g, 520 + k * 120, 830 - k * 70, out_back(q)):
                g.circle(0, 0, 56); g.fill('#FFFFFF')
                g.text(0, 14, s, 38, NAVY)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12])}
