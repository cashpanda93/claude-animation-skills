"""Upgrade Daily #15: Do power poses really work? Visual zone y 560-1180, centre x 490, art inside x 100-900."""
import math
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


# Front-facing poses for a faceless silhouette; hip at (0, 0), y down, ~375 px tall at s=1.
STAND = dict(neck=(0, -150), head=(0, -205), eb=(-30, -78), hb=(-36, -8), ef=(30, -78), hf=(36, -8),
             kb=(-18, 85), fb=(-22, 170), kf=(18, 85), ff=(22, 170))
HIPS = dict(neck=(0, -152), head=(0, -208), eb=(-96, -78), hb=(-40, -6), ef=(96, -78), hf=(40, -6),
            kb=(-44, 85), fb=(-72, 170), kf=(44, 85), ff=(72, 170))
VICTORY = dict(neck=(0, -152), head=(0, -208), eb=(-80, -205), hb=(-120, -280), ef=(80, -205), hf=(120, -280),
               kb=(-40, 85), fb=(-64, 170), kf=(40, 85), ff=(64, 170))
SLUMP = dict(neck=(14, -118), head=(30, -150), eb=(18, -60), hb=(30, -2), ef=(28, -58), hf=(40, 2),
             kb=(-10, 85), fb=(-8, 170), kf=(10, 85), ff=(8, 170))


def mix(pa, pb, f):
    return {k: (lerp(pa[k][0], pb[k][0], f), lerp(pa[k][1], pb[k][1], f)) for k in pa}


def figure(g, x, y, s, P, col=FIG, a=1.0, cape=None, t=0.0):
    """A faceless silhouette with thick rounded limbs, shoes, and an optional flowing cape."""
    back = shade(col, -.12)
    cx = g.ctx

    def limb(p0, p1, p2, c, w):
        cx.move_to(*p0); cx.line_to(*p1); cx.line_to(*p2)
        cx.set_line_join(1)
        g.stroke(c, w)

    with sat(g, x, y, s, alpha=a):
        nk = P['neck']
        if cape:
            w = math.sin(t * 2.2) * 16
            dc = shade(cape, -.22)
            cx.move_to(nk[0] - 46, nk[1] + 14)
            cx.curve_to(-120 + w, -70, -170 + w, 60, -180 + w * 1.4, 150)
            cx.curve_to(-120 + w, 132, -60 + w, 168, 0 + w, 150)
            cx.curve_to(60 + w, 168, 120 + w, 132, 180 + w * 1.4, 150)
            cx.curve_to(170 + w, 60, 120 + w, -70, nk[0] + 46, nk[1] + 14)
            cx.close_path(); g.fill(dc, .95)
            for sx in (-1, 1):
                cx.move_to(sx * 40, nk[1] + 40); cx.curve_to(sx * 90 + w, -20, sx * 110 + w, 60, sx * 120 + w * 1.2, 140)
                g.stroke(cape, 10, .8)
            g.circle(nk[0] - 40, nk[1] + 14, 12); g.fill(GOLD)
            g.circle(nk[0] + 40, nk[1] + 14, 12); g.fill(GOLD)
        sh = (nk[0] * .9, nk[1] * .9)
        for side, c in (('b', back), ('f', col)):
            limb((0, 0), P['k' + side], P['f' + side], c, 34)
            g.ellipse(P['f' + side][0], P['f' + side][1] + 4, 26, 13); g.fill(shade(TEAL, -.25) if side == 'b' else TEAL)
        cx.move_to(0, 0); cx.line_to(*nk); g.stroke(col, 70)
        g.circle(P['head'][0], P['head'][1], 36); g.fill(col)
        limb(sh, P['eb'], P['hb'], back, 26)
        limb(sh, P['ef'], P['hf'], col, 26)


def bust(g, x, y, s, col, a=1.0):
    """Faceless head-and-shoulders figure; (x, y) = base centre."""
    with sat(g, x, y, s, alpha=a):
        g.ctx.move_to(-80, 0); g.ctx.curve_to(-80, -80, -50, -100, 0, -100)
        g.ctx.curve_to(50, -100, 80, -80, 80, 0); g.ctx.close_path(); g.fill(shade(col, -.15))
        g.circle(0, -145, 48); g.fill(col)


def vial(g, x, y, s, col, lvl, lab=None):
    """A test tube with liquid at level lvl (0-1)."""
    with sat(g, x, y, s):
        g.rrect(-34, -130, 68, 230, 34); g.fill('#FFFFFF', .12)
        h = 200 * clamp(lvl)
        g.rrect(-26, 92 - h, 52, h, 26); g.fill(col, .9)
        g.rrect(-34, -130, 68, 230, 34); g.stroke('#FFFFFF', 6, .8)
        g.rrect(-46, -146, 92, 22, 10); g.fill('#B8C4C6')
        if lab:
            g.text(0, 150, lab, 30, '#FFFFFF', which='body')


def study_card(g, x, y, s, col=PAPER, top=TEAL):
    with sat(g, x, y, s):
        g.rrect(-45, -58, 90, 116, 12); g.fill(col, .95)
        g.rrect(-30, -40, 60, 9, 4); g.fill(top)
        for k in range(3):
            g.rrect(-30, -18 + k * 16, 60 - k * 12, 7, 3); g.fill(FIG)
        g.circle(0, 36, 10); g.fill(GREY)


def gauge(g, x, y, r, val, lab, col=TEAL):
    """Half-dial gauge, val 0-1 maps to the needle angle left-to-right."""
    g.ctx.arc(x, y, r, math.pi, math.tau); g.stroke('#FFFFFF', 22, .15)
    g.ctx.arc(x, y, r, math.pi, math.pi + math.pi * clamp(val)); g.stroke(col, 22)
    for k in range(6):
        ang = math.pi + math.pi * k / 5
        g.ctx.move_to(x + math.cos(ang) * (r - 34), y + math.sin(ang) * (r - 34))
        g.ctx.line_to(x + math.cos(ang) * (r - 52), y + math.sin(ang) * (r - 52)); g.stroke('#FFFFFF', 4, .5)
    ang = math.pi + math.pi * clamp(val)
    g.ctx.move_to(x, y); g.ctx.line_to(x + math.cos(ang) * (r - 40), y + math.sin(ang) * (r - 40)); g.stroke(GOLD, 10)
    g.circle(x, y, 16); g.fill('#FFFFFF')
    g.text(x, y + 60, lab, 26, '#FFFFFF', which='body', a=.85)


def stopwatch(g, x, y, r, frac, col=GOLD):
    g.rrect(x - 18, y - r - 34, 36, 26, 8); g.fill('#B8C4C6')
    g.circle(x, y, r); g.fill('#071F22')
    g.circle(x, y, r); g.stroke('#FFFFFF', 7, .85)
    if frac > 0:
        g.ctx.move_to(x, y); g.ctx.arc(x, y, r - 14, -math.pi / 2, -math.pi / 2 + math.tau * clamp(frac)); g.ctx.close_path()
        g.fill(col, .35)
    ang = -math.pi / 2 + math.tau * frac
    g.ctx.move_to(x, y); g.ctx.line_to(x + math.cos(ang) * (r - 20), y + math.sin(ang) * (r - 20)); g.stroke(col, 8)
    g.circle(x, y, 9); g.fill('#FFFFFF')


def sticker(g, x, y, s, txt, col=GOLD, rot=-.08):
    with sat(g, x, y, s, rot=rot):
        g.rrect(-84, -40, 168, 80, 18); g.fill(col)
        g.text(0, 14, txt, 40, INK)


def stamp(g, x, y, q, txt, col=CORAL, w=380, size=32, rot=-.1):
    if q <= 0:
        return
    with sat(g, x, y, lerp(1.6, 1, out_back(q)), rot=rot, alpha=clamp(q * 2)):
        g.rrect(-w / 2, -44, w, 88, 14); g.fill(INK, .65)
        g.rrect(-w / 2, -44, w, 88, 14); g.stroke(col, 7)
        g.text(0, size * .42, txt, size, col)


# ---------------------------------------------------------------- shots
def s0(g, u, I):          # poster: a caped silhouette in a hands-on-hips pose, hormone vials with a question mark, Volt thinking
    g.glow(360, 880, 320, TEAL, .2)
    g.poly([(300, 600), (420, 600), (560, 1120), (160, 1120)]); g.fill(TEAL, .07)
    g.ellipse(360, 1100, 170, 34); g.fill(TEAL, .18)
    figure(g, 360, 890, .95, HIPS, PAPER, cape=CORAL, t=I.t)
    bob = math.sin(I.t * 2) * 8
    vial(g, 610, 700 + bob, .42, TEAL, .55 + .2 * math.sin(I.t * 1.7))
    vial(g, 700, 720 - bob, .42, CORAL, .5 - .2 * math.sin(I.t * 1.7))
    g.qmark(655, 640, 90, GOLD, a=.75 + .25 * math.sin(I.t * 4))
    mascots.draw(g, 'volt', 790, 1010, 250, I.t, 'think')
    badge(g, I, 'MIXED', stem='hormones')


def s1(g, u, I):          # 2010: a figure holding a V pose with a stopwatch, a grid of 42 busts, 42 PEOPLE / 2 POSES x 1 MIN
    sticker(g, 220, 690, out_back(clamp(u * 4)), '2010')
    f = ease(prog(u, 0, .4))
    figure(g, 250, 960, .55, mix(STAND, VICTORY, f), PAPER)
    stopwatch(g, 360, 760, 38, (I.t * .5) % 1)
    p = max(ease(prog(u, .05, .75)), .001)
    for j in range(42):
        q = clamp(p * 2.4 - j * .03)
        r, c = divmod(j, 7)
        bust(g, 470 + c * 62, 750 + r * 64, .3 * out_back(q), WARM[j % 5])
    with sat(g, 640, 1135, out_back(I.at('forty', .5))):
        g.pill(0, 0, 250, 60, GOLD, '42 PEOPLE', INK, 28)
    with sat(g, 270, 1135, out_back(I.at('poses', .5))):
        g.pill(0, 0, 300, 60, PANEL, '2 POSES x 1 MIN', '#FFFFFF', 26)
    badge(g, I, 'EARLY', stem='held')


def s2(g, u, I):          # claimed results: TESTOSTERONE up, STRESS HORMONE down, BETS up; CLAIMED stamp
    items = (('TESTOSTERONE', 'testosterone', TEAL, 1), ('STRESS HORMONE', 'stress', CORAL, -1), ('BOLDER BETS', 'bolder', GOLD, 1))
    for k, (lab, stem, col, d) in enumerate(items):
        x = 230 + k * 265
        q = I.at(stem, .7)
        g.card(x - 115, 680, 230, 380, DEEP, 28, border=EDGE)
        if k < 2:
            vial(g, x, 850, .62, col, .5 + .3 * d * ease(q))
        else:
            for j in range(4):
                hh = 26
                y = 960 - j * (hh + 4) - (j >= 2) * 40 * ease(q) * (j - 1)
                g.ellipse(x - 20 + (j % 2) * 10, y, 56, 16); g.fill(GOLD)
                g.ellipse(x - 20 + (j % 2) * 10, y, 56, 16); g.stroke(shade(GOLD, -.35), 4)
        if q > 0:
            ay = 760 if d > 0 else 1000
            g.arrow(x + 70, ay + 60 * d, x + 70, ay - 60 * d, col, 10, 28, a=q)
        g.text(x, 1010, lab, 21 if len(lab) > 12 else 24, '#FFFFFF', which='body')
    stamp(g, CX, 1120, I.at('reported', .5), 'CLAIMED', GOLD, 260, 34)
    badge(g, I, 'EARLY', stem='reported')


def s3(g, u, I):          # a talk stage: faceless speaker in the pose, a rising view counter
    g.ellipse(360, 1060, 230, 46); g.fill(CORAL, .55)
    g.glow(360, 860, 260, GOLD, .14)
    g.poly([(320, 600), (400, 600), (560, 1060), (160, 1060)]); g.fill(GOLD, .06)
    figure(g, 360, 860, .6, HIPS, PAPER)
    q = I.at('views', .5)
    p = ease(prog(u, .1, .9))
    with sat(g, 720, 800, 1):
        g.rrect(-150, -110, 300, 220, 30); g.fill(DEEP)
        g.rrect(-150, -110, 300, 220, 30); g.stroke(EDGE, 5)
        g.ellipse(0, -30, 70, 36); g.stroke('#FFFFFF', 8)
        g.circle(0, -30, 18); g.fill(TEAL)
        n = int(lerp(0, 40, p))
        g.text(0, 70, f'{n}M+', 44, GOLD)
    for k in range(5):
        a = clamp(p * 5 - k)
        g.circle(620 + k * 50, 960 - (k % 2) * 16, 12 * a); g.fill(TEAL, .6)
    with sat(g, 680, 1120, out_back(I.at('talk', .5))):
        g.pill(0, 0, 330, 58, PANEL, 'VIRAL TALK', '#FFFFFF', 28)
    with sat(g, 720, 690 - 60, out_back(q)):
        g.pill(0, 0, 300, 56, GOLD, 'TENS OF MILLIONS', INK, 25)
    badge(g, I, 'MIXED', stem='drew')


def s4(g, u, I):          # 2015: a field of 200 dots filling in, ZURICH pill, 200 PEOPLE
    sticker(g, 220, 690, out_back(clamp(u * 4)), '2015', TEAL)
    p = ease(prog(u, 0, .8))
    for j in range(200):
        r, c = divmod(j, 20)
        a = clamp(p * 1.3 * 200 / 10 - j / 10)
        x = 160 + c * 35
        y = 790 + r * 32
        g.circle(x, y, 12 * a); g.fill(WARM[(j * 7) % 5], .95)
    with sat(g, 640, 690, out_back(I.at('zurich', .5))):
        g.pill(0, 0, 220, 58, PANEL, 'ZURICH', '#FFFFFF', 28)
    with sat(g, CX, 1140, out_back(I.at('hundred', .5))):
        g.pill(0, 0, 280, 62, GOLD, '200 PEOPLE', INK, 30)
    badge(g, I, 'STRONG', stem='tested')


def s5(g, u, I):          # two panels: HORMONES before/after equal, RISK before/after equal, NO CHANGE stamps
    for k, (lab, stem) in enumerate((('HORMONES', 'hormones'), ('RISK TAKING', 'risk'))):
        x0 = 120 + k * 390
        g.card(x0, 650, 350, 420, DEEP, 30, border=EDGE)
        g.text(x0 + 175, 712, lab, 28, '#FFFFFF', which='body')
        base, H = 980, 210
        gp = ease(prog(u, k * .25, k * .25 + .35))
        for j, (bl, col) in enumerate((('BEFORE', GREY), ('AFTER', TEAL))):
            x = x0 + 105 + j * 140
            hh = H * .8 * max(gp, .02)
            g.rrect(x - 50, base - hh, 100, hh, 18); g.fill(col)
            g.text(x, base + 40, bl, 21, '#FFFFFF', which='body', a=.8)
        q = I.at('change', .5) if k == 0 else I.at('taking', .5)
        stamp(g, x0 + 175, 1110, q, 'NO CHANGE', CORAL, 270, 30)
    badge(g, I, 'STRONG', stem='hormones')


def s6(g, u, I):          # a statement page: POWER POSE EFFECTS struck through, NOT REAL stamp, LEAD AUTHOR 2016
    p = ease_out(prog(u, 0, .4))
    with sat(g, 430, 880, lerp(.9, 1, p), rot=-.03):
        g.rrect(-230, -240, 460, 480, 24); g.fill(PAPER)
        g.rrect(-180, -195, 240, 22, 8); g.fill(TEAL)
        g.text(0, -110, 'POWER POSE', 40, INK)
        g.text(0, -60, 'EFFECTS', 40, INK)
        for k in range(5):
            g.rrect(-180, 0 + k * 38, 360 - (k % 3) * 60, 14, 6); g.fill(FIG)
        q = I.at('said', .6)
        if q > 0:
            g.ctx.move_to(-170, -88); g.ctx.line_to(lerp(-170, 170, q), -88); g.stroke(CORAL, 10)
            g.ctx.move_to(-130, -38); g.ctx.line_to(lerp(-130, 130, q), -38); g.stroke(CORAL, 10)
    stamp(g, 620, 1080, I.at('real', .5), 'NOT REAL', CORAL, 300, 40, rot=-.14)
    with sat(g, 700, 680, out_back(I.at('author', .5))):
        g.pill(0, 0, 320, 56, GOLD, 'LEAD AUTHOR, 2016', INK, 24)
    badge(g, I, 'STRONG', stem='original')


def s7(g, u, I):          # a FELT POWER gauge nudging up a little beside a figure in the pose
    figure(g, 250, 930, .55, HIPS, PAPER)
    q = I.at('feel', .9)
    gauge(g, 640, 950, 190, lerp(.45, .58, ease(q)) + .01 * math.sin(I.t * 5), 'FELT POWER', TEAL)
    with sat(g, 640, 680, out_back(I.at('bit', .5))):
        g.pill(0, 0, 230, 58, GOLD, 'A BIT HIGHER', INK, 26)
    badge(g, I, 'MIXED', stem='people')


def s8(g, u, I):          # a wall of ~130 experiment cards
    p = max(ease(prog(u, 0, .7)), .001)
    for j in range(130):
        q = clamp(p * 1.6 - j * .005)
        r, c = divmod(j, 13)
        study_card(g, 160 + c * 56, 690 + r * 41, .3 * out_back(q), PAPER, (TEAL, GOLD, CORAL)[j % 3])
    with sat(g, 320, 1135, out_back(I.at('thirty', .5))):
        g.pill(0, 0, 300, 60, GOLD, '~130 EXPERIMENTS', INK, 25)
    with sat(g, 680, 1135, out_back(I.at('review', .5))):
        g.pill(0, 0, 300, 60, PANEL, '~10,000 PEOPLE', '#FFFFFF', 26)
    badge(g, I, 'MIXED', stem='review')


def s9(g, u, I):          # result rows: MOOD check, CONFIDENCE check, HORMONES cross
    rows = (('MOOD', 'mood', TEAL, True), ('CONFIDENCE', 'confidence', TEAL, True), ('HORMONES', 'hormones', CORAL, False))
    for k, (lab, stem, col, ok) in enumerate(rows):
        y = 720 + k * 150
        q = I.at(stem, .5)
        with sat(g, CX, y, lerp(.9, 1, ease_out(clamp(q * 2 + .3))), alpha=clamp(q * 2 + .35)):
            g.rrect(-340, -56, 680, 112, 28); g.fill(DEEP)
            g.rrect(-340, -56, 680, 112, 28); g.stroke(col if q > 0 else EDGE, 5)
            g.text(-290, 14, lab, 36, '#FFFFFF', which='body', align='l')
        if q > 0:
            (g.check if ok else g.cross)(CX + 250, y, .7 * out_back(q), col)
    with sat(g, CX, 1150, out_back(I.at('nudged', .5))):
        g.pill(0, 0, 280, 54, PANEL, 'SELF-REPORTS', '#FFFFFF', 24)
    badge(g, I, 'MIXED', stem='poses')


def trio(g, u, I, stage):
    """SLUMP / NORMAL / POWER figures; stage 0 = normal stance rarely tested, 1 = how-people-felt bars."""
    labs = (('SLUMP', SLUMP, CORAL), ('NORMAL', STAND, PAPER), ('POWER', HIPS, TEAL))
    fy = 950
    for k, (lab, P, col) in enumerate(labs):
        x = 220 + k * 270
        if k == 1 and stage == 0:
            q = I.at('standing', .6)
            figure(g, x, fy, .5, P, PAPER, a=.18 + .4 * q)
            g.qmark(x, 800, 80, GOLD, a=.7 + .3 * math.sin(I.t * 4))
            with sat(g, x, 1150, out_back(I.at('few', .5))):
                g.pill(0, 0, 250, 54, GOLD, 'RARELY TESTED', INK, 22)
        else:
            figure(g, x, fy, .5, P, PAPER if k != 0 else '#B9CDD0')
        g.text(x, 1095, lab, 28, col if k != 1 else '#FFFFFF', which='body')
    if stage == 1:
        y0, H = 715, 150
        g.text(130, 668, 'HOW PEOPLE FELT', 22, '#FFFFFF', which='body', a=.8, align='l')
        p = ease(prog(u, 0, .5))
        for k, (v, col) in enumerate(((-.55, CORAL), (0, '#FFFFFF'), (.1, TEAL))):
            x = 220 + k * 270
            h = H * v * max(p, .02)
            if abs(h) < 6:
                g.rrect(x - 45, y0 - 3, 90, 6, 3)
            elif h > 0:
                g.rrect(x - 45, y0 - h, 90, h, 12)
            else:
                g.rrect(x - 45, y0, 90, -h, 12)
            g.fill(col)
        g.ctx.move_to(120, y0); g.ctx.line_to(860, y0); g.stroke('#FFFFFF', 3, .6)


def s10(g, u, I):         # the catch: the NORMAL stance is a faint outline with a question mark, RARELY TESTED
    trio(g, u, I, 0)
    badge(g, I, 'MIXED', stem='catch')


def s11(g, u, I):         # feeling bars: slump dips well below normal, power barely above
    trio(g, u, I, 1)
    with sat(g, 325, 1150, out_back(I.at('hurt', .5))):
        g.pill(0, 0, 280, 54, CORAL, 'SLUMP HURTS', INK, 24)
    with sat(g, 655, 1150, out_back(I.at('helped', .5))):
        g.pill(0, 0, 300, 54, PANEL, 'POSE: BARELY', '#FFFFFF', 24)
    badge(g, I, 'EARLY', stem='slumping')


def s12(g, u, I):         # a figure rising from a slump to standing tall, a calm meter steadying
    f = ease(prog(u, .1, .6))
    figure(g, 300, 930, .6, mix(SLUMP, STAND, f), PAPER)
    g.ctx.move_to(300, 640); g.ctx.line_to(300, 1140); g.stroke(GOLD, 3, .35 * f, dash=[12, 10])
    wob = (1 - f) * 22
    pts = [(560 + k * 12, 900 + math.sin(k * .9 + I.t * 6) * wob * (1 - k / 40) + math.sin(k * .5) * 4) for k in range(26)]
    g.rrect(530, 760, 360, 280, 28); g.fill(DEEP)
    g.rrect(530, 760, 360, 280, 28); g.stroke(EDGE, 5)
    g.poly(pts, close=False); g.stroke(TEAL, 7)
    g.text(710, 1000, 'NERVES', 24, '#FFFFFF', which='body', a=.8)
    with sat(g, 710, 690, out_back(I.at('steadier', .5))):
        g.pill(0, 0, 260, 58, TEAL, 'STEADIER?', INK, 28)
    with sat(g, 300, 1130, out_back(I.at('slump', .5))):
        g.pill(0, 0, 260, 56, GOLD, 'SKIP THE SLUMP', INK, 23)
    badge(g, I, 'EARLY', stem='skipping')


def s13(g, u, I):         # the question: STRIKE A POSE vs STAND TALL cards, Volt thinking, Not medical advice
    for k, (lab, P, col) in enumerate((('STRIKE A POSE', VICTORY, GOLD), ('STAND TALL', STAND, TEAL))):
        x0 = 120 + k * 390
        g.card(x0, 640, 350, 340, DEEP, 30, border=col)
        figure(g, x0 + 175, 860, .42, P, PAPER, cape=CORAL if k == 0 else None, t=I.t)
        g.pill(x0 + 175, 940, 270, 52, col, lab, INK, 24)
    mascots.draw(g, 'volt', CX, 1085, 180, I.t, 'think')
    g.qmark(600, 1060, 80, GOLD, a=.5 + .5 * math.sin(I.t * 4))
    g.rrect(CX - 170, 532, 340, 50, 25); g.fill(INK, .8)
    g.text(CX, 567, 'Not medical advice', 30, '#FFFFFF', which='body', a=.9)


SHOTS = {i: f for i, f in enumerate((s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13))}
