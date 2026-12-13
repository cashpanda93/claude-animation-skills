"""Upgrade Daily #18: When your coffee keeps you up. Visual zone y 560-1180, centre x 490, art inside x 100-900.
No caffeine amounts anywhere: times and study sizes only."""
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
MUGC = '#E8F1F2'
RULE = '#C9BFA8'
SCRIPT = '#3B5A66'
FIG = '#8FB3B8'
GREY = '#5E6B70'
COFFEE = '#7A4E2D'
NIGHT = '#0A1E3A'
NIGHT2 = '#06122A'
ADEN = '#B79CFF'          # adenosine (violet)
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


def chip(g, x, y, q, txt, col=PANEL, tcol='#FFFFFF', w=260, h=56, size=25):
    if q <= 0:
        return
    with sat(g, x, y, out_back(q)):
        g.pill(0, 0, w, h, col, txt, tcol, size)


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


def mug(g, x, y, s, t, steam=1.0, a=1.0):
    """Coffee mug; (x, y) = base centre, 150 tall at s=1, with drifting steam."""
    with sat(g, x, y, s, alpha=a):
        g.ellipse(0, 4, 80, 12); g.fill('#000000', .25)
        g.rrect(-66, -150, 132, 150, 20); g.fill(MUGC)
        g.ellipse(0, -150, 66, 14); g.fill(COFFEE)
        g.ctx.new_sub_path(); g.ctx.arc(70, -84, 34, -math.pi / 2, math.pi / 2); g.stroke(MUGC, 14)
        g.rrect(-66, -100, 132, 16, 0); g.fill(TEAL, .8)
        for k in range(3):
            ph = (t * .5 + k / 3) % 1
            g.ctx.move_to(-30 + k * 30, -168)
            g.ctx.curve_to(-50 + k * 30, -198, -10 + k * 30, -218, -30 + k * 30, -168 - 80 * ph - 20)
            g.stroke('#FFFFFF', 5, .45 * steam * math.sin(ph * math.pi))


def specks(g, x0, y0, x1, y1, t, n=9, col=GOLD, a=1.0, bend=-120, line=True):
    """Glowing caffeine specks flowing along a curve from (x0, y0) to (x1, y1)."""
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2 + bend

    def pt(f):
        return ((1 - f) ** 2 * x0 + 2 * (1 - f) * f * mx + f * f * x1,
                (1 - f) ** 2 * y0 + 2 * (1 - f) * f * my + f * f * y1)
    if line:
        g.smooth([pt(k / 24) for k in range(25)]); g.stroke(col, 4, .35 * a, dash=[10, 12])
    for k in range(n):
        f = (t * .3 + k / n) % 1
        px, py = pt(f)
        g.glow(px, py, 22, col, .25 * a)
        g.circle(px, py, 5 + (k % 3) * 2); g.fill(col, a * (.4 + .6 * math.sin(f * math.pi)))


def stars(g, x0, y0, w, h, t, n=9, a=1.0):
    for k in range(n):
        sx = x0 + (k * 137.5 % w)
        sy = y0 + (k * 71.3 % h)
        g.sparkle(sx, sy, 6 + (k % 3) * 2, '#FFFFFF', a * (.4 + .4 * math.sin(t * 2 + k)))


def night_panel(g, x, y, w, h, t, a=1.0, moon=True):
    g.rrect(x, y, w, h, 30)
    g.paint(g.vgrad(y, y + h, [(0, NIGHT), (1, NIGHT2)]))
    g.rrect(x, y, w, h, 30); g.stroke('#2A4B7A', 5, a)
    stars(g, x + 20, y + 20, w - 120, h * .35, t, a=a)
    if moon:
        g.moon(x + w - 70, y + 70, 36, '#F4F1DE', bg=NIGHT)


def bed_volt(g, x, y, w, t, pose='wow', size=150, blanket='#2E8C85'):
    """A bed (top of mattress at y, x = left) with Volt sitting up under the blanket."""
    g.rrect(x, y, w, 70, 20); g.fill('#3A5A5E')
    g.rrect(x, y + 60, 24, 44, 8); g.fill('#26383A'); g.rrect(x + w - 24, y + 60, 24, 44, 8); g.fill('#26383A')
    g.rrect(x - 6, y - 120, 26, 190, 10); g.fill('#2C4548')                      # headboard
    g.rrect(x + 26, y - 46, 110, 56, 26); g.fill('#F2F7F6')                        # pillow
    mascots.draw(g, 'volt', x + 130, y - 118, size, t, pose)
    g.rrect(x + 40, y - 34, w - 40, 76, 30); g.fill(blanket)
    g.rrect(x + 40, y - 34, w - 40, 14, 7); g.fill(shade(blanket, .25))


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


def vmeter(g, x, y, h, val, lab, col=TEAL, w=80, size=24):
    """Vertical meter, bottom at y, filled to val 0..1."""
    g.rrect(x - w / 2, y - h, w, h, w / 2); g.fill(INK, .7)
    g.rrect(x - w / 2, y - h, w, h, w / 2); g.stroke(EDGE, 5)
    hh = max((h - 16) * clamp(val), 2)
    g.rrect(x - w / 2 + 8, y - 8 - hh, w - 16, hh, (w - 16) / 2); g.fill(col)
    if lab:
        g.text(x, y + 40, lab, size, '#FFFFFF', which='body', a=.85)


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


def clock(g, x, y, r, hh, mm, col=PAPER, face=PANEL):
    g.circle(x, y, r); g.fill(face)
    g.circle(x, y, r); g.stroke(col, 8)
    for k in range(12):
        a = k / 12 * math.tau
        g.ctx.move_to(x + math.cos(a) * r * .74, y + math.sin(a) * r * .74)
        g.ctx.line_to(x + math.cos(a) * r * .88, y + math.sin(a) * r * .88)
    g.stroke(col, 4, .8)
    for ang, L, w in (((hh % 12 + mm / 60) / 12, .48, 9), (mm / 60, .72, 6)):
        a = -math.pi / 2 + ang * math.tau
        g.ctx.move_to(x, y); g.ctx.line_to(x + math.cos(a) * r * L, y + math.sin(a) * r * L); g.stroke(col, w)
    g.circle(x, y, 7); g.fill(col)


def decay(h, f):
    """Fraction of caffeine left after f hours with half-life h."""
    return 0.5 ** (f / h)


def level_chart(g, x0, x1, yb, top, hours, curves, p, band=None, half=True, bq=0.0):
    """Caffeine-left chart: x axis 0..hours, y axis 0..1. curves: list of (half_life, col, width, alpha)."""
    g.ctx.move_to(x0, top - 10); g.ctx.line_to(x0, yb); g.ctx.line_to(x1, yb); g.stroke('#FFFFFF', 4, .7)
    for hr in range(0, hours + 1, 2):
        xx = x0 + (x1 - x0) * hr / hours
        g.ctx.move_to(xx, yb); g.ctx.line_to(xx, yb + 10); g.stroke('#FFFFFF', 3, .6)
        g.text(xx, yb + 40, str(hr), 22, '#FFFFFF', which='body', a=.75)
    g.text((x0 + x1) / 2, yb + 76, 'HOURS AFTER', 22, '#FFFFFF', which='body', a=.6)
    if band:
        bx0 = x0 + (x1 - x0) * band[0] / hours
        bx1 = x0 + (x1 - x0) * band[1] / hours
        g.rrect(bx0, top, (bx1 - bx0), yb - top, 8); g.fill(GOLD, .18 * bq)
    if half:
        ym = yb - (yb - top) * .5
        g.ctx.move_to(x0, ym); g.ctx.line_to(x1, ym); g.stroke(GOLD, 3, .6, dash=[10, 10])
        g.text(x0 - 14, ym + 9, '1/2', 24, GOLD, which='body', align='r')
    g.text(x0 - 14, top + 10, 'ALL', 20, '#FFFFFF', which='body', align='r', a=.7)
    for (hl, col, w, a) in curves:
        n = max(int(60 * p), 2)
        pts = []
        for k in range(n + 1):
            f = hours * p * k / n
            pts.append((x0 + (x1 - x0) * f / hours, yb - (yb - top) * decay(hl, f)))
        g.smooth(pts); g.stroke(col, w, a)
        g.circle(*pts[-1], w * .9); g.fill(col, a)


def hypno(g, x0, x1, y0, rows, segs, col, deep_col, p=1.0, a=1.0):
    """Sleep-stage staircase. segs: list of (stage 0..3, length) where 3 = deep; rows: y step."""
    total = sum(L for _, L in segs)
    x = x0
    last = None
    lim = x0 + (x1 - x0) * p
    for st, L in segs:
        w = (x1 - x0) * L / total
        if x >= lim:
            break
        ww = min(w, lim - x)
        yy = y0 + st * rows
        if st == 3:
            g.rrect(x, yy - 2, ww, rows * 1.1, 8); g.fill(deep_col, .95 * a)
            g.glow(x + ww / 2, yy + rows * .5, ww * .6 + 20, deep_col, .18 * a)
        if last is not None:
            g.ctx.move_to(x, y0 + last * rows); g.ctx.line_to(x, yy); g.stroke(col, 6, a)
        g.ctx.move_to(x, yy); g.ctx.line_to(x + ww, yy); g.stroke(col, 6, a)
        last = st
        x += w


def diary(g, x, y, s, t, q):
    """A spiral sleep-diary page with a smaller, uncertain gap."""
    with sat(g, x, y, s, rot=-.03):
        g.shadow(0, 220, 190, 18, .35)
        g.rrect(-190, -200, 380, 420, 18); g.fill(PAPER)
        for k in range(8):
            g.circle(-150 + k * 43, -200, 9); g.fill(GREY)
        g.text(0, -140, 'SLEEP DIARY', 28, SCRIPT)
        for k in range(3):
            g.ctx.move_to(-150, -95 + k * 34); g.ctx.line_to(150 - k * 40, -95 + k * 34); g.stroke(RULE, 4)
        base, H = 170, 150
        g.ctx.move_to(-140, base); g.ctx.line_to(140, base); g.stroke(SCRIPT, 3, .6)
        for k, (v, col, lab) in enumerate(((.92, TEAL, 'NO CAFF.'), (.92 - .09 * ease(q), CORAL, '6 H'))):
            xx = -70 + k * 140
            hh = H * v
            g.rrect(xx - 42, base - hh, 84, hh, 12); g.fill(col)
            g.text(xx, base + 32, lab, 19, SCRIPT, which='body')


# ---------------------------------------------------------------- shots
def s0(g, u, I):          # poster: a mug at 3 PM streams caffeine specks into a night panel where Volt sits up wide awake
    g.glow(250, 900, 240, GOLD, .14)
    night_panel(g, 500, 650, 390, 470, I.t)
    bed_volt(g, 540, 990, 320, I.t, 'wow', 180)
    mug(g, 250, 1060, 1.25, I.t)
    specks(g, 250, 840, 620, 840, I.t, n=11, bend=-230)
    with sat(g, 250, 700, 1, rot=-.06):
        g.pill(0, 0, 170, 64, GOLD, '3 PM', INK, 32)
    with sat(g, 600, 712, 1, rot=.04):
        g.pill(0, 0, 170, 64, '#2A4B7A', '11 PM', '#FFFFFF', 32)
    g.qmark(820, 860, 56, GOLD, a=.6 + .4 * math.sin(I.t * 4))
    chip(g, 250, 1140, 1.0, 'STILL WORKING?', PANEL, '#FFFFFF', 280, 56, 25)
    badge(g, I, 'STRONG', stem='still')


def s1(g, u, I):          # adenosine dots pile up in a brain through the day; SLEEPY meter rises; sun -> moon
    p = ease(prog(u, 0, .9))
    brain(g, 400, 860, 1.25)
    import random
    rnd = random.Random(7)
    pts = [(rnd.uniform(-150, 150), rnd.uniform(-100, 90)) for _ in range(46)]
    for j, (dx, dy) in enumerate(pts):
        if (dx / 160) ** 2 + ((dy + 10) / 110) ** 2 > 1:
            continue
        q = clamp(p * 1.4 * 46 / 46 - j / 46)
        if q > 0:
            g.circle(400 + dx * 1.25, 860 + dy * 1.25, 11 * out_back(q)); g.fill(ADEN, .95)
    vmeter(g, 760, 1060, 380, lerp(.08, .85, p), '', ADEN, w=96)
    g.text(760, 1100, 'SLEEPY', 24, '#FFFFFF', which='body', a=.85)
    # day bar: sun -> moon
    g.rrect(140, 1120, 520, 14, 7); g.fill(INK, .7)
    g.rrect(140, 1120, 520 * p, 14, 7); g.fill(GOLD)
    g.sun(130, 1127, 26, I.t)
    g.moon(680, 1127, 24, '#F4F1DE', bg='#04363A')
    with sat(g, 400, 680, out_back(I.at('adenosine', .5))):
        g.pill(0, 0, 250, 56, ADEN, 'ADENOSINE', INK, 26)
    badge(g, I, 'STRONG', stem='adenosine')


def receptor(g, x, y, s, fill=None, q=0.0):
    """A cup-shaped receptor on a membrane; fill = colour of the plug sitting in it."""
    with sat(g, x, y, s):
        g.ctx.move_to(-60, 0); g.ctx.line_to(-60, -70); g.ctx.line_to(-34, -70); g.ctx.line_to(-34, -30)
        g.ctx.curve_to(-20, -10, 20, -10, 34, -30); g.ctx.line_to(34, -70); g.ctx.line_to(60, -70)
        g.ctx.line_to(60, 0); g.ctx.close_path(); g.fill(TEAL, .9)
        if fill and q > 0:
            yy = lerp(-160, -46, ease_out(q))
            g.rrect(-28, yy - 22, 56, 44, 12); g.fill(fill)
            g.glow(0, yy, 40, fill, .3)


def s2(g, u, I):          # receptors on a cell membrane: gold caffeine plugs sit in them; violet adenosine bounces off
    g.rrect(110, 960, 770, 100, 30)
    g.paint(g.vgrad(960, 1060, [(0, '#16585C'), (1, '#0B3D42')]))
    g.text(CX, 1024, 'BRAIN CELL', 24, '#FFFFFF', which='body', a=.6)
    q = I.at('blocks', .8)
    xs = (230, 490, 750)
    for k, x in enumerate(xs):
        receptor(g, x, 964, 1.25, GOLD, clamp(q * 1.6 - k * .25))
    for k, x in enumerate(xs):
        ph = (I.t * .55 + k * .33) % 1
        if q < .5:
            yy, xx = lerp(720, 860, ph), x
        else:
            yy = 860 - math.sin(ph * math.pi) * 120
            xx = x + (ph - .5) * 150 * (1 if k % 2 else -1)
        g.glow(xx, yy, 40, ADEN, .25)
        g.circle(xx, yy, 26); g.fill(ADEN)
        if q >= .5 and ph > .4:
            g.cross(xx + 38, yy - 30, .45, CORAL)
    chip(g, 270, 1130, I.at('caffeine', .5), 'CAFFEINE', GOLD, INK, 220, 54, 24)
    chip(g, 690, 1130, I.at('receptors', .5), 'ADENOSINE', ADEN, INK, 240, 54, 24)
    stamp(g, CX, 690, I.at('signal', .5), "SIGNAL BLOCKED", CORAL, 360, 30, rot=-.05)
    badge(g, I, 'STRONG', stem='blocks')


def hourglass(g, x, y, s, t, f):
    """Hourglass with gold 'caffeine' sand; f = fraction drained (0..1)."""
    with sat(g, x, y, s):
        g.rrect(-130, -250, 260, 28, 12); g.fill(shade(COFFEE, .2))
        g.rrect(-130, 222, 260, 28, 12); g.fill(shade(COFFEE, .2))
        for sx in (-110, 100):
            g.rrect(sx, -225, 10, 450, 5); g.fill(shade(COFFEE, -.1))
        glass = [(-95, -220), (95, -220), (95, -170), (14, -10), (14, 10), (95, 170), (95, 220), (-95, 220),
                 (-95, 170), (-14, 10), (-14, -10), (-95, -170)]
        g.poly(glass); g.fill('#FFFFFF', .1)
        top_h = 160 * (1 - f)
        if top_h > 2:
            w = 81 * top_h / 160
            g.poly([(-14 - w, -10 - top_h), (14 + w, -10 - top_h), (14, -10), (-14, -10)]); g.fill(GOLD)
        bot = 160 * f * .6
        if bot > 2:
            g.poly([(-95, 220), (95, 220), (95, 220 - bot * .7), (0, 220 - bot), (-95, 220 - bot * .7)]); g.fill(GOLD)
        for k in range(4):
            yy = 10 + ((t * 1.2 + k / 4) % 1) * (200 - bot)
            g.circle(0, yy, 4); g.fill(GOLD, .9)
        g.poly(glass); g.stroke('#FFFFFF', 4, .6)


def s3(g, u, I):          # an hourglass of gold caffeine sand trickles slowly; SLOW pill; Volt thinking
    hourglass(g, 360, 880, 1.0, I.t, lerp(.08, .22, ease(u)))
    mascots.draw(g, 'volt', 720, 1010, 190, I.t, 'think')
    with sat(g, 680, 720, out_back(I.at('slowly', .5)), rot=-.06):
        g.pill(0, 0, 220, 64, GOLD, 'SLOW', INK, 32)
    chip(g, 360, 1170, ease_out(clamp(u * 4)), 'CLEARING CAFFEINE', PANEL, '#FFFFFF', 330, 52, 22)
    badge(g, I, 'STRONG', stem='clears')


def s4(g, u, I):          # caffeine-left curve from a mug; half line; a gold 4-6 h band
    g.card(110, 630, 770, 520, DEEP, 30, border=EDGE)
    mug(g, 215, 790, .45, I.t)
    g.text(300, 700, 'CAFFEINE LEFT', 24, '#FFFFFF', which='body', a=.75, align='l')
    p = ease(prog(u, 0, .7))
    level_chart(g, 220, 830, 1040, 820, 12, [(5, GOLD, 10, 1)], p, band=(4, 6), bq=I.at('four', .5))
    chip(g, 640, 760, I.at('six', .5), 'HALF: ~4-6 H', GOLD, INK, 260, 54, 25)
    badge(g, I, 'STRONG', stem='half')


def s5(g, u, I):          # the same chart: curves fan out for different people (2 h ... 12 h)
    g.card(110, 630, 770, 520, DEEP, 30, border=EDGE)
    g.text(150, 690, 'DIFFERENT PEOPLE', 24, '#FFFFFF', which='body', a=.75, align='l')
    p = ease(prog(u, 0, .7))
    q = I.at('lingers', .6)
    level_chart(g, 220, 830, 1040, 820, 12,
                [(2, TEAL, 7, .8), (5, GOLD, 8, .8), (12 * lerp(.42, 1, q), CORAL, 11, 1)], p, half=True)
    chip(g, 640, 750, I.at('longer', .5), 'CAN RANGE 2-12 H', CORAL, INK, 300, 54, 24)
    badge(g, I, 'STRONG', stem='some')


def s6(g, u, I):          # timeline: mug at 5 PM -> bed at 11 PM with a 6 H bracket; 12 people; 2013 sticker
    sticker(g, 190, 690, out_back(clamp(u * 4)), '2013')
    for j in range(12):
        r, c = divmod(j, 6)
        q = clamp(ease(prog(u, 0, .5)) * 2.2 - j * .08)
        bust(g, 400 + c * 64, 730 + r * 80, .3 * out_back(q), WARM[j % 5])
    y = 1000
    p = ease(prog(u, .15, .7))
    g.rrect(180, y - 8, 620, 16, 8); g.fill(INK, .7)
    g.rrect(180, y - 8, 620 * p, 16, 8); g.fill(GOLD)
    mug(g, 180, y - 30, .6, I.t)
    g.text(180, y + 60, '5 PM', 26, '#FFFFFF', which='body')
    with sat(g, 800, y - 30, 1):
        g.rrect(-80, -40, 160, 40, 12); g.fill('#3A5A5E')
        g.rrect(-74, -66, 56, 30, 14); g.fill('#F2F7F6')
        g.rrect(-20, -60, 100, 40, 16); g.fill('#2E8C85')
        g.moon(50, -110, 22, '#F4F1DE', bg='#04363A')
    g.text(800, y + 60, '11 PM', 26, '#FFFFFF', which='body')
    q = I.at('six', .6)
    if q > 0:
        with sat(g, 490, y - 70, out_back(q)):
            g.pill(0, 0, 160, 58, GOLD, '6 H', INK, 30)
    chip(g, 490, 1150, I.at('small', .5), '12 PEOPLE', PANEL, '#FFFFFF', 220, 54, 25)
    badge(g, I, 'EARLY', stem='small')


def headband(g, x, y, s, t):
    """A faceless sleeper's head on a pillow wearing a sleep-monitoring headband, with an EEG trace above."""
    with sat(g, x, y, s):
        g.rrect(-140, 10, 280, 70, 30); g.fill('#F2F7F6')                       # pillow
        g.circle(0, 0, 70); g.fill(WARM[0])                                    # faceless head
        g.ctx.arc(0, 0, 72, math.pi * .98, math.pi * 2.02); g.ctx.close_path(); g.fill('#3B2A20')   # hair
        g.ctx.arc(0, 0, 80, math.pi * 1.05, math.pi * 1.95); g.stroke('#1B2B30', 22)
        g.ctx.move_to(-150, 140); g.ctx.curve_to(-140, 70, -60, 60, 0, 60)    # blanket over shoulders
        g.ctx.curve_to(60, 60, 140, 70, 150, 140); g.ctx.close_path(); g.fill('#2E8C85')
        g.rrect(-150, 120, 300, 30, 12); g.fill('#2E8C85')
        for k in range(2):
            ph = (t * .45 + k / 2) % 1
            g.text(100 + 30 * ph, -30 - 60 * ph, 'z', 30 + 10 * k, '#FFFFFF', a=.8 * math.sin(ph * math.pi))
        g.rrect(-30, -96, 60, 30, 10); g.fill('#1B2B30')
        g.circle(0, -81, 7); g.fill(TEAL, .6 + .4 * math.sin(t * 5))
        pts = [(-100 + k * 6.6, -150 + 16 * math.sin(k * .9 + t * 6) * (1.8 if k % 7 == 0 else 1)) for k in range(31)]
        g.smooth(pts); g.stroke(TEAL, 5, .85)


def s7(g, u, I):          # measured total sleep: NO CAFFEINE vs 6 H BEFORE bars; a coral -1 H+ gap; sleeper with headband
    g.card(110, 640, 770, 500, DEEP, 30, border=EDGE)
    g.text(140, 700, 'MEASURED SLEEP', 24, '#FFFFFF', which='body', a=.75, align='l')
    headband(g, 750, 960, .75, I.t)
    base, H = 1040, 300
    p = ease(prog(u, 0, .45))
    q = I.at('cut', .8)
    g.ctx.move_to(150, base); g.ctx.line_to(600, base); g.stroke('#FFFFFF', 3, .6)
    for k, (lab, v, col) in enumerate((('NO CAFFEINE', .95, TEAL), ('6 H BEFORE', .95 - .16 * ease(q), CORAL))):
        x = 260 + k * 220
        hh = H * v * max(p, .03)
        g.rrect(x - 70, base - hh, 140, hh, 14); g.fill(col)
        g.text(x, base + 40, lab, 22, '#FFFFFF', which='body', a=.85)
    if q > 0:
        y0, y1 = base - H * .95, base - H * (.95 - .16 * ease(q))
        g.ctx.move_to(570, y0); g.ctx.line_to(590, y0); g.ctx.line_to(590, y1); g.ctx.line_to(570, y1)
        g.stroke(CORAL, 5)
    with sat(g, 740, 760, out_back(I.at('sleep', .5))):
        g.pill(0, 0, 190, 60, CORAL, '-1 H+', INK, 30)
    badge(g, I, 'EARLY', stem='measured')


def s8(g, u, I):          # sleep diary page with a smaller, unclear gap; the headband sleeper with its -1 H+; NOT CLEAR stamp
    diary(g, 320, 880, 1.0, I.t, ease(prog(u, 0, .5)))
    g.qmark(560, 760, 64, GOLD, a=(.6 + .4 * math.sin(I.t * 4)) * clamp(u * 3))
    headband(g, 730, 980, .6, I.t)
    with sat(g, 730, 1090, 1):
        g.pill(0, 0, 230, 50, PANEL, 'HEADBAND: -1 H+', CORAL, 21)
    stamp(g, 320, 1140, I.at('clearly', .5), 'NOT CLEAR', GOLD, 280, 30, rot=-.06)
    badge(g, I, 'EARLY', stem='diaries')


def s9(g, u, I):          # 24 study cards; a TOTAL SLEEP bar shrinks; ~45 MIN LESS
    p = ease(prog(u, 0, .6))
    for j in range(24):
        r, c = divmod(j, 6)
        q = clamp(p * 1.8 - j * .03)
        study_card(g, 150 + c * 62, 690 + r * 80, .5 * out_back(q), PAPER, (TEAL, GOLD, CORAL)[j % 3])
    q = I.at('shortens', .8)
    vmeter(g, 700, 1080, 420, lerp(.9, .8, ease(q)), '', ADEN, w=120)
    with sat(g, 700, 1080, 1):
        hh = (420 - 16) * .9
        g.ctx.move_to(-80, -8 - hh); g.ctx.line_to(80, -8 - hh); g.stroke('#FFFFFF', 4, .5, dash=[10, 8])
    g.moon(700, 620, 22, '#F4F1DE', bg='#04363A')
    g.text(700, 1120, 'TOTAL SLEEP', 22, '#FFFFFF', which='body', a=.85)
    chip(g, 330, 1060, I.at('twenty', .5), '24 STUDIES', PANEL, '#FFFFFF', 230, 54, 25)
    chip(g, 330, 1140, I.at('overall', .5), '~45 MIN LESS', GOLD, INK, 250, 58, 26)
    badge(g, I, 'STRONG', stem='review')


SLEEP_A = [(0, 1), (1, 2), (2, 3), (3, 6), (2, 3), (1, 2), (2, 3), (3, 5), (2, 4), (1, 3), (2, 4), (3, 2), (2, 4),
           (1, 4), (2, 5), (1, 4)]
SLEEP_B = [(0, 3), (1, 3), (2, 4), (3, 4), (2, 3), (1, 3), (2, 4), (3, 3), (2, 4), (1, 3), (0, 1), (1, 3), (2, 4),
           (1, 4), (2, 5), (1, 4)]


def s10(g, u, I):         # two sleep-stage staircases: the caffeine night has shorter DEEP blocks
    g.card(110, 630, 770, 520, DEEP, 30, border=EDGE)
    p = ease(prog(u, 0, .55))
    q = I.at('trims', .6)
    for k, (lab, segs, col, y0) in enumerate((('NO CAFFEINE', SLEEP_A, TEAL, 700),
                                               ('CAFFEINE', SLEEP_B, CORAL, 920))):
        g.text(150, y0 - 14, lab, 22, col, which='body', align='l')
        a = 1 if k == 0 else lerp(.35, 1, q)
        hypno(g, 260, 850, y0 + 8, 40, segs, '#FFFFFF', ADEN if k == 0 else CORAL, p, a)
        g.text(240, y0 + 8 + 3 * 40 + 22, 'DEEP', 18, '#FFFFFF', which='body', align='r', a=.6)
    chip(g, 690, 672, I.at('deepest', .5), 'LESS DEEP SLEEP', CORAL, INK, 290, 52, 24)
    badge(g, I, 'STRONG', stem='trims')


def s11(g, u, I):         # morning clock (7 AM) with a mug -> an arc across the day -> night clock (11 PM) and bed; 9 PEOPLE
    g.glow(240, 820, 200, GOLD, .16)
    g.sun(240, 690, 40, I.t)
    clock(g, 240, 850, 110, 7, 0)
    mug(g, 240, 1090, .6, I.t)
    night_panel(g, 560, 650, 320, 440, I.t)
    clock(g, 720, 850, 100, 11, 0, face=NIGHT)
    with sat(g, 720, 1040, 1):
        g.rrect(-110, -30, 220, 44, 12); g.fill('#3A5A5E')
        g.rrect(-100, -58, 64, 32, 14); g.fill('#F2F7F6')
        g.rrect(-30, -54, 136, 44, 18); g.fill('#2E8C85')
    p = ease(prog(u, .05, .6))
    specks(g, 330, 820, 620, 820, I.t, n=7, bend=-170, a=p)
    q = I.at('trimmed', .6)
    with sat(g, 720, 1110, out_back(q)):
        g.pill(0, 0, 230, 54, CORAL, 'LESS SLEEP', INK, 24)
    chip(g, 420, 1150, I.at('tiny', .5), '9 PEOPLE', PANEL, '#FFFFFF', 190, 52, 24)
    badge(g, I, 'EARLY', stem='tiny')


def s12(g, u, I):         # echo of the poster: mug -> specks -> Volt in bed; FELT vs MEASURED mini bars
    night_panel(g, 500, 650, 390, 470, I.t)
    bed_volt(g, 540, 990, 320, I.t, 'think', 175)
    mug(g, 230, 960, .9, I.t)
    specks(g, 230, 800, 620, 840, I.t, n=8, bend=-200, a=.8)
    q = I.at('notice', .6)
    with sat(g, 250, 1080, 1):
        g.rrect(-150, -28, 300, 120, 20); g.fill(INK, .75)
        for k, (lab, v, col) in enumerate((('FELT', .9, FIG), ('MEASURED', lerp(.9, .6, ease(q)), CORAL))):
            yy = 8 + k * 46
            g.text(-135, yy + 9, lab, 20, '#FFFFFF', which='body', align='l', a=.85)
            g.rrect(0, yy - 10, 130 * v, 22, 10); g.fill(col)
    with sat(g, 300, 700, out_back(I.at('before', .5)), rot=-.05):
        g.pill(0, 0, 280, 62, GOLD, 'TIMING MATTERS', INK, 26)
    badge(g, I, 'MIXED', stem='sleep')


def s13(g, u, I):         # question: MORNING / AFTERNOON / EVENING mug cards; Volt thinking
    g.rrect(CX - 170, 532, 340, 50, 25); g.fill(INK, .8)
    g.text(CX, 567, 'Not medical advice', 30, '#FFFFFF', which='body', a=.9)
    cards = (('MORNING', 'sun', GOLD), ('AFTERNOON', 'sun2', TEAL), ('EVENING', 'moon', CORAL))
    for k, (lab, icon, col) in enumerate(cards):
        q = ease_out(prog(u, k * .1, k * .1 + .3))
        x = 220 + k * 270
        with sat(g, x, 820, lerp(.85, 1, q), alpha=q):
            g.card(-120, -170, 240, 320, DEEP, 26, border=col)
            if icon == 'moon':
                g.moon(0, -105, 32, '#F4F1DE', bg=DEEP)
            else:
                g.sun(0, -105 if icon == 'sun' else -95, 32 if icon == 'sun' else 26, I.t)
            mug(g, 0, 70, .62, I.t)
            g.text(0, 125, lab, 22, col, which='body')
    mascots.draw(g, 'volt', CX, 1150, 170, I.t, 'think')
    g.qmark(CX + 130, 1030, 60, GOLD, a=.5 + .5 * math.sin(I.t * 4))


SHOTS = {i: f for i, f in enumerate((s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13))}
