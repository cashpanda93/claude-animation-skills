"""Upgrade Daily #17: Does your phone drain your focus? Visual zone y 560-1180, centre x 490, art inside x 100-900."""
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
WOOD = '#8A5A3C'
PINK = '#F4A3B4'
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


def bell_off(g, x, y, r, col='#FFFFFF', a=1.0):
    """A bell with a slash: silent mode."""
    cx = g.ctx
    cx.move_to(x - r * .75, y + r * .45)
    cx.curve_to(x - r * .55, y + r * .2, x - r * .6, y - r * .75, x, y - r * .8)
    cx.curve_to(x + r * .6, y - r * .75, x + r * .55, y + r * .2, x + r * .75, y + r * .45)
    cx.close_path(); g.fill(col, a)
    g.circle(x, y + r * .62, r * .16); g.fill(col, a)
    cx.move_to(x - r * .85, y - r * .85); cx.line_to(x + r * .85, y + r * .85); g.stroke(CORAL, r * .2, a)


def phone(g, x, y, s, t=0.0, rot=0.0, face=True, a=1.0, glow=0.0):
    """Upright phone centred at (x, y), 140 x 260 at s=1; face=False shows the back."""
    with sat(g, x, y, s, rot=rot, alpha=a):
        if glow > 0:
            g.glow(0, 0, 200, TEAL, .25 * glow)
        g.rrect(-70, -130, 140, 260, 26); g.fill('#1B2B30')
        g.rrect(-70, -130, 140, 260, 26); g.stroke('#3A5056', 4)
        if face:
            g.rrect(-58, -112, 116, 214, 14)
            g.paint(g.vgrad(-112, 102, [(0, '#1E4F55'), (1, '#0B2A2F')]))
            g.text(0, -62, '9:41', 30, '#FFFFFF', which='body', a=.55)
            bell_off(g, 0, 20, 34, '#FFFFFF', .9)
            g.rrect(-24, 112, 48, 8, 4); g.fill(GREY)
        else:
            g.rrect(-50, -112, 46, 60, 14); g.fill('#2C4046')
            g.circle(-38, -96, 9); g.fill('#0B1416')
            g.circle(-16, -96, 9); g.fill('#0B1416')


def flat_phone(g, x, y, s, face=False):
    """A phone lying on a desk, seen at a low angle."""
    with sat(g, x, y, s, sx=s, sy=s * .34):
        g.shadow(0, 140, 90, 30, .45)
        g.rrect(-140, -70, 280, 140, 26); g.fill('#1B2B30')
        g.rrect(-140, -70, 280, 140, 26); g.stroke('#3A5056', 5)
        if face:
            g.rrect(-120, -56, 240, 112, 14); g.fill('#123A40')


def desk(g, x0, x1, y, depth=40):
    g.rrect(x0, y, x1 - x0, depth, 10)
    g.paint(g.vgrad(y, y + depth, [(0, shade(WOOD, .15)), (1, shade(WOOD, -.25))]))
    g.rrect(x0, y, x1 - x0, 8, 4); g.fill(shade(WOOD, .35))
    g.rrect(x0 + 20, y + depth, 18, 70, 6); g.fill(shade(WOOD, -.4))
    g.rrect(x1 - 38, y + depth, 18, 70, 6); g.fill(shade(WOOD, -.4))


def brain(g, x, y, s, col=PINK, a=1.0):
    """Side-on brain: bumpy lobed outline, a central fold, wavy gyri and a small stem."""
    dark = shade(col, -.32)
    with sat(g, x, y, s, alpha=a):
        g.rrect(-14, 70, 36, 60, 14); g.fill(shade(col, -.15))
        pts = []
        for k in range(48):
            ang = k / 48 * math.tau
            rr = 1 + .07 * math.sin(ang * 9)
            pts.append((math.cos(ang) * 150 * rr, math.sin(ang) * 105 * rr - 10))
        g.smooth(pts, close=True)
        g.paint(g.rgrad(-40, -50, 190, [(0, shade(col, .25)), (1, shade(col, -.1))]))
        g.smooth(pts, close=True); g.stroke(dark, 6, .8)
        g.ctx.move_to(-20, -112); g.ctx.curve_to(10, -60, -30, -10, 10, 40); g.stroke(dark, 7, .8)
        for (x0, y0, L) in ((-120, -40, 80), (-110, 20, 90), (40, -60, 90), (40, 0, 90), (-60, 60, 120)):
            pts2 = [(x0 + j * L / 10, y0 + 12 * math.sin(j * 1.3)) for j in range(11)]
            g.smooth(pts2); g.stroke(dark, 6, .7)


def meter(g, x, y, h, val, lab, col=TEAL, w=80, size=24):
    """Vertical meter, bottom at y, filled to val 0..1."""
    g.rrect(x - w / 2, y - h, w, h, w / 2); g.fill(INK, .7)
    g.rrect(x - w / 2, y - h, w, h, w / 2); g.stroke(EDGE, 5)
    hh = max((h - 16) * clamp(val), 2)
    g.rrect(x - w / 2 + 8, y - 8 - hh, w - 16, hh, (w - 16) / 2); g.fill(col)
    if lab:
        g.text(x, y + 40, lab, size, '#FFFFFF', which='body', a=.85)


def drain(g, x0, y0, x1, y1, t, n=9, col=GOLD, a=1.0, bend=-80):
    """Specks flowing along a curve from (x0, y0) to (x1, y1)."""
    mx, my = (x0 + x1) / 2 + bend, (y0 + y1) / 2
    pts = [((1 - f) ** 2 * x0 + 2 * (1 - f) * f * mx + f * f * x1,
            (1 - f) ** 2 * y0 + 2 * (1 - f) * f * my + f * f * y1) for f in [k / 20 for k in range(21)]]
    g.smooth(pts); g.stroke(col, 4, .35 * a, dash=[10, 12])
    for k in range(n):
        f = (t * .35 + k / n) % 1
        px = (1 - f) ** 2 * x0 + 2 * (1 - f) * f * mx + f * f * x1
        py = (1 - f) ** 2 * y0 + 2 * (1 - f) * f * my + f * f * y1
        g.circle(px, py, 5 + (k % 3) * 2); g.fill(col, a * math.sin(f * math.pi) * .9)


def sticker(g, x, y, s, txt, col=GOLD, rot=-.08, w=168):
    with sat(g, x, y, s, rot=rot):
        g.rrect(-w / 2, -40, w, 80, 18); g.fill(col)
        g.text(0, 14, txt, 40, INK)


def stamp(g, x, y, q, txt, col=CORAL, w=380, size=32, rot=-.1):
    if q <= 0:
        return
    with sat(g, x, y, lerp(1.6, 1, out_back(q)), rot=rot, alpha=clamp(q * 2)):
        g.rrect(-w / 2, -44, w, 88, 14); g.fill(INK, .7)
        g.rrect(-w / 2, -44, w, 88, 14); g.stroke(col, 7)
        g.text(0, size * .42, txt, size, col)


def bust(g, x, y, s, col, a=1.0):
    """Faceless head-and-shoulders figure; (x, y) = base centre."""
    with sat(g, x, y, s, alpha=a):
        g.ctx.move_to(-80, 0); g.ctx.curve_to(-80, -80, -50, -100, 0, -100)
        g.ctx.curve_to(50, -100, 80, -80, 80, 0); g.ctx.close_path(); g.fill(shade(col, -.15))
        g.circle(0, -145, 48); g.fill(col)


def study_card(g, x, y, s, col=PAPER, top=TEAL):
    with sat(g, x, y, s):
        g.rrect(-45, -58, 90, 116, 12); g.fill(col, .95)
        g.rrect(-30, -40, 60, 9, 4); g.fill(top)
        for k in range(3):
            g.rrect(-30, -18 + k * 16, 60 - k * 12, 7, 3); g.fill(FIG)


def door(g, x, y, s, op=0.0, sign=None, a=1.0):
    """Door with frame; (x, y) = bottom centre; op 0 closed .. 1 open."""
    with sat(g, x, y, s, alpha=a):
        g.rrect(-110, -330, 220, 330, 10); g.fill('#08262A')
        g.rrect(-110, -330, 220, 330, 10); g.stroke(shade(WOOD, .1), 12)
        g.glow(0, -160, 150, GOLD, .25 * op)
        w = 200 * lerp(1, .22, ease(op))
        g.rrect(-100, -320, w, 320, 6); g.fill(shade(WOOD, -.05))
        if w > 80:
            g.rrect(-80, -290, w - 40, 110, 6); g.stroke(shade(WOOD, -.35), 4)
            g.rrect(-80, -160, w - 40, 130, 6); g.stroke(shade(WOOD, -.35), 4)
        g.circle(-100 + w - 22, -160, 10); g.fill(GOLD)
        if sign:
            g.rrect(-95, -400, 190, 50, 14); g.fill(PANEL)
            g.text(0, -366, sign, 22, '#FFFFFF', which='body')


def chip(g, x, y, q, txt, col=PANEL, tcol='#FFFFFF', w=260, h=56, size=25):
    if q <= 0:
        return
    with sat(g, x, y, out_back(q)):
        g.pill(0, 0, w, h, col, txt, tcol, size)


# ---------------------------------------------------------------- shots
def s0(g, u, I):          # poster: a silent phone on a desk draining a glowing brain; FOCUS meter half drained; Volt thinking
    g.glow(380, 780, 260, PINK, .22)
    desk(g, 110, 520, 1080)
    phone(g, 250, 968, .82, I.t, rot=-.12, glow=.6)
    brain(g, 410, 740, .85)
    drain(g, 330, 800, 270, 880, I.t, n=7, bend=-70)
    drain(g, 460, 830, 330, 900, I.t + .5, n=6, bend=50)
    meter(g, 640, 1090, 360, .42 + .03 * math.sin(I.t * 2), 'FOCUS', TEAL)
    g.qmark(640, 660, 70, GOLD, a=.75 + .25 * math.sin(I.t * 4))
    mascots.draw(g, 'volt', 815, 1165, 190, I.t, 'think')
    badge(g, I, 'MIXED', stem='drain')


def s1(g, u, I):          # 2017 sticker, a grid of students, a test card with a memory row and a matrix puzzle
    sticker(g, 200, 690, out_back(clamp(u * 4)), '2017')
    for j in range(16):
        r, c = divmod(j, 4)
        q = clamp(ease(prog(u, 0, .5)) * 2.2 - j * .06)
        bust(g, 140 + c * 62, 840 + r * 72, .3 * out_back(q), WARM[j % 5])
    with sat(g, 640, 870, 1, rot=.03):
        g.shadow(0, 230, 200, 20, .35)
        g.rrect(-200, -210, 400, 420, 22); g.fill(PAPER)
        g.text(0, -160, 'BRAIN TESTS', 28, SCRIPT)
        letters = 'FKPJRT'
        p = ease(prog(u, .1, .7))
        for k, ch in enumerate(letters):
            q = clamp(p * 6 - k)
            if q > 0:
                with sat(g, -150 + k * 60, -95, out_back(q)):
                    g.rrect(-24, -28, 48, 56, 10); g.fill(TEAL if k % 2 else GOLD)
                    g.text(0, 12, ch, 30, INK)
        g.text(0, -30, 'MEMORY', 22, SCRIPT, which='body')
        for r in range(3):
            for c in range(3):
                xx, yy = -78 + c * 52, 20 + r * 52
                g.rrect(xx, yy, 44, 44, 8); g.fill('#FFFFFF')
                g.rrect(xx, yy, 44, 44, 8); g.stroke(RULE, 2)
                if (r, c) == (2, 2):
                    g.text(xx + 22, yy + 34, '?', 32, CORAL)
                else:
                    n = (r + c) % 3 + 1
                    for m in range(n):
                        g.circle(xx + 10 + m * 12, yy + 22, 5); g.fill(SCRIPT)
        g.text(110, 110, 'REASON', 22, SCRIPT, which='body')
    chip(g, 230, 1140, I.at('five', .5), '520 STUDENTS', PANEL, '#FFFFFF', 260, 58, 26)
    badge(g, I, 'EARLY', stem='famous')


def s2(g, u, I):          # DESK / POCKET / OTHER ROOM panels; ALL SILENCED pill
    items = (('ON THE DESK', None), ('IN A POCKET', 'pocket'), ('OTHER ROOM', 'another'))
    for k, (lab, stem) in enumerate(items):
        x = 225 + k * 265
        q = ease_out(clamp(u * 4)) if stem is None else I.at(stem, .5)
        g.card(x - 120, 660, 240, 400, DEEP, 28, border=TEAL if q > .5 else EDGE)
        a = lerp(.35, 1, q)
        if k == 0:
            desk(g, x - 95, x + 95, 930, 26)
            flat_phone(g, x, 905, .55)
            g.arrow(x, 820, x, 875, GOLD, 6, 18, a=a * .8)
        elif k == 1:
            with sat(g, x, 880, 1, alpha=a):
                g.rrect(-80, -120, 160, 230, 20); g.fill('#3C5A8A')
                g.ctx.move_to(-70, -60); g.ctx.curve_to(-40, 30, 40, 30, 70, -60); g.stroke('#2B456E', 6)
                g.rrect(-40, -140, 80, 90, 12); g.fill('#1B2B30')
                g.rrect(-80, -60, 160, 170, 20); g.fill('#3C5A8A')
                g.ctx.move_to(-70, -60); g.ctx.curve_to(-40, 30, 40, 30, 70, -60); g.stroke(GOLD, 4, dash=[8, 6])
        else:
            door(g, x, 990, .75, op=.15 * q, a=a)
            phone(g, x + 62, 690 + 20 * (1 - q), .22, I.t, a=q * .9)
        g.text(x, 1030, lab, 24, '#FFFFFF', which='body', a=a)
    with sat(g, CX, 1140, out_back(I.at('silenced', .5))):
        g.pill(0, 0, 320, 58, GOLD, '   ALL SILENCED', INK, 26)
        bell_off(g, -118, 0, 20, INK)
    badge(g, I, 'EARLY', stem='silenced')


def s3(g, u, I):          # score bars on a full scale: other room a bit higher than the desk; MEMORY + REASONING chips
    g.card(110, 640, 770, 470, DEEP, 30, border=EDGE)
    g.text(140, 700, 'TEST SCORES', 24, '#FFFFFF', which='body', a=.75, align='l')
    base, H = 1010, 250
    vals = (('DESK', .58, CORAL), ('POCKET', .63, FIG), ('OTHER ROOM', .70, TEAL))
    p = ease(prog(u, 0, .6))
    g.ctx.move_to(150, base); g.ctx.line_to(840, base); g.stroke('#FFFFFF', 3, .6)
    for k, (lab, v, col) in enumerate(vals):
        x = 260 + k * 235
        hh = H * v * max(p, .03)
        g.rrect(x - 60, base - hh, 120, hh, 14); g.fill(col)
        g.text(x, base + 40, lab, 22, '#FFFFFF', which='body', a=.85)
    q = I.at('beat', .6)
    if q > 0:
        g.check(730, base - H * .7 - 50, .9 * out_back(q), TEAL)
    chip(g, 330, 1150, I.at('people', .5), 'MEMORY', PANEL, '#FFFFFF', 220, 54, 24)
    chip(g, 650, 1150, I.at('room', .5), 'REASONING', PANEL, '#FFFFFF', 250, 54, 24)
    badge(g, I, 'EARLY', stem='people')


def s4(g, u, I):          # a student bust with a thought cloud full of test symbols, a tiny phone crossed out
    g.glow(330, 980, 200, TEAL, .12)
    bust(g, 300, 1090, 1.15, WARM[1])
    p = ease_out(prog(u, 0, .4))
    for k, (dx, dy, r) in enumerate(((390, 930, 12), (430, 885, 18))):
        g.circle(dx, dy, r * p); g.fill('#FFFFFF', .9)
    with sat(g, 620, 830, out_back(p)):
        g.cloud(0, 0, 1.95, '#FFFFFF')
        for k, ch in enumerate('FKP'):
            g.rrect(-140 + k * 58, -40, 46, 52, 10); g.fill(TEAL if k % 2 else GOLD)
            g.text(-117 + k * 58, -2, ch, 28, INK)
        for m in range(3):
            g.circle(50 + m * 22, -14, 8); g.fill(SCRIPT)
        q = I.at('thinking', .6)
        phone(g, 100, 50, .3, I.t, a=.85)
        if q > 0:
            g.cross(100, 50, 1.2 * out_back(q), CORAL)
    chip(g, 650, 1040, I.at('even', .5), 'TOP ANSWER:', PANEL, '#FFFFFF', 250, 52, 22)
    chip(g, 650, 1110, I.at('phones', .5), 'NOT AT ALL', GOLD, INK, 250, 58, 27)
    badge(g, I, 'EARLY', stem='many')


def clipboard(g, x, y, title, vals, q, tcol=SCRIPT):
    with sat(g, x, y, 1):
        g.shadow(0, 210, 170, 18, .35)
        g.rrect(-170, -190, 340, 390, 20); g.fill('#B98A5C')
        g.rrect(-150, -165, 300, 350, 12); g.fill(PAPER)
        g.rrect(-50, -205, 100, 40, 12); g.fill(GREY)
        g.text(0, -115, title, 26, tcol)
        base, H = 130, 180
        g.ctx.move_to(-120, base); g.ctx.line_to(120, base); g.stroke(SCRIPT, 3, .6)
        for k, (v, col, lab) in enumerate(zip(vals, (CORAL, TEAL), ('DESK', 'AWAY'))):
            xx = -60 + k * 120
            hh = H * v * max(ease(q), .03)
            g.rrect(xx - 38, base - hh, 76, hh, 12); g.fill(col)
            g.text(xx, base + 34, lab, 20, SCRIPT, which='body')


def s5(g, u, I):          # ORIGINAL clipboard (gap) vs REPEAT clipboard (equal); NO DIFFERENCE stamp; PRE-REGISTERED chip
    clipboard(g, 290, 880, 'ORIGINAL', (.62, .78), prog(u, 0, .4))
    clipboard(g, 690, 880, 'REPEAT', (.7, .7), prog(u, .1, .55))
    g.text(690, 795, 'CANADA', 22, SCRIPT, which='body', a=clamp(u * 3))
    g.text(290, 795, '2017', 22, SCRIPT, which='body', a=clamp(u * 3))
    chip(g, 290, 1140, I.at('careful', .5), 'PRE-REGISTERED', PANEL, '#FFFFFF', 290, 56, 24)
    stamp(g, 690, 1130, I.at('difference', .5), 'NO DIFFERENCE', CORAL, 340, 30)
    badge(g, I, 'MIXED', stem='careful')


def s6(g, u, I):          # 300 dots fill in; DESK vs ACROSS ROOM memory bars, equal; NO OVERALL DIP
    p = ease(prog(u, 0, .55))
    for j in range(300):
        r, c = divmod(j, 20)
        a = clamp(p * 1.6 - j / 300)
        if a > 0:
            g.circle(140 + c * 17.5, 690 + r * 21, 6.5 * a); g.fill(WARM[(j * 7) % 5], .95)
    g.card(530, 650, 350, 440, DEEP, 30, border=EDGE)
    g.text(705, 712, 'MEMORY', 26, '#FFFFFF', which='body')
    base, H = 1010, 240
    q = ease(prog(u, .1, .6))
    for k, (lab, col) in enumerate((('DESK', CORAL), ('AWAY', TEAL))):
        x = 630 + k * 150
        hh = H * .66 * max(q, .03)
        g.rrect(x - 45, base - hh, 90, hh, 14); g.fill(col)
        g.text(x, base + 36, lab, 20, '#FFFFFF', which='body', a=.85)
    e = I.at('overall', .5)
    if e > 0:
        g.text(705, base - H * .66 - 30, '=', 60, GOLD, a=e)
    chip(g, 300, 1060, I.at('three', .5), '302 PEOPLE', PANEL, '#FFFFFF', 240, 56, 25)
    chip(g, 300, 1140, I.at('dip', .5), 'NO OVERALL DIP', GOLD, INK, 300, 58, 25)
    badge(g, I, 'MIXED', stem='switzerland')


def s7(g, u, I):          # a wall of 56 study cards; WORKING MEMORY meter dips a little
    p = ease(prog(u, 0, .7))
    for j in range(56):
        r, c = divmod(j, 8)
        q = clamp(p * 1.8 - j * .015)
        study_card(g, 145 + c * 50, 680 + r * 64, .38 * out_back(q), PAPER, (TEAL, GOLD, CORAL)[j % 3])
    q = I.at('hit', .9)
    meter(g, 720, 1080, 400, lerp(.82, .74, ease(q)), '', TEAL, w=110)
    with sat(g, 720, 1080, 1):
        hh = (400 - 16) * .82
        g.ctx.move_to(-75, -8 - hh); g.ctx.line_to(75, -8 - hh); g.stroke('#FFFFFF', 4, .5, dash=[10, 8])
    if q > 0:
        g.arrow(820, 760, 820, 820, CORAL, 8, 22, a=q)
    g.text(720, 1120, 'WORKING MEMORY', 22, '#FFFFFF', which='body', a=.85)
    chip(g, 330, 1150, I.at('fifty', .5), '56 STUDIES, 7,093 PEOPLE', GOLD, INK, 400, 58, 24)
    badge(g, I, 'MIXED', stem='review')


def s8(g, u, I):          # effect chart: a dashed FIRST CLAIM outline vs a small MEMORY bar; other skills near zero
    g.card(110, 640, 770, 490, DEEP, 30, border=EDGE)
    g.text(140, 700, 'HOW BIG A HIT?', 24, '#FFFFFF', which='body', a=.75, align='l')
    base = 1030
    p = ease(prog(u, 0, .5))
    g.ctx.move_to(150, base); g.ctx.line_to(840, base); g.stroke('#FFFFFF', 3, .6)
    bars = (('MEMORY', 70, TEAL), ('ATTENTION', 10, FIG), ('REASONING', 10, FIG))
    for k, (lab, h, col) in enumerate(bars):
        x = 260 + k * 235
        if k == 0:
            g.rrect(x - 60, base - 240, 120, 240, 14); g.stroke(GOLD, 4, .8, dash=[14, 10])
            q = I.at('claimed', .5)
            if q > 0:
                with sat(g, x, base - 270, out_back(q)):
                    g.text(0, 0, 'FIRST CLAIM', 22, GOLD, which='body')
        hh = max(h * p, 4)
        g.rrect(x - 60, base - hh, 120, hh, 12 if hh > 24 else 3); g.fill(col)
        if k > 0:
            q = I.at('nothing', .5)
            if q > 0:
                with sat(g, x, base - 40, out_back(q)):
                    g.text(0, 0, '~0', 34, '#FFFFFF')
        g.text(x, base + 40, lab, 22, '#FFFFFF', which='body', a=.85)
    chip(g, CX, 1160, I.at('smaller', .5), 'SMALLER THAN CLAIMED', GOLD, INK, 380, 56, 24)
    badge(g, I, 'MIXED', stem='smaller')


def s9(g, u, I):          # a big effect gauge whose needle settles on zero; 33 STUDIES; NO OVERALL EFFECT stamp
    p = ease(prog(u, 0, .7))
    for j in range(33):
        r, c = divmod(j, 11)
        a = clamp(p * 2.2 - j * .04)
        g.circle(210 + c * 57, 700 + r * 44, 14 * a); g.fill(WARM[j % 5], .95)
    with sat(g, CX, 1010, 1):
        g.ctx.arc(0, 0, 230, math.pi, math.tau); g.stroke('#FFFFFF', 26, .12)
        g.ctx.arc(0, 0, 230, math.pi, math.pi * 1.5); g.stroke(CORAL, 26, .55)
        g.ctx.arc(0, 0, 230, math.pi * 1.5, math.tau); g.stroke(TEAL, 26, .55)
        g.text(-230, 50, 'WORSE', 22, CORAL, which='body')
        g.text(230, 50, 'BETTER', 22, TEAL, which='body')
        swing = math.sin(I.t * 5) * .5 * (1 - p)
        ang = math.pi * 1.5 + lerp(-.6, 0, p) + swing
        g.ctx.move_to(0, 0); g.ctx.line_to(math.cos(ang) * 190, math.sin(ang) * 190); g.stroke(GOLD, 10)
        g.circle(0, 0, 18); g.fill('#FFFFFF')
        g.text(0, -250, '0', 30, '#FFFFFF', which='body')
    chip(g, 230, 1150, I.at('another', .5), '33 STUDIES', PANEL, '#FFFFFF', 230, 56, 25)
    stamp(g, 640, 1130, I.at('effect', .5), 'NO OVERALL EFFECT', CORAL, 380, 28, rot=-.06)
    badge(g, I, 'MIXED', stem='another')


def s10(g, u, I):         # phone beside a brain; a small dashed "nibble" ring with a question mark; SMALL / MAYBE pills
    desk(g, 120, 400, 1090)
    phone(g, 250, 960, .7, I.t, rot=-.1)
    brain(g, 610, 850, .95)
    q = I.at('nibble', .6)
    if q > 0:
        with sat(g, 505, 900, out_back(q)):
            g.circle(0, 0, 42); g.stroke(GOLD, 6, dash=[10, 8])
            g.circle(0, 0, 42); g.fill(INK, .35)
    drain(g, 320, 900, 470, 900, I.t, n=4, a=.6 * q, bend=0)
    g.qmark(780, 700, 80, GOLD, a=(.6 + .4 * math.sin(I.t * 4)) * I.at('might', .5))
    chip(g, 420, 1150, I.at('memory', .5), 'SMALL', TEAL, INK, 200, 58, 27)
    chip(g, 680, 1150, I.at('not', .5), 'MAYBE', GOLD, INK, 200, 58, 27)
    badge(g, I, 'MIXED', stem='nearby')


def s11(g, u, I):         # the phone glides off the desk through an open door into another room; FREE TO TRY
    desk(g, 110, 370, 1060)
    op = ease(prog(u, 0, .35))
    door(g, 700, 1090, .95, op=op, sign='OTHER ROOM')
    m = ease(prog(u, .2, .75))
    x = lerp(240, 690, m)
    y = lerp(960, 880, m) - math.sin(m * math.pi) * 90
    phone(g, x, y, lerp(.6, .3, m), I.t, rot=lerp(-.1, .3, m), a=lerp(1, .55, prog(m, .8, 1)))
    mascots.draw(g, 'volt', 470, 1170, 170, I.t, 'wave')
    with sat(g, 500, 700, out_back(I.at('free', .5)), rot=-.06):
        g.pill(0, 0, 260, 64, GOLD, 'FREE TO TRY', INK, 30)
    badge(g, I, 'MIXED', stem='curious')


def s12(g, u, I):         # question: ON THE DESK vs OUT OF SIGHT cards, Volt thinking between
    g.rrect(CX - 170, 532, 340, 50, 25); g.fill(INK, .8)
    g.text(CX, 567, 'Not medical advice', 30, '#FFFFFF', which='body', a=.9)
    q1 = ease_out(clamp(u * 4))
    q2 = ease_out(prog(u, .12, .4))
    with sat(g, 285, 820, lerp(.85, 1, q1), alpha=q1):
        g.card(-170, -190, 340, 360, DEEP, 28, border=CORAL)
        desk(g, -130, 130, 40, 26)
        phone(g, 0, -60, .55, I.t, rot=-.08, glow=.4)
        g.text(0, 150, 'ON THE DESK', 26, CORAL, which='body')
    with sat(g, 695, 820, lerp(.85, 1, q2), alpha=q2):
        g.card(-170, -190, 340, 360, DEEP, 28, border=TEAL)
        door(g, 0, 100, .78, op=0)
        g.text(0, 150, 'OUT OF SIGHT', 26, TEAL, which='body')
    mascots.draw(g, 'volt', CX, 1175, 170, I.t, 'think')
    g.qmark(CX + 130, 1050, 60, GOLD, a=.5 + .5 * math.sin(I.t * 4))


SHOTS = {i: f for i, f in enumerate((s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12))}
