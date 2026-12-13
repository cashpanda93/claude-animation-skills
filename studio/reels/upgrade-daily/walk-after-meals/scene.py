"""Upgrade Daily #3: Why a walk after meals helps. Visual zone y 560-1180, centre x 490, art inside x 100-955."""
import math
from contextlib import contextmanager

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, shade

CX = 490
TEAL = '#2EF2D0'
GOLD = '#FFC857'
CORAL = '#FF9A7A'
SUGAR = '#FFD86B'
INK = '#021A1C'
DEEP = '#0B3D42'
MUSCLE = '#E8707A'
VESSEL = '#B8394A'
FIG = '#2B6E72'
SKY = '#5C7BA8'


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


def ring(g, x, y, r, frac, col, w=22, start=0.0, a=1.0):
    if frac <= 0:
        return
    g.ctx.new_sub_path()
    g.ctx.arc(x, y, r, -math.pi / 2 + start * math.tau, -math.pi / 2 + (start + frac) * math.tau)
    g.stroke(col, w, a)


def limb(g, x0, y0, x1, y1, w, col):
    g.ctx.move_to(x0, y0); g.ctx.line_to(x1, y1); g.stroke(col, w)


def figure(g, x, y, h, pose='stand', t=0.0, col=FIG, a=1.0):
    """Faceless rounded figure, (x, y) = feet centre. pose: stand, sit, walk."""
    s = h / 600
    with g.at(x, y, s, alpha=a):
        dark = shade(col, -.18)
        if pose == 'sit':
            g.rrect(-120, -250, 220, 30, 12); g.fill('#3A5A5E')                       # seat
            g.rrect(-130, -470, 30, 250, 12); g.fill('#3A5A5E')                       # back
            for dx in (-12, 12):
                limb(g, -40 + dx, -260, 90 + dx, -260, 56, dark)
                limb(g, 90 + dx, -260, 90 + dx, -20, 52, dark)
            g.rrect(-90, -500, 150, 250, 64); g.fill(col)
            limb(g, 30, -450, 110, -330, 40, shade(col, -.06))
            g.circle(-12, -560, 66); g.fill(col)
            return
        sw = math.sin(t * 6) if pose == 'walk' else 0.0
        hip = (0, -270)
        for side in (-1, 1):
            ang = side * .42 * sw
            kx, ky = hip[0] + math.sin(ang) * 140, hip[1] + math.cos(ang) * 140
            fx, fy = kx + math.sin(ang - .25 * abs(sw)) * 130, ky + 130
            limb(g, hip[0], hip[1], kx, ky, 58, dark)
            limb(g, kx, ky, fx, min(fy, -14), 54, dark)
            g.ellipse(fx + 18, -12, 44, 16); g.fill(TEAL if pose == 'walk' else dark)
        g.rrect(-80, -510, 160, 270, 66); g.fill(col)
        for side in (-1, 1):
            ang = -side * .5 * sw
            limb(g, side * 62, -470, side * 62 + math.sin(ang) * 180 + side * 12, -470 + math.cos(ang) * 180, 40, shade(col, -.06))
        g.circle(0, -575, 66); g.fill(col)


def plate(g, x, y, s=1.0, full=1.0):
    with sat(g, x, y, s):
        g.shadow(0, 30, 170, 22, .3)
        g.ellipse(0, 0, 170, 64); g.fill('#E8F1F2')
        g.ellipse(0, -4, 120, 42); g.fill('#FFFFFF')
        if full > 0:
            g.blob(-40, -14, 30 * full, '#F2B24A')
            g.blob(20, -18, 34 * full, '#7BC46B')
            g.blob(50, -6, 24 * full, '#E86A5A')
        g.rrect(-226, -50, 14, 110, 7); g.fill('#B8C4C6')
        g.rrect(212, -50, 14, 110, 7); g.fill('#B8C4C6')


def cube(g, x, y, r, a=1.0):
    g.glow(x, y, r * 2.2, SUGAR, .35 * a)
    g.rrect(x - r, y - r, r * 2, r * 2, r * .35); g.fill(SUGAR, a)
    g.rrect(x - r * .55, y - r * .55, r * .5, r * .5, r * .15); g.fill('#FFFFFF', .7 * a)


def vessel(g, x0, x1, y, h, t, n=0, flow=1.0):
    """A horizontal blood vessel with n sugar dots streaming through it."""
    g.rrect(x0, y - h / 2, x1 - x0, h, h / 2)
    g.paint(g.vgrad(y - h / 2, y + h / 2, [(0, shade(VESSEL, .2)), (.5, VESSEL), (1, shade(VESSEL, -.25))]))
    g.rrect(x0 + 10, y - h / 2 + 8, x1 - x0 - 20, h * .22, h * .1); g.fill('#FFFFFF', .12)
    for k in range(n):
        ph = (t * .25 * flow + k * .618) % 1
        cube(g, lerp(x0 + 30, x1 - 30, ph), y + (k % 3 - 1) * h * .22, h * .1)


def muscle(g, x, y, s, t, squeeze=0.0):
    """A muscle belly with striations; squeeze makes it bulge and pulse."""
    b = 1 + .12 * squeeze * (.6 + .4 * math.sin(t * 8))
    with sat(g, x, y, s):
        g.rrect(-260, -16, 70, 32, 16); g.fill('#F2E6D8')
        g.rrect(190, -16, 70, 32, 16); g.fill('#F2E6D8')
        g.ctx.save(); g.ctx.scale(1, b)
        g.ellipse(0, 0, 210, 110)
        g.paint(g.vgrad(-110, 110, [(0, shade(MUSCLE, .2)), (1, shade(MUSCLE, -.25))]))
        for k in range(-3, 4):
            g.ctx.move_to(-190, k * 24); g.ctx.curve_to(-80, k * 30, 80, k * 30, 190, k * 24)
        g.stroke(shade(MUSCLE, -.35), 4, .5)
        g.ctx.restore()


def door(g, x, y, w, h, opn, col=TEAL):
    g.rrect(x - w / 2, y - h / 2, w, h, 12); g.fill(INK)
    with g.at(x - w / 2, y, 1, sx=max(.05, 1 - opn), sy=1):
        g.rrect(0, -h / 2, w, h, 12); g.fill(col)
        g.circle(w * .78, 0, 7); g.fill(INK)


def key(g, x, y, s, rot=0.0, col=GOLD):
    with sat(g, x, y, s, rot=rot):
        g.circle(-60, 0, 36); g.fill(col)
        g.circle(-60, 0, 14); g.fill(INK)
        g.rrect(-30, -10, 110, 20, 8); g.fill(col)
        g.rrect(50, 6, 14, 26, 4); g.fill(col); g.rrect(70, 6, 10, 18, 4); g.fill(col)


def curve(g, x0, x1, ybase, peak, p, col, w=10, a=1.0):
    """A post-meal glucose bump drawn to fraction p."""
    pts = []
    n = max(2, int(60 * p))
    for k in range(n + 1):
        f = k / 60
        pts.append((lerp(x0, x1, f), ybase - peak * math.exp(-((f - .35) / .18) ** 2)))
    g.smooth(pts); g.stroke(col, w, a)
    return pts[-1]


def chart_axes(g, x0, x1, y0, y1, ylab='BLOOD SUGAR'):
    g.ctx.move_to(x0, y1); g.ctx.line_to(x0, y0); g.ctx.line_to(x1, y0); g.stroke('#FFFFFF', 4, .6)
    with g.at(x0 - 28, (y0 + y1) / 2, 1, rot=-math.pi / 2):
        g.text(0, 0, ylab, 26, '#FFFFFF', which='body', a=.7)


def sneaker(g, x, y, s):
    with sat(g, x, y, s):
        g.ctx.move_to(-90, 20); g.ctx.line_to(-90, -40); g.ctx.curve_to(-40, -50, -10, -10, 40, -6)
        g.ctx.curve_to(90, 0, 100, 20, 96, 30); g.ctx.line_to(-90, 30); g.ctx.close_path()
        g.fill(TEAL)
        g.rrect(-96, 22, 196, 18, 9); g.fill('#FFFFFF')
        for k in range(3):
            g.ctx.move_to(-50 + k * 22, -30 + k * 6); g.ctx.line_to(-34 + k * 22, -18 + k * 6)
        g.stroke(INK, 5)


# ---------------------------------------------------------------- shots
def s0(g, u, I):          # poster: a meal, a gold SIT spike flattening into a teal WALK curve, Volt striding
    x0, x1, yb = 160, 920, 930
    g.rrect(120, 610, 830, 360, 30); g.fill(INK, .6)
    chart_axes(g, x0, x1, yb, 640)
    curve(g, x0, x1, yb, 270, 1.0, GOLD, 12, .95)
    curve(g, x0, x1, yb, 100, 1.0, TEAL, 14)
    g.pill(430, 640, 150, 56, GOLD, 'SIT', INK, 32)
    g.pill(720, 790, 170, 56, TEAL, 'WALK', INK, 32)
    for j in range(6):
        ph = (I.t * .6 + j / 6) % 1
        cube(g, lerp(370, 610, ph), 1080 - 90 * math.sin(ph * math.pi), 11, a=.9 * math.sin(ph * math.pi))
    plate(g, 270, 1120, .62)
    x = 700 + 30 * math.sin(I.t * 1.5)
    for k in range(3):
        g.ctx.move_to(x - 150 - k * 26, 1050 + k * 30); g.ctx.line_to(x - 100 - k * 26, 1050 + k * 30); g.stroke('#FFFFFF', 7, .5)
    mascots.draw(g, 'volt', x, 1070, 210, I.t, 'wow' if I.at('muscles') > .5 else 'idle')
    sneaker(g, x - 34, 1162, .42); sneaker(g, x + 38, 1162, .42)


def s1(g, u, I):          # a meal empties, sugar dots pour into a blood vessel and the gauge climbs
    e = I.at('meal', 1.2)
    plate(g, 260, 760, .9, full=1 - e)
    r = I.at('rises', 1.2)
    vessel(g, 120, 940, 1020, 150, I.t, n=int(3 + 12 * max(e * .5, r)))
    for k in range(4):
        ph = (I.t * .8 + k / 4) % 1
        cube(g, lerp(260, 420, ph), lerp(780, 980, ph), 12, a=e * math.sin(ph * math.pi))
    with sat(g, 720, 770, 1):
        g.rrect(-60, -130, 120, 260, 30); g.fill(INK, .9); g.rrect(-60, -130, 120, 260, 30); g.stroke(GOLD, 5)
        hh = 230 * lerp(.2, .9, r)
        g.rrect(-44, 115 - hh, 88, hh, 20); g.fill(GOLD)
    if r > .3:
        g.arrow(820, 830, 820, 700, GOLD, 12, 34, a=r)
    badge(g, I, 'STRONG', stem='blood')


def cell(g, x, y, r, t, col='#2A6E8C'):
    g.glow(x, y, r * 1.4, col, .3)
    g.blob(x, y, r, col)
    g.circle(x - r * .25, y - r * .2, r * .28); g.fill(shade(col, -.3))


def s2(g, u, I):          # insulin key turns in a cell's lock; sugar slides in
    cell(g, 640, 880, 230, I.t)
    k = I.at('key', .8)
    door(g, 430, 880, 70, 130, I.at('letting', .6), GOLD)
    key(g, lerp(150, 300, k), 880, .9, rot=lerp(0, math.pi / 2, I.at('letting', .5)))
    with sat(g, 230, 760, out_back(I.at('insulin', .5))):
        g.pill(0, 0, 200, 56, GOLD, 'INSULIN', INK, 28)
    p = I.at('cells', .8)
    for j in range(5):
        ph = clamp(p * 1.6 - j * .15)
        cube(g, lerp(250, 640 + (j - 2) * 50, ph), lerp(1080, 880 + (j % 2) * 60 - 30, ph), 16, a=clamp(ph * 3))
    badge(g, I, 'STRONG', stem='insulin')


def s3(g, u, I):          # a working muscle squeezes and pulls sugar in through its own side door
    sq = I.at('working', .6)
    vessel(g, 120, 940, 700, 110, I.t, n=8)
    muscle(g, CX, 960, 1.4, I.t, squeeze=sq)
    d = I.at('door', .6)
    door(g, CX + 150, 880, 54, 90, d, TEAL)
    for j in range(6):
        ph = (I.t * .9 + j / 6) % 1
        a = clamp(d * 1.5) * math.sin(ph * math.pi)
        cube(g, lerp(CX + 150 + (j - 3) * 40, CX + 60 + (j - 3) * 20, ph), lerp(720, 960, ph), 13, a=a)
    with sat(g, 790, 1130, out_back(I.at('own', .5))):
        g.pill(0, 0, 260, 60, TEAL, 'SIDE DOOR', INK, 30)
    badge(g, I, 'STRONG', stem='working')


def s4(g, u, I):          # seven trial cards fan in, each with a seated figure
    for j in range(7):
        p = clamp(I.at('researchers', .3) * 1.0 + I.at('seven', 1.2) * 1.4 - j * .18)
        x = 170 + j * 113
        with sat(g, x, 880, lerp(.4, 1, out_back(p)), alpha=clamp(p * 2)):
            g.card(-50, -120, 100, 220, '#E8F1F2', 18)
            g.rrect(-22, -132, 44, 20, 6); g.fill('#7C8A90')
            for k in range(3):
                g.rrect(-34, -86 + k * 22, 68 - (k % 2) * 20, 9, 4); g.fill(TEAL, .8)
            figure(g, 0, 86, 100, 'sit', col='#2B6E72')
    with sat(g, CX, 1110, out_back(I.at('sat', .5))):
        g.pill(0, 0, 300, 64, GOLD, 'HOURS OF SITTING', INK, 28)
    badge(g, I, 'STRONG', stem='pooled')


def s5(g, u, I):          # three groups: sit, stand, walk
    for x, pose, stem, lab in ((230, 'sit', 'sat', 'SIT'), (CX, 'stand', 'stood', 'STAND'), (760, 'walk', 'walks', 'WALK')):
        p = I.at(stem, .5)
        hot = p > .5
        g.card(x - 120, 640, 240, 470, DEEP if hot else '#082A2E', 30, border=TEAL if hot else '#1E4E52')
        figure(g, x + (25 if pose == 'sit' else 0), 1040, 300, pose, I.t if hot else 0.0, col=FIG if hot else '#1F4E52')
        with sat(g, x, 1150, out_back(p)):
            g.pill(0, 0, 170, 56, TEAL if pose == 'walk' else GOLD if pose == 'stand' else SKY, lab, INK, 28)


def s6(g, u, I):          # a sitting day timeline with short breaks; a stopwatch shows 2 to 5 minutes
    x0, x1, y = 140, 900, 1080
    g.rrect(x0, y - 18, x1 - x0, 36, 18); g.fill(SKY, .6)
    f = ease(prog(u, .1, 2.2))
    for j in range(6):
        bx = lerp(x0 + 60, x1 - 60, j / 5)
        q = clamp(f * 6 - j)
        if q > 0:
            with sat(g, bx, y, out_back(q)):
                g.rrect(-14, -30, 28, 60, 10); g.fill(TEAL)
    g.text(x0, y + 62, 'SITTING', 28, '#FFFFFF', which='body', align='l', a=.8)
    g.text(x1, y + 62, 'BREAKS', 28, TEAL, which='body', align='r')
    p = ease(prog(I.t - I.word('two'), 0, 1.2))
    g.circle(CX, 830, 170); g.fill('#E8F1F2')
    g.circle(CX, 830, 145); g.fill(INK)
    g.rrect(CX - 22, 640, 44, 30, 8); g.fill('#B8C4C6')
    ring(g, CX, 830, 118, lerp(2, 5, p) / 60 * 4, TEAL, w=30)
    g.text(CX, 846, '2-5 min', 44, '#FFFFFF')
    badge(g, I, 'STRONG', stem='many')


def bars(g, I, show_walk, stem_walk=None):
    x0, y0 = 170, 1100
    chart_axes(g, x0 - 20, 900, y0, 640)
    vals = [('SIT', 400, CORAL, 1.0), ('STAND', 330, GOLD, I.at('standing', .9, 7)), ('WALK', 230, TEAL, I.at('walking', .9) if show_walk else 0)]
    for j, (lab, h, col, p) in enumerate(vals):
        x = 260 + j * 240
        if p <= 0:
            continue
        hh = h * out_back(p)
        g.rrect(x - 70, y0 - hh, 140, hh, 20)
        g.paint(g.vgrad(y0 - h, y0, [(0, shade(col, .2)), (1, shade(col, -.15))]))
        g.text(x, y0 + 50, lab, 32, '#FFFFFF', which='body')


def s7(g, u, I):          # bar chart: sitting vs standing, standing a little lower
    bars(g, I, False)
    badge(g, I, 'MIXED', stem='standing')


def s8(g, u, I):          # walking drops lowest, and an insulin mini-gauge drops too
    bars(g, I, True)
    q = I.at('insulin', .8)
    with sat(g, 780, 720, out_back(q)):
        g.card(-110, -80, 220, 160, DEEP, 24, border=TEAL)
        g.text(0, -30, 'INSULIN', 26, '#FFFFFF', which='body')
        g.arrow(0, -10, 0, 60, TEAL, 12, 30)
    if I.at('better') > .5:
        g.check(740, 820, 1.0 * out_back(I.at('better', .5)), TEAL)
    badge(g, I, 'STRONG', stem='light')


def s9(g, u, I):          # a pace dial with the needle resting in EASY; sneakers on a path
    x, y, r = CX, 1010, 290
    for a0, a1, col in ((1.0, 1.36, TEAL), (1.36, 1.66, GOLD), (1.66, 2.0, CORAL)):
        g.ctx.new_sub_path(); g.ctx.arc(x, y, r, a0 * math.pi + .03, a1 * math.pi - .03); g.stroke(col, 44)
    g.text(x - r + 10, y + 60, 'EASY', 34, TEAL)
    g.text(x + r - 10, y + 60, 'FAST', 34, CORAL)
    p = I.at('slow', 1.0)
    ang = lerp(1.82, 1.18, p) * math.pi + .03 * math.sin(I.t * 3)
    g.ctx.move_to(x, y); g.ctx.line_to(x + math.cos(ang) * r * .8, y + math.sin(ang) * r * .8); g.stroke('#FFFFFF', 12)
    g.circle(x, y, 22); g.fill('#FFFFFF')
    gym = I.at('gym', .5)
    with sat(g, 830, 1150, .8 * out_back(gym)):
        g.rrect(-70, -14, 140, 28, 10); g.fill('#B8C4C6')
        g.rrect(-90, -40, 30, 80, 10); g.fill('#7C8A90'); g.rrect(60, -40, 30, 80, 10); g.fill('#7C8A90')
        g.cross(0, 0, 1.6, CORAL)
    sneaker(g, 170, 1150, .6)
    badge(g, I, 'STRONG', stem='slow')


def s10(g, u, I):         # one day circled on a calendar; months beyond carry a question mark
    g.card(150, 650, 480, 470, '#E8F1F2', 30)
    g.rrect(150, 650, 480, 90, 30); g.fill(CORAL)
    g.rrect(150, 700, 480, 40, 0); g.fill(CORAL)
    for k in range(28):
        cx_, cy_ = 200 + (k % 7) * 64, 790 + (k // 7) * 80
        g.circle(cx_, cy_, 18); g.fill('#B8C4C6', .8)
    p = I.at('one', .6)
    if p > 0:
        g.ctx.new_sub_path(); g.ctx.arc(200 + 2 * 64, 790 + 80, 34, 0, math.tau * p); g.stroke(TEAL, 8)
    q = I.at('long', .6)
    with sat(g, 790, 880, out_back(q)):
        g.card(-110, -150, 220, 300, DEEP, 30, border=CORAL)
        g.qmark(0, -10, 140, GOLD)
        g.text(0, 110, 'YEARS?', 30, '#FFFFFF', which='body')
    badge(g, I, 'EARLY', stem='short')


def s11(g, u, I):         # a guidelines card with three checks: sit less, move more, any pace
    g.card(170, 640, 640, 500, '#E8F1F2', 34)
    g.rrect(170, 640, 640, 90, 34); g.fill(DEEP); g.rrect(170, 690, 640, 40, 0); g.fill(DEEP)
    g.text(490, 700, 'GUIDELINES', 40, '#FFFFFF')
    for j, (stem, lab) in enumerate((('sit', 'Sit less'), ('move', 'Move more'), ('any', 'Any pace counts'))):
        y = 800 + j * 110
        p = I.at(stem, .5)
        g.rrect(220, y - 30, 60, 60, 14); g.fill(INK, .15)
        if p > 0:
            g.check(250, y, .8 * out_back(p), '#12A88A')
        g.text(310, y + 14, lab, 44, INK, which='body', align='l', a=clamp(.35 + p))
    mascots.draw(g, 'volt', 860, 1060, 150, I.t, 'wow' if I.at('any') > .5 else 'idle')
    badge(g, I, 'STRONG', stem='guidelines')


def s12(g, u, I):         # echo: Volt strides on, sugar dots stream into a working muscle
    muscle(g, CX, 830, 1.15, I.t, squeeze=1.0)
    s = I.at('soak', .8)
    for j in range(10):
        ph = (I.t * .7 + j / 10) % 1
        ang = j / 10 * math.tau
        rr = lerp(330, 40, ph)
        cube(g, CX + math.cos(ang) * rr, 830 + math.sin(ang) * rr * .6, 12, a=math.sin(ph * math.pi) * (.4 + .6 * s))
    g.glow(CX, 830, 260, TEAL, .3 * s)
    x = 300 + 380 * ease(prog(u, 0, 2.6))
    mascots.draw(g, 'volt', x, 1060, 160, I.t, 'wow' if s > .3 else 'idle')
    sneaker(g, x - 26, 1140, .32); sneaker(g, x + 30, 1140, .32)


def couch(g, x, y, s):
    with sat(g, x, y, s):
        g.rrect(-130, -60, 260, 90, 30); g.fill('#6B4A7E')
        g.rrect(-150, -10, 300, 70, 26); g.fill('#7C5A8E')
        g.rrect(-170, -40, 50, 100, 22); g.fill('#5E3F70'); g.rrect(120, -40, 50, 100, 22); g.fill('#5E3F70')
        g.rrect(-140, 60, 20, 30, 6); g.fill('#3A2A44'); g.rrect(120, 60, 20, 30, 6); g.fill('#3A2A44')


def s13(g, u, I):         # the question: COUCH or STROLL, Volt thinking, Not medical advice
    for x, lab, which in ((280, 'COUCH', 'couch'), (700, 'STROLL', 'stroll')):
        hot = I.at(which, .5)
        with sat(g, x, 800, lerp(1, 1.06, hot)):
            g.card(-170, -200, 340, 380, DEEP, 36, border=TEAL if hot > .5 else '#1E6B6E')
            if which == 'couch':
                couch(g, 0, -20, .9)
            else:
                figure(g, 0, 80, 220, 'walk', I.t)
            g.text(0, 140, lab, 40, '#FFFFFF')
    mascots.draw(g, 'volt', CX, 1080, 190, I.t, 'think')
    g.qmark(CX + 120, 990, 90, GOLD, a=.5 + .5 * math.sin(I.t * 4))
    g.rrect(CX - 170, 532, 340, 50, 25); g.fill(INK, .8)
    g.text(CX, 567, 'Not medical advice', 30, '#FFFFFF', which='body', a=.9)


SHOTS = {0: s0, 1: s1, 2: s2, 3: s3, 4: s4, 5: s5, 6: s6, 7: s7, 8: s8, 9: s9, 10: s10, 11: s11, 12: s12, 13: s13}
