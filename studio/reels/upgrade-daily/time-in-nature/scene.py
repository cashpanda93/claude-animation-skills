"""Upgrade Daily #10: How much time in nature actually helps? Visual zone y 560-1180, centre x 490, art inside x 100-900."""
import math
from contextlib import contextmanager

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, shade

CX = 490
TEAL = '#2EF2D0'
GOLD = '#FFC857'
CORAL = '#FF9A7A'
SKY = '#7FB8FF'
INK = '#021A1C'
DEEP = '#0B3D42'
PANEL = '#0E4A50'
EDGE = '#1E6B6E'
PAPER = '#E8F1F2'
LEAF = '#5FD38D'
LEAF2 = '#3FAE6E'
HILL = '#1F7A55'
HILL2 = '#17603F'
BARK = '#7A5232'
FIG = '#8FB3B8'
WATER = '#5CC8FF'
ROAD = '#3A4448'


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


def tree(g, x, y, s, t=0.0, col=LEAF):
    """A round flat-illustration tree, (x, y) = trunk base."""
    sway = 4 * math.sin(t * 1.2 + x * .01)
    with sat(g, x, y, s):
        g.ellipse(0, 2, 50, 10); g.fill('#000000', .2)
        g.ctx.move_to(-14, 0); g.ctx.line_to(-8, -120); g.ctx.line_to(8, -120); g.ctx.line_to(14, 0); g.ctx.close_path(); g.fill(BARK)
        for dx, dy, r, c in ((-40, -150, 58, shade(col, -.15)), (40, -150, 58, shade(col, -.15)), (0, -200, 72, col), (-20, -170, 50, col)):
            g.circle(dx + sway, dy, r); g.fill(c)
        g.circle(-24 + sway, -222, 22); g.fill('#FFFFFF', .15)


def hills(g, y0, t):
    g.ctx.move_to(100, y0 + 40)
    g.ctx.curve_to(260, y0 - 70, 420, y0 - 20, 520, y0 - 30)
    g.ctx.curve_to(660, y0 - 50, 800, y0 - 100, 900, y0 - 40)
    g.ctx.line_to(900, y0 + 180); g.ctx.line_to(100, y0 + 180); g.ctx.close_path(); g.fill(HILL2)
    g.ctx.move_to(100, y0 + 70)
    g.ctx.curve_to(300, y0 + 10, 520, y0 + 60, 700, y0 + 20)
    g.ctx.curve_to(800, y0 + 5, 860, y0 + 20, 900, y0 + 30)
    g.ctx.line_to(900, y0 + 180); g.ctx.line_to(100, y0 + 180); g.ctx.close_path(); g.fill(HILL)


def ring(g, x, y, r, frac, col, w=22, a=1.0):
    if frac <= 0:
        return
    g.ctx.new_sub_path()
    g.ctx.arc(x, y, r, -math.pi / 2, -math.pi / 2 + frac * math.tau)
    g.stroke(col, w, a)


def limb(g, x0, y0, x1, y1, w, col):
    g.ctx.move_to(x0, y0); g.ctx.line_to(x1, y1); g.stroke(col, w)


def figure(g, x, y, h, pose='stand', t=0.0, col=FIG, a=1.0, flip=1):
    """Faceless rounded figure, (x, y) = feet centre. pose: stand, walk."""
    s = h / 600
    with g.at(x, y, s, alpha=a, sx=s * flip, sy=s):
        dark = shade(col, -.18)
        sw = math.sin(t * 5) if pose == 'walk' else 0.0
        hip = (0, -270)
        for side in (-1, 1):
            ang = side * .4 * sw
            kx, ky = hip[0] + math.sin(ang) * 140, hip[1] + math.cos(ang) * 140
            fx, fy = kx + math.sin(ang - .25 * abs(sw)) * 130, ky + 130
            limb(g, hip[0], hip[1], kx, ky, 58, dark)
            limb(g, kx, ky, fx, min(fy, -14), 54, dark)
            g.ellipse(fx + 18, -12, 44, 16); g.fill(dark)
        g.rrect(-80, -510, 160, 270, 66); g.fill(col)
        for side in (-1, 1):
            ang = -side * .45 * sw
            limb(g, side * 62, -470, side * 62 + math.sin(ang) * 180 + side * 12, -470 + math.cos(ang) * 180, 40, shade(col, -.06))
        g.circle(0, -575, 66); g.fill(col)


def thought(g, x, y, s, scribble, t, col=CORAL):
    """A thought cloud holding a tangled scribble of size scribble 0..1."""
    with sat(g, x, y, s):
        g.circle(-70, 90, 10); g.fill(PAPER, .8)
        g.circle(-50, 60, 16); g.fill(PAPER, .8)
        g.cloud(0, 0, 1.2, PAPER, .92)
        if scribble > .02:
            pts = []
            for k in range(60):
                a = k * .55 + t * 1.5
                r = (30 + 22 * math.sin(k * 1.7)) * scribble
                pts.append((math.cos(a) * r * 1.3, math.sin(a) * r * .8))
            g.smooth(pts); g.stroke(col, 5)


def car(g, x, y, s, col):
    with sat(g, x, y, s):
        g.rrect(-80, -40, 160, 40, 14); g.fill(col)
        g.rrect(-46, -70, 92, 36, 14); g.fill(shade(col, -.1))
        g.rrect(-36, -62, 32, 22, 6); g.fill(SKY, .8)
        g.rrect(4, -62, 32, 22, 6); g.fill(SKY, .8)
        for dx in (-48, 48):
            g.circle(dx, 0, 16); g.fill('#1A1A1A')


def scene_card(g, x, y, w, h, kind, t):
    """Small landscape tiles: park, canal, beach, woods."""
    with g.clip_rect(x, y, w, h, 24):
        g.rrect(x, y, w, h, 0); g.paint(g.vgrad(y, y + h, [(0, '#6FB7E8'), (1, '#BFE4F5')]))
        if kind == 'PARK':
            g.rrect(x, y + h * .62, w, h * .38, 0); g.fill(LEAF2)
            tree(g, x + w * .3, y + h * .72, .5, t)
            g.rrect(x + w * .55, y + h * .64, w * .3, 10, 4); g.fill(BARK)
            g.rrect(x + w * .58, y + h * .66, 8, 24, 2); g.fill(BARK)
            g.rrect(x + w * .8, y + h * .66, 8, 24, 2); g.fill(BARK)
        elif kind == 'CANAL':
            g.rrect(x, y + h * .55, w, h * .45, 0); g.fill(LEAF2)
            g.rrect(x, y + h * .68, w, h * .18, 0); g.fill(WATER)
            g.rrect(x + w * .3 + 10 * math.sin(t), y + h * .66, w * .4, 18, 8); g.fill(CORAL)
        elif kind == 'BEACH':
            g.rrect(x, y + h * .55, w, h * .2, 0); g.fill(WATER)
            g.rrect(x, y + h * .72, w, h * .3, 0); g.fill('#F2D79B')
            g.circle(x + w * .75, y + h * .25, 24); g.fill(GOLD)
        else:
            g.rrect(x, y + h * .7, w, h * .3, 0); g.fill(HILL)
            for k in range(3):
                tree(g, x + w * (.2 + k * .3), y + h * .82, .45, t + k, LEAF if k % 2 else LEAF2)
    g.rrect(x, y, w, h, 24); g.stroke(PAPER, 5, .8)
    g.text(x + w / 2, y + h + 40, kind, 28, '#FFFFFF', which='body')


def bars3(g, vals, labels, cols, base, x0, gap, p, hl=None):
    for j, (v, lab, col) in enumerate(zip(vals, labels, cols)):
        x = x0 + j * gap
        h = v * p
        g.rrect(x - 70, base - h, 140, h, 20); g.fill(col, 1 if hl is None or hl == j else .45)
        g.text(x, base + 46, lab, 28, '#FFFFFF', which='body')
    g.ctx.move_to(x0 - 110, base); g.ctx.line_to(x0 + gap * (len(vals) - 1) + 110, base); g.stroke('#FFFFFF', 4, .6)


# ---------------------------------------------------------------- shots
def s0(g, u, I):          # poster: hills, trees and a winding path, Volt walking, a 2 H / WEEK ring round the sun
    g.glow(700, 760, 220, GOLD, .25)
    hills(g, 960, I.t)
    g.ctx.move_to(330, 1140); g.ctx.curve_to(400, 1060, 600, 1060, 560, 990); g.stroke('#E6D3A3', 36, .85)
    for x, y, s in ((170, 1010, .8), (280, 990, .65), (870, 1080, .6), (650, 1130, .75)):
        tree(g, x, y, s, I.t)
    g.sun(700, 760, 56, I.t)
    ring(g, 700, 760, 130, 1, EDGE, 20)
    ring(g, 700, 760, 130, .8 + .01 * math.sin(I.t * 2), TEAL, 20)
    with sat(g, 470, 760, 1):
        g.pill(0, 0, 220, 58, TEAL, '2 H / WEEK', INK, 28)
    mascots.draw(g, 'volt', 420, 1040, 140, I.t, 'wave')
    badge(g, I, 'MIXED', stem='magic')


def s1(g, u, I):          # a survey clipboard and a field of faceless dots: about 20,000 adults
    g.card(130, 690, 260, 360, PAPER, 22)
    g.rrect(210, 670, 100, 40, 10); g.fill('#9FB3B6')
    g.text(260, 780, 'NATURE', 32, INK)
    g.text(260, 820, 'TIME?', 32, INK)
    for k in range(4):
        g.rrect(165, 860 + k * 44, 24, 24, 5); g.stroke(EDGE, 4)
        g.rrect(205, 866 + k * 44, 140 - (k % 2) * 40, 12, 6); g.fill('#9FB3B6')
        if clamp(ease(prog(u, .2 + k * .12, .35 + k * .12))) > .5:
            g.check(177, 872 + k * 44, .4, TEAL)
    p = max(ease(prog(u, 0, .8)), .001)
    n = 120
    for k in range(n):
        if k / n > p:
            break
        x = 450 + (k % 12) * 36
        y = 700 + (k // 12) * 40
        g.circle(x, y - 8, 9); g.fill(FIG)
        g.rrect(x - 10, y + 2, 20, 18, 8); g.fill(FIG)
    with sat(g, 650, 1130, out_back(I.at('twenty', .5))):
        g.pill(0, 0, 320, 62, GOLD, '19,806 ADULTS', INK, 30)
    badge(g, I, 'MIXED', stem='survey')


def s2(g, u, I):          # bars: no nature / under 2 h / 2 h+, the 2 h+ bar taller
    p = ease(prog(u, 0, .6))
    q = I.at('better', .7)
    bars3(g, [170, 180, lerp(180, 300, q)], ['0', '< 2 H', '2 H+'], [EDGE, SKY, TEAL], 1070, 240, 250, max(p, .01))
    g.text(CX, 700, 'GOOD HEALTH & WELLBEING', 28, '#FFFFFF', which='body', a=.85)
    if q > 0:
        with sat(g, 740, 1070 - 300 - 50, out_back(q)):
            g.circle(0, 0, 36); g.fill(TEAL)
            g.check(0, 2, .7, INK)
    badge(g, I, 'MIXED', stem='two')


def s3(g, u, I):          # same bars, the under-2-hours bar highlighted: NO CLEAR LINK
    bars3(g, [170, 180, 300], ['0', '< 2 H', '2 H+'], [EDGE, SKY, TEAL], 1070, 240, 250, 1, hl=1)
    g.text(CX, 700, 'GOOD HEALTH & WELLBEING', 28, '#FFFFFF', which='body', a=.85)
    q = I.at('less', .5)
    g.ctx.move_to(170, 890); g.ctx.line_to(560, 880); g.stroke(GOLD, 5, clamp(q * 2), dash=[12, 10])
    with sat(g, 370, 840, out_back(max(q, I.at('showed', .5)))):
        g.pill(0, 0, 300, 58, GOLD, 'NO CLEAR LINK', INK, 28)
    badge(g, I, 'MIXED', stem='less')


def s4(g, u, I):          # a benefit curve that levels off around 3-5 hours a week
    x0, y0, x1 = 160, 1090, 860
    g.ctx.move_to(x0, 700); g.ctx.line_to(x0, y0); g.ctx.line_to(x1, y0); g.stroke('#FFFFFF', 4, .6)
    sx = lambda h: x0 + h / 7 * (x1 - x0)
    q = I.at('leveled', 1.0)
    if q > 0:
        g.rrect(sx(3.3), 720, sx(5) - sx(3.3), y0 - 720, 12); g.fill(GOLD, .18 * q)
        with sat(g, (sx(3.3) + sx(5)) / 2, 760, out_back(q)):
            g.pill(0, 0, 190, 54, GOLD, '3-5 H', INK, 28)
    p = ease(prog(u, 0, .7))
    pts = []
    for k in range(int(2 + 68 * p)):
        h = k / 10
        v = 0 if h < 2 else (1 - math.exp(-(h - 2) * 1.2))
        pts.append((sx(h), y0 - 40 - 260 * v))
    if len(pts) > 1:
        g.smooth(pts); g.stroke(TEAL, 9)
    for h in range(0, 8):
        g.text(sx(h), y0 + 44, f'{h}H', 26, '#FFFFFF', which='body', a=.7)
    g.text(x1, y0 + 90, 'PER WEEK', 24, '#FFFFFF', which='body', align='r', a=.7)
    badge(g, I, 'MIXED', stem='benefits')


def s5(g, u, I):          # one long visit = several short ones
    g.text(130, 760, 'ONE LONG VISIT', 30, '#FFFFFF', which='body', align='l')
    p = ease(prog(u, 0, .45))
    g.rrect(130, 790, 600 * p, 60, 20); g.fill(TEAL)
    g.text(130, 960, 'A FEW SHORT ONES', 30, '#FFFFFF', which='body', align='l')
    q = max(I.at('few', .9), ease(prog(u, .2, .6)))
    for k in range(4):
        e = clamp(q * 4 - k)
        if e > 0:
            g.rrect(130 + k * 160, 990, 140 * e, 60, 20); g.fill(SKY)
    for y in (820, 1020):
        g.text(800, y + 14, '2 H', 40, '#FFFFFF')
    m = I.at('ones', .5)
    with sat(g, CX, 1130, out_back(m)):
        g.pill(0, 0, 260, 62, TEAL, '= SAME', INK, 32)
    badge(g, I, 'MIXED', stem='long')


def s6(g, u, I):          # four landscape tiles: park, canal, beach, woods
    for k, kind in enumerate(('PARK', 'CANAL', 'BEACH', 'WOODS')):
        x = 130 + (k % 2) * 380
        y = 680 + (k // 2) * 250
        q = max(ease(prog(u, k * .1, .3 + k * .1)), .001)
        with sat(g, x + 170, y + 90, lerp(.8, 1, out_back(q)), alpha=clamp(q * 2)):
            scene_card(g, -170, -90, 340, 180, kind, I.t)
    with sat(g, 300, 905, out_back(I.at('parks', .5))):
        g.pill(0, 0, 220, 52, TEAL, 'COUNTS TOO', INK, 24)
    badge(g, I, 'MIXED', stem='city')


def s7(g, u, I):          # chicken-and-egg loop between NATURE and HEALTH, a snapshot camera
    p = ease(prog(u, 0, .5))
    for x, lab, col in ((270, 'NATURE', LEAF), (710, 'HEALTH', TEAL)):
        g.circle(x, 880, 110); g.fill(DEEP)
        g.circle(x, 880, 110); g.stroke(col, 8)
        g.text(x, 892, lab, 32, '#FFFFFF')
    g.ctx.new_sub_path(); g.ctx.arc(490, 940, 200, math.pi * 1.25, math.pi * (1.25 + .5 * p)); g.stroke(GOLD, 8)
    q = I.at('healthier', .8)
    if q > 0:
        g.ctx.new_sub_path(); g.ctx.arc_negative(490, 820, 200, math.pi * .75, math.pi * (.75 - .5 * q)); g.stroke(CORAL, 8)
    g.text(490, 700, '?', 70, GOLD)
    with sat(g, 490, 1100, out_back(I.at('snapshot', .5))):
        g.rrect(-70, -44, 140, 88, 16); g.fill(PAPER)
        g.circle(0, 0, 30); g.fill(INK)
        g.circle(0, 0, 18); g.fill(SKY)
        g.rrect(-50, -58, 40, 18, 6); g.fill(PAPER)
    badge(g, I, 'MIXED', stem='snapshot')


def s8(g, u, I):          # a faceless walker on a tree-lined path; the brooding scribble shrinks
    hills(g, 1000, I.t)
    for x, s in ((170, .7), (330, .55), (650, .6), (830, .75)):
        tree(g, x, 1040, s, I.t)
    figure(g, 500, 1120, 240, 'walk', I.t)
    q = I.at('cut', 1.2)
    thought(g, 700, 760, 1, lerp(1, .15, q), I.t)
    with sat(g, 230, 760, 1):
        g.pill(0, 0, 170, 54, GOLD, '90 MIN', INK, 28)
    badge(g, I, 'EARLY', stem='experiment')


def s9(g, u, I):          # the same walk beside traffic; the scribble stays
    g.rrect(100, 900, 800, 110, 0); g.fill(ROAD)
    for k in range(6):
        g.rrect(110 + ((k * 150 + I.t * 120) % 800), 952, 70, 8, 4); g.fill(GOLD, .7)
    car(g, 100 + (I.t * 220) % 900, 950, .85, CORAL)
    car(g, 900 - (I.t * 160 + 300) % 900, 1002, .85, SKY)
    g.rrect(100, 1010, 800, 40, 0); g.fill('#5E6B70')
    figure(g, 480, 1130, 210, 'walk', I.t)
    thought(g, 700, 780, 1, 1, I.t)
    with sat(g, 250, 790, out_back(I.at('didn', .5))):
        g.pill(0, 0, 240, 56, CORAL, 'NO CHANGE', INK, 28)
    badge(g, I, 'EARLY', stem='same')


def s10(g, u, I):         # a stopwatch with the 20-30 minute wedge glowing; stress falls fastest there
    cx, cy, r = 320, 900, 170
    g.circle(cx, cy, r + 20); g.fill(PANEL)
    g.circle(cx, cy, r + 20); g.stroke(PAPER, 10)
    g.rrect(cx - 24, cy - r - 60, 48, 36, 10); g.fill(PAPER)
    q = max(I.at('twenty', .8), .001)
    g.ctx.move_to(cx, cy)
    g.ctx.arc(cx, cy, r, -math.pi / 2 + 20 / 60 * math.tau, -math.pi / 2 + lerp(20, 30, q) / 60 * math.tau)
    g.ctx.close_path(); g.fill(GOLD, .9)
    for k in range(12):
        a = k / 12 * math.tau
        g.ctx.move_to(cx + math.cos(a) * r * .82, cy + math.sin(a) * r * .82)
        g.ctx.line_to(cx + math.cos(a) * r * .95, cy + math.sin(a) * r * .95)
    g.stroke(PAPER, 4, .7)
    a = -math.pi / 2 + ((I.t * 6) % 60) / 60 * math.tau
    g.ctx.move_to(cx, cy); g.ctx.line_to(cx + math.cos(a) * r * .8, cy + math.sin(a) * r * .8); g.stroke(PAPER, 6)
    g.circle(cx, cy, 10); g.fill(PAPER)
    # stress curve
    x0, y0, x1 = 560, 1080, 880
    g.ctx.move_to(x0, 740); g.ctx.line_to(x0, y0); g.ctx.line_to(x1, y0); g.stroke('#FFFFFF', 4, .6)
    pts = [(x0 + k * 8, 770 + 280 * (1 - math.exp(-k / 14))) for k in range(41)]
    g.smooth(pts); g.stroke(CORAL, 8)
    g.text(x0 + 10, 730, 'STRESS', 26, '#FFFFFF', which='body', align='l', a=.8)
    g.text(x1, y0 + 40, 'MINUTES', 24, '#FFFFFF', which='body', align='r', a=.8)
    with sat(g, 320, 1150, out_back(I.at('relief', .5))):
        g.pill(0, 0, 300, 56, GOLD, 'BEST PER MINUTE', INK, 26)
    badge(g, I, 'EARLY', stem='another')


def s11(g, u, I):         # two hospital beds: a window onto trees vs a brick wall
    for j, (x, kind) in enumerate(((290, 'TREES'), (690, 'WALL'))):
        wx, wy, ww, wh = x - 130, 680, 260, 200
        with g.clip_rect(wx, wy, ww, wh, 12):
            if kind == 'TREES':
                g.rrect(wx, wy, ww, wh, 0); g.paint(g.vgrad(wy, wy + wh, [(0, '#6FB7E8'), (1, '#BFE4F5')]))
                for k in range(3):
                    tree(g, wx + 50 + k * 80, wy + wh + 10, .55, I.t + k, LEAF if k % 2 else LEAF2)
            else:
                g.rrect(wx, wy, ww, wh, 0); g.fill('#8A5A44')
                for r in range(9):
                    for c in range(6):
                        g.rrect(wx + c * 50 - (r % 2) * 25, wy + r * 24, 46, 20, 2); g.fill('#A46A4E')
        g.rrect(wx, wy, ww, wh, 12); g.stroke(PAPER, 10)
        g.ctx.move_to(x, wy); g.ctx.line_to(x, wy + wh); g.stroke(PAPER, 6)
        # bed
        g.rrect(x - 150, 990, 300, 50, 14); g.fill(PAPER)
        g.rrect(x - 150, 950, 80, 50, 18); g.fill('#FFFFFF')
        g.rrect(x - 70, 960, 210, 40, 16); g.fill(SKY if j == 0 else '#9FB3B6')
        g.rrect(x - 150, 1040, 14, 60, 6); g.fill('#9FB3B6')
        g.rrect(x + 136, 1040, 14, 60, 6); g.fill('#9FB3B6')
    q = I.at('patients', .6)
    with sat(g, 290, 1140, out_back(q)):
        g.pill(0, 0, 280, 56, TEAL, 'HOME SOONER', INK, 26)
    badge(g, I, 'EARLY', stem='hospital')


def s12(g, u, I):         # the question: a week of tree tiles filling with minutes, Volt thinking, Not medical advice
    for k in range(7):
        x = 160 + k * 95
        g.rrect(x - 40, 760, 80, 110, 14); g.fill(DEEP)
        g.rrect(x - 40, 760, 80, 110, 14); g.stroke(EDGE, 4)
        g.text(x, 745, 'MTWTFSS'[k], 24, '#FFFFFF', which='body', a=.7)
        q = clamp(ease_out(prog(u, .1 + k * .07, .35 + k * .07)))
        if k in (1, 3, 5, 6) and q > 0:
            with sat(g, x, 850, out_back(q)):
                tree(g, 0, 0, .35, I.t + k)
    mins = int(lerp(0, 120, ease(prog(u, .1, .7))))
    g.text(330, 1000, f'{mins} MIN', 60, TEAL)
    mascots.draw(g, 'volt', 760, 1080, 150, I.t, 'think')
    g.qmark(850, 990, 80, GOLD, a=.5 + .5 * math.sin(I.t * 4))
    g.rrect(CX - 170, 532, 340, 50, 25); g.fill(INK, .8)
    g.text(CX, 567, 'Not medical advice', 30, '#FFFFFF', which='body', a=.9)


SHOTS = {i: f for i, f in enumerate((s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12))}
