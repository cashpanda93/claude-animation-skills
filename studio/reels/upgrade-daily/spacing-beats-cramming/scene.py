"""Upgrade Daily #9: Why spacing beats cramming. Visual zone y 560-1180, centre x 490, art inside x 100-900."""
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
SEPIA = '#C9A27A'
BOOKS = ('#7FB8FF', '#2EF2D0', '#FFC857', '#FF9A7A', '#B49CFF')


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


def block(g, x, y, w, h, k):
    """One study block (a closed book lying flat), (x, y) = bottom centre."""
    col = BOOKS[k % len(BOOKS)]
    g.rrect(x - w / 2, y - h, w, h, 6); g.fill(col)
    g.rrect(x - w / 2 + 6, y - h + 5, w - 12, h * .32, 3); g.fill(PAPER, .85)
    g.rrect(x - w / 2, y - h, 8, h, 4); g.fill(shade(col, -.3))


def day_slot(g, x, y, w, label, a=1.0):
    g.rrect(x - w / 2, y, w, 10, 5); g.fill(EDGE, a)
    g.text(x, y + 46, label, 24, '#FFFFFF', which='body', a=.75 * a)


def meter(g, x, y, w, h, lvl, col, label):
    """Vertical memory meter with a small brain-ish bulb label above."""
    g.rrect(x - w / 2, y - h, w, h, w / 2); g.fill(EDGE)
    if lvl > 0:
        g.rrect(x - w / 2, y - h * lvl, w, h * lvl, w / 2)
        g.paint(g.vgrad(y - h, y, [(0, shade(col, .2)), (1, shade(col, -.3))]))
    g.text(x, y + 44, label, 24, '#FFFFFF', which='body', a=.8)


def calendar(g, x, y, w, h, top, big, col=TEAL, a=1.0, size=None):
    """A tear-off calendar page centred at (x, y)."""
    with sat(g, x, y, 1, alpha=a):
        g.card(-w / 2, -h / 2, w, h, PAPER, 22)
        g.rrect(-w / 2, -h / 2, w, h * .28, 22); g.fill(col)
        g.rrect(-w / 2, -h / 2 + h * .14, w, h * .14, 0); g.fill(col)
        for k in (-1, 1):
            g.rrect(k * w * .25 - 7, -h / 2 - 16, 14, 34, 7); g.fill('#5E6B70')
        g.text(0, -h / 2 + h * .2, top, h * .11, INK, which='body')
        g.text(0, h * .3, big, size or h * .4, INK)


def flashcard(g, x, y, w, h, flip, front='?', back=None, col=PAPER):
    """A card that flips around its vertical axis: flip 0 = front, 1 = back."""
    sx = abs(math.cos(flip * math.pi))
    with sat(g, x, y, 1, sx=max(sx, .02), sy=1):
        g.card(-w / 2, -h / 2, w, h, col if flip < .5 else '#FFF6DE', 20)
        if flip < .5:
            g.text(0, h * .14, front, h * .4, INK)
        else:
            g.circle(0, 0, h * .22); g.fill(TEAL)
            g.check(0, 4, h / 220, INK)


def bust(g, x, y, s, col=SEPIA):
    """A faceless historical portrait bust in an oval frame."""
    with sat(g, x, y, s):
        g.ellipse(0, 0, 150, 190); g.fill('#5A3F28')
        g.ellipse(0, 0, 136, 176); g.fill('#E9D8BE')
        with g.clip_rect(-136, -176, 272, 352, 120):
            g.ctx.move_to(-120, 176); g.ctx.curve_to(-120, 60, -60, 40, 0, 40)
            g.ctx.curve_to(60, 40, 120, 60, 120, 176); g.ctx.close_path(); g.fill(shade(col, -.35))
            g.rrect(-24, 0, 48, 50, 10); g.fill(col)
            g.ellipse(0, -50, 62, 74); g.fill(col)
            g.ctx.move_to(-28, 10); g.ctx.curve_to(-20, 50, 20, 50, 28, 10); g.ctx.close_path(); g.fill(shade(col, -.45))
            g.poly([(-16, 40), (0, 70), (16, 40)]); g.fill('#FFFFFF', .8)


def highlighter(g, x, y, s, rot=-.6):
    with sat(g, x, y, s, rot=rot):
        g.rrect(-110, -26, 170, 52, 14); g.fill(GOLD)
        g.rrect(60, -20, 40, 40, 6); g.fill('#3A5A5E')
        g.poly([(100, -14), (130, -8), (130, 8), (100, 14)]); g.fill(GOLD)
        g.rrect(-90, -18, 60, 36, 10); g.fill('#FFFFFF', .3)


# ---------------------------------------------------------------- shots
def s0(g, u, I):          # poster: CRAM (one tall pile, low memory) vs SPACE (small stacks over days, full memory)
    g.text(130, 690, 'CRAM', 36, CORAL, align='l')
    g.text(130, 1000, 'SPACE', 36, TEAL, align='l')
    for d in range(4):
        x = 190 + d * 120
        day_slot(g, x, 890, 100, f'DAY {d + 1}')
        day_slot(g, x, 1130, 100, f'DAY {d + 1}')
    for k in range(6):
        block(g, 550, 890 - k * 30, 96, 26, k)
    for d in range(4):
        for k in range(2):
            block(g, 190 + d * 120, 1130 - k * 30, 96, 26, d * 2 + k)
    meter(g, 730, 890, 64, 180, .28 + .02 * math.sin(I.t * 3), CORAL, 'MEMORY')
    meter(g, 730, 1130, 64, 180, .9 + .02 * math.sin(I.t * 3), TEAL, 'MEMORY')
    for k in range(3):
        ph = (I.t * .6 + k / 3) % 1
        g.circle(730 + 14 * math.sin(k * 2), 900 + ph * 50, 7); g.fill(CORAL, .8 * (1 - ph))
    g.cross(805, 800, .7, CORAL)
    g.check(805, 1040, .8, TEAL)
    mascots.draw(g, 'volt', 880, 900, 110, I.t, 'point')
    badge(g, I, 'STRONG', stem='keep')


def s1(g, u, I):          # a faceless 1885 portrait with a notebook of nonsense syllables
    g.glow(320, 870, 250, SEPIA, .15)
    bust(g, 320, 870, 1.0)
    with sat(g, 320, 1110, 1):
        g.pill(0, 0, 200, 56, SEPIA, '1885', INK, 30)
    g.card(560, 700, 300, 380, '#F4ECD8', 16)
    for k, syl in enumerate(('DAX', 'BOK', 'YAT', 'ZEP', 'MIF')):
        q = clamp(ease_out(prog(u, .1 + k * .1, .3 + k * .1)) * 2)
        g.text(710, 780 + k * 62, syl, 40, '#5A3F28', a=q)
    p = I.at('spacing', .6)
    with sat(g, 710, 1130, out_back(p)):
        g.pill(0, 0, 300, 58, TEAL, 'SPACING EFFECT', INK, 26)
    badge(g, I, 'STRONG', stem='spotted')


def s2(g, u, I):          # the same six blocks slide from one day out across three days; memory rises
    p = I.at('several', 1.2)
    xs = [210, 390, 570]
    for d, x in enumerate(xs):
        day_slot(g, x, 1060, 150, f'DAY {d + 1}')
    for k in range(6):
        x0, y0 = 210, 1060 - k * 34
        d = k // 2
        x1, y1 = xs[d], 1060 - (k % 2) * 34
        e = ease(clamp(p * 1.4 - k * .08))
        block(g, lerp(x0, x1, e), lerp(y0, y1, e) - 60 * math.sin(e * math.pi), 130, 30, k)
    meter(g, 800, 1060, 80, 300, lerp(.35, .85, I.at('days', 1.0)), TEAL, 'REMEMBERED')
    g.text(390, 760, 'SAME TOTAL TIME', 30, '#FFFFFF', which='body', a=.85)
    badge(g, I, 'STRONG', stem='spread')


def s3(g, u, I):          # experiment cards fill a grid: 317 EXPERIMENTS
    p = max(ease(prog(u, 0, .7)), .001)
    n = 60
    for j in range(n):
        q = clamp(p * 1.8 - j * .012)
        with sat(g, 165 + (j % 10) * 74, 690 + (j // 10) * 72, out_back(q)):
            g.rrect(-28, -30, 56, 60, 8); g.fill(PAPER, .9)
            g.rrect(-18, -16, 36, 6, 3); g.fill(TEAL)
            g.rrect(-18, -2, 26, 6, 3); g.fill(TEAL, .6)
    with sat(g, CX, 1130, out_back(I.at('three', .5))):
        g.pill(0, 0, 360, 70, GOLD, '317 EXPERIMENTS', INK, 32)
    badge(g, I, 'STRONG', stem='review')


def s4(g, u, I):          # 271 comparison dots, only 12 coral: spacing ahead almost every time
    p = max(ease(prog(u, 0, .55)), .001)
    coral = {17, 41, 66, 90, 118, 139, 160, 187, 205, 228, 249, 266}
    cols, step = 21, 36
    for k in range(271):
        if k / 271 > p:
            break
        x = 130 + (k % cols) * step
        y = 660 + (k // cols) * step
        g.circle(x, y, 13); g.fill(CORAL if k in coral else TEAL, .95)
    q = I.at('every', .5)
    with sat(g, CX, 1150, out_back(q)):
        g.pill(0, 0, 400, 64, TEAL, 'SPACING AHEAD ~95%', INK, 28)
    badge(g, I, 'STRONG', stem='comparison')


def s5(g, u, I):          # two timelines: test in a week (short gaps) vs test in a year (long gaps)
    for j, (lab, gaps, flag) in enumerate((('TEST IN A WEEK', [0, .12, .24], .45), ('TEST IN A YEAR', [0, .3, .62], 1.0))):
        y = 800 + j * 230
        g.text(130, y - 50, lab, 30, '#FFFFFF', which='body', align='l')
        g.rrect(130, y - 5, 720, 10, 5); g.fill(EDGE)
        p = I.at('longer', .8) if j == 0 else I.at('gaps', .8)
        p = max(p, .25 if j == 0 else 0)
        for k, f in enumerate(gaps):
            q = clamp(p * 3 - k * .6)
            if q > 0:
                with sat(g, 160 + f * 680, y, out_back(q)):
                    block(g, 0, 18, 70, 30, k + j)
        fx = 160 + flag * 660
        g.rrect(fx - 4, y - 70, 8, 75, 4); g.fill(GOLD)
        g.poly([(fx + 4, y - 70), (fx + 60, y - 55), (fx + 4, y - 40)]); g.fill(GOLD)
    with sat(g, 640, 1110, out_back(I.at('gaps', .5))):
        g.pill(0, 0, 290, 58, GOLD, 'BIGGER GAPS', INK, 28)
    badge(g, I, 'STRONG', stem='longer')


def s6(g, u, I):          # CRAM feels smooth, SPACE feels like effort
    for j, (lab, col, x) in enumerate((('CRAM', CORAL, 280), ('SPACE', TEAL, 700))):
        g.card(x - 180, 680, 360, 420, DEEP, 32, border=EDGE)
        g.text(x, 750, lab, 40, col)
    # cram: an easy downhill slide with Volt
    g.ctx.move_to(130, 840); g.ctx.curve_to(240, 860, 300, 1030, 430, 1040); g.stroke(CORAL, 12)
    p = (I.t * .35) % 1
    mascots.draw(g, 'volt', lerp(160, 400, p), lerp(810, 990, ease(p)), 80, I.t, 'wow')
    # space: steps up with effort droplets
    for k in range(4):
        g.rrect(560 + k * 70, 1040 - k * 50, 70, 50 + k * 50, 8); g.fill(TEAL, .8)
    with sat(g, 280, 1060, out_back(I.at('easier', .5))):
        g.pill(0, 0, 230, 52, CORAL, 'FEELS EASY', INK, 24)
    with sat(g, 700, 830, out_back(I.at('cram', .5))):
        g.pill(0, 0, 260, 52, PANEL, 'FEELS HARDER', '#FFFFFF', 24)
    badge(g, I, 'MIXED', stem='feels')


def s7(g, u, I):          # THOUGHT vs SCORED: people rate cramming higher but score lower
    base = 1060
    for j, (lab, h_cram, h_space, stem) in enumerate((('RATED', 260, 170, 'rated'), ('SCORED', 140, 245, 'scoring'))):
        x = 290 + j * 380
        q = max(I.at(stem, .8), ease(prog(u, 0, .5)) if j == 0 else 0, .001)
        g.rrect(x - 120, base - h_cram * q, 100, h_cram * q, 16); g.fill(CORAL)
        g.rrect(x + 20, base - h_space * q, 100, h_space * q, 16); g.fill(TEAL)
        g.text(x, base + 50, lab, 32, '#FFFFFF')
    g.ctx.move_to(130, base); g.ctx.line_to(850, base); g.stroke('#FFFFFF', 4, .6)
    for x, lab, col in ((300, 'CRAM', CORAL), (480, 'SPACE', TEAL)):
        g.circle(x - 50, 700, 12); g.fill(col)
        g.text(x - 30, 710, lab, 26, '#FFFFFF', which='body', align='l')
    badge(g, I, 'MIXED', stem='study')


def s8(g, u, I):          # a flashcard flips to a check; rereading a book is crossed out
    f = I.at('yourself', .8)
    flashcard(g, 300, 900, 280, 340, f)
    g.text(300, 1120, 'QUIZ YOURSELF', 28, '#FFFFFF', which='body')
    with sat(g, 700, 900, 1):
        g.ctx.move_to(-130, -100); g.ctx.line_to(0, -80); g.ctx.line_to(130, -100); g.ctx.line_to(130, 100)
        g.ctx.line_to(0, 120); g.ctx.line_to(-130, 100); g.ctx.close_path(); g.fill(PAPER)
        g.ctx.move_to(0, -80); g.ctx.line_to(0, 120); g.stroke('#9FB3B6', 4)
        for k in range(5):
            g.rrect(-110, -60 + k * 32, 90, 10, 5); g.fill('#9FB3B6')
            g.rrect(20, -60 + k * 32, 90, 10, 5); g.fill('#9FB3B6')
    g.text(700, 1120, 'REREAD', 28, '#FFFFFF', which='body')
    c = I.at('rereading', .5)
    if c > 0:
        with sat(g, 700, 900, out_back(c)):
            g.cross(0, 0, 3, CORAL)
    badge(g, I, 'STRONG', stem='test')


def s9(g, u, I):          # bars: 61% self-test vs 40% reread, one week later
    base = 1080
    calendar(g, 790, 760, 150, 170, '1 WEEK', 'LATER', GOLD, size=34)
    for j, (lab, v, col, stem) in enumerate((('SELF-TEST', 61, TEAL, 'sixty'), ('REREAD', 40, CORAL, 'forty'))):
        x = 270 + j * 260
        q = ease(prog(u, .05 + j * .25, .6 + j * .25))
        h = 4.4 * v * q
        g.rrect(x - 90, base - h, 180, h, 20); g.fill(col)
        g.text(x, base - h - 24, f'{round(v * q)}%', 48, col)
        g.text(x, base + 46, lab, 28, '#FFFFFF', which='body')
    g.ctx.move_to(140, base); g.ctx.line_to(700, base); g.stroke('#FFFFFF', 4, .6)
    badge(g, I, 'MIXED', stem='week')


def s10(g, u, I):         # a report card of 10 techniques: two rated HIGH
    g.card(160, 660, 560, 480, PAPER, 26)
    rows = ('SPACING', 'SELF-TESTING', '', '', '', '', '', '', '', '')
    p = I.at('top', .6)
    for k in range(10):
        y = 700 + k * 42
        if k < 2:
            if p > 0:
                g.rrect(180, y - 4, 520 * p, 36, 8); g.fill(GOLD, .9)
            g.text(200, y + 24, rows[k], 26, INK, align='l')
            g.text(680, y + 24, 'HIGH', 24, INK, align='r', a=clamp(p * 2))
        else:
            g.rrect(200, y + 8, 260 - (k % 3) * 50, 14, 7); g.fill('#9FB3B6', .8)
    with sat(g, 800, 760, out_back(p)):
        g.star(0, 0, 60, GOLD)
    mascots.draw(g, 'volt', 820, 1050, 120, I.t, 'wave')
    badge(g, I, 'STRONG', stem='review')


def s11(g, u, I):         # a highlighter streaks across text; LOW stamp
    g.card(160, 700, 560, 380, PAPER, 22)
    p = ease(prog(u, .0, .6))
    for k in range(6):
        y = 760 + k * 50
        g.rrect(200, y, 460 - (k % 3) * 60, 16, 8); g.fill('#9FB3B6')
        if k in (1, 2, 3):
            w = (460 - (k % 3) * 60 + 20) * clamp(p * 3 - (k - 1))
            if w > 0:
                g.rrect(190, y - 8, w, 32, 6); g.fill(GOLD, .55)
    highlighter(g, lerp(260, 640, p), 880 + 50 * math.floor(min(p * 3, 2.99)), 1)
    q = I.at('low', .5)
    if q > 0:
        with sat(g, 700, 1090, lerp(1.6, 1, out_back(q)), rot=-.12, alpha=clamp(q * 2)):
            g.rrect(-150, -48, 300, 96, 14); g.fill(INK, .6)
            g.rrect(-150, -48, 300, 96, 14); g.stroke(CORAL, 8)
            g.text(0, 18, 'LOW', 52, CORAL)
    badge(g, I, 'STRONG', stem='highlighting')


def s12(g, u, I):         # TODAY study, TOMORROW quiz, NEXT WEEK quiz
    for k, (lab, stem) in enumerate((('TODAY', None), ('TOMORROW', 'tomorrow'), ('NEXT WEEK', 'again'))):
        x = 210 + k * 280
        calendar(g, x, 800, 190, 200, lab, ' ', [SKY, TEAL, GOLD][k])
        q = 1.0 if stem is None else I.at(stem, .6)
        if k == 0:
            block(g, x, 860, 120, 40, 0)
        elif q > 0:
            flashcard(g, x, 850, lerp(40, 110, out_back(q)), lerp(50, 120, out_back(q)), clamp(q * 2 - .4))
        if k < 2:
            g.arrow(x + 105, 800, x + 170, 800, PAPER, 6, 20, a=.6)
    with sat(g, CX, 1060, out_back(I.at('quiz', .5))):
        g.pill(0, 0, 380, 64, TEAL, 'SPACE + QUIZ', INK, 32)
    badge(g, I, 'STRONG', stem='easy')


def s13(g, u, I):         # the question: a blank week with a question mark, Volt thinking, Not medical advice
    for k in range(5):
        x = 170 + k * 120
        g.rrect(x - 50, 780, 100, 120, 14); g.fill(DEEP)
        g.rrect(x - 50, 780, 100, 120, 14); g.stroke(EDGE, 4)
        g.text(x, 760, 'MTWTF'[k], 26, '#FFFFFF', which='body', a=.7)
        if k in (0, 2, 4):
            q = clamp(ease_out(prog(u, .2 + k * .08, .5 + k * .08)))
            if q > 0:
                with sat(g, x, 840, out_back(q)):
                    block(g, 0, 20, 70, 30, k)
    mascots.draw(g, 'volt', 760, 1080, 150, I.t, 'think')
    g.qmark(850, 990, 80, GOLD, a=.5 + .5 * math.sin(I.t * 4))
    g.rrect(CX - 170, 532, 340, 50, 25); g.fill(INK, .8)
    g.text(CX, 567, 'Not medical advice', 30, '#FFFFFF', which='body', a=.9)


SHOTS = {i: f for i, f in enumerate((s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13))}
