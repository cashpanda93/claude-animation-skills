"""Upgrade Daily #19: Why strength matters as you age. Visual zone y 560-1180, centre x 490, art inside x 100-900.
Observational evidence badged honestly; no routines, minutes or loads anywhere. Not built around grip strength."""
import math
import random
from contextlib import contextmanager

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, shade

CX = 490
TEAL = '#2EF2D0'
GOLD = '#FFC857'
CORAL = '#FF9A7A'
INK = '#021A1C'
DEEP = '#0B3D42'
PANEL = '#0E4A50'
EDGE = '#1E6B6E'
PAPER = '#E8F1F2'
FIG = '#8FB3B8'
GREY = '#5E6B70'
SILVER = '#DCE3E6'
ILL = '#B79CFF'
WARM = ('#F2B27A', '#E8907A', '#C9A0DC', '#F2D07A', '#9FD3C7')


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


def chip(g, x, y, q, txt, col=PANEL, tcol='#FFFFFF', w=260, h=56, size=25):
    if q <= 0:
        return
    with sat(g, x, y, out_back(q)):
        g.pill(0, 0, w, h, col, txt, tcol, size)


def sticker(g, x, y, s, txt, col=GOLD, rot=-.08, w=168, size=40):
    with sat(g, x, y, s, rot=rot):
        g.rrect(-w / 2, -40, w, 80, 18); g.fill(col)
        g.text(0, size * .36, txt, size, INK)


def stamp(g, x, y, q, txt, col=CORAL, w=380, size=32, rot=-.1):
    if q <= 0:
        return
    with sat(g, x, y, lerp(1.6, 1, out_back(q)), rot=rot, alpha=clamp(q * 2)):
        g.rrect(-w / 2, -44, w, 88, 14); g.fill(INK, .7)
        g.rrect(-w / 2, -44, w, 88, 14); g.stroke(col, 7)
        g.text(0, size * .42, txt, size, col)


def heart(g, x, y, r, col=CORAL, a=1.0):
    g.ctx.move_to(x, y + r * .9)
    g.ctx.curve_to(x - r * 1.4, y - r * .1, x - r * .7, y - r * 1.2, x, y - r * .45)
    g.ctx.curve_to(x + r * .7, y - r * 1.2, x + r * 1.4, y - r * .1, x, y + r * .9)
    g.fill(col, a)


def dumbbell(g, x, y, s, rot=0.0):
    with sat(g, x, y, s, rot=rot):
        g.rrect(-110, -12, 220, 24, 10); g.fill('#B8C4C6')
        for side in (-1, 1):
            g.rrect(side * 110 - 22, -70, 44, 140, 14); g.fill('#5E6B70')
            g.rrect(side * 150 - 16, -50, 32, 100, 12); g.fill('#7C8A90')


def bust(g, x, y, s, col, a=1.0, hair=None):
    """Faceless head-and-shoulders figure; (x, y) = base centre."""
    with sat(g, x, y, s, alpha=a):
        g.ctx.move_to(-80, 0); g.ctx.curve_to(-80, -80, -50, -100, 0, -100)
        g.ctx.curve_to(50, -100, 80, -80, 80, 0); g.ctx.close_path(); g.fill(shade(col, -.15))
        g.circle(0, -145, 48); g.fill(col)
        if hair:
            g.ctx.arc(0, -148, 52, math.pi * 1.02, math.pi * 1.98); g.ctx.close_path(); g.fill(hair)


def study_card(g, x, y, s, col=PAPER, top=TEAL):
    with sat(g, x, y, s):
        g.rrect(-45, -58, 90, 116, 12); g.fill(col, .95)
        g.rrect(-30, -40, 60, 9, 4); g.fill(top)
        for k in range(3):
            g.rrect(-30, -18 + k * 16, 60 - k * 12, 7, 3); g.fill(FIG)
        dumbbell(g, 0, 36, .14)


# Poses for a faceless side-on figure; hip at (0, 0), y down, ~375 px tall at s=1, facing right.
STAND = dict(neck=(0, -150), head=(0, -205), eb=(-14, -78), hb=(-18, -8), ef=(14, -78), hf=(18, -8),
             kb=(-14, 85), fb=(-18, 170), kf=(14, 85), ff=(18, 170))
CURL_DN = dict(STAND, eb=(-12, -76), hb=(-6, -8), ef=(10, -76), hf=(22, -6))
CURL_UP = dict(STAND, eb=(-12, -76), hb=(-6, -8), ef=(12, -74), hf=(58, -126))
SIT = dict(neck=(4, -150), head=(8, -205), eb=(16, -76), hb=(70, -46), ef=(26, -76), hf=(82, -40),
           kb=(76, 4), fb=(70, 88), kf=(86, 0), ff=(84, 86))
LEAN = dict(neck=(78, -128), head=(112, -172), eb=(96, -56), hb=(132, -10), ef=(108, -52), hf=(146, -6),
            kb=(80, 4), fb=(70, 88), kf=(90, 2), ff=(84, 86))
RISEN = dict(neck=(70, -150), head=(70, -205), eb=(56, -78), hb=(52, -8), ef=(84, -78), hf=(88, -8),
             kb=(64, 85), fb=(70, 170), kf=(86, 85), ff=(84, 170))


def mix(pa, pb, f):
    return {k: (lerp(pa[k][0], pb[k][0], f), lerp(pa[k][1], pb[k][1], f)) for k in pa}


def figure(g, x, y, s, P, col=FIG, a=1.0, hair=SILVER, bell=False):
    """A faceless silhouette with thick rounded limbs, sneakers, silver hair and an optional dumbbell in the front hand."""
    back = shade(col, -.2)
    cx = g.ctx

    def limb(p0, p1, p2, c, w):
        cx.move_to(*p0); cx.line_to(*p1); cx.line_to(*p2)
        cx.set_line_join(1)
        g.stroke(c, w)

    def shoe(p, c):
        g.ellipse(p[0] + 10, p[1] + 4, 26, 13); g.fill(c)

    with sat(g, x, y, s, alpha=a):
        nk = P['neck']
        sh = (nk[0] * .9, nk[1] * .9)
        limb(sh, P['eb'], P['hb'], back, 26)
        limb((0, 0), P['kb'], P['fb'], back, 34)
        shoe(P['fb'], shade(TEAL, -.25))
        cx.move_to(0, 0); cx.line_to(*nk); g.stroke(col, 64)
        hx, hy = P['head']
        g.circle(hx, hy, 36); g.fill(col)
        if hair:
            cx.arc(hx, hy, 39, math.pi * .62, math.pi * 1.72); cx.line_to(hx, hy); cx.close_path(); g.fill(hair)
        limb((0, 0), P['kf'], P['ff'], col, 34)
        shoe(P['ff'], TEAL)
        limb(sh, P['ef'], P['hf'], col, 26)
        if bell:
            dumbbell(g, P['hf'][0] + 4, P['hf'][1], .3, rot=math.pi / 2)


def chair(g, x, y, s, col='#3A5A5E'):
    """Side-on chair; (x, y) = front edge of the seat top."""
    with sat(g, x, y, s):
        g.rrect(-120, 0, 140, 22, 8); g.fill(col)
        g.rrect(-120, -150, 20, 170, 8); g.fill(shade(col, -.15))
        g.rrect(-116, 20, 14, 90, 5); g.fill(shade(col, -.2))
        g.rrect(2, 20, 14, 90, 5); g.fill(shade(col, -.2))


def vmeter(g, x, y, h, val, lab, col=TEAL, w=80, size=24):
    """Vertical meter, bottom at y, filled to val 0..1."""
    g.rrect(x - w / 2, y - h, w, h, w / 2); g.fill(INK, .7)
    g.rrect(x - w / 2, y - h, w, h, w / 2); g.stroke(EDGE, 5)
    hh = max((h - 16) * clamp(val), 2)
    g.rrect(x - w / 2 + 8, y - 8 - hh, w - 16, hh, (w - 16) / 2); g.fill(col)
    if lab:
        g.text(x, y + 40, lab, size, '#FFFFFF', which='body', a=.85)


def clock_face(g, x, y, r, t, col=GOLD):
    g.circle(x, y, r); g.fill(INK)
    g.circle(x, y, r); g.stroke(col, 5)
    for ang, L in ((t * .3, .55), (t * 1.8, .78)):
        a = -math.pi / 2 + ang
        g.ctx.move_to(x, y); g.ctx.line_to(x + math.cos(a) * r * L, y + math.sin(a) * r * L); g.stroke(col, 5)


def risk_bars(g, x0, base, H, vals, labs, cols, p, gap=190, w=130, size=21):
    """Bars on a full 0..1 scale from a shared baseline; returns bar tops."""
    g.ctx.move_to(x0 - 90, base); g.ctx.line_to(x0 + gap * (len(vals) - 1) + 90, base); g.stroke('#FFFFFF', 3, .6)
    tops = []
    for k, (v, lab, col) in enumerate(zip(vals, labs, cols)):
        x = x0 + k * gap
        hh = H * v * max(p, .03)
        g.rrect(x - w / 2, base - hh, w, hh, 14); g.fill(col)
        g.text(x, base + 36, lab, size, '#FFFFFF', which='body', a=.85)
        tops.append((x, base - hh))
    return tops


def thigh_slice(g, x, y, r, a=1.0):
    """A CT-style thigh cross-section: skin ring, muscle, bone."""
    g.circle(x, y, r); g.fill('#E9C8A8', a)
    g.circle(x, y, r * .86); g.fill('#C8605A', a)
    for k in range(5):
        ang = k / 5 * math.tau + .3
        g.ctx.move_to(x, y); g.ctx.line_to(x + math.cos(ang) * r * .86, y + math.sin(ang) * r * .86)
        g.stroke('#A44A46', 3, a)
    g.circle(x + r * .08, y + r * .05, r * .24); g.fill('#F4EEDC', a)
    g.circle(x + r * .08, y + r * .05, r * .1); g.fill('#D8C9A0', a)


def bag(g, x, y, s, col=GOLD):
    with sat(g, x, y, s):
        g.ctx.arc(0, -70, 34, math.pi, math.tau); g.stroke(shade(col, -.3), 9)
        g.rrect(-62, -74, 124, 120, 14); g.fill(col)
        g.circle(-20, -86, 16); g.fill('#7AD36B')
        g.rrect(10, -112, 16, 44, 6); g.fill('#F4F1DE')


def stairs(g, x, y, s, col=TEAL):
    with sat(g, x, y, s):
        pts = [(-80, 50)]
        for k in range(4):
            pts += [(-80 + k * 40, 50 - (k + 1) * 30), (-40 + k * 40, 50 - (k + 1) * 30)]
        pts += [(80, 50)]
        g.poly(pts); g.fill(col)


def _poster_badge(g):
    """The poster badge is fully drawn from frame one (the poster is t=0)."""
    class _Full:
        u = 1.0
    badge(g, _Full, 'MIXED')


# ---------------------------------------------------------------- shots
def s0(g, u, I):          # poster: silver-haired figure curling a dumbbell; tall STRENGTH meter; heart + clock LONGER LIFE?
    g.glow(300, 900, 260, TEAL, .14)
    f = .5 + .5 * math.sin(I.t * 2.2)
    figure(g, 290, 930, .95, mix(CURL_DN, CURL_UP, .55 + .45 * f), bell=True)
    vmeter(g, 650, 1100, 400, .86 + .03 * math.sin(I.t * 2), '', TEAL, w=100)
    g.text(650, 1140, 'STRENGTH', 24, '#FFFFFF', which='body', a=.9)
    heart(g, 620, 672, 34, CORAL)
    clock_face(g, 690, 662, 28, I.t)
    mascots.draw(g, 'volt', 820, 1000, 185, I.t, 'wow')
    g.qmark(815, 760, 60, GOLD, a=.6 + .4 * math.sin(I.t * 4))
    with sat(g, 290, 1150, 1, rot=-.04):
        g.pill(0, 0, 290, 58, CORAL, 'LINK OR CAUSE?', INK, 27)
    with sat(g, 650, 740, 1, rot=.05):
        g.pill(0, 0, 230, 52, GOLD, 'LONGER LIFE?', INK, 23)
    _poster_badge(g)


def age_chart(g, x0, x1, yb, top, p, q):
    g.ctx.move_to(x0, top - 10); g.ctx.line_to(x0, yb); g.ctx.line_to(x1, yb); g.stroke('#FFFFFF', 4, .7)
    for k, age in enumerate((30, 40, 50, 60, 70, 80)):
        xx = lerp(x0, x1, k / 5)
        g.ctx.move_to(xx, yb); g.ctx.line_to(xx, yb + 10); g.stroke('#FFFFFF', 3, .6)
        g.text(xx, yb + 40, str(age), 22, '#FFFFFF', which='body', a=.75)
    g.text((x0 + x1) / 2, yb + 76, 'AGE', 22, '#FFFFFF', which='body', a=.6)

    def curve(drop, col, w, a):
        n = max(int(50 * p), 2)
        pts = []
        for j in range(n + 1):
            f = p * j / n
            v = 1 - drop * (f ** 1.8)
            pts.append((lerp(x0, x1, f), lerp(yb, top, v * .92)))
        g.smooth(pts); g.stroke(col, w, a)
        g.circle(*pts[-1], w * .9); g.fill(col, a)
        return pts[-1]
    e1 = curve(.25, FIG, 9, .95)
    e2 = curve(lerp(.25, .62, q), CORAL, 11, 1)
    return e1, e2


def s1(g, u, I):          # age chart: MUSCLE SIZE eases down, STRENGTH drops faster
    g.card(110, 630, 770, 520, '#0B3D42', 30, border=EDGE)
    p = ease(prog(u, 0, .75))
    q = I.at('strength', .7)
    e1, e2 = age_chart(g, 200, 820, 1030, 690, p, q)
    g.text(220, 700, 'SHAPE, NOT DATA', 18, '#FFFFFF', which='body', align='l', a=.5)
    chip(g, 690, 760, I.at('shrinks', .5), 'MUSCLE SIZE', FIG, INK, 220, 50, 22)
    chip(g, 420, 1100, I.at('fades', .5), 'STRENGTH FADES FASTER', CORAL, INK, 380, 54, 23)
    badge(g, I, 'STRONG', stem='strength')


def leg(g, x, y, s, col=FIG):
    """A side-on leg kicking out from a seat (knee extension), as a strength icon."""
    with sat(g, x, y, s):
        g.rrect(-90, -10, 120, 24, 8); g.fill('#3A5A5E')
        g.ctx.move_to(-60, -30); g.ctx.line_to(20, -30); g.ctx.line_to(90, -80)
        g.ctx.set_line_join(1); g.stroke(col, 34)
        g.ellipse(102, -88, 26, 13); g.fill(TEAL)


def s2(g, u, I):          # yearly loss bars: STRENGTH ~3% vs MASS ~1%, hanging down from a 0 line
    g.card(110, 630, 770, 520, DEEP, 30, border=EDGE)
    g.text(150, 690, 'LOST EACH YEAR', 24, '#FFFFFF', which='body', a=.75, align='l')
    top, H = 760, 300
    p = ease(prog(u, 0, .5))
    g.ctx.move_to(170, top); g.ctx.line_to(640, top); g.stroke('#FFFFFF', 4, .7)
    g.text(160, top + 8, '0', 22, '#FFFFFF', which='body', align='r', a=.7)
    for k, (lab, v, col, stem, txt) in enumerate((('LEG STRENGTH', 1.0, CORAL, 'three', '~3%'),
                                                  ('MUSCLE MASS', 1 / 3, FIG, 'mass', '~1%'))):
        x = 300 + k * 220
        hh = H * v * p
        g.rrect(x - 70, top, 140, max(hh, 2), 14); g.fill(col)
        g.text(x, top + H + 50, lab, 21, '#FFFFFF', which='body', a=.85)
        with sat(g, x, top + max(hh - 36, 30), out_back(I.at(stem, .5))):
            g.pill(0, 0, 110, 48, INK, txt, col, 26)
    leg(g, 735, 960, 1.0, FIG)
    chip(g, 740, 1080, ease_out(clamp(u * 4)), '1,880 OLDER ADULTS', PANEL, '#FFFFFF', 250, 46, 18)
    badge(g, I, 'STRONG', stem='strength')


def s3(g, u, I):          # a field of dots (8,762 men) + a 19-year timeline bar
    rnd = random.Random(3)
    p = ease(prog(u, 0, .6))
    n = 260
    for j in range(n):
        r, c = divmod(j, 26)
        q = clamp(p * 1.5 - j / n * .9)
        if q > 0:
            g.circle(150 + c * 27 + rnd.uniform(-3, 3), 680 + r * 27, 8 * out_back(q)); g.fill(WARM[j % 5], .9)
    for k in range(4):
        bust(g, 230 + k * 110, 1010, .42 * out_back(clamp(p * 2 - k * .15)), WARM[k], hair=None)
    chip(g, 750, 960, I.at('nine', .5), '8,762 MEN', GOLD, INK, 220, 56, 27)
    y = 1100
    q = ease(prog(u, .2, .95))
    g.rrect(160, y - 8, 680, 16, 8); g.fill(INK, .7)
    g.rrect(160, y - 8, 680 * q, 16, 8); g.fill(TEAL)
    for k in range(0, 20, 3):
        xx = 160 + 680 * k / 19
        g.circle(xx, y, 6); g.fill('#FFFFFF', .6 if k / 19 <= q else .2)
    g.text(160, y + 46, 'START', 20, '#FFFFFF', which='body', a=.7)
    with sat(g, 160 + 680 * q, y - 46, out_back(I.at('nineteen', .5))):
        g.pill(0, 0, 160, 50, TEAL, '19 YEARS', INK, 23)
    badge(g, I, 'MIXED', stem='study')


def s4(g, u, I):          # death-risk bars by strength third: WEAKEST 1.0, MIDDLE .72, STRONGEST .77
    g.card(110, 630, 770, 520, DEEP, 30, border=EDGE)
    g.text(150, 690, 'DEATH RISK', 24, '#FFFFFF', which='body', a=.75, align='l')
    p = ease(prog(u, 0, .45))
    q = I.at('less', .6)
    vals = (1.0, lerp(1, .72, ease(q)), lerp(1, .77, ease(q)))
    risk_bars(g, 290, 1050, 250, vals, ('WEAKEST', 'MIDDLE', 'STRONGEST'), (GREY, GOLD, TEAL), p, gap=200)
    chip(g, 590, 690, I.at('pressed', .5), 'BENCH + LEG PRESS', PANEL, '#FFFFFF', 300, 48, 21)
    with sat(g, 590, 760, out_back(I.at('die', .5))):
        g.pill(0, 0, 280, 54, TEAL, '~1/4 LOWER', INK, 26)
    badge(g, I, 'MIXED', stem='pressed')


def shoe_icon(g, x, y, s):
    with sat(g, x, y, s):
        g.ctx.move_to(-90, 20); g.ctx.line_to(-90, -40); g.ctx.curve_to(-40, -50, -10, -10, 40, -6)
        g.ctx.curve_to(90, 0, 100, 20, 96, 30); g.ctx.line_to(-90, 30); g.ctx.close_path(); g.fill(TEAL)
        g.rrect(-96, 22, 196, 18, 9); g.fill('#FFFFFF')


def s5(g, u, I):          # same bars after a FITNESS adjustment slider: strongest still lower
    g.card(110, 630, 770, 520, DEEP, 30, border=EDGE)
    g.text(150, 690, 'DEATH RISK', 24, '#FFFFFF', which='body', a=.75, align='l')
    q = I.at('accounting', .8)
    vals = (1.0, lerp(.72, .74, ease(q)), lerp(.77, .80, ease(q)))
    tops = risk_bars(g, 290, 1050, 250, vals, ('WEAKEST', 'MIDDLE', 'STRONGEST'),
                     (GREY, GOLD, TEAL), 1.0, gap=200)
    # fitness slider card
    with sat(g, 430, 700, 1):
        g.rrect(-120, -40, 240, 80, 20); g.fill(INK, .8)
        shoe_icon(g, -78, 4, .34)
        g.rrect(-30, -6, 130, 12, 6); g.fill(GREY)
        g.rrect(-30, -6, 130 * ease(q), 12, 6); g.fill(GOLD)
        g.circle(-30 + 130 * ease(q), 0, 14); g.fill('#FFFFFF')
    chip(g, 430, 762, q, 'FITNESS ADJUSTED', GOLD, INK, 260, 46, 21)
    x, yt = tops[2]
    with sat(g, x, yt - 44, out_back(I.at('fitness', .5))):
        g.pill(0, 0, 220, 50, TEAL, 'STILL LOWER', INK, 23)
    badge(g, I, 'MIXED', stem='held')


def s6(g, u, I):          # STRENGTH (kicking leg, check) vs MUSCLE SIZE (thigh slice, cross); 2,292 adults 70-79
    p = ease_out(prog(u, 0, .35))
    for k, (lab, col) in enumerate((('STRENGTH', TEAL), ('MUSCLE SIZE', FIG))):
        x = 290 + k * 400
        with sat(g, x, 880, lerp(.85, 1, p), alpha=p):
            g.card(-170, -200, 340, 380, DEEP, 28, border=col)
            g.text(0, -150, lab, 26, col)
            if k == 0:
                leg(g, -10, 40, 1.15, FIG)
            else:
                thigh_slice(g, 0, 10, 100)
    qa = I.at('survival', .5)
    if qa > 0:
        with sat(g, 290, 1030, out_back(qa)):
            g.circle(0, 0, 40); g.fill(INK); g.check(0, 0, .8, TEAL)
    qb = I.at('muscle', .5)
    if qb > 0:
        with sat(g, 690, 1030, out_back(qb)):
            g.circle(0, 0, 40); g.fill(INK); g.cross(0, 0, .8, CORAL)
    chip(g, CX, 1130, I.at('seventies', .5), '2,292 ADULTS AGED 70-79', PANEL, '#FFFFFF', 380, 50, 22)
    badge(g, I, 'MIXED', stem='strength')


def s7(g, u, I):          # 16 study cards + NO vs SOME strength training risk bars; ~15% LOWER; SELF-REPORTED
    p = ease(prog(u, 0, .5))
    for j in range(16):
        r, c = divmod(j, 4)
        q = clamp(p * 1.8 - j * .05)
        study_card(g, 170 + c * 74, 700 + r * 98, .62 * out_back(q), PAPER, (TEAL, GOLD, CORAL)[j % 3])
    q = I.at('lower', .6)
    risk_bars(g, 560, 1030, 300, (1.0, lerp(1, .85, ease(q))), ('NONE', 'SOME'), (GREY, TEAL),
              ease(prog(u, .1, .5)), gap=180, w=120)
    g.text(650, 680, 'DEATH RISK', 22, '#FFFFFF', which='body', a=.75)
    dumbbell(g, 740, 1105, .28)
    g.text(700, 1110, 'STRENGTH WORK:', 18, '#FFFFFF', which='body', align='r', a=.6)
    with sat(g, 740, 735, out_back(I.at('death', .5))):
        g.pill(0, 0, 210, 50, TEAL, '~15% LOWER', INK, 23)
    chip(g, 290, 1140, I.at('linked', .5), 'SELF-REPORTED', GOLD, INK, 250, 48, 22)
    badge(g, I, 'MIXED', stem='review')


def s8(g, u, I):          # STRENGTH -> LONGER LIFE with a ?, and ILLNESS pulling on both; NOT PROOF stamp
    p = ease_out(prog(u, 0, .35))
    with sat(g, 250, 760, lerp(.8, 1, p), alpha=p):
        g.card(-130, -90, 260, 180, DEEP, 26, border=TEAL)
        dumbbell(g, 0, -20, .45)
        g.text(0, 60, 'STRENGTH', 24, TEAL)
    with sat(g, 730, 760, lerp(.8, 1, p), alpha=p):
        g.card(-130, -90, 260, 180, DEEP, 26, border=GOLD)
        heart(g, -36, -24, 30, CORAL)
        clock_face(g, 36, -24, 28, I.t)
        g.text(0, 60, 'LONGER LIFE', 24, GOLD)
    g.arrow(400, 760, 580, 760, '#FFFFFF', 8, 26, .8)
    g.qmark(490, 720, 44, GOLD, a=.6 + .4 * math.sin(I.t * 4))
    q = I.at('illness', .6)
    if q > 0:
        with sat(g, CX, 1040, out_back(q)):
            g.cloud(0, 0, 1.1, ILL, .9)
            g.text(0, 14, 'ILLNESS', 30, INK)
        g.arrow(420, 990, 300, 870, ILL, 8, 26, clamp(q * 2))
        g.arrow(560, 990, 680, 870, ILL, 8, 26, clamp(q * 2))
    stamp(g, CX, 1150, I.at('proof', .5), 'NOT PROOF', CORAL, 260, 30, rot=-.05)
    badge(g, I, 'MIXED', stem='links')


def s9(g, u, I):          # 121 trials; ages 60-90 chips each with a rising strength meter
    p = ease(prog(u, 0, .5))
    rnd = random.Random(5)
    for j in range(121):
        r, c = divmod(j, 22)
        q = clamp(p * 1.6 - j / 121)
        if q > 0:
            g.rrect(150 + c * 31 + rnd.uniform(-1, 1), 660 + r * 26, 22, 18, 4); g.fill(PAPER, .85 * q)
    q = I.at('built', .9)
    for k, age in enumerate(('60s', '70s', '80s', '90s')):
        x = 220 + k * 175
        vmeter(g, x, 1080, 280, lerp(.3, .7, ease(clamp(q * 1.4 - k * .12))), '', TEAL, w=72)
        g.text(x, 1120, age, 26, '#FFFFFF', which='body', a=.85)
    chip(g, CX, 1170, I.at('trials', .5), '121 TRIALS, 6,700 PEOPLE', PANEL, '#FFFFFF', 380, 48, 21)
    badge(g, I, 'STRONG', stem='trials')


def s10(g, u, I):         # BEFORE vs AFTER 8 WEEKS strength bars (x2+); faceless 90-year-old busts; tiny-study chip
    sticker(g, 220, 700, out_back(clamp(u * 4)), '~90 Y/O', GOLD, w=200, size=34)
    for k in range(3):
        bust(g, 180 + k * 90, 900, .42 * out_back(clamp(ease(prog(u, 0, .4)) * 2 - k * .2)), WARM[k + 1], hair=SILVER)
    q = I.at('doubled', .8)
    p = ease(prog(u, 0, .4))
    risk_bars(g, 560, 1060, 120, (1.0, lerp(1, 2.74, ease(q))), ('BEFORE', 'AFTER 8 WK'), (GREY, TEAL), p,
              gap=190, w=120)
    with sat(g, 750, 690, out_back(I.at('their', .5))):
        g.pill(0, 0, 160, 58, GOLD, 'x2+', INK, 32)
    chip(g, 260, 1010, I.at('tiny', .5), '10 PEOPLE', PANEL, '#FFFFFF', 200, 48, 22)
    chip(g, 260, 1080, I.at('people', .5), 'NO CONTROL GROUP', CORAL, INK, 280, 48, 20)
    badge(g, I, 'EARLY', stem='tiny')


def s11(g, u, I):         # a silver-haired figure rises from a chair; check; 11 TRIALS
    seat_x, seat_y = 330, 960
    chair(g, seat_x, seat_y, 1.0)
    f = ease(prog(u, .1, .75))
    P = mix(SIT, LEAN, clamp(f * 2)) if f < .5 else mix(LEAN, RISEN, clamp(f * 2 - 1))
    lift = 85 * ease(clamp(f * 2 - 1))
    figure(g, seat_x - 60, seat_y - lift, .95, P)
    g.ctx.move_to(130, seat_y + 110); g.ctx.line_to(620, seat_y + 110); g.stroke('#FFFFFF', 3, .4)
    q = I.at('easier', .5)
    if q > 0:
        with sat(g, 680, 820, out_back(q)):
            g.circle(0, 0, 56); g.fill(INK); g.check(0, 0, 1.1, TEAL)
    chip(g, 690, 940, I.at('chair', .5), 'CHAIR RISE', TEAL, INK, 220, 52, 24)
    chip(g, 690, 1010, I.at('trials', .5), '11 TRIALS', PANEL, '#FFFFFF', 200, 48, 22)
    badge(g, I, 'MIXED', stem='trials')


def s12(g, u, I):         # question: CARRY / CLIMB / GET UP cards; Volt thinking
    g.rrect(CX - 170, 532, 340, 50, 25); g.fill(INK, .8)
    g.text(CX, 567, 'Not medical advice', 30, '#FFFFFF', which='body', a=.9)
    cards = (('CARRY', GOLD), ('CLIMB', TEAL), ('GET UP', CORAL))
    for k, (lab, col) in enumerate(cards):
        q = ease_out(prog(u, k * .1, k * .1 + .3))
        x = 220 + k * 270
        with sat(g, x, 820, lerp(.85, 1, q), alpha=q):
            g.card(-120, -170, 240, 320, DEEP, 26, border=col)
            if k == 0:
                bag(g, 0, 10, 1.0, GOLD)
            elif k == 1:
                stairs(g, 0, -10, 1.0, TEAL)
            else:
                chair(g, 10, -10, .7)
                g.arrow(-60, 20, -60, -80, CORAL, 8, 22)
            g.text(0, 125, lab, 24, col, which='body')
    mascots.draw(g, 'volt', CX, 1150, 170, I.t, 'think')
    g.qmark(CX + 130, 1030, 60, GOLD, a=.5 + .5 * math.sin(I.t * 4))


SHOTS = {i: f for i, f in enumerate((s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12))}
