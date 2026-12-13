"""Upgrade Daily #16: Does a gratitude journal work? Visual zone y 560-1180, centre x 490, art inside x 100-900."""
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
PAPER = '#F4ECD8'
RULE = '#C9BFA8'
SCRIPT = '#3B5A66'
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


def heart(g, x, y, r, col, a=1.0):
    cx = g.ctx
    cx.move_to(x, y + r * .9)
    cx.curve_to(x - r * 1.5, y - r * .1, x - r * .9, y - r * 1.3, x, y - r * .45)
    cx.curve_to(x + r * .9, y - r * 1.3, x + r * 1.5, y - r * .1, x, y + r * .9)
    cx.close_path(); g.fill(col, a)


def cup(g, x, y, r, col):
    g.rrect(x - r, y - r * .7, r * 1.6, r * 1.4, r * .3); g.fill(col)
    g.ctx.arc(x + r * .7, y, r * .4, -math.pi / 2, math.pi / 2); g.stroke(col, r * .22)
    for k in (-1, 0, 1):
        g.ctx.move_to(x - r * .2 + k * r * .4, y - r * 1.0)
        g.ctx.curve_to(x + k * r * .4, y - r * 1.3, x - r * .4 + k * r * .4, y - r * 1.5, x - r * .2 + k * r * .4, y - r * 1.8)
        g.stroke(col, r * .12, .6)


def icon(g, kind, x, y, r, t=0.0):
    if kind == 'sun':
        g.circle(x, y, r * .55); g.fill(GOLD)
        for k in range(8):
            a = k * math.tau / 8 + t * .5
            g.ctx.move_to(x + math.cos(a) * r * .75, y + math.sin(a) * r * .75)
            g.ctx.line_to(x + math.cos(a) * r, y + math.sin(a) * r); g.stroke(GOLD, r * .14)
    elif kind == 'cup':
        cup(g, x, y + r * .25, r * .7, CORAL)
    elif kind == 'heart':
        heart(g, x, y, r * .7, CORAL)
    elif kind == 'star':
        g.star(x, y, r * .8, GOLD)
    elif kind == 'leaf':
        g.ellipse(x, y, r * .45, r * .8); g.fill('#5FBF8F')
        g.ctx.move_to(x, y + r * .8); g.ctx.line_to(x, y - r * .6); g.stroke('#2F7F5A', r * .1)


def scribble(g, x, y, w, p, col=SCRIPT, lw=6, seed=0):
    """A hand-written line that grows left to right with progress p."""
    if p <= 0:
        return
    n = 24
    pts = []
    for k in range(int(n * clamp(p)) + 1):
        f = k / n
        pts.append((x + w * f, y + math.sin(f * 21 + seed) * 5 + math.sin(f * 9 + seed * 2) * 3))
    if len(pts) > 1:
        g.poly(pts, close=False); g.stroke(col, lw)


def pen(g, x, y, s=1.0, rot=-.7):
    with sat(g, x, y, s, rot=rot):
        g.poly([(0, 0), (-10, -26), (10, -26)]); g.fill('#E8D9B0')
        g.circle(0, -4, 3); g.fill(INK)
        g.rrect(-12, -150, 24, 126, 10); g.fill(GOLD)
        g.rrect(-12, -150, 24, 22, 8); g.fill(shade(GOLD, -.3))
        g.rrect(8, -140, 6, 60, 3); g.fill(shade(GOLD, -.35))


def journal(g, x, y, s, title='THANKFUL FOR', rows=(), t=0.0, write=None):
    """Open journal centred at (x, y), ~520 x 340 at s=1. rows = [(icon, progress)]; write = row index the pen is on."""
    with sat(g, x, y, s):
        g.shadow(0, 182, 250, 26, .4)
        g.rrect(-268, -178, 536, 356, 24); g.fill('#6B3E2E')
        for sx in (-1, 1):
            g.rrect(-256 if sx < 0 else 4, -168, 252, 336, 14); g.fill(PAPER)
        g.rrect(-10, -168, 20, 336, 6); g.fill(shade(PAPER, -.18))
        g.text(-130, -118, title, 28, SCRIPT)
        for k in range(6):
            yy = -80 + k * 44
            for x0 in (-236, 24):
                g.ctx.move_to(x0, yy); g.ctx.line_to(x0 + 212, yy); g.stroke(RULE, 2)
        tip = None
        for k, (kind, p) in enumerate(rows[:6]):
            col_left = k < 3
            xx = -226 if col_left else 34
            yy = -88 + (k % 3) * 88 + (0 if col_left else -30)
            if p > 0:
                icon(g, kind, xx + 18, yy, 22 * clamp(p * 3), t)
                scribble(g, xx + 52, yy + 4, 150, ease(prog(p, .2, 1)), seed=k * 1.7)
                if write == k:
                    tip = (xx + 52 + 150 * ease(prog(p, .2, 1)), yy + 4)
        if tip:
            pen(g, tip[0], tip[1] + math.sin(t * 20) * 3, .9)


def meter(g, x, y, h, val, lab, col=TEAL, hype=None):
    """Tall vertical meter, val 0-1; optional dashed hype line at hype (0-1)."""
    g.rrect(x - 40, y - h, 80, h, 40); g.fill(INK, .7)
    g.rrect(x - 40, y - h, 80, h, 40); g.stroke(EDGE, 5)
    hh = max((h - 16) * clamp(val), 2)
    g.rrect(x - 30, y - 8 - hh, 60, hh, 30); g.fill(col)
    if hype is not None:
        yy = y - 8 - (h - 16) * hype
        g.ctx.move_to(x - 70, yy); g.ctx.line_to(x + 70, yy); g.stroke(GOLD, 5, .9, dash=[14, 10])
        g.text(x, yy - 18, 'HYPE', 24, GOLD, which='body')
    g.text(x, y + 44, lab, 24, '#FFFFFF', which='body', a=.85)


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


def bust(g, x, y, s, col, a=1.0):
    """Faceless head-and-shoulders figure; (x, y) = base centre."""
    with sat(g, x, y, s, alpha=a):
        g.ctx.move_to(-80, 0); g.ctx.curve_to(-80, -80, -50, -100, 0, -100)
        g.ctx.curve_to(50, -100, 80, -80, 80, 0); g.ctx.close_path(); g.fill(shade(col, -.15))
        g.circle(0, -145, 48); g.fill(col)


def mini_book(g, x, y, s, col, kind, t=0.0):
    """A closed notebook with a coloured band and an icon on the cover."""
    with sat(g, x, y, s):
        g.shadow(0, 150, 110, 16, .35)
        g.rrect(-110, -140, 220, 280, 18); g.fill(shade(col, -.35))
        g.rrect(-100, -140, 210, 280, 16); g.fill(PAPER)
        g.rrect(-100, -140, 30, 280, 10); g.fill(col)
        if kind == 'heart':
            heart(g, 15, -30, 46, col)
        elif kind == 'storm':
            g.cloud(15, -50, .9, '#8C9AA0')
            g.poly([(5, -20), (-15, 25), (8, 25), (-6, 70), (34, 10), (12, 10), (26, -20)]); g.fill(CORAL)
        elif kind == 'cal':
            g.rrect(-40, -80, 110, 100, 10); g.fill('#FFFFFF')
            g.rrect(-40, -80, 110, 26, 8); g.fill(GREY)
            for r in range(2):
                for c in range(4):
                    g.rrect(-30 + c * 25, -44 + r * 28, 16, 16, 4); g.fill(FIG)
        for k in range(3):
            g.rrect(-55, 60 + k * 22, 140 - k * 30, 9, 4); g.fill(RULE)


def study_card(g, x, y, s, col=PAPER, top=TEAL):
    with sat(g, x, y, s):
        g.rrect(-45, -58, 90, 116, 12); g.fill(col, .95)
        g.rrect(-30, -40, 60, 9, 4); g.fill(top)
        for k in range(3):
            g.rrect(-30, -18 + k * 16, 60 - k * 12, 7, 3); g.fill(FIG)


# effect-size chart shared by shots 6-8: d values from Davis et al. 2016
BARS = (('VS NOTHING', .31, TEAL, 'SMALL'), ('VS WRITING', .17, GOLD, 'SMALLER'), ('VS UPBEAT', 0.0, CORAL, 'A TIE'))
LARGE = .8


def effect_chart(g, u, I, upto, stem):
    x0, base, H = 150, 1060, 380          # H px per d = 1 * .475 (so d = .8 at 304 px)
    scale = H / LARGE * .8
    g.card(110, 640, 770, 520, DEEP, 30, border=EDGE)
    g.text(140, 700, 'EFFECT SIZE', 24, '#FFFFFF', which='body', a=.75, align='l')
    yl = base - LARGE * scale
    g.ctx.move_to(140, yl); g.ctx.line_to(850, yl); g.stroke(GOLD, 4, .8, dash=[16, 12])
    g.text(850, yl - 14, 'LARGE EFFECT', 22, GOLD, which='body', align='r')
    g.ctx.move_to(140, base); g.ctx.line_to(850, base); g.stroke('#FFFFFF', 3, .6)
    for k, (lab, d, col, word) in enumerate(BARS):
        x = 260 + k * 235
        if k < upto:
            hh = max(d * scale, 6)
            g.rrect(x - 60, base - hh, 120, hh, 14 if hh > 20 else 3); g.fill(col)
            g.text(x, base - hh - 22, word, 26, col)
        elif k == upto:
            p = ease(prog(u, 0, .55))
            hh = max(d * scale * p, 6)
            g.rrect(x - 60, base - hh, 120, hh, 14 if hh > 20 else 3); g.fill(col)
            q = I.at(stem, .5)
            if q > 0:
                with sat(g, x, base - max(d * scale, 6) - 22, out_back(q)):
                    g.text(0, 0, word, 28, col)
        else:
            g.rrect(x - 60, base - 120, 120, 120, 14); g.stroke('#FFFFFF', 3, .25, dash=[10, 8])
        g.text(x, base + 40, lab, 22, '#FFFFFF', which='body', a=.85 if k <= upto else .35)


# ---------------------------------------------------------------- shots
def s0(g, u, I):          # poster: a glowing gratitude journal being written, a meter with a small lift under a HYPE line, Volt thinking
    g.glow(380, 900, 340, GOLD, .18)
    p = ease(prog(u, 0, 1.5))
    rows = (('sun', 1), ('cup', 1), ('heart', clamp(.62 + p * .38)))
    journal(g, 360, 850, .9, 'THANKFUL FOR', rows, I.t, write=2)
    meter(g, 760, 1100, 400, .3 + .03 * math.sin(I.t * 3), 'HAPPINESS', TEAL, hype=.85)
    g.qmark(760, 680, 70, GOLD, a=.75 + .25 * math.sin(I.t * 4))
    mascots.draw(g, 'volt', 560, 1170, 140, I.t, 'think')
    badge(g, I, 'MIXED', stem='less')


def s1(g, u, I):          # 2003 sticker, a page of five blessings filling in, 192 STUDENTS, 5 A WEEK
    sticker(g, 200, 690, out_back(clamp(u * 4)), '2003')
    p = ease(prog(u, 0, .9))
    kinds = ('sun', 'cup', 'heart', 'star', 'leaf')
    with sat(g, 560, 880, 1):
        g.shadow(0, 230, 200, 20, .35)
        g.rrect(-210, -220, 420, 440, 22); g.fill(PAPER)
        g.text(0, -168, 'THIS WEEK', 30, SCRIPT)
        for k in range(5):
            yy = -105 + k * 70
            g.ctx.move_to(-170, yy + 20); g.ctx.line_to(180, yy + 20); g.stroke(RULE, 2)
            q = clamp(p * 5.2 - k)
            g.text(-182, yy + 12, f'{k + 1}.', 26, SCRIPT, which='body', align='l')
            if q > 0:
                icon(g, kinds[k], -115, yy, 22 * clamp(q * 3), I.t)
                scribble(g, -80, yy + 4, 230 - (k % 2) * 50, ease(q), seed=k)
    for j in range(16):
        r, c = divmod(j, 4)
        q = clamp(ease(prog(u, 0, .5)) * 2.2 - j * .06)
        bust(g, 140 + c * 62, 830 + r * 72, .3 * out_back(q), WARM[j % 5])
    with sat(g, 230, 1140, out_back(I.at('students', .5))):
        g.pill(0, 0, 260, 58, PANEL, '192 STUDENTS', '#FFFFFF', 26)
    with sat(g, 600, 1160, out_back(I.at('five', .5))):
        g.pill(0, 0, 300, 60, GOLD, '5 EACH WEEK', INK, 28)
    badge(g, I, 'EARLY', stem='classic')


def s2(g, u, I):          # three notebooks: GRATITUDE, HASSLES, EVENTS
    items = (('GRATITUDE', 'heart', GOLD, None), ('HASSLES', 'storm', CORAL, 'hassles'), ('EVENTS', 'cal', FIG, 'events'))
    for k, (lab, kind, col, stem) in enumerate(items):
        x = 230 + k * 265
        q = ease_out(clamp(u * 3)) if stem is None else I.at(stem, .5)
        q = max(q, .0)
        y = lerp(940, 880, q)
        mini_book(g, x, y, .9 * lerp(.85, 1, q), col, kind, I.t)
        g.text(x, 1080, lab, 28, col if q > .5 else '#FFFFFF', which='body', a=lerp(.35, 1, q))
    with sat(g, CX, 1150, out_back(I.at('week', .5))):
        g.pill(0, 0, 320, 54, PANEL, '3 GROUPS, SAME TASK', '#FFFFFF', 22)
    badge(g, I, 'EARLY', stem='others')


def bars3(g, u, x0, title, vals, q, top=6.0):
    """Three bars (gratitude, hassles, events) on a full 0-6 scale."""
    g.card(x0, 650, 350, 440, DEEP, 30, border=EDGE)
    g.text(x0 + 175, 712, title, 26, '#FFFFFF', which='body')
    base, H = 1010, 250
    for j, (v, col, lab) in enumerate(zip(vals, (GOLD, CORAL, FIG), ('THANKS', 'HASSLE', 'EVENT'))):
        x = x0 + 75 + j * 100
        hh = H * v / top * max(ease(q), .03)
        g.rrect(x - 34, base - hh, 68, hh, 14); g.fill(col)
        g.text(x, base + 36, lab, 18, '#FFFFFF', which='body', a=.8)


def s3(g, u, I):          # LIFE RATED and HOPEFUL bars on a full scale: gratitude a little higher
    bars3(g, u, 120, 'LIFE RATED', (5.05, 4.67, 4.66), prog(u, 0, .5))
    bars3(g, u, 510, 'HOPEFUL', (5.48, 5.11, 5.10), prog(u, .15, .65))
    with sat(g, CX, 1150, out_back(I.at('higher', .5))):
        g.pill(0, 0, 300, 56, GOLD, 'A BIT HIGHER', INK, 26)
    badge(g, I, 'EARLY', stem='ten')


def s4(g, u, I):          # SYMPTOMS card with ache marks fading, EXERCISE card with a sneaker and stopwatch
    g.card(120, 650, 350, 440, DEEP, 30, border=EDGE)
    g.card(510, 650, 350, 440, DEEP, 30, border=EDGE)
    q1 = I.at('symptoms', .9)
    bust(g, 295, 960, .9, FIG)
    for k in range(5):
        a = (1 - .7 * q1) * (.6 + .4 * math.sin(I.t * 6 + k))
        ang = -2.6 + k * .5
        x, y = 295 + math.cos(ang) * 75, 830 + math.sin(ang) * 75
        g.poly([(x, y), (x + 10, y - 12), (x + 18, y), (x + 28, y - 12)], close=False); g.stroke(CORAL, 6, a)
    g.arrow(420, 760, 420, 880, TEAL, 10, 26, a=q1)
    g.text(295, 1050, 'SYMPTOMS', 26, '#FFFFFF', which='body')
    q2 = I.at('exercise', .6)
    with sat(g, 685, 900 - 10 * abs(math.sin(I.t * 5)) * q2, 1, rot=-.08):
        g.rrect(-90, -30, 180, 60, 26); g.fill(TEAL)
        g.rrect(-90, 10, 190, 22, 10); g.fill('#FFFFFF')
        g.rrect(-80, -70, 90, 60, 24); g.fill(TEAL)
        for k in range(3):
            g.ctx.move_to(-60 + k * 18, -55); g.ctx.line_to(-40 + k * 18, -20); g.stroke('#FFFFFF', 4)
    g.circle(760, 760, 36); g.fill('#071F22'); g.circle(760, 760, 36); g.stroke('#FFFFFF', 5)
    ang = -math.pi / 2 + I.t * 3
    g.ctx.move_to(760, 760); g.ctx.line_to(760 + math.cos(ang) * 24, 760 + math.sin(ang) * 24); g.stroke(GOLD, 6)
    g.arrow(610, 880, 610, 760, TEAL, 10, 26, a=q2)
    g.text(685, 1050, 'EXERCISE', 26, '#FFFFFF', which='body')
    with sat(g, CX, 1150, out_back(I.at('reported', .5))):
        g.pill(0, 0, 280, 54, PANEL, 'SELF-REPORTED', '#FFFFFF', 24)
    badge(g, I, 'EARLY', stem='even')


def s5(g, u, I):          # dozens of trial cards sliding into a stack; a big EFFECT bar shrinking
    p = ease(prog(u, 0, .8))
    for j in range(36):
        r, c = divmod(j, 6)
        sx, sy = 160 + c * 62, 700 + r * 72
        q = clamp(p * 1.6 - j * .02)
        study_card(g, sx, sy, .42 * out_back(q), PAPER, (TEAL, GOLD, CORAL)[j % 3])
    q = I.at('shrank', 1.0)
    hh = lerp(380, 120, ease(q))
    g.rrect(640, 1080 - 380, 150, 380, 20); g.stroke('#FFFFFF', 3, .3, dash=[10, 8])
    g.rrect(640, 1080 - hh, 150, hh, 20); g.fill(TEAL)
    g.text(715, 1120, 'EFFECT', 26, '#FFFFFF', which='body')
    if q > 0:
        g.arrow(830, 720, 830, 900, CORAL, 10, 28, a=q)
    with sat(g, 340, 1150, out_back(I.at('dozens', .5))):
        g.pill(0, 0, 300, 58, GOLD, 'DOZENS OF TRIALS', INK, 25)
    badge(g, I, 'MIXED', stem='reviews')


def s6(g, u, I):          # effect chart: VS NOTHING bar, SMALL
    effect_chart(g, u, I, 0, 'small')
    badge(g, I, 'MIXED', stem='versus')


def s7(g, u, I):          # effect chart: VS WRITING bar, SMALLER
    effect_chart(g, u, I, 1, 'lift')
    badge(g, I, 'STRONG', stem='compared')


def s8(g, u, I):          # effect chart: VS UPBEAT flat, A TIE
    effect_chart(g, u, I, 2, 'tie')
    badge(g, I, 'MIXED', stem='against')


def s9(g, u, I):          # 27 study dots around a rain cloud that lightens a little; SMALL EFFECT
    p = ease(prog(u, 0, .7))
    for j in range(27):
        r, c = divmod(j, 9)
        a = clamp(p * 2.5 - j * .06)
        g.circle(170 + c * 40, 1030 + r * 40, 13 * a); g.fill(WARM[j % 5], .95)
    q = I.at('small', .9)
    with sat(g, 340, 800, 1):
        g.cloud(0, 0, 2.0, shade('#7F8C92', .25 * q))
        for k in range(6):
            dy = ((I.t * 160 + k * 45) % 130)
            g.droplet(-80 + k * 32, 70 + dy, 9, '#5CC8FF', a=(1 - .5 * q) * (1 - dy / 130))
    with sat(g, 700, 830, 1):
        g.ctx.arc(0, 60, 150, math.pi, math.tau); g.stroke('#FFFFFF', 20, .15)
        v = lerp(.75, .62, ease(q))
        g.ctx.arc(0, 60, 150, math.pi, math.pi + math.pi * v); g.stroke(CORAL, 20)
        ang = math.pi + math.pi * v
        g.ctx.move_to(0, 60); g.ctx.line_to(math.cos(ang) * 115, 60 + math.sin(ang) * 115); g.stroke(GOLD, 9)
        g.circle(0, 60, 14); g.fill('#FFFFFF')
        g.text(0, 120, 'SYMPTOMS', 24, '#FFFFFF', which='body', a=.85)
    with sat(g, 340, 1150, out_back(I.at('twenty', .5))):
        g.pill(0, 0, 250, 56, PANEL, '27 STUDIES', '#FFFFFF', 26)
    with sat(g, 700, 1010, out_back(I.at('effect', .5))):
        g.pill(0, 0, 260, 58, GOLD, 'SMALL DIP', INK, 27)
    badge(g, I, 'STRONG', stem='depression')


def s10(g, u, I):         # journal on the left, a care card with two speech bubbles on the right; NO SUBSTITUTE stamp
    journal(g, 260, 860, .5, 'THANKFUL FOR', (('sun', 1), ('heart', 1), ('cup', 1)), I.t)
    g.text(260, 1000, 'JOURNAL', 26, GOLD, which='body')
    g.card(520, 700, 340, 330, DEEP, 30, border=TEAL)
    g.rrect(560, 750, 170, 80, 26); g.fill(TEAL)
    g.poly([(590, 826), (580, 860), (620, 828)]); g.fill(TEAL)
    g.rrect(650, 850, 170, 80, 26); g.fill(PAPER)
    g.poly([(790, 926), (800, 960), (760, 928)]); g.fill(PAPER)
    for k in range(3):
        g.circle(605 + k * 40, 790, 8); g.fill(INK)
    g.text(690, 1000, 'PROVEN CARE', 26, TEAL, which='body')
    g.arrow(400, 860, 500, 860, '#FFFFFF', 8, 24, a=.5)
    stamp(g, CX, 1120, I.at('substitute', .5), 'NO SUBSTITUTE', CORAL, 400, 34)
    badge(g, I, 'STRONG', stem='researchers')


def week(g, x0, y, ticks, lab, col, q, t):
    days = 'MTWTFSS'
    g.text(x0, y - 50, lab, 26, col, which='body', align='l')
    for k in range(7):
        x = x0 + 25 + k * 66
        g.rrect(x - 26, y - 26, 52, 64, 12); g.fill(PANEL)
        g.text(x, y - 2, days[k], 20, '#FFFFFF', which='body', a=.7)
        if k in ticks:
            j = ticks.index(k)
            a = clamp(q * 3 - j * .6)
            if a > 0:
                heart(g, x, y + 22, 13 * out_back(a), col)


def s11(g, u, I):         # ONCE A WEEK row (one heart) with a meter up vs 3X A WEEK row (three hearts) with a flat meter
    q = ease(prog(u, 0, .6))
    week(g, 130, 760, [6], 'ONCE A WEEK', TEAL, q, I.t)
    week(g, 130, 980, [0, 2, 4], '3 TIMES A WEEK', CORAL, q, I.t)
    w = I.at('beat', .8)
    g.text(770, 640, 'WELL-BEING', 22, '#FFFFFF', which='body', a=.8)
    meter(g, 770, 860, 200, lerp(.35, .7, w), '', TEAL)
    meter(g, 770, 1080, 200, .35, '', CORAL)
    if w > 0:
        g.check(840, 720, .8 * out_back(w), TEAL)
    with sat(g, CX, 1150, out_back(I.at('twist', .5))):
        g.pill(0, 0, 260, 54, GOLD, 'ONE STUDY', INK, 25)
    badge(g, I, 'EARLY', stem='twist')


def s12(g, u, I):         # Volt nudging a gauge needle up a little; NUDGE pill, NOT A CURE crossed, FREE tag
    with sat(g, 600, 900, 1):
        g.ctx.arc(0, 60, 190, math.pi, math.tau); g.stroke('#FFFFFF', 22, .15)
        v = lerp(.5, .6, ease(I.at('nudge', .8)))
        g.ctx.arc(0, 60, 190, math.pi, math.pi + math.pi * v); g.stroke(TEAL, 22)
        ang = math.pi + math.pi * v
        g.ctx.move_to(0, 60); g.ctx.line_to(math.cos(ang) * 150, 60 + math.sin(ang) * 150); g.stroke(GOLD, 10)
        g.circle(0, 60, 16); g.fill('#FFFFFF')
        g.text(0, 120, 'WELL-BEING', 24, '#FFFFFF', which='body', a=.85)
    mascots.draw(g, 'volt', 260, 1040, 220, I.t, 'wave')
    with sat(g, 600, 690, out_back(I.at('nudge', .5))):
        g.pill(0, 0, 220, 58, TEAL, 'A NUDGE', INK, 28)
    q = I.at('cure', .5)
    with sat(g, 520, 1140, out_back(q)):
        g.pill(0, 0, 250, 54, PANEL, 'NOT A CURE', '#FFFFFF', 24)
    with sat(g, 790, 1140, out_back(I.at('free', .5)), rot=-.08):
        g.pill(0, 0, 180, 54, GOLD, 'FREE', INK, 26)
    badge(g, I, 'MIXED', stem='nudge')


def s13(g, u, I):         # question: an empty 3 GOOD THINGS page under a moon, pen bobbing, Volt thinking
    g.moon(800, 690, 50, '#F4F1DE')
    for k in range(5):
        g.sparkle(150 + k * 150, 650 + (k % 2) * 40, 10, '#FFFFFF', a=.4 + .4 * math.sin(I.t * 3 + k))
    with sat(g, 400, 890, 1):
        g.shadow(0, 200, 230, 20, .35)
        g.rrect(-250, -190, 500, 380, 22); g.fill(PAPER)
        g.text(0, -138, '3 GOOD THINGS', 34, SCRIPT)
        for k in range(3):
            yy = -50 + k * 80
            g.text(-210, yy + 10, f'{k + 1}.', 30, SCRIPT, which='body', align='l')
            g.ctx.move_to(-170, yy + 20); g.ctx.line_to(210, yy + 20); g.stroke(RULE, 3)
        q = I.at('write', 1.2)
        scribble(g, -160, -42, 200, q, seed=1)
        pen(g, -160 + 200 * q, -38 + math.sin(I.t * 4) * 6, .6, rot=.5)
    mascots.draw(g, 'volt', 770, 1070, 170, I.t, 'think')
    g.qmark(860, 960, 70, GOLD, a=.5 + .5 * math.sin(I.t * 4))
    g.rrect(CX - 170, 532, 340, 50, 25); g.fill(INK, .8)
    g.text(CX, 567, 'Not medical advice', 30, '#FFFFFF', which='body', a=.9)


SHOTS = {i: f for i, f in enumerate((s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13))}
