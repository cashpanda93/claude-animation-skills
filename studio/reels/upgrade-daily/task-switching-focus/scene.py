"""Upgrade Daily #6: The hidden cost of switching tasks. Visual zone y 560-1180, centre x 490, art inside x 100-955."""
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


def envelope(g, x, y, s, col=PAPER, flap=INK):
    with sat(g, x, y, s):
        g.rrect(-60, -40, 120, 80, 10); g.fill(col)
        g.poly([(-60, -36), (0, 10), (60, -36)], close=False); g.stroke(flap, 6, .7)


def window(g, x, y, w, h, title, kind, lit=0.0, a=1.0, col=TEAL, t=0.0):
    """A rounded app window with a title bar and simple content: mail, chart or doc."""
    with sat(g, x, y, 1, alpha=a):
        if lit > 0:
            g.glow(0, 0, max(w, h) * .75, col, .35 * lit)
        g.card(-w / 2, -h / 2, w, h, PANEL, 26, border=col if lit > .5 else EDGE)
        for k, c in enumerate((CORAL, GOLD, TEAL)):
            g.circle(-w / 2 + 28 + k * 24, -h / 2 + 28, 7); g.fill(c, .9)
        g.text(w / 2 - 22, -h / 2 + 38, title, 24, '#FFFFFF', which='body', align='r', a=.9)
        top, bot = -h / 2 + 60, h / 2 - 22
        mid = (top + bot) / 2
        if kind == 'mail':
            envelope(g, 0, mid, min(w, h) / 230)
        elif kind == 'chart':
            bw = w * .12
            for k, hh in enumerate((.35, .6, .45, .85)):
                bh = (bot - top) * hh
                g.rrect(-w * .3 + k * w * .17, bot - bh, bw, bh, 6); g.fill(GOLD if k == 3 else TEAL, .9)
        else:
            for k in range(4):
                ww = w * (.7 if k % 2 == 0 else .5)
                g.rrect(-w * .35, top + 6 + k * (bot - top) / 4.2, ww, 12, 6); g.fill(PAPER, .75)


def flip_arc(g, x0, x1, y, lift, col=GOLD, w=12, a=1.0):
    """A curved double-headed arrow from x0 to x1 that arcs upward by lift."""
    cx_ = (x0 + x1) / 2
    g.ctx.move_to(x0, y); g.ctx.curve_to(x0 + 40, y - lift, x1 - 40, y - lift, x1, y)
    g.stroke(col, w, a)
    for (px, py, dx) in ((x0, y, -1), (x1, y, 1)):
        g.poly([(px + dx * 4, py + 14), (px - dx * 30, py - 22), (px + dx * 24, py - 30)]); g.fill(col, a)


def pricetag(g, x, y, s, text, col=GOLD, rot=0.0):
    with sat(g, x, y, s, rot=rot):
        g.poly([(-130, -38), (110, -38), (145, 0), (110, 38), (-130, 38)]); g.fill(col)
        g.circle(112, 0, 9); g.fill(INK)
        g.text(-12, 11, text, 30, INK)


def stopwatch(g, x, y, r, frac, col=TEAL):
    with sat(g, x, y, 1):
        g.rrect(-18, -r - 34, 36, 26, 8); g.fill(PAPER)
        g.circle(0, 0, r); g.fill(PANEL)
        g.circle(0, 0, r); g.stroke(PAPER, 10)
        if frac > 0:
            g.ctx.move_to(0, 0)
            g.ctx.arc(0, 0, r - 16, -math.pi / 2, -math.pi / 2 + math.tau * clamp(frac))
            g.ctx.close_path(); g.fill(col, .8)
        ang = -math.pi / 2 + math.tau * frac
        g.ctx.move_to(0, 0); g.ctx.line_to(math.cos(ang) * (r - 20), math.sin(ang) * (r - 20)); g.stroke('#FFFFFF', 8)
        g.circle(0, 0, 10); g.fill('#FFFFFF')


def brain(g, x, y, s, col='#F4A3B4'):
    """Side-on brain: bumpy lobed outline, a central fold, wavy gyri and a small stem."""
    dark = shade(col, -.32)
    with sat(g, x, y, s):
        g.rrect(-14, 70, 36, 60, 14); g.fill(shade(col, -.15))
        pts = []
        for k in range(48):
            a = k / 48 * math.tau
            rr = 1 + .07 * math.sin(a * 9)
            pts.append((math.cos(a) * 150 * rr, math.sin(a) * 105 * rr - 10))
        g.smooth(pts, close=True)
        g.paint(g.rgrad(-40, -50, 190, [(0, shade(col, .25)), (1, shade(col, -.1))]))
        g.smooth(pts, close=True); g.stroke(dark, 6, .8)
        g.ctx.move_to(-20, -112); g.ctx.curve_to(10, -60, -30, -10, 10, 40); g.stroke(dark, 7, .8)
        for (x0, y0, L) in ((-120, -40, 80), (-110, 20, 90), (40, -60, 90), (40, 0, 90), (-60, 60, 120)):
            pts2 = [(x0 + j * L / 10, y0 + 12 * math.sin(j * 1.3)) for j in range(11)]
            g.smooth(pts2); g.stroke(dark, 6, .7)


def phone(g, x, y, s, t, lit=1.0):
    with sat(g, x, y, s):
        g.rrect(-70, -130, 140, 260, 26); g.fill('#1B2B30')
        g.rrect(-58, -112, 116, 214, 14)
        g.paint(g.vgrad(-112, 102, [(0, '#1E6B6E'), (1, '#0B3D42')]))
        g.rrect(-24, 112, 48, 8, 4); g.fill('#5E6B70')
        for k in range(3):
            g.rrect(-44, -90 + k * 50, 88, 34, 10); g.fill(TEAL if k == 0 else PAPER, .5 + .4 * lit * (k == 0))


def meter(g, x, y0, h, level, col, label, size=26):
    """Vertical meter, bottom at y0, filled to level 0..1."""
    w = 90
    g.rrect(x - w / 2, y0 - h, w, h, 30); g.fill(INK, .6)
    g.rrect(x - w / 2, y0 - h, w, h, 30); g.stroke(EDGE, 4)
    fh = (h - 12) * clamp(level)
    if fh > 2:
        g.rrect(x - w / 2 + 6, y0 - 6 - fh, w - 12, fh, 24)
        g.paint(g.vgrad(y0 - h, y0, [(0, CORAL), (1, GOLD)]))
    for k, ln in enumerate(label.split('|')):
        g.text(x, y0 + 44 + k * 32, ln, size, '#FFFFFF', which='body')


def flask(g, x, y, s, col=TEAL):
    with sat(g, x, y, s):
        g.poly([(-18, -70), (18, -70), (18, -20), (60, 60), (-60, 60), (-18, -20)]); g.fill(PAPER, .9)
        g.poly([(-40, 20), (40, 20), (60, 60), (-60, 60)]); g.fill(col)
        g.rrect(-26, -82, 52, 16, 6); g.fill('#B8C4C6')


def dust(g, x0, y0, x1, y1, t, n, col=GOLD, a=1.0, spread=60):
    """Golden specks drifting from (x0, y0) toward (x1, y1)."""
    for k in range(n):
        ph = (t * .35 + k * .618) % 1
        x = lerp(x0, x1, ph) + spread * math.sin(k * 2.3 + t * 1.5)
        y = lerp(y0, y1, ph) + spread * .6 * math.cos(k * 1.7 + t)
        g.circle(x, y, 5 + (k % 3) * 2); g.fill(col, a * math.sin(ph * math.pi) * .9)


def which_lit(t, rate=.9):
    """0 or 1 alternating, plus a smooth 0..1 glow for each."""
    ph = (t * rate) % 2
    a = clamp(1 - abs(ph - .5) * 2.2) if ph < 1 else 0
    b = clamp(1 - abs(ph - 1.5) * 2.2) if ph >= 1 else 0
    return max(a, .15), max(b, .15)


# ---------------------------------------------------------------- shots
def s0(g, u, I):          # poster: Volt between EMAIL and REPORT, a gold arc flipping, SWITCH COST tag
    la, lb = which_lit(I.t)
    window(g, 250, 900, 270, 240, 'EMAIL', 'mail', la)
    window(g, 730, 900, 270, 240, 'REPORT', 'chart', lb)
    flip_arc(g, 250, 730, 760, 120)
    pricetag(g, CX, 700, .9, 'SWITCH COST', rot=-.04 + .04 * math.sin(I.t * 2))
    mascots.draw(g, 'volt', CX, 1075, 190, I.t, 'wow')
    badge(g, I, 'STRONG', stem='switching')


def s1(g, u, I):          # a brain throws one spotlight that flips between task A and task B
    brain(g, CX, 760, .8)
    ph = (I.t * .8) % 2
    k = ease(clamp(ph * 2)) if ph < 1 else 1 - ease(clamp((ph - 1) * 2))
    tx = lerp(280, 700, k)
    g.poly([(CX - 30, 850), (CX + 30, 850), (tx + 150, 950), (tx - 150, 950)]); g.fill(GOLD, .22)
    window(g, 280, 1060, 260, 190, 'TASK A', 'doc', 1 - k)
    window(g, 700, 1060, 260, 190, 'TASK B', 'chart', k)
    badge(g, I, 'STRONG', stem='juggle')


def s2(g, u, I):          # each flip pays a toll: the arc passes a swinging price tag
    window(g, 230, 960, 220, 200, 'A', 'doc', .3)
    window(g, 750, 960, 220, 200, 'B', 'chart', .3)
    p = ease(prog(u, .05, .6))
    flip_arc(g, 230, 750, 840, 160, a=p)
    for k in range(3):
        ph = (I.t * .5 + k / 3) % 1
        x = lerp(260, 720, ph)
        yy = 840 - 160 * .75 * math.sin(ph * math.pi)
        g.circle(x, yy, 14); g.fill(GOLD, math.sin(ph * math.pi))
    q = I.at('switch', .5)
    pricetag(g, CX, 1120, out_back(clamp(.25 + q)), 'SWITCH COST', rot=.06 * math.sin(I.t * 2.5))
    badge(g, I, 'STRONG', stem='price')


def s3(g, u, I):          # tiny stopwatch slivers pile into a big LOST TIME bar across the day
    stopwatch(g, 250, 820, 110, .08 + .02 * math.sin(I.t * 3))
    g.text(250, 990, 'TENTHS OF A', 26, '#FFFFFF', which='body')
    g.text(250, 1024, 'SECOND', 26, '#FFFFFF', which='body')
    x0, x1, y = 470, 900, 1100
    g.ctx.move_to(x0, y); g.ctx.line_to(x1, y); g.stroke('#FFFFFF', 4, .6)
    p = ease(prog(I.t - I.word('add'), -.6, 1.6))
    n = int(4 + 40 * p)
    for k in range(n):
        g.rrect(x0 + 20 + (k % 8) * 50, y - 22 - (k // 8) * 26, 40, 18, 6); g.fill(GOLD if k % 5 else CORAL, .9)
    g.text((x0 + x1) / 2, y + 44, 'ALL DAY', 30, '#FFFFFF', which='body')
    with sat(g, 685, 760, out_back(I.at('add', .5))):
        g.pill(0, 0, 250, 62, CORAL, 'ADDS UP', INK, 32)
    badge(g, I, 'STRONG', stem='tenths')


def s4(g, u, I):          # switch time bars: simple short, complex and unfamiliar taller
    base = 1080
    items = (('SIMPLE', 120, TEAL, None), ('COMPLEX', 240, GOLD, 'complex'), ('UNFAMILIAR', 260, CORAL, 'unfamiliar'))
    for j, (lab, h, col, stem) in enumerate(items):
        x = 230 + j * 260
        p = 1.0 if stem is None else I.at(stem, .7)
        hh = h * out_back(p)
        if hh > 1:
            g.rrect(x - 75, base - hh, 150, hh, 22); g.fill(col)
        g.text(x, base + 46, lab, 26, '#FFFFFF', which='body')
        stopwatch(g, x, base - max(hh, 0) - 60, 34, .3 + .3 * j)
    g.ctx.move_to(130, base); g.ctx.line_to(900, base); g.stroke('#FFFFFF', 4, .6)
    g.text(CX, 668, 'TIME LOST PER SWITCH', 28, '#FFFFFF', which='body', a=.85)
    badge(g, I, 'STRONG', stem='lab')


def s5(g, u, I):          # the famous 40% with a pie, then stamped ESTIMATE
    p = ease(prog(u, 0, .4))
    g.circle(290, 880, 150); g.fill(PANEL)
    g.ctx.move_to(290, 880); g.ctx.arc(290, 880, 150, -math.pi / 2, -math.pi / 2 + math.tau * .4 * p); g.ctx.close_path()
    g.fill(GOLD)
    g.circle(290, 880, 150); g.stroke(EDGE, 6)
    g.text(680, 920, '40%', 150, GOLD)
    q = I.at('estimate', .4)
    with sat(g, 680, 1080, lerp(1.6, 1, out_back(q)), rot=-.1, alpha=clamp(q * 2)):
        g.rrect(-180, -46, 360, 92, 14); g.stroke(CORAL, 8)
        g.text(0, 16, 'ESTIMATE', 44, CORAL)
    with sat(g, 290, 1110, out_back(I.at('researcher', .5))):
        g.pill(0, 0, 300, 54, SKY, 'ONE RESEARCHER', INK, 24)
    badge(g, I, 'EARLY', stem='famous')


def s6(g, u, I):          # attention residue: gold dust drifts from the old window onto the new one
    window(g, 300, 790, 300, 220, 'OLD TASK', 'mail', 0, .45)
    window(g, 640, 960, 360, 270, 'NEW TASK', 'chart', .6)
    dust(g, 330, 820, 640, 960, I.t, 22)
    with sat(g, 300, 1130, out_back(I.at('residue', .5))):
        g.pill(0, 0, 250, 60, GOLD, 'RESIDUE', INK, 32)
    badge(g, I, 'EARLY', stem='residue')


def s7(g, u, I):          # two small experiments; next-task score lower with leftover focus
    for j in range(2):
        flask(g, 210 + j * 120, 760, .9, TEAL if j == 0 else GOLD)
    with sat(g, 270, 880, out_back(I.at('small', .5))):
        g.pill(0, 0, 270, 52, CORAL, '2 SMALL STUDIES', INK, 24)
    base = 1090
    q = I.at('hurt', .8)
    for j, (lab, h, col) in enumerate((('CLEAN', 300, TEAL), ('LEFTOVER', lerp(300, 200, q), GOLD))):
        x = 590 + j * 200
        g.rrect(x - 70, base - h, 140, h, 22); g.fill(col)
        g.text(x, base + 44, lab, 26, '#FFFFFF', which='body')
    dust(g, 790, 860, 790, 1060, I.t, 8, CORAL, .8, 50)
    g.ctx.move_to(500, base); g.ctx.line_to(900, base); g.stroke('#FFFFFF', 4, .6)
    g.text(690, 720, 'NEXT TASK', 28, '#FFFFFF', which='body', a=.85)
    badge(g, I, 'EARLY', stem='experiments')


def bubble(g, x, y, s, col):
    with sat(g, x, y, s):
        g.rrect(-50, -34, 100, 64, 22); g.fill(col)
        g.poly([(-24, 26), (-38, 52), (0, 28)]); g.fill(col)
        for k in range(3):
            g.circle(-24 + k * 24, -2, 7); g.fill(INK)


def s8(g, u, I):          # email task: interrupted finished sooner; pings pop around the inbox
    for k in range(3):
        envelope(g, 220, 790 + k * 26, 1.2 - k * .05, PAPER if k == 2 else '#C9D6D8')
    for k in range(3):
        ph = (I.t * .6 + k / 3) % 1
        with sat(g, 160 + k * 90, 950 + 30 * math.sin(k + I.t), out_back(clamp(ph * 4)), alpha=clamp((1 - ph) * 3)):
            bubble(g, 0, 0, .8, SKY if k % 2 else TEAL)
    base = 1100
    q = I.at('faster', .8)
    for j, (lab, h, col) in enumerate((('NO PINGS', 340, TEAL), ('PINGED', lerp(340, 306, q), GOLD))):
        x = 600 + j * 200
        g.rrect(x - 70, base - h, 140, h, 22); g.fill(col)
        g.text(x, base + 44, lab, 26, '#FFFFFF', which='body')
    g.ctx.move_to(500, base); g.ctx.line_to(900, base); g.stroke('#FFFFFF', 4, .6)
    g.text(700, 690, 'TIME TO FINISH', 28, '#FFFFFF', which='body', a=.85)
    with sat(g, 220, 1120, out_back(q)):
        g.pill(0, 0, 220, 60, GOLD, 'FASTER', INK, 32)
    badge(g, I, 'EARLY', stem='email')


def s9(g, u, I):          # three meters rise: stress, frustration, time pressure
    items = (('STRESS', 'stress', .78), ('FRUSTR-|ATION', 'frustration', .7), ('TIME|PRESSURE', 'pressure', .74))
    for j, (lab, stem, lv) in enumerate(items):
        x = 250 + j * 240
        meter(g, x, 1060, 340, lerp(.35, lv, I.at(stem, .8)), CORAL, lab, 24)
    badge(g, I, 'EARLY', stem='reported')


def s10(g, u, I):         # a clock sweeps an 11-minute wedge while project folders take turns
    cx, cy, r = 320, 880, 170
    g.circle(cx, cy, r); g.fill(PANEL)
    g.circle(cx, cy, r); g.stroke(PAPER, 10)
    for k in range(12):
        ang = k / 12 * math.tau
        g.ctx.move_to(cx + math.cos(ang) * (r - 14), cy + math.sin(ang) * (r - 14))
        g.ctx.line_to(cx + math.cos(ang) * (r - 34), cy + math.sin(ang) * (r - 34))
    g.stroke(PAPER, 6, .8)
    p = ease(prog(u, .1, .7))
    g.ctx.move_to(cx, cy); g.ctx.arc(cx, cy, r - 40, -math.pi / 2, -math.pi / 2 + math.tau * 11 / 60 * p); g.ctx.close_path()
    g.fill(GOLD, .85)
    with sat(g, cx, 1110, out_back(I.at('eleven', .5))):
        g.pill(0, 0, 230, 62, GOLD, '~11 MIN', INK, 34)
    act = int(I.t * 1.2) % 3
    for k in range(3):
        y = 740 + k * 150
        on = k == act
        with sat(g, 730, y, 1.08 if on else 1):
            g.rrect(-120, -55, 90, 24, 10); g.fill(GOLD if on else EDGE)
            g.rrect(-120, -40, 240, 100, 16); g.fill(GOLD if on else EDGE)
            g.text(0, 22, 'PROJECT ' + 'ABC'[k], 26, INK if on else '#FFFFFF', which='body')
    badge(g, I, 'EARLY', stem='office')


def s11(g, u, I):         # a phone on the desk, faint waves toward a brain: SMALL EFFECT
    g.rrect(120, 1080, 820, 24, 12); g.fill('#5E6B70')
    phone(g, 290, 950, .9, I.t)
    for k in range(3):
        ph = (I.t * .5 + k / 3) % 1
        x = lerp(380, 600, ph)
        g.ctx.move_to(x, 830); g.ctx.curve_to(x + 30, 880, x - 30, 940, x, 990)
        g.stroke(GOLD, 6, .6 * math.sin(ph * math.pi))
    brain(g, 760, 860, .75)
    with sat(g, 760, 1040, out_back(I.at('memory', .5))):
        g.pill(0, 0, 270, 58, GOLD, 'SMALL EFFECT', INK, 28)
    badge(g, I, 'MIXED', stem='phone')


def s12(g, u, I):         # echo: Volt focused on one bright window, the rest dimmed
    for k, (x, y) in enumerate(((180, 720), (800, 720), (180, 1080), (800, 1080))):
        window(g, x, y, 170, 140, '', ('mail', 'doc', 'chart', 'doc')[k], 0, .3)
    p = I.at('fewer', .6)
    window(g, CX, 830, 330, 260, '', 'chart', lerp(.4, 1, p))
    mascots.draw(g, 'volt', CX, 1110, 150, I.t, 'idle')
    with sat(g, CX + 160, 705, out_back(I.at('cost', .5))):
        g.circle(0, 0, 44); g.fill(TEAL)
        g.check(0, 2, .9, INK)
    badge(g, I, 'STRONG', stem='fewer')


def s13(g, u, I):         # the question: a browser with a growing row of tabs, Volt thinking
    x0, w = 140, 700
    g.card(x0, 660, w, 280, PANEL, 26, border=EDGE)
    n = int(3 + 9 * ease(prog(u, .05, .8)))
    tw = (w - 40) / n
    for k in range(n):
        g.rrect(x0 + 20 + k * tw, 680, tw - 8, 40, 10); g.fill(GOLD if k == n - 1 else EDGE)
    for k in range(3):
        g.rrect(x0 + 50, 760 + k * 50, w * (.75 if k % 2 == 0 else .55), 16, 8); g.fill(PAPER, .6)
    mascots.draw(g, 'volt', CX, 1090, 170, I.t, 'think')
    g.qmark(CX + 130, 1010, 90, GOLD, a=.5 + .5 * math.sin(I.t * 4))
    g.rrect(CX - 170, 532, 340, 50, 25); g.fill(INK, .8)
    g.text(CX, 567, 'Not medical advice', 30, '#FFFFFF', which='body', a=.9)


SHOTS = {0: s0, 1: s1, 2: s2, 3: s3, 4: s4, 5: s5, 6: s6, 7: s7, 8: s8, 9: s9, 10: s10, 11: s11, 12: s12, 13: s13}
