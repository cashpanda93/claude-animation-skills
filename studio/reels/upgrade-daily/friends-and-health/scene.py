"""Upgrade Daily #11: Why friends are a health upgrade. Visual zone y 560-1180, centre x 490, art inside x 100-900."""
import math
from contextlib import contextmanager

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, shade

CX = 490
TEAL = '#2EF2D0'
GOLD = '#FFC857'
CORAL = '#FF9A7A'
SKY = '#7FB8FF'
LILAC = '#B49CFF'
INK = '#021A1C'
DEEP = '#0B3D42'
PANEL = '#0E4A50'
EDGE = '#1E6B6E'
PAPER = '#E8F1F2'
FIG = '#8FB3B8'
GREY = '#5E6B70'
HEART = '#FF5D73'
VIRUS = '#7BD88F'
FRIENDS = (CORAL, GOLD, SKY, LILAC)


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


def bust(g, x, y, s, col=FIG, a=1.0):
    """A faceless head-and-shoulders figure, (x, y) = base centre, ~200 px tall at s=1."""
    with sat(g, x, y, s, alpha=a):
        g.ctx.move_to(-80, 0); g.ctx.curve_to(-80, -80, -50, -100, 0, -100)
        g.ctx.curve_to(50, -100, 80, -80, 80, 0); g.ctx.close_path(); g.fill(shade(col, -.12))
        g.circle(0, -145, 48); g.fill(col)


def heart(g, x, y, r, col=HEART, a=1.0):
    g.ctx.move_to(x, y + r * .9)
    g.ctx.curve_to(x - r * 1.4, y - r * .1, x - r * .7, y - r * 1.2, x, y - r * .45)
    g.ctx.curve_to(x + r * .7, y - r * 1.2, x + r * 1.4, y - r * .1, x, y + r * .9)
    g.fill(col, a)


def brain(g, x, y, s, col='#FF9DB5'):
    """Lobed brain outline with a central fold and a small stem."""
    with sat(g, x, y, s):
        g.rrect(-10, 40, 20, 40, 8); g.fill(shade(col, -.2))
        for dx, dy, r in ((-50, -10, 42), (-20, -40, 44), (25, -40, 44), (55, -8, 40), (-30, 25, 38), (30, 25, 38)):
            g.circle(dx, dy, r)
        g.fill(col)
        g.ctx.move_to(0, -75); g.ctx.curve_to(-10, -40, 10, -10, 0, 50); g.stroke(shade(col, -.25), 6)
        for dx, dy in ((-50, -20), (40, -30), (-30, 20), (40, 20)):
            g.ctx.move_to(dx - 15, dy); g.ctx.curve_to(dx - 5, dy - 10, dx + 5, dy + 10, dx + 15, dy); g.stroke(shade(col, -.25), 5)


def virus(g, x, y, r, t, a=1.0):
    for k in range(8):
        ang = k / 8 * math.tau + t * .5
        g.ctx.move_to(x + math.cos(ang) * r, y + math.sin(ang) * r)
        g.ctx.line_to(x + math.cos(ang) * r * 1.45, y + math.sin(ang) * r * 1.45); g.stroke(VIRUS, r * .22, a)
        g.circle(x + math.cos(ang) * r * 1.5, y + math.sin(ang) * r * 1.5, r * .2); g.fill(VIRUS, a)
    g.circle(x, y, r); g.fill(VIRUS, a)
    g.circle(x - r * .3, y - r * .3, r * .25); g.fill('#FFFFFF', .3 * a)


def link(g, x0, y0, x1, y1, t, col=TEAL, a=1.0):
    g.ctx.move_to(x0, y0); g.ctx.line_to(x1, y1); g.stroke(col, 6, .5 * a)
    f = (t * .6) % 1
    g.glow(lerp(x0, x1, f), lerp(y0, y1, f), 22, col, .8 * a)


def phone(g, x, y, s):
    with sat(g, x, y, s):
        g.rrect(-110, -200, 220, 400, 32); g.fill('#1A2A2E')
        g.rrect(-96, -180, 192, 360, 22); g.fill(PANEL)
        g.rrect(-30, -194, 60, 10, 5); g.fill('#000000', .5)


# ---------------------------------------------------------------- shots
def s0(g, u, I):          # poster: Volt charged in the middle, linked to four faceless friends
    pts = [(190, 820), (790, 820), (210, 1110), (770, 1110)]
    for k, (x, y) in enumerate(pts):
        link(g, CX, 920, x, y - 60, I.t + k * .25)
    for k, (x, y) in enumerate(pts):
        g.glow(x, y - 80, 110, FRIENDS[k], .25)
        bust(g, x, y, .85, FRIENDS[k])
    pulse = [(CX - 150 + k * 10, 1170 - (60 if k == 15 else (-30 if k == 17 else 0))) for k in range(31)]
    g.smooth(pulse); g.stroke(HEART, 6, .7)
    mascots.draw(g, 'volt', CX, 920, 190, I.t, 'wow')
    badge(g, I, 'MIXED', stem='quitting')


def s1(g, u, I):          # a fan of study cards: 148 studies, 308,849 people
    p = max(ease(prog(u, 0, .7)), .001)
    for j in range(24):
        q = clamp(p * 1.6 - j * .025)
        with sat(g, 165 + (j % 8) * 95, 700 + (j // 8) * 125, out_back(q)):
            g.rrect(-36, -48, 72, 96, 10); g.fill(PAPER, .92)
            g.rrect(-24, -30, 48, 8, 4); g.fill(TEAL)
            for k in range(3):
                g.circle(-16 + k * 16, 10, 7); g.fill(FIG)
    with sat(g, 330, 1120, out_back(I.at('pooled', .5))):
        g.pill(0, 0, 280, 62, GOLD, '148 STUDIES', INK, 30)
    with sat(g, 680, 1120, out_back(I.at('forty', .5))):
        g.pill(0, 0, 300, 62, PANEL, '308,849 PEOPLE', '#FFFFFF', 28)
    badge(g, I, 'MIXED', stem='review')


def s2(g, u, I):          # odds of survival: weaker vs stronger ties (about 1.5x)
    base = 1070
    p = ease(prog(u, 0, .4))
    q = I.at('fifty', .9)
    for j, (lab, h, col, n) in enumerate((('WEAKER TIES', 180, GREY, 1), ('STRONGER TIES', lerp(180, 270, q), TEAL, 4))):
        x = 320 + j * 340
        hh = h * max(p, .01)
        g.rrect(x - 95, base - hh, 190, hh, 24); g.fill(col)
        g.text(x, base + 46, lab, 28, '#FFFFFF', which='body')
        for k in range(n):
            bust(g, x - (n - 1) * 30 + k * 60, base - hh - 14, .3, FRIENDS[k] if j else FIG)
    g.ctx.move_to(140, base); g.ctx.line_to(840, base); g.stroke('#FFFFFF', 4, .6)
    g.text(CX, 700, 'ODDS OF SURVIVAL', 28, '#FFFFFF', which='body', a=.85)
    with sat(g, 490, 900, out_back(q)):
        g.pill(0, 0, 140, 58, GOLD, '~1.5x', INK, 30)
    badge(g, I, 'MIXED', stem='stronger')


def s3(g, u, I):          # horizontal bars: social ties link bigger than obesity or inactivity
    rows = (('SOCIAL TIES', 1.0, TEAL, 'bigger'), ('OBESITY', .55, CORAL, 'obesity'), ('INACTIVITY', .6, GOLD, 'inactivity'))
    for k, (lab, v, col, stem) in enumerate(rows):
        y = 740 + k * 140
        g.text(140, y - 18, lab, 30, '#FFFFFF', which='body', align='l')
        q = max(I.at(stem, .7), ease(prog(u, 0, .35)) if k == 0 else 0)
        g.rrect(140, y, 700, 44, 22); g.fill(EDGE)
        if q > 0:
            g.rrect(140, y, 700 * v * q, 44, 22); g.fill(col)
    g.text(CX, 1150, 'LINK WITH LIFESPAN (ONE REVIEW)', 24, '#FFFFFF', which='body', a=.75)
    badge(g, I, 'MIXED', stem='bigger')


def s4(g, u, I):          # ten faceless people, about half dimmed and alone: 1 in 2 felt lonely
    q = I.at('half', .8)
    for k in range(10):
        x = 170 + (k % 5) * 160
        y = 860 + (k // 5) * 220
        lonely = k in (0, 2, 3, 6, 9)
        col = lerp_col(FRIENDS[k % 4], GREY, q) if lonely else FRIENDS[k % 4]
        dx = (-20 if lonely else 0) * q
        bust(g, x + dx, y, .75, col)
    with sat(g, CX, 1150, out_back(q)):
        g.pill(0, 0, 260, 60, GOLD, '~1 IN 2', INK, 32)
    badge(g, I, 'MIXED', stem='surgeon')


def lerp_col(c1, c2, x):
    a = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    return '#%02X%02X%02X' % tuple(int(lerp(a[i], b[i], clamp(x))) for i in range(3))


def s5(g, u, I):          # heart, blood vessel and brain, each with a rising risk arrow
    items = (('HEART', 'heart'), ('STROKE', 'stroke'), ('DEMENTIA', 'dementia'))
    for k, (lab, stem) in enumerate(items):
        x = 220 + k * 270
        q = max(I.at(stem, .6), .001)
        with sat(g, x, 880, lerp(.8, 1, out_back(q))):
            g.circle(0, 0, 110); g.fill(DEEP)
            g.circle(0, 0, 110); g.stroke(EDGE, 6)
            if k == 0:
                heart(g, 0, 0, 60)
            elif k == 1:
                g.rrect(-70, -22, 140, 44, 22); g.fill('#FF8FA3')
                g.rrect(-70, -12, 140, 24, 12); g.fill('#C84A62')
                g.circle(10, 0, 16); g.fill(GOLD)
            else:
                brain(g, 0, -10, .8)
        g.text(x, 1040, lab, 28, '#FFFFFF', which='body')
        if q > .05:
            g.arrow(x + 90, 860, x + 90, 800, CORAL, 8, 22, a=clamp(q * 2))
    with sat(g, CX, 1130, out_back(I.at('higher', .5))):
        g.pill(0, 0, 280, 56, CORAL, 'HIGHER RISK', INK, 28)
    badge(g, I, 'MIXED', stem='isolation')


def s6(g, u, I):          # a scatter of dots rising together, stamped CORRELATION, arrows both ways
    x0, y0, x1, y1 = 170, 1080, 600, 720
    g.ctx.move_to(x0, y1); g.ctx.line_to(x0, y0); g.ctx.line_to(x1, y0); g.stroke('#FFFFFF', 4, .6)
    g.text(x1, y0 + 40, 'FRIENDS', 24, '#FFFFFF', which='body', align='r', a=.8)
    g.text(x0 + 10, y1 - 14, 'HEALTH', 24, '#FFFFFF', which='body', align='l', a=.8)
    p = max(ease(prog(u, 0, .5)), .001)
    for k in range(22):
        if k / 22 > p:
            break
        f = ((k * .37) % 1)
        g.circle(x0 + 30 + f * 380, y0 - 30 - f * 280 + 40 * math.sin(k * 2.3), 10); g.fill(TEAL)
    q = I.at('shape', .7)
    heart(g, 760, 760, 44, HEART)
    bust(g, 760, 1100, .55, GOLD)
    g.arrow(730, 830, 730, 950, TEAL, 8, 24, a=clamp(I.at('correlations', .5) * 2))
    g.arrow(790, 950, 790, 830, CORAL, 8, 24, a=clamp(q * 2))
    with sat(g, 390, 760, lerp(1.6, 1, out_back(max(I.at('correlations', .5), .001))), rot=-.08, alpha=clamp(I.at('correlations', .5) * 2)):
        g.rrect(-170, -40, 340, 80, 12); g.fill(INK, .6)
        g.rrect(-170, -40, 340, 80, 12); g.stroke(GOLD, 6)
        g.text(0, 13, 'CORRELATION', 36, GOLD)
    badge(g, I, 'MIXED', stem='correlations')


def s7(g, u, I):          # a dropper over a faceless head in profile drips cold-virus particles
    with sat(g, 360, 1130, 1):
        g.ctx.move_to(-120, 0); g.ctx.curve_to(-120, -90, -80, -120, -20, -120)
        g.ctx.line_to(-20, -160); g.ctx.curve_to(-120, -170, -130, -280, -60, -330)
        g.ctx.curve_to(0, -380, 110, -350, 120, -260); g.ctx.line_to(150, -210); g.ctx.line_to(120, -200)
        g.ctx.curve_to(120, -160, 80, -150, 60, -150); g.ctx.line_to(60, -120)
        g.ctx.curve_to(110, -110, 130, -80, 130, 0); g.ctx.close_path(); g.fill(FIG)
    dx, dy = 560, 760
    with sat(g, dx, dy, 1, rot=.5):
        g.rrect(-22, -120, 44, 130, 10); g.fill(PAPER, .85)
        g.rrect(-30, -170, 60, 60, 24); g.fill(CORAL)
        g.poly([(-12, 10), (12, 10), (0, 50)]); g.fill(PAPER, .85)
    for k in range(4):
        ph = (I.t * .7 + k / 4) % 1
        x = lerp(540, 500, ph)
        y = lerp(810, 920, ph)
        virus(g, x, y, 9, I.t, math.sin(ph * math.pi))
    virus(g, 760, 900, 30, I.t)
    g.text(760, 990, 'COLD VIRUS', 26, '#FFFFFF', which='body')
    with sat(g, 760, 1080, out_back(I.at('volunteers', .5))):
        g.pill(0, 0, 220, 52, PANEL, '276 PEOPLE', '#FFFFFF', 24)
    badge(g, I, 'EARLY', stem='experiment')


def s8(g, u, I):          # bars: colds among people with few vs many kinds of relationships
    base = 1080
    p = ease(prog(u, 0, .45))
    for j, (lab, h, col, n) in enumerate((('FEW TIES', 280, CORAL, 1), ('MANY TIES', 110, TEAL, 6))):
        x = 320 + j * 340
        hh = h * max(p, .01)
        g.rrect(x - 95, base - hh, 190, hh, 24); g.fill(col)
        g.text(x, base + 46, lab, 28, '#FFFFFF', which='body')
        for k in range(n):
            bust(g, x - 75 + (k % 6) * 30 + (0 if n > 1 else 75), base - hh - 14, .22, FRIENDS[k % 4] if j else GREY)
    g.ctx.move_to(140, base); g.ctx.line_to(840, base); g.stroke('#FFFFFF', 4, .6)
    g.text(CX, 700, 'CAUGHT A COLD', 28, '#FFFFFF', which='body', a=.85)
    virus(g, 320, base - 280 * p - 80, 22, I.t, clamp(p * 2))
    with sat(g, 760, 790, out_back(I.at('caught', .5))):
        g.pill(0, 0, 240, 58, CORAL, 'HIGHER ODDS', INK, 28)
    badge(g, I, 'EARLY', stem='fewer')


def s9(g, u, I):          # a long timeline from 1938 to today; files stacking
    x0, x1, y = 150, 840, 960
    g.rrect(x0, y - 6, x1 - x0, 12, 6); g.fill(EDGE)
    p = ease(prog(u, 0, .85))
    g.rrect(x0, y - 6, (x1 - x0) * p, 12, 6); g.fill(GOLD)
    for yr in (1938, 1960, 1980, 2000, 2026):
        x = x0 + (yr - 1938) / (2026 - 1938) * (x1 - x0)
        g.circle(x, y, 12); g.fill(GOLD if (x - x0) / (x1 - x0) <= p else EDGE)
        g.text(x, y + 56, 'NOW' if yr == 2026 else str(yr), 28, '#FFFFFF', which='body', a=.8)
    for k in range(5):
        q = clamp(p * 5 - k)
        if q > 0:
            with sat(g, 230 + k * 140, 860 - k * 14, out_back(q)):
                g.rrect(-50, -60, 100, 120, 10); g.fill(PAPER)
                g.rrect(-50, -70, 50, 20, 6); g.fill(GOLD)
                bust(g, 0, 40, .3, FIG)
    with sat(g, CX, 1120, out_back(I.at('eighty', .5))):
        g.pill(0, 0, 300, 60, GOLD, '80+ YEARS', INK, 30)
    badge(g, I, 'MIXED', stem='harvard')


def s10(g, u, I):         # AGE 50: relationship hearts full -> AGE 80: health meter high
    g.card(130, 690, 300, 380, DEEP, 30, border=EDGE)
    g.text(280, 750, 'AGE 50', 38, '#FFFFFF')
    q = max(I.at('relationships', .8), ease(prog(u, 0, .3)))
    for k in range(3):
        heart(g, 200 + k * 80, 860, 30, HEART, .3 + .7 * clamp(q * 3 - k))
    bust(g, 240, 1040, .45, GOLD)
    bust(g, 320, 1040, .45, SKY)
    g.card(550, 690, 300, 380, DEEP, 30, border=EDGE)
    g.text(700, 750, 'AGE 80', 38, '#FFFFFF')
    r = I.at('healthiest', .9)
    g.rrect(660, 800, 80, 230, 40); g.fill(EDGE)
    lv = lerp(.2, .9, r)
    g.rrect(660, 800 + 230 * (1 - lv), 80, 230 * lv, 40); g.fill(TEAL)
    g.text(700, 1060, 'HEALTH', 26, '#FFFFFF', which='body', a=.8)
    g.arrow(450, 880, 530, 880, GOLD, 10, 30, a=clamp(q * 2))
    badge(g, I, 'MIXED', stem='people')


def s11(g, u, I):         # a train carriage: two faceless commuters chatting, commute meter rising
    g.rrect(120, 700, 760, 380, 40); g.fill('#16353A')
    g.rrect(120, 700, 760, 380, 40); g.stroke(EDGE, 8)
    for k in range(3):
        g.rrect(160 + k * 240, 740, 200, 110, 16); g.fill('#6FB7E8', .55)
    g.rrect(120, 1000, 760, 20, 0); g.fill(EDGE)
    bust(g, 380, 1000, .7, CORAL)
    bust(g, 600, 1000, .7, SKY)
    c = I.at('chatted', .5)
    for k, (x, col) in enumerate(((300, PAPER), (690, PAPER))):
        q = clamp(c * 2 - k * .5)
        if q > 0:
            with sat(g, x, 800, out_back(q)):
                g.rrect(-60, -34, 120, 68, 30); g.fill(col)
                g.poly([(-10 if k else 10, 30), (k * 40 - 20, 60), (20 if k else -20, 30)]); g.fill(col)
                for d in range(3):
                    g.circle(-28 + d * 28, 0, 8); g.fill(INK)
    e = I.at('enjoyed', .8)
    with sat(g, CX, 1130, out_back(e)):
        g.pill(0, 0, 340, 58, TEAL, 'BETTER COMMUTE', INK, 28)
    badge(g, I, 'EARLY', stem='commuters')


def s12(g, u, I):         # the question: a phone with a message bubble, Volt thinking, Not medical advice
    phone(g, 380, 900, 1.0)
    p = ease(prog(u, .1, .5))
    with sat(g, 400, 860, out_back(max(p, .001))):
        g.rrect(-80, -40, 160, 80, 24); g.fill(TEAL)
        g.text(0, 12, 'Hey!', 34, INK)
    q = ease(prog(u, .35, .75))
    if q > 0:
        with sat(g, 360, 960, out_back(q)):
            g.rrect(-70, -30, 140, 60, 24); g.fill(PAPER)
            heart(g, 0, 2, 16, HEART)
    mascots.draw(g, 'volt', 720, 1060, 160, I.t, 'think')
    g.qmark(810, 960, 80, GOLD, a=.5 + .5 * math.sin(I.t * 4))
    g.rrect(CX - 170, 532, 340, 50, 25); g.fill(INK, .8)
    g.text(CX, 567, 'Not medical advice', 30, '#FFFFFF', which='body', a=.9)


SHOTS = {i: f for i, f in enumerate((s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12))}
