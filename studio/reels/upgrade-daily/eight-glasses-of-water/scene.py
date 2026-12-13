"""Upgrade Daily #8: Do you really need eight glasses of water? Visual zone y 560-1180, centre x 490, art inside x 100-900."""
import math
from contextlib import contextmanager

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, shade

CX = 490
TEAL = '#2EF2D0'
GOLD = '#FFC857'
CORAL = '#FF9A7A'
SKY = '#7FB8FF'
WATER = '#5CC8FF'
INK = '#021A1C'
DEEP = '#0B3D42'
PANEL = '#0E4A50'
EDGE = '#1E6B6E'
PAPER = '#E8F1F2'
FIG = '#8FB3B8'
COFFEE = '#7A4E2D'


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


def glass(g, x, y, s=1.0, lvl=.72, t=0.0, col=WATER, a=1.0):
    """A tumbler of water, (x, y) = base centre, about 170 px tall at s=1."""
    H, wt, wb = 170, 64, 50
    with sat(g, x, y, s, alpha=a):
        g.ellipse(0, 4, wb + 14, 10); g.fill('#000000', .25)
        g.poly([(-wt, -H), (wt, -H), (wb, 0), (-wb, 0)]); g.fill(PAPER, .13)
        top = -H * lvl
        k = lvl
        xl, xr = -lerp(wb, wt, k) + 4, lerp(wb, wt, k) - 4
        pts = [(-wb + 4, -4)]
        for i in range(13):
            f = i / 12
            pts.append((lerp(xl, xr, f), top + 4 * math.sin(f * 7 + t * 3)))
        pts.append((wb - 4, -4))
        g.poly(pts)
        g.paint(g.lgrad(0, top, 0, 0, [(0, shade(col, .25)), (1, shade(col, -.25))]))
        g.ctx.move_to(xl, top + 2); g.ctx.line_to(xr, top + 2); g.stroke('#FFFFFF', 3, .55)
        g.poly([(-wt, -H), (wt, -H), (wb, 0), (-wb, 0)]); g.stroke(PAPER, 6, .9)
        g.ctx.move_to(-wt + 16, -H + 18); g.ctx.line_to(-wb + 14, -24); g.stroke('#FFFFFF', 6, .35)


def stamp(g, x, y, text, p, col=CORAL, w=340, size=40, rot=-.12):
    if p <= 0:
        return
    with sat(g, x, y, lerp(1.6, 1, out_back(p)), rot=rot, alpha=clamp(p * 2)):
        g.rrect(-w / 2, -44, w, 88, 14); g.fill(INK, .55)
        g.rrect(-w / 2, -44, w, 88, 14); g.stroke(col, 8)
        g.text(0, size * .36, text, size, col)


def sheet(g, x, y, w, h, hi_row=None, hi_p=0.0, hi_col=GOLD, hi_text=''):
    """A typed guideline page; row hi_row gets a highlighter sweep with text on it."""
    g.card(x, y, w, h, PAPER, 22)
    g.rrect(x, y, w, 70, 22); g.fill(SKY)
    g.rrect(x, y + 40, w, 30, 0); g.fill(SKY)
    g.text(x + w / 2, y + 48, 'NUTRITION GUIDE  1940s', 26, INK, which='body')
    for r in range(6):
        yy = y + 110 + r * 52
        if r == hi_row and hi_p > 0:
            g.rrect(x + 26, yy - 10, (w - 52) * hi_p, 46, 8); g.fill(hi_col, .9)
            g.text(x + w / 2, yy + 23, hi_text, 28, INK, a=clamp(hi_p * 2 - .6))
        else:
            g.rrect(x + 30, yy, (w - 60) * (.9 - (r % 3) * .12), 20, 10); g.fill('#9FB3B6', .8)


def plate_food(g, x, y, t, s=1.0):
    with sat(g, x, y, s):
        g.shadow(0, 34, 180, 22, .3)
        g.ellipse(0, 0, 180, 60); g.fill(PAPER)
        g.ellipse(0, -4, 130, 40); g.fill('#FFFFFF')
        # watermelon wedge
        g.ctx.move_to(-110, -10); g.ctx.arc(-50, -10, 60, math.pi, 2 * math.pi); g.ctx.close_path(); g.fill('#5FD38D')
        g.ctx.move_to(-102, -10); g.ctx.arc(-50, -10, 52, math.pi, 2 * math.pi); g.ctx.close_path(); g.fill('#FF5D73')
        for k in range(4):
            g.ellipse(-80 + k * 20, -28 - (k % 2) * 10, 3, 6); g.fill(INK)
        # orange
        g.circle(60, -40, 46); g.fill('#FF9F2E')
        g.circle(46, -54, 12); g.fill('#FFFFFF', .3)
        g.ellipse(66, -86, 14, 7); g.fill('#5FD38D')


def gauge(g, x, y, r, v, col=TEAL, label=''):
    """Top semicircle gauge, v 0..1."""
    g.ctx.new_sub_path(); g.ctx.arc(x, y, r, math.pi, 2 * math.pi); g.stroke(EDGE, 28)
    if v > 0:
        g.ctx.new_sub_path(); g.ctx.arc(x, y, r, math.pi, math.pi * (1 + v)); g.stroke(col, 28)
    a = math.pi * (1 + v)
    g.ctx.move_to(x, y); g.ctx.line_to(x + math.cos(a) * r * .8, y + math.sin(a) * r * .8); g.stroke(PAPER, 10)
    g.circle(x, y, 16); g.fill(PAPER)
    if label:
        g.text(x, y + 60, label, 34, '#FFFFFF', which='body')


def limb(g, x0, y0, x1, y1, w, col):
    g.ctx.move_to(x0, y0); g.ctx.line_to(x1, y1); g.stroke(col, w)


def figure(g, x, y, h, pose='stand', t=0.0, col=FIG, a=1.0):
    """Faceless rounded figure, (x, y) = feet centre. pose: stand, run."""
    s = h / 600
    with g.at(x, y, s, alpha=a):
        dark = shade(col, -.18)
        sw = math.sin(t * 8) if pose == 'run' else 0.0
        hip = (0, -270)
        for side in (-1, 1):
            ang = side * .55 * sw
            kx, ky = hip[0] + math.sin(ang) * 140, hip[1] + math.cos(ang) * 140
            fx, fy = kx + math.sin(ang - .3 * abs(sw)) * 130, ky + 130
            limb(g, hip[0], hip[1], kx, ky, 58, dark)
            limb(g, kx, ky, fx, min(fy, -14), 54, dark)
            g.ellipse(fx + 18, -12, 44, 16); g.fill(TEAL if pose == 'run' else dark)
        lean = .12 if pose == 'run' else 0
        with g.at(0, -240, 1, rot=lean):
            g.rrect(-80, -270, 160, 270, 66); g.fill(col)
            for side in (-1, 1):
                ang = -side * .7 * sw
                limb(g, side * 62, -230, side * 62 + math.sin(ang) * 170 + side * 12, -230 + math.cos(ang) * 150, 40, shade(col, -.06))
            g.circle(0, -335, 66); g.fill(col)


def mug(g, x, y, s, t, kind='coffee'):
    with sat(g, x, y, s):
        g.ellipse(0, 4, 80, 12); g.fill('#000000', .25)
        if kind == 'tea':
            g.ellipse(0, 0, 110, 18); g.fill(PAPER)               # saucer
            g.ctx.move_to(-80, -100); g.ctx.curve_to(-80, -10, 80, -10, 80, -100); g.ctx.close_path(); g.fill(PAPER)
            g.ellipse(0, -100, 80, 16); g.fill('#C98A3A')
            g.ctx.new_sub_path(); g.ctx.arc(92, -66, 22, -math.pi / 2, math.pi / 2); g.stroke(PAPER, 10)
        else:
            g.rrect(-66, -150, 132, 150, 20); g.fill(PAPER)
            g.ellipse(0, -150, 66, 14); g.fill(COFFEE)
            g.ctx.new_sub_path(); g.ctx.arc(70, -84, 34, -math.pi / 2, math.pi / 2); g.stroke(PAPER, 14)
            g.rrect(-66, -100, 132, 16, 0); g.fill(TEAL, .8)
        top = -118 if kind == 'tea' else -168
        for k in range(3):
            ph = (t * .5 + k / 3) % 1
            g.ctx.move_to(-30 + k * 30, top)
            g.ctx.curve_to(-50 + k * 30, top - 30, -10 + k * 30, top - 50, -30 + k * 30, top - 80 * ph - 20)
            g.stroke('#FFFFFF', 5, .4 * math.sin(ph * math.pi))


def vessel(g, x, y, w, h, n, t, label, col=WATER, lab_col=PAPER):
    """A blood-vessel cutaway holding n gold sodium dots."""
    with g.clip_rect(x, y, w, h, h / 2):
        g.rrect(x, y, w, h, h / 2)
        g.paint(g.lgrad(0, y, 0, y + h, [(0, shade(col, .1)), (1, shade(col, -.35))]))
        for k in range(n):
            fx = ((k * 0.618 + t * .08) % 1)
            fy = .2 + .6 * ((k * 0.37) % 1)
            g.circle(x + fx * w, y + fy * h, 14); g.fill(GOLD)
    g.rrect(x, y, w, h, h / 2); g.stroke('#FF8FA3', 10)
    g.text(x + w / 2, y - 22, label, 30, lab_col, which='body')


def bottle(g, x, y, s):
    with sat(g, x, y, s):
        g.rrect(-44, -190, 88, 190, 26); g.fill(SKY, .9)
        g.rrect(-28, -224, 56, 40, 10); g.fill(TEAL)
        g.rrect(-44, -120, 88, 70, 0); g.fill(PAPER, .5)


def phone(g, x, y, s, t):
    with sat(g, x, y, s):
        g.rrect(-62, -200, 124, 200, 22); g.fill('#1A2A2E')
        g.rrect(-52, -186, 104, 172, 14); g.fill(PANEL)
        g.droplet(0, -110, 24, WATER)
        g.rrect(-36, -52, 72 * (.6 + .1 * math.sin(t)), 12, 6); g.fill(TEAL)


# ---------------------------------------------------------------- shots
def s0(g, u, I):          # poster: eight glasses, a gold 8 x 8? stamp, Volt pointing
    g.glow(400, 900, 330, WATER, .14)
    for k in range(8):
        r, c = divmod(k, 4)
        glass(g, 175 + c * 135 + r * 40, 900 + r * 220, .9, .7 + .04 * math.sin(k), I.t + k)
    with sat(g, 425, 900, 1, rot=-.1):
        g.rrect(-190, -50, 380, 100, 16); g.fill(INK, .7)
        g.rrect(-190, -50, 380, 100, 16); g.stroke(GOLD, 8)
        g.text(0, 22, '8 x 8 ?', 64, GOLD)
    mascots.draw(g, 'volt', 830, 960, 170, I.t, 'point')
    g.qmark(840, 770, 90, GOLD, a=.6 + .4 * math.sin(I.t * 3))
    badge(g, I, 'STRONG', stem='study')


def s1(g, u, I):          # an old guideline page: 1 mL per calorie
    p = I.at('milliliter', .8)
    sheet(g, 120, 680, 440, 440, 1, p, GOLD, '1 mL PER CALORIE')
    g.droplet(780, 800, 46, WATER)
    g.text(780, 900, '1 mL', 40, '#FFFFFF')
    g.text(780, 960, 'per', 30, '#FFFFFF', which='body', a=.8)
    g.flame(780, 1090, .55, I.t)
    g.text(780, 1150, '1 CALORIE', 30, '#FFFFFF', which='body')
    badge(g, I, 'MIXED', stem='come')


def s2(g, u, I):          # the next line: MOST IS IN FOOD, arrow to a plate of food
    sheet(g, 120, 680, 440, 440, 1, 1.0, GOLD, '1 mL PER CALORIE')
    p = I.at('next', .9)
    with g.clip_rect(120, 680, 440, 440, 22):
        yy = 680 + 110 + 2 * 52
        if p > 0:
            g.rrect(146, yy - 10, 388 * p, 46, 8); g.fill(TEAL, .95)
            g.text(340, yy + 23, 'MOST IS IN FOOD', 28, INK, a=clamp(p * 2 - .6))
    q = I.at('food', .6)
    g.arrow(570, 930, lerp(570, 640, q) + 1, 960, TEAL, 10, 30, a=clamp(q * 2))
    plate_food(g, 770, 1040, I.t, .85)
    for k in range(5):
        ph = (I.t * .4 + k * .2) % 1
        g.droplet(700 + k * 34, 960 - ph * 160, 10, WATER, .8 * math.sin(ph * math.pi) * clamp(q * 2))
    badge(g, I, 'STRONG', stem='line')


def s3(g, u, I):          # a magnifier sweeps over empty study slots: NO STUDY FOUND
    for k in range(5):
        x = 150 + k * 150
        g.rrect(x, 760, 120, 160, 14); g.stroke(PAPER, 5, .5, dash=[14, 10])
        g.text(x + 60, 860, '?', 60, PAPER, a=.3)
    p = ease(prog(u, .05, .85))
    mx = lerp(200, 790, p)
    with sat(g, mx, 840, 1):
        g.circle(0, 0, 84); g.fill('#FFFFFF', .12)
        g.circle(0, 0, 84); g.stroke(GOLD, 14)
        with sat(g, 0, 0, 1, rot=.8):
            g.rrect(84, -14, 120, 28, 12); g.fill(GOLD)
    with sat(g, CX, 1080, out_back(I.at('study', .5))):
        g.pill(0, 0, 400, 70, CORAL, 'NO STUDY FOUND', INK, 34)
    badge(g, I, 'STRONG', stem='kidney')


def s4(g, u, I):          # a THIRST gauge as the guide; Volt with a droplet thought
    v = .25 + .45 * ease(prog(u, .1, .9)) + .03 * math.sin(I.t * 3)
    gauge(g, 360, 1000, 200, v, TEAL, 'THIRST')
    g.droplet(360, 900, 30, WATER)
    mascots.draw(g, 'volt', 790, 980, 150, I.t, 'idle')
    for k, (dx, dy, r) in enumerate(((-40, -120, 10), (-20, -150, 15))):
        g.circle(790 + dx, 980 + dy - 20, r); g.fill(PAPER, .8)
    g.circle(800, 760, 56); g.fill(PAPER, .9)
    g.droplet(800, 768, 24, WATER)
    with sat(g, 360, 700, out_back(I.at('guide', .5))):
        g.pill(0, 0, 260, 62, TEAL, 'YOUR GUIDE', INK, 30)
    badge(g, I, 'STRONG', stem='healthy')


def s5(g, u, I):          # a scale of blood concentration: thirst at under 2%, dehydration at 5%+
    x0, x1, y = 160, 860, 980
    sc = lambda v: x0 + v / 6 * (x1 - x0)
    g.text(CX, 720, 'BLOOD CONCENTRATION RISE', 28, '#FFFFFF', which='body', a=.85)
    g.rrect(x0, y - 14, x1 - x0, 28, 14); g.fill(EDGE)
    p = ease(prog(u, .0, .8))
    g.rrect(x0, y - 14, (x1 - x0) * p, 28, 14)
    g.paint(g.lgrad(x0, 0, x1, 0, [(0, TEAL), (.45, GOLD), (1, CORAL)]))
    for v in range(7):
        g.text(sc(v), y + 60, f'{v}%', 28, '#FFFFFF', which='body', a=.7)
    q = max(I.at('thirst', .5), ease(prog(u, 0, .25)))
    with sat(g, sc(1.5), y - 110, out_back(q)):
        g.pill(0, 0, 190, 60, TEAL, 'THIRST', INK, 30)
        g.arrow(0, 32, 0, 80, TEAL, 6, 20)
    r = I.at('dehydration', .5)
    with sat(g, sc(5), y - 110, out_back(r)):
        g.pill(0, 0, 250, 60, CORAL, 'DEHYDRATED', INK, 28)
        g.arrow(0, 32, 0, 80, CORAL, 6, 20)
    with sat(g, sc(3.2), y + 140, out_back(I.at('early', .5))):
        g.pill(0, 0, 300, 58, GOLD, 'THIRST COMES FIRST', INK, 26)
    badge(g, I, 'STRONG', stem='thirst')


def s6(g, u, I):          # donut: about 80% from drinks, 20% from food
    cx, cy, r = 360, 900, 170
    p = ease(prog(u, 0, .6))
    g.ctx.new_sub_path(); g.ctx.arc(cx, cy, r, -math.pi / 2, -math.pi / 2 + .8 * math.tau * p); g.stroke(WATER, 70)
    q = max(I.at('fifth', .6), 0)
    if q > 0:
        g.ctx.new_sub_path(); g.ctx.arc(cx, cy, r, -math.pi / 2 + .8 * math.tau, -math.pi / 2 + (.8 + .2 * q) * math.tau)
        g.stroke(GOLD, 70 + 10 * q)
    g.text(cx, cy + 16, 'WATER', 34, '#FFFFFF', which='body')
    g.text(cx, cy + 56, 'IN', 24, '#FFFFFF', which='body', a=.7)
    with sat(g, 740, 760, 1):
        g.pill(0, 0, 220, 60, WATER, '~80% DRINKS', INK, 26)
    with sat(g, 740, 880, out_back(q)):
        g.pill(0, 0, 220, 60, GOLD, '~20% FOOD', INK, 26)
    with sat(g, 740, 1060, out_back(I.at('food', .5))):
        plate_food(g, 0, 0, I.t, .7)
    badge(g, I, 'STRONG', stem='fifth')


def s7(g, u, I):          # water, coffee and tea all get a check
    glass(g, 220, 1040, 1.15, .72, I.t)
    mug(g, 490, 1040, 1.1, I.t, 'coffee')
    mug(g, 760, 1040, 1.1, I.t, 'tea')
    for x, lab, stem in ((220, 'WATER', None), (490, 'COFFEE', 'coffee'), (760, 'TEA', 'tea')):
        g.text(x, 1110, lab, 30, '#FFFFFF', which='body')
        c = 1.0 if stem is None else I.at(stem, .5)
        if c > 0:
            with sat(g, x, 740, out_back(c)):
                g.circle(0, 0, 40); g.fill(TEAL)
                g.check(0, 2, .8, INK)
    badge(g, I, 'STRONG', stem='coffee')


def s8(g, u, I):          # one small study (26 men): focus bar dips slightly
    g.card(140, 690, 300, 400, PAPER, 22)
    g.rrect(230, 670, 120, 44, 12); g.fill('#9FB3B6')
    g.text(290, 790, '1 SMALL', 36, INK)
    g.text(290, 840, 'STUDY', 36, INK)
    for k in range(3):
        g.rrect(180, 890 + k * 50, 220 - (k % 2) * 60, 18, 9); g.fill(TEAL, .7)
    with sat(g, 290, 1050, 1):
        g.pill(0, 0, 200, 56, CORAL, '26 MEN', INK, 28)
    # focus meter
    bx, by, bw, bh = 640, 700, 120, 380
    g.rrect(bx, by, bw, bh, 24); g.fill(EDGE)
    d = I.at('dip', .9)
    lvl = lerp(.9, .78, d) + .01 * math.sin(I.t * 4)
    g.rrect(bx, by + bh * (1 - lvl), bw, bh * lvl, 24)
    g.paint(g.vgrad(by, by + bh, [(0, TEAL), (1, shade(TEAL, -.4))]))
    g.ctx.move_to(bx - 20, by + bh * .1); g.ctx.line_to(bx + bw + 20, by + bh * .1); g.stroke(PAPER, 4, .6, dash=[10, 8])
    g.text(bx + bw / 2, by + bh + 50, 'FOCUS', 30, '#FFFFFF', which='body')
    with sat(g, 760, 870, out_back(d)):
        g.pill(0, 0, 220, 56, GOLD, 'SLIGHT DIP', INK, 26)
    badge(g, I, 'EARLY', stem='mild')


def s9(g, u, I):          # TIRED and TENSE bars nudge up; Volt low on charge
    for j, (lab, stem) in enumerate((('TIRED', 'tired'), ('TENSE', 'tense'))):
        y = 780 + j * 170
        g.text(150, y - 26, lab, 34, '#FFFFFF', align='l')
        g.rrect(150, y, 420, 40, 20); g.fill(EDGE)
        q = I.at(stem, .8)
        g.rrect(150, y, 420 * lerp(.4, .62, q), 40, 20); g.fill(CORAL if j == 0 else GOLD)
        if q > 0:
            g.arrow(600, y + 34, 600, y - 6, CORAL if j == 0 else GOLD, 8, 22, a=clamp(q * 2))
    mascots.draw(g, 'volt', 790, 960, 160, I.t, 'sleep')
    for k in range(3):
        ph = (I.t * .4 + k / 3) % 1
        g.text(840 + k * 20 + ph * 30, 790 - ph * 90, 'z', 30 + k * 8, PAPER, a=math.sin(ph * math.pi) * .8)
    g.text(360, 1110, 'MILDLY DEHYDRATED', 28, '#FFFFFF', which='body', a=.8)
    badge(g, I, 'EARLY', stem='those')


def s10(g, u, I):         # sun and a faceless runner throwing off sweat: needs rise
    g.sun(220, 760, 70, I.t)
    g.ctx.move_to(120, 1110); g.ctx.line_to(860, 1110); g.stroke(EDGE, 10)
    figure(g, 480, 1100, 360, 'run', I.t)
    for k in range(6):
        ph = (I.t * .9 + k / 6) % 1
        ang = -2.2 + k * .35
        g.droplet(480 + math.cos(ang) * (90 + ph * 120), 820 + math.sin(ang) * (60 + ph * 80), 10, WATER, math.sin(ph * math.pi))
    with sat(g, 770, 840, out_back(I.at('needs', .5))):
        g.pill(0, 0, 230, 62, GOLD, 'NEEDS RISE', INK, 28)
        g.arrow(0, 120, 0, 50, GOLD, 10, 28)
    badge(g, I, 'STRONG', stem='heat')


def s11(g, u, I):         # two vessels: NORMAL sodium vs diluted by far too much water
    vessel(g, 140, 760, 700, 120, 14, I.t, 'NORMAL')
    q = I.at('dilutes', .9)
    vessel(g, 140, 990, 700, 120, max(3, int(lerp(14, 4, q))), I.t, 'TOO MUCH WATER', col=shade(WATER, .1))
    g.circle(160, 1170, 10); g.fill(GOLD)
    g.text(180, 1180, 'SODIUM', 24, '#FFFFFF', which='body', align='l', a=.8)
    with sat(g, 765, 935, out_back(I.at('risky', .5))):
        g.pill(0, 0, 240, 56, CORAL, 'TOO DILUTE', INK, 28)
    badge(g, I, 'STRONG', stem='overdrinking')


def s12(g, u, I):         # eight faceless runners, one highlighted: about 1 in 8
    g.ctx.move_to(110, 1100); g.ctx.line_to(880, 1100); g.stroke(EDGE, 8)
    g.text(780, 720, 'FINISH', 30, GOLD, which='body')
    g.rrect(760, 740, 10, 360, 5); g.fill(GOLD, .6)
    p = max(ease(prog(u, 0, .3)), .001)
    q = I.at('eight', .6)
    for k in range(8):
        a = clamp(p * 3 - k * .2)
        col = CORAL if (k == 5 and q > 0) else FIG
        figure(g, 140 + k * 82, 1090, 230, 'run', I.t + k * .7, col=col, a=a)
    with sat(g, 400, 760, out_back(q)):
        g.pill(0, 0, 230, 66, CORAL, '~1 IN 8', INK, 34)
    with sat(g, 400, 840, out_back(I.at('sodium', .5))):
        g.pill(0, 0, 240, 50, PANEL, 'LOW SODIUM', '#FFFFFF', 24)
    badge(g, I, 'MIXED', stem='marathon')


def s13(g, u, I):         # the eight glasses again: NOT A RULE stamp
    for k in range(8):
        glass(g, 150 + k * 92, 1020, .72, .7, I.t + k)
    q = I.at('wrong', .5)
    with sat(g, CX, 760, out_back(q)):
        g.pill(0, 0, 300, 62, TEAL, 'NOT WRONG', INK, 30)
    stamp(g, CX, 1110, 'NOT A RULE', I.at('rule', .5), GOLD, 360, 44, -.06)
    badge(g, I, 'MIXED', stem='glasses')


def s14(g, u, I):         # the question: THIRST / BOTTLE / APP cards, Volt thinking, Not medical advice
    for k, (lab, stem) in enumerate((('THIRST', 'thirst'), ('BOTTLE', 'bottle'), ('APP', 'app'))):
        x = 210 + k * 220
        p = max(I.at(stem, .5), .001)
        with sat(g, x, 860, lerp(.85, 1, out_back(p))):
            g.card(-95, -150, 190, 300, DEEP, 30, border=GOLD if p > .5 else EDGE)
            g.text(0, 120, lab, 30, '#FFFFFF')
            if k == 0:
                g.droplet(0, -10, 42, WATER)
            elif k == 1:
                bottle(g, 0, 70, .55)
            else:
                phone(g, 0, 80, .6, I.t)
    mascots.draw(g, 'volt', 790, 1110, 130, I.t, 'think')
    g.qmark(860, 1040, 70, GOLD, a=.5 + .5 * math.sin(I.t * 4))
    g.rrect(CX - 170, 532, 340, 50, 25); g.fill(INK, .8)
    g.text(CX, 567, 'Not medical advice', 30, '#FFFFFF', which='body', a=.9)


SHOTS = {i: f for i, f in enumerate((s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14))}
