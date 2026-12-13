"""Upgrade Daily #12: Do blue-light glasses actually work? Visual zone y 560-1180, centre x 490, art inside x 100-900."""
import math
from contextlib import contextmanager

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, shade

CX = 490
TEAL = '#2EF2D0'
GOLD = '#FFC857'
CORAL = '#FF9A7A'
BLUE = '#5AA9FF'
AMBER = '#FFB347'
INK = '#021A1C'
DEEP = '#0B3D42'
PANEL = '#0E4A50'
EDGE = '#1E6B6E'
PAPER = '#E8F1F2'
FIG = '#8FB3B8'
GREY = '#5E6B70'
LEAF = '#5FD08A'
NIGHT = '#06171A'


# ---------------------------------------------------------------- helpers
@contextmanager
def sat(g, x, y, s=1.0, **kw):
    """g.at with the scale clamped (an out_back scale of 0 breaks cairo)."""
    with g.at(x, y, max(s, .002), **kw):
        yield g


def badge(g, I, level='STRONG', y=585, stem=None, line=None):
    """Small evidence badge: EVIDENCE: STRONG / MIXED / EARLY."""
    p = I.at(stem, .4, line) if stem else ease_out(prog(I.u, .25, .65))
    if p <= 0:
        return
    col = {'STRONG': TEAL, 'MIXED': GOLD, 'EARLY': CORAL}[level]
    with sat(g, CX, y, lerp(.7, 1, out_back(p)), alpha=clamp(p * 1.5)):
        g.rrect(-200, -30, 400, 60, 30)
        g.fill(INK, .85)
        g.rrect(-200, -30, 400, 60, 30)
        g.stroke(col, 4)
        g.circle(-168, 0, 10); g.fill(col)
        g.text(-150, 11, 'EVIDENCE: ', 30, '#FFFFFF', which='body', align='l')
        w = g.tw('EVIDENCE: ', 30, 'body')
        g.text(-150 + w, 11, level, 30, col, align='l')


def laptop(g, x, y, s=1.0, t=0.0, bright=1.0):
    """Open laptop, (x, y) = front base centre; screen ~300 x 200 at s=1, glowing blue."""
    with sat(g, x, y, s):
        g.glow(0, -110, 210, BLUE, .4 * bright)
        g.rrect(-152, -214, 304, 206, 18); g.fill('#1A2A2E')
        g.rrect(-138, -200, 276, 178, 10); g.fill(shade(BLUE, -.55 + .35 * bright))
        g.rrect(-138, -200, 276, 178, 10); g.fill('#9FD0FF', .25 * bright)
        for k, w in enumerate((180, 230, 140, 200)):
            g.rrect(-110, -176 + k * 36, w, 14, 7); g.fill('#FFFFFF', .55 * bright)
        g.poly([(-170, -6), (170, -6), (190, 14), (-190, 14)]); g.fill('#8FA3A8')
        g.rrect(-36, -6, 72, 8, 4); g.fill('#5E6B70')


def phone(g, x, y, s=1.0, bright=1.0):
    with sat(g, x, y, s):
        g.glow(0, 0, 200, BLUE, .4 * bright)
        g.rrect(-90, -170, 180, 340, 28); g.fill('#1A2A2E')
        g.rrect(-78, -154, 156, 308, 18); g.fill(shade(BLUE, -.6 + .4 * bright))
        g.rrect(-78, -154, 156, 308, 18); g.fill('#9FD0FF', .2 * bright)
        for k in range(4):
            g.rrect(-56, -110 + k * 44, 112 - (k % 2) * 30, 14, 7); g.fill('#FFFFFF', .5 * bright)
        g.rrect(-24, -164, 48, 8, 4); g.fill('#000000', .5)


def glasses(g, x, y, r, tint=None, frame='#1A2A2E', lw=None, a=1.0):
    """Front view of a pair of glasses; (x, y) = bridge, r = lens radius."""
    lw = lw or max(r * .14, 2)
    for side in (-1, 1):
        lx = x + side * r * 1.18
        if tint:
            g.circle(lx, y, r); g.fill(tint, .42 * a)
        else:
            g.circle(lx, y, r); g.fill('#DFF6FF', .12 * a)
        g.ctx.move_to(lx - r * .45, y - r * .35); g.ctx.line_to(lx - r * .1, y - r * .62); g.stroke('#FFFFFF', lw * .6, .55 * a)
        g.circle(lx, y, r); g.stroke(frame, lw, a)
        g.ctx.move_to(lx + side * r, y - r * .2); g.ctx.line_to(lx + side * r * 1.55, y - r * .32); g.stroke(frame, lw, a)
    g.ctx.move_to(x - r * .2, y - r * .05); g.ctx.curve_to(x - r * .1, y - r * .3, x + r * .1, y - r * .3, x + r * .2, y - r * .05)
    g.stroke(frame, lw, a)


def volt_specs(g, x, y, size, t, tint=AMBER):
    """Glasses drawn on Volt's face (matches Volt's bob and eye height)."""
    s = size / 300
    yy = y + math.sin(t * 2.4) * 7 * s - 72 * s
    glasses(g, x, yy, 24 * s, tint, frame='#F4F7F8', lw=6 * s)
    return yy


def wave(g, x0, y0, x1, y1, t, col=BLUE, w=6, a=1.0, amp=12, n=3.5):
    """A wavy light ray travelling from (x0, y0) to (x1, y1)."""
    dx, dy = x1 - x0, y1 - y0
    L = math.hypot(dx, dy) or 1
    nx, ny = -dy / L, dx / L
    pts = []
    for k in range(41):
        f = k / 40
        o = amp * math.sin(f * n * math.tau - t * 7)
        pts.append((x0 + dx * f + nx * o, y0 + dy * f + ny * o))
    g.smooth(pts); g.stroke(col, w, a)
    f = (t * .7) % 1
    g.glow(x0 + dx * f, y0 + dy * f, 18, '#BFE0FF', .8 * a)


def eye(g, x, y, s, lid=0.0, iris=BLUE):
    """Big almond eye; lid 0 = open, 1 = closed."""
    with sat(g, x, y, s):
        def almond():
            g.ctx.move_to(-160, 0); g.ctx.curve_to(-80, -112, 80, -112, 160, 0)
            g.ctx.curve_to(80, 112, -80, 112, -160, 0); g.ctx.close_path()
        almond(); g.fill('#F4F7F8')
        g.ctx.save(); almond(); g.ctx.clip()
        g.circle(0, 0, 64); g.fill(iris)
        g.circle(0, 0, 64); g.stroke(shade(iris, -.3), 6)
        g.circle(0, 0, 28); g.fill(INK)
        g.circle(-20, -22, 12); g.fill('#FFFFFF', .85)
        if lid > 0:
            g.rrect(-180, -130, 360, 260 * lid + 4, 0); g.fill('#3D7C80')
            g.ctx.move_to(-170, -130 + 260 * lid); g.ctx.line_to(170, -130 + 260 * lid); g.stroke(INK, 6)
        g.ctx.restore()
        almond(); g.stroke(INK, 8)
        for k in range(5):
            ang = -2.5 + k * .25
            px, py = math.cos(ang) * 150, math.sin(ang) * 95 - 10 + 260 * lid * .0
            g.ctx.move_to(px, py); g.ctx.line_to(px * 1.18, py * 1.25); g.stroke(INK, 6)


def stopwatch(g, x, y, r, frac, col=GOLD, label=None):
    g.rrect(x - r * .2, y - r * 1.32, r * .4, r * .26, r * .08); g.fill('#8FA3A8')
    g.circle(x, y, r); g.fill(DEEP)
    g.circle(x, y, r); g.stroke('#8FA3A8', r * .12)
    if frac > 0:
        g.ctx.move_to(x, y); g.ctx.arc(x, y, r * .82, -math.pi / 2, -math.pi / 2 + math.tau * clamp(frac)); g.ctx.close_path()
        g.fill(col, .85)
    ang = -math.pi / 2 + math.tau * frac
    g.ctx.move_to(x, y); g.ctx.line_to(x + math.cos(ang) * r * .8, y + math.sin(ang) * r * .8); g.stroke('#FFFFFF', r * .08)
    g.circle(x, y, r * .1); g.fill('#FFFFFF')
    if label:
        g.text(x, y + r + 44, label, 28, '#FFFFFF', which='body')


def tree(g, x, y, s):
    with sat(g, x, y, s):
        g.rrect(-12, -70, 24, 70, 6); g.fill('#8A5A3C')
        for dx, dy, r in ((-36, -100, 44), (30, -104, 46), (0, -146, 52)):
            g.circle(dx, dy, r)
        g.fill(LEAF)
        g.circle(-14, -160, 16); g.fill('#FFFFFF', .2)


def trial_card(g, x, y, s, col=PAPER, mark=None):
    with sat(g, x, y, s):
        g.rrect(-45, -58, 90, 116, 12); g.fill(col, .95)
        g.rrect(-30, -40, 60, 9, 4); g.fill(TEAL if mark != 'same' else GREY)
        for k in range(3):
            g.rrect(-30, -18 + k * 16, 60 - k * 12, 7, 3); g.fill(FIG)
        if mark == 'check':
            g.check(0, 34, .55, '#0FA88C')
        elif mark == 'same':
            g.rrect(-18, 22, 36, 7, 3); g.fill(GREY)
            g.rrect(-18, 36, 36, 7, 3); g.fill(GREY)
        else:
            glasses(g, 0, 36, 11, AMBER, lw=3)


# ---------------------------------------------------------------- shots
def s0(g, u, I):          # poster: a laptop beams blue rays at Volt in amber blue-light glasses
    vx, vy, vs = 680, 920, 340
    laptop(g, 255, 1110, 1.0, I.t)
    ly = vy + math.sin(I.t * 2.4) * 7 * vs / 300 - 72 * vs / 300   # lens height on Volt
    for k in range(5):
        y0 = 950 + k * 26
        wave(g, 395, y0, 615, ly + (k - 2) * 7, I.t + k * .3, BLUE, 6, .9, amp=10)
    mascots.draw(g, 'volt', vx, vy, vs, I.t, 'think')
    volt_specs(g, vx, vy, vs, I.t)
    s = vs / 300
    lx = vx - 24 * s * 1.18 - 24 * s
    wave(g, lx - 6, ly - 10, lx - 70, ly - 95, I.t, BLUE, 5, .9, amp=6, n=2)
    g.arrow(lx - 60, ly - 82, lx - 84, ly - 114, BLUE, 5, 20, a=.9)
    g.sparkle(lx - 4, ly - 6, 18, '#FFFFFF', .9)
    with sat(g, 255, 840, 1):
        g.pill(0, 0, 240, 56, BLUE, 'BLUE LIGHT', INK, 26)
    g.qmark(850, 720, 120, GOLD, a=.75 + .25 * math.sin(I.t * 4))
    badge(g, I, 'MIXED', stem='probably')


def s1(g, u, I):          # seventeen trial cards fly in; 17 TRIALS and 619 PEOPLE pills
    p = max(ease(prog(u, 0, .7)), .001)
    for j in range(17):
        q = clamp(p * 1.7 - j * .035)
        row = j // 6
        n = 6 if row < 2 else 5
        x = CX + ((j % 6) - (n - 1) / 2) * 128
        trial_card(g, x, 720 + row * 140, out_back(q))
    with sat(g, 320, 1130, out_back(I.at('seventeen', .5))):
        g.pill(0, 0, 260, 62, GOLD, '17 TRIALS', INK, 30)
    with sat(g, 670, 1130, out_back(I.at('pooled', .5))):
        g.pill(0, 0, 270, 62, PANEL, '619 PEOPLE', '#FFFFFF', 28)
    badge(g, I, 'MIXED', stem='review')


def s2(g, u, I):          # CLEAR vs BLUE-FILTER glasses over equal eye-strain bars
    for j, (lab, tint) in enumerate((('CLEAR', None), ('BLUE FILTER', AMBER))):
        x = 300 + j * 380
        glasses(g, x, 720, 52, tint, frame='#F4F7F8', lw=7)
        g.text(x, 820, lab, 28, '#FFFFFF', which='body')
    base = 1090
    p = ease(prog(u, 0, .45))
    for j, col in enumerate((FIG, AMBER)):
        x = 300 + j * 380
        hh = 190 * max(p, .01)
        g.rrect(x - 80, base - hh, 160, hh, 22); g.fill(col)
    g.ctx.move_to(150, base); g.ctx.line_to(830, base); g.stroke('#FFFFFF', 4, .6)
    g.text(CX, base + 50, 'EYE STRAIN', 28, '#FFFFFF', which='body', a=.85)
    with sat(g, CX, 990, out_back(I.at('strain', .5))):
        g.pill(0, 0, 190, 62, GOLD, '= SAME', INK, 30)
    badge(g, I, 'MIXED', stem='strain')


def s3(g, u, I):          # a big amber lens: most blue rays pass, a couple bounce off
    lx, ly, r = 520, 880, 150
    p = ease(prog(u, 0, .5))
    blocked = (2, 7)
    for k in range(9):
        y = 760 + k * 30
        x_end = lx - math.sqrt(max(r * r - (y - ly) ** 2, 0))
        if k in blocked:
            wave(g, 130, y, x_end, y, I.t + k * .2, BLUE, 5, .9, amp=7, n=3)
            q = clamp(p * 2 - .3)
            if q > 0:
                g.arrow(x_end - 10, y, x_end - 10 - 80 * q, y - 60 * q, CORAL, 7, 22, a=q)
        else:
            wave(g, 130, y, 880 * p + x_end * (1 - p), y, I.t + k * .2, BLUE, 5, .85, amp=7, n=6)
    g.circle(lx, ly, r); g.fill(AMBER, .35)
    g.circle(lx, ly, r); g.stroke('#F4F7F8', 12)
    g.ctx.move_to(lx - 80, ly - 70); g.ctx.line_to(lx - 30, ly - 115); g.stroke('#FFFFFF', 8, .5)
    with sat(g, CX, 1120, out_back(I.at('ten', .5))):
        g.pill(0, 0, 340, 62, GOLD, 'BLOCKS ~10-25%', INK, 28)
    badge(g, I, 'STRONG', stem='filter')


def s4(g, u, I):          # daylight vs screen blue light: a long bar vs a sliver
    p = ease(prog(u, 0, .5))
    g.sun(210, 745, 52, I.t)
    g.text(210, 885, 'DAYLIGHT', 24, '#FFFFFF', which='body')
    g.rrect(320, 735, 540, 50, 25); g.fill(EDGE)
    g.rrect(320, 735, 540 * max(p, .02), 50, 25); g.fill(BLUE)
    phone(g, 210, 1000, .45)
    g.text(210, 1110, 'SCREEN', 24, '#FFFFFF', which='body')
    g.rrect(320, 975, 540, 50, 25); g.fill(EDGE)
    g.rrect(320, 975, 12, 50, 6); g.fill(BLUE)
    with sat(g, 600, 1000, out_back(I.at('thousandth', .5))):
        g.pill(0, 0, 220, 60, GOLD, '~1/1000', INK, 30)
    g.text(590, 880, 'BLUE LIGHT', 26, '#FFFFFF', which='body', a=.75)
    badge(g, I, 'STRONG', stem='screens')


def s5(g, u, I):          # Volt leans in close to a laptop while a clock spins through the hours
    laptop(g, 640, 1110, .95, I.t)
    mascots.draw(g, 'volt', 330, 960, 250, I.t, 'think', look=(1, 0))
    q = I.at('close', .6)
    s = 250 / 300
    ey = 960 + math.sin(I.t * 2.4) * 7 * s - 72 * s
    if q > 0:
        g.ctx.move_to(370, ey); g.ctx.line_to(lerp(370, 520, q), lerp(ey, 990, q))
        g.stroke(GOLD, 6, .9, dash=[14, 12])
    stopwatch(g, 770, 720, 62, (u * .45) % 1, GOLD)
    with sat(g, 770, 830, out_back(I.at('hours', .5))):
        g.pill(0, 0, 150, 50, PANEL, 'HOURS', '#FFFFFF', 24)
    with sat(g, 330, 1150, out_back(q)):
        g.pill(0, 0, 280, 56, GOLD, 'CLOSE FOCUS', INK, 26)
    badge(g, I, 'MIXED', stem='close')


def s6(g, u, I):          # a big eye that only half-closes when it blinks; a drying droplet
    cyc = (u * .9) % 1
    lid = .5 * math.sin(clamp(cyc / .3) * math.pi) if cyc < .3 else 0
    eye(g, CX, 840, 1.25, lid)
    d = I.at('fully', .9)
    g.droplet(780, 1060, 46 * lerp(1, .55, d), '#5CC8FF', lerp(1, .5, d))
    with sat(g, 300, 1080, out_back(I.at('blink', .5))):
        g.pill(0, 0, 280, 60, GOLD, 'HALF BLINKS', INK, 28)
    with sat(g, 780, 1160, out_back(d)):
        g.pill(0, 0, 150, 48, CORAL, 'DRIER', INK, 24)
    badge(g, I, 'MIXED', stem='blink')


def s7(g, u, I):          # three big 20 tiles: MINUTES, FEET, SECONDS
    for k, lab in enumerate(('MINUTES', 'FEET', 'SECONDS')):
        q = clamp(ease_out(prog(u, .1 + k * .35, .6 + k * .35)))
        x = 220 + k * 270
        with sat(g, x, 880, out_back(max(q, .001))):
            g.rrect(-110, -130, 220, 260, 30); g.fill(DEEP)
            g.rrect(-110, -130, 220, 260, 30); g.stroke(GOLD, 6)
            g.text(0, 40, '20', 120, GOLD)
            g.text(0, 100, lab, 26, '#FFFFFF', which='body')
    with sat(g, CX, 1110, out_back(I.at('suggest', .5))):
        g.pill(0, 0, 320, 56, PANEL, 'EYE DOCTORS’ TIP', '#FFFFFF', 24)
    badge(g, I, 'EARLY', stem='rule')


def s8(g, u, I):          # Volt at a laptop looks across the room to a window with a tree
    stopwatch(g, 200, 730, 56, clamp(u / 3.5), GOLD)
    with sat(g, 200, 830, out_back(I.at('minutes', .5))):
        g.pill(0, 0, 150, 48, PANEL, '20 MIN', '#FFFFFF', 24)
    laptop(g, 230, 1130, .6, I.t, .7)
    mascots.draw(g, 'volt', 400, 1000, 200, I.t, 'idle', look=(1, -.3))
    # window
    g.rrect(620, 720, 240, 300, 18); g.fill('#7FC8F0')
    g.rrect(620, 960, 240, 60, 0); g.fill('#4FA36A')
    tree(g, 740, 975, .9)
    g.rrect(620, 720, 240, 300, 18); g.stroke('#F4F7F8', 12)
    g.ctx.move_to(740, 720); g.ctx.line_to(740, 1020); g.stroke('#F4F7F8', 8)
    q = I.at('look', .8)
    if q > 0:
        g.ctx.move_to(440, 920); g.ctx.curve_to(500, 820, 560, 820, lerp(440, 610, q), lerp(920, 860, q))
        g.stroke(GOLD, 6, .9, dash=[14, 12])
    with sat(g, 520, 790, out_back(I.at('feet', .5))):
        g.pill(0, 0, 150, 50, GOLD, '20 FT', INK, 26)
    with sat(g, 740, 1080, out_back(I.at('seconds', .5))):
        g.pill(0, 0, 150, 50, TEAL, '20 SEC', INK, 24)
    badge(g, I, 'EARLY', stem='every')


def s9(g, u, I):          # night: a phone glows blue at a body-clock dial whose hand slides later
    g.card(120, 660, 760, 520, NIGHT, 40, border=EDGE)
    g.moon(780, 740, 40)
    for sx, sy in ((200, 720), (320, 760), (600, 700), (680, 780)):
        g.sparkle(sx, sy, 8, '#FFFFFF', .6 + .4 * math.sin(I.t * 3 + sx))
    phone(g, 290, 960, .7)
    for k in range(3):
        wave(g, 360, 930 + k * 30, 520, 950 + k * 10, I.t + k * .3, BLUE, 5, .8, amp=8)
    cx_, cy_, r = 660, 960, 115
    g.circle(cx_, cy_, r); g.fill(DEEP)
    g.circle(cx_, cy_, r); g.stroke(GOLD, 8)
    for k in range(12):
        ang = k / 12 * math.tau
        g.ctx.move_to(cx_ + math.cos(ang) * r * .78, cy_ + math.sin(ang) * r * .78)
        g.ctx.line_to(cx_ + math.cos(ang) * r * .9, cy_ + math.sin(ang) * r * .9); g.stroke('#FFFFFF', 5, .7)
    d = I.at('delay', 1.2)
    a0 = -math.pi / 2 - math.tau / 12 * 2
    ang = a0 + math.tau / 12 * 2.5 * d
    if d > 0:
        g.ctx.move_to(cx_, cy_); g.ctx.arc(cx_, cy_, r * .7, a0, ang); g.ctx.close_path(); g.fill(CORAL, .35)
    g.ctx.move_to(cx_, cy_); g.ctx.line_to(cx_ + math.cos(ang) * r * .72, cy_ + math.sin(ang) * r * .72); g.stroke(CORAL, 10)
    g.circle(cx_, cy_, 12); g.fill('#FFFFFF')
    g.text(cx_, cy_ + r + 40, 'BODY CLOCK', 24, '#FFFFFF', which='body', a=.85)
    with sat(g, 300, 1130, out_back(d)):
        g.pill(0, 0, 170, 50, CORAL, 'LATER', INK, 26)
    badge(g, I, 'STRONG', stem='blue')


def s10(g, u, I):         # six sleep-trial cards: three better, three no change
    p = max(ease(prog(u, 0, .6)), .001)
    for k in range(6):
        q = clamp(p * 1.6 - k * .1)
        x = 150 + k * 136 + (24 if k > 2 else -24)
        trial_card(g, x, 860, out_back(q) * 1.15, PAPER, 'check' if k < 3 else 'same')
    sp = I.at('split', .6)
    if sp > 0:
        g.ctx.move_to(CX, 760); g.ctx.line_to(CX, lerp(760, 1000, sp)); g.stroke(GOLD, 6, .9, dash=[12, 10])
    g.text(286, 1010, 'BETTER SLEEP', 26, '#FFFFFF', which='body')
    g.text(694, 1010, 'NO CHANGE', 26, '#FFFFFF', which='body')
    with sat(g, CX, 1110, out_back(sp)):
        g.pill(0, 0, 200, 62, GOLD, '3 vs 3', INK, 32)
    badge(g, I, 'EARLY', stem='trials')


def s11(g, u, I):         # a phone dims as a slider slides down; bedtime clock card
    d = ease(prog(u, .4, 2.6))
    phone(g, 300, 900, .95, lerp(1, .25, d))
    g.rrect(440, 780, 26, 240, 13); g.fill(EDGE)
    ky = lerp(790, 1000, d)
    g.rrect(440, ky, 26, 1010 - ky, 13); g.fill(GOLD, .8)
    g.circle(453, ky, 22); g.fill('#FFFFFF')
    g.sun(453, 750, 14, I.t, GOLD)
    g.card(560, 700, 300, 340, DEEP, 30, border=EDGE)
    g.moon(710, 790, 46)
    g.rrect(605, 900, 210, 70, 20); g.fill('#3D6E8C')
    g.rrect(605, 880, 70, 40, 14); g.fill(PAPER)
    g.rrect(600, 965, 16, 40, 4); g.fill('#3D6E8C')
    g.rrect(804, 965, 16, 40, 4); g.fill('#3D6E8C')
    with sat(g, 710, 1090, out_back(I.at('two', .5))):
        g.pill(0, 0, 260, 56, GOLD, '2-3 H BEFORE', INK, 26)
    with sat(g, 300, 1130, out_back(I.at('bright', .5))):
        g.pill(0, 0, 220, 52, PANEL, 'DIM IT', '#FFFFFF', 26)
    badge(g, I, 'MIXED', stem='suggests')


def s12(g, u, I):         # the question: Volt in glasses, HELPED vs NO CHANGE, Not medical advice
    p = ease(prog(u, .1, .5))
    q = ease(prog(u, .35, .75))
    for k, (lab, col, mark, pr) in enumerate((('HELPED', TEAL, 'check', p), ('NO CHANGE', GREY, 'same', q))):
        y = 760 + k * 200
        with sat(g, 300, y, out_back(max(pr, .001))):
            g.rrect(-170, -70, 340, 140, 30); g.fill(DEEP)
            g.rrect(-170, -70, 340, 140, 30); g.stroke(col, 6)
            if mark == 'check':
                g.check(-110, 0, .8, TEAL)
            else:
                g.rrect(-136, -16, 52, 10, 5); g.fill('#B8C4C8')
                g.rrect(-136, 8, 52, 10, 5); g.fill('#B8C4C8')
            g.text(30, 12, lab, 32, '#FFFFFF', which='body')
    mascots.draw(g, 'volt', 710, 990, 290, I.t, 'think')
    volt_specs(g, 710, 990, 290, I.t)
    g.qmark(820, 760, 90, GOLD, a=.5 + .5 * math.sin(I.t * 4))
    g.rrect(CX - 170, 532, 340, 50, 25); g.fill(INK, .8)
    g.text(CX, 567, 'Not medical advice', 30, '#FFFFFF', which='body', a=.9)


SHOTS = {i: f for i, f in enumerate((s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12))}
