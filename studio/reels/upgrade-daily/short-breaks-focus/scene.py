"""Upgrade Daily #20: Do short breaks boost focus? Visual zone y 560-1180, centre x 490, art inside x 100-900."""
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
TOMATO = '#E5483A'
LEAF = '#3FA35B'
RADAR = '#3DF59A'
WARM = ('#F2B27A', '#E8907A', '#C9A0DC', '#F2D07A', '#9FD3C7')


# ---------------------------------------------------------------- helpers
@contextmanager
def sat(g, x, y, s=1.0, **kw):
    """g.at with the scale clamped (an out_back scale of 0 breaks cairo)."""
    with g.at(x, y, max(s, .002), **kw):
        yield g


def badge(g, I, level='STRONG', y=585, stem=None, line=None, now=False):
    """Small evidence badge: EVIDENCE: STRONG / MIXED / EARLY."""
    if now:
        p = 1.0
    else:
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


def chip(g, x, y, q, txt, col=PANEL, tcol='#FFFFFF', w=260, h=56, size=25):
    if q <= 0:
        return
    with sat(g, x, y, out_back(q)):
        g.pill(0, 0, w, h, col, txt, tcol, size)


def bust(g, x, y, s, col, a=1.0, phones=False):
    """Faceless head-and-shoulders figure; (x, y) = base centre; optional headphones."""
    with sat(g, x, y, s, alpha=a):
        g.ctx.move_to(-80, 0); g.ctx.curve_to(-80, -80, -50, -100, 0, -100)
        g.ctx.curve_to(50, -100, 80, -80, 80, 0); g.ctx.close_path(); g.fill(shade(col, -.15))
        g.circle(0, -145, 48); g.fill(col)
        if phones:
            g.ctx.arc(0, -150, 56, math.pi * 1.05, math.pi * 1.95); g.stroke('#2B3A40', 12)
            g.rrect(-66, -170, 22, 46, 10); g.fill('#2B3A40')
            g.rrect(44, -170, 22, 46, 10); g.fill('#2B3A40')


def study_card(g, x, y, s, col=PAPER, top=TEAL):
    with sat(g, x, y, s):
        g.rrect(-45, -58, 90, 116, 12); g.fill(col, .95)
        g.rrect(-30, -40, 60, 9, 4); g.fill(top)
        for k in range(3):
            g.rrect(-30, -18 + k * 16, 60 - k * 12, 7, 3); g.fill(FIG)


def desk(g, x0, x1, y, depth=40):
    g.rrect(x0, y, x1 - x0, depth, 10)
    g.paint(g.vgrad(y, y + depth, [(0, shade(WOOD, .15)), (1, shade(WOOD, -.25))]))
    g.rrect(x0, y, x1 - x0, 8, 4); g.fill(shade(WOOD, .35))
    g.rrect(x0 + 20, y + depth, 18, 70, 6); g.fill(shade(WOOD, -.4))
    g.rrect(x1 - 38, y + depth, 18, 70, 6); g.fill(shade(WOOD, -.4))


def tomato(g, x, y, s, turn=0.0, a=1.0):
    """Tomato-shaped kitchen timer; (x, y) = centre; turn scrolls the dial."""
    with sat(g, x, y, s, alpha=a):
        g.shadow(0, 98, 90, 16, .35)
        g.ellipse(0, 0, 112, 98)
        g.paint(g.rgrad(-35, -35, 150, [(0, shade(TOMATO, .25)), (1, shade(TOMATO, -.2))]))
        g.ellipse(-48, -42, 22, 12); g.fill('#FFFFFF', .35)
        # dial band
        g.ctx.save()
        g.ellipse(0, 0, 112, 98); g.ctx.clip()
        g.rrect(-120, -4, 240, 44, 6); g.fill(PAPER, .95)
        for k in range(-6, 7):
            xx = k * 22 - (turn * 22) % 22
            sq = math.cos(clamp(abs(xx) / 115, 0, 1) * math.pi / 2)
            g.rrect(xx - 1.5 * sq, 2, 3 * sq + .5, 12, 1); g.fill(SCRIPT, .8)
        g.ctx.restore()
        g.poly([(-9, -18), (9, -18), (0, -2)]); g.fill(GOLD)
        # leaves and stem
        for k in range(5):
            ang = -math.pi / 2 + (k - 2) * .55
            with sat(g, math.cos(ang) * 22, -92 + math.sin(ang) * 6 + 8, 1, rot=ang + math.pi / 2):
                g.ellipse(0, -14, 10, 22); g.fill(LEAF)
        g.rrect(-5, -118, 10, 24, 4); g.fill(shade(LEAF, -.2))


def focus_line(g, pts, p, col, w=8, a=1.0):
    """Draw the first p (0..1) of a polyline."""
    n = max(2, int(len(pts) * clamp(p)) + 1)
    if p <= 0:
        return
    g.smooth(pts[:min(n, len(pts))]); g.stroke(col, w, a)
    hx, hy = pts[min(n, len(pts)) - 1]
    g.circle(hx, hy, w * .9); g.fill(col, a)


def pause_icon(g, x, y, s, col=GOLD):
    with sat(g, x, y, s):
        g.circle(0, 0, 26); g.fill(col)
        g.rrect(-10, -12, 7, 24, 3); g.fill(INK)
        g.rrect(3, -12, 7, 24, 3); g.fill(INK)


def meter(g, x, y, h, val, lab, col=TEAL, w=90, size=24):
    """Vertical meter, bottom at y, filled to val 0..1."""
    g.rrect(x - w / 2, y - h, w, h, w / 2); g.fill(INK, .7)
    g.rrect(x - w / 2, y - h, w, h, w / 2); g.stroke(EDGE, 5)
    hh = max((h - 16) * clamp(val), 2)
    g.rrect(x - w / 2 + 8, y - 8 - hh, w - 16, hh, (w - 16) / 2); g.fill(col)
    if lab:
        g.text(x, y + 40, lab, size, '#FFFFFF', which='body', a=.85)


def stopwatch(g, x, y, r, frac, t=0.0, col=GOLD):
    """Stopwatch with a coloured wedge covering frac of the face."""
    g.rrect(x - 22, y - r - 40, 44, 30, 8); g.fill(FIG)
    g.circle(x, y, r + 12); g.fill('#D9E4E2')
    g.circle(x, y, r); g.fill(PAPER)
    if frac > 0:
        g.ctx.move_to(x, y); g.ctx.arc(x, y, r - 8, -math.pi / 2, -math.pi / 2 + math.tau * frac)
        g.ctx.close_path(); g.fill(col, .85)
    for k in range(12):
        ang = k / 12 * math.tau
        g.ctx.move_to(x + math.cos(ang) * (r - 6), y + math.sin(ang) * (r - 6))
        g.ctx.line_to(x + math.cos(ang) * (r - 22), y + math.sin(ang) * (r - 22)); g.stroke(SCRIPT, 4)
    ang = -math.pi / 2 + math.tau * frac
    g.ctx.move_to(x, y); g.ctx.line_to(x + math.cos(ang) * (r - 26), y + math.sin(ang) * (r - 26)); g.stroke(INK, 7)
    g.circle(x, y, 10); g.fill(INK)


# ---------------------------------------------------------------- shots
def s0(g, u, I):          # poster: focus line slides, breaks at a gold BREAK gap, restarts high; tomato timer; Volt thinking
    g.card(110, 640, 540, 330, DEEP, 30, border=EDGE)
    g.text(140, 690, 'FOCUS', 26, '#FFFFFF', which='body', a=.8, align='l')
    base = 930
    g.ctx.move_to(140, base); g.ctx.line_to(620, base); g.stroke('#FFFFFF', 3, .5)
    a = [(150 + k * 9, 730 + k * k * .16 + 6 * math.sin(k * .9)) for k in range(24)]
    b = [(440 + k * 9, 730 + k * k * .1 + 5 * math.sin(k * .9 + 1)) for k in range(19)]
    focus_line(g, a, 1, CORAL, 8)
    pulse = .5 + .5 * math.sin(I.t * 3)
    g.rrect(370, 700, 56, 226, 16); g.fill(GOLD, .16 + .1 * pulse)
    g.rrect(370, 700, 56, 226, 16); g.stroke(GOLD, 4, .9, dash=[10, 8])
    pause_icon(g, 398, 880, .8)
    focus_line(g, b, 1, TEAL, 8)
    g.arrow(380, 862, 434, 742, GOLD, 6, 18, a=.85)
    g.qmark(470, 690, 60, GOLD, a=.65 + .35 * pulse)
    g.text(398, 956, 'BREAK', 20, GOLD, which='body')
    desk(g, 120, 600, 1120)
    tomato(g, 360, 1052, .66, turn=I.t * .4)
    mascots.draw(g, 'volt', 800, 1165, 190, I.t, 'think')
    badge(g, I, 'MIXED', now=True)


def s1(g, u, I):          # WWII radar scope with a sweeping beam; blips flare and fade; one MISSED; operator in headphones
    sticker(g, 200, 690, out_back(clamp(u * 4)), 'WWII', w=150)
    cx, cy, R = 610, 880, 230
    g.glow(cx, cy, 300, RADAR, .12)
    g.circle(cx, cy, R + 16); g.fill('#2B3A40')
    g.circle(cx, cy, R); g.fill('#05231C')
    for rr in (R * .33, R * .66, R * .97):
        g.circle(cx, cy, rr); g.stroke(RADAR, 3, .25)
    g.ctx.move_to(cx - R, cy); g.ctx.line_to(cx + R, cy); g.stroke(RADAR, 2, .2)
    g.ctx.move_to(cx, cy - R); g.ctx.line_to(cx, cy + R); g.stroke(RADAR, 2, .2)
    sw = I.t * 2.0
    for k in range(14):
        a0 = sw - k * .05
        g.ctx.move_to(cx, cy); g.ctx.arc(cx, cy, R - 4, a0 - .05, a0); g.ctx.close_path()
        g.fill(RADAR, .32 * (1 - k / 14))
    g.ctx.move_to(cx, cy); g.ctx.line_to(cx + math.cos(sw) * (R - 4), cy + math.sin(sw) * (R - 4)); g.stroke(RADAR, 4, .9)
    blips = ((.55, -2.3), (.8, -.6), (.4, .9), (.7, 2.2), (.85, 3.6))
    for k, (rf, ang) in enumerate(blips):
        d = (sw - ang) % math.tau
        br = math.exp(-d * .9)
        bx, by = cx + math.cos(ang) * R * rf, cy + math.sin(ang) * R * rf
        g.circle(bx, by, 9 + 6 * br); g.fill(RADAR, .15 + .85 * br)
    q = I.at('missed', .5)
    if q > 0:
        bx, by = cx + math.cos(.9) * R * .4, cy + math.sin(.9) * R * .4
        with sat(g, bx, by, out_back(q)):
            g.circle(0, 0, 36); g.stroke(CORAL, 6, dash=[10, 7])
        chip(g, bx + 40, by + 90, q, 'MISSED', CORAL, INK, 150, 50, 24)
    bust(g, 230, 1110, 1.05, WARM[0], phones=True)
    badge(g, I, 'STRONG', stem='radar')


def s2(g, u, I):          # the clock test: a pointer ticking once a second, now and then a double jump flashes gold; a press button
    sticker(g, 200, 690, out_back(clamp(u * 4)), '1948')
    cx, cy, R = 600, 870, 225
    step = int(I.t * 1.3)
    doubles = sum(1 for k in range(step + 1) if k % 5 == 3)
    pos = step + doubles
    flash = 1.0 if step % 5 == 3 else 0.0
    flash *= 1 - (I.t * 1.3 - step)
    g.glow(cx, cy, 300, GOLD, .25 * flash)
    g.shadow(cx, cy + R + 30, R * .9, 22, .35)
    g.circle(cx, cy, R + 18); g.fill('#2B3A40')
    g.circle(cx, cy, R); g.fill(PAPER)
    for k in range(100):
        ang = k / 100 * math.tau - math.pi / 2
        L = 26 if k % 10 == 0 else 12
        g.ctx.move_to(cx + math.cos(ang) * (R - 10), cy + math.sin(ang) * (R - 10))
        g.ctx.line_to(cx + math.cos(ang) * (R - 10 - L), cy + math.sin(ang) * (R - 10 - L))
        g.stroke(SCRIPT, 4 if k % 10 == 0 else 2)
    ang = pos / 100 * math.tau - math.pi / 2
    g.ctx.move_to(cx - math.cos(ang) * 30, cy - math.sin(ang) * 30)
    g.ctx.line_to(cx + math.cos(ang) * (R - 40), cy + math.sin(ang) * (R - 40)); g.stroke(INK, 12)
    g.circle(cx, cy, 16); g.fill(INK)
    if flash > 0:
        g.circle(cx, cy, R + 4); g.stroke(GOLD, 10, flash)
        g.text(cx, cy + 110, 'DOUBLE JUMP!', 26, CORAL, which='body', a=flash)
    # press button
    press = flash
    bx, by = 220, 1040
    g.rrect(bx - 95, by - 10, 190, 60, 18); g.fill('#2B3A40')
    g.ellipse(bx, by + 4 - 14 * (1 - press), 70, 26); g.fill(shade(CORAL, -.3))
    g.ellipse(bx, by - 8 - 14 * (1 - press), 70, 26); g.fill(CORAL)
    g.text(bx, by + 100, 'PRESS!', 24, '#FFFFFF', which='body', a=.85)
    chip(g, 230, 870, I.at('rare', .5), 'RARE SIGNALS', PANEL, '#FFFFFF', 250, 56, 24)
    badge(g, I, 'STRONG', stem='clock')


def s3(g, u, I):          # SIGNALS CAUGHT over two hours: a drop over the first 30 minutes, then a gentler slide
    g.card(110, 640, 770, 480, DEEP, 30, border=EDGE)
    g.text(140, 700, 'SIGNALS CAUGHT', 24, '#FFFFFF', which='body', a=.75, align='l')
    g.text(850, 700, 'SHAPE ONLY', 18, '#FFFFFF', which='body', a=.5, align='r')
    base, top, x0, x1 = 1030, 740, 170, 840
    g.rrect(x0, top - 10, (x1 - x0) * .25, base - top + 10, 10); g.fill(GOLD, .12 + .1 * I.at('half', .6))
    g.ctx.move_to(150, base); g.ctx.line_to(860, base); g.stroke('#FFFFFF', 3, .6)
    for m, lab in ((0, '0'), (30, '30'), (60, '60'), (120, '120 MIN')):
        g.text(x0 + (x1 - x0) * m / 120, base + 36, lab, 20, '#FFFFFF', which='body', a=.75)
    pts = []
    for k in range(61):
        m = k * 2
        v = .92 - .24 * min(m, 30) / 30 - .1 * max(0, m - 30) / 90
        pts.append((x0 + (x1 - x0) * m / 120, base - (base - top) * v / .95))
    focus_line(g, pts, ease(prog(u, 0, .75)), TEAL, 9)
    chip(g, 330, 1160, I.at('half', .5), 'FIRST 30 MIN', GOLD, INK, 260, 56, 24)
    chip(g, 650, 1160, I.at('catching', .5), 'CAUGHT FEWER', CORAL, INK, 270, 56, 24)
    badge(g, I, 'STRONG', stem='within')


def eye(g, x, y, s, lid):
    """A simple eye; lid 0 open .. 1 half-closed."""
    with sat(g, x, y, s):
        g.ellipse(0, 0, 46, 30); g.fill('#FFFFFF')
        g.circle(0, 2, 16); g.fill(INK)
        g.circle(5, -3, 5); g.fill('#FFFFFF')
        if lid > 0:
            g.ctx.save(); g.ellipse(0, 0, 46, 30); g.ctx.clip()
            g.rrect(-50, -34, 100, 34 * lid * 1.1, 4); g.fill(shade(TEAL, -.35))
            g.ctx.restore()
        g.ellipse(0, 0, 46, 30); g.stroke(INK, 4)


def s4(g, u, I):          # ATTENTION orb rolling slowly down a long slope; its eye droops; WELL-KNOWN EFFECT chip
    pts = [(140 + k * 14, 720 + 330 * (1 - math.cos(k / 50 * math.pi)) / 2) for k in range(51)]
    poly = pts + [(840, 1110), (140, 1110)]
    g.poly(poly); g.paint(g.vgrad(720, 1110, [(0, PANEL), (1, DEEP)]))
    g.smooth(pts); g.stroke(TEAL, 6, .8)
    g.text(160, 690, 'ATTENTION', 24, '#FFFFFF', which='body', a=.75, align='l')
    m = ease(prog(u, 0, .9)) * .85 + .04
    k = m * 50
    i0 = int(k); f = k - i0
    xA, yA = pts[i0]; xB, yB = pts[min(i0 + 1, 50)]
    bx, by = lerp(xA, xB, f), lerp(yA, yB, f)
    g.glow(bx, by - 56, 120, TEAL, .35 * (1 - m))
    g.circle(bx, by - 56, 54); g.fill(lerp_col(TEAL, FIG, m))
    eye(g, bx, by - 58, 1, m * .9)
    for j in range(3):
        g.circle(bx - 60 - j * 34, by - 30 - j * 22 * (1 - m), 6 - j); g.fill(TEAL, .4 - j * .1)
    chip(g, 630, 760, I.at('scientists', .5), 'WELL-KNOWN EFFECT', PANEL, '#FFFFFF', 330, 56, 24)
    badge(g, I, 'STRONG', stem='call')


def lerp_col(c0, c1, f):
    a = [int(c0[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
    return '#%02X%02X%02X' % tuple(int(lerp(x, y, clamp(f))) for x, y in zip(a, b))


def monitor(g, x, y, s, t):
    """Monitor showing the same dull shape again and again."""
    with sat(g, x, y, s):
        g.rrect(-20, 120, 40, 60, 6); g.fill(GREY)
        g.rrect(-90, 172, 180, 18, 8); g.fill(GREY)
        g.rrect(-190, -130, 380, 260, 22); g.fill('#1B2B30')
        g.rrect(-172, -112, 344, 224, 12); g.fill('#123A40')
        on = (t * 1.6) % 1 < .5
        g.rrect(-60, -16, 120, 32, 8); g.fill(FIG, .9 if on else .25)


def s5(g, u, I):          # 2011 sticker, 84 dots, a monitor repeating one dull shape, 50 MIN stopwatch
    sticker(g, 200, 690, out_back(clamp(u * 4)), '2011')
    p = ease(prog(u, .05, .55))
    for j in range(84):
        r, c = divmod(j, 12)
        a = clamp(p * 1.7 - j / 84)
        if a > 0:
            g.circle(140 + c * 29, 790 + r * 34, 11 * a); g.fill(WARM[(j * 7) % 5], .95)
    chip(g, 300, 1080, I.at('eighty', .5), '84 PEOPLE', PANEL, '#FFFFFF', 230, 56, 25)
    monitor(g, 680, 810, .85, I.t)
    stopwatch(g, 620, 1080, 70, ease(I.at('fifty', 1.2)) * 50 / 60)
    chip(g, 790, 1080, I.at('fifty', .5), '50 MIN', GOLD, INK, 150, 50, 24)
    badge(g, I, 'EARLY', stem='eighty')


def perf_chart(g, u, I, steady):
    g.card(110, 640, 770, 480, DEEP, 30, border=EDGE)
    g.text(140, 700, 'PERFORMANCE', 24, '#FFFFFF', which='body', a=.75, align='l')
    g.text(850, 700, 'SHAPE ONLY', 18, '#FFFFFF', which='body', a=.5, align='r')
    base, top, x0, x1 = 1030, 740, 170, 840
    g.ctx.move_to(150, base); g.ctx.line_to(860, base); g.stroke('#FFFFFF', 3, .6)
    for m, lab in ((0, '0'), (25, '25'), (50, '50 MIN')):
        g.text(x0 + (x1 - x0) * m / 50, base + 36, lab, 20, '#FFFFFF', which='body', a=.75)
    p = 1.0 if steady else ease(prog(u, 0, .8))
    for k, (drop, col) in enumerate(((.46, CORAL), (.40, FIG), (.52, GREY))):
        pts = [(x0 + (x1 - x0) * j / 40, base - (base - top) * (.86 - drop * (j / 40) ** 1.2 + .01 * math.sin(j + k))) for j in range(41)]
        focus_line(g, pts, p, col, 7, .9 if not steady else .55)
    if steady:
        q = ease(prog(u, 0, .75))
        pts = [(x0 + (x1 - x0) * j / 40, base - (base - top) * (.88 + .012 * math.sin(j * .8))) for j in range(41)]
        for mm in (17, 34):
            xx = x0 + (x1 - x0) * mm / 50
            a = I.at('twice', .5) if mm == 17 else I.at('quick', .5)
            if a > 0:
                g.ctx.move_to(xx, top - 20); g.ctx.line_to(xx, base); g.stroke(GOLD, 4, .8 * a, dash=[10, 8])
                pause_icon(g, xx, base - 40, .8 * out_back(a))
        focus_line(g, pts, q, TEAL, 9)


def s6(g, u, I):          # three groups' performance lines slide downward
    perf_chart(g, u, I, False)
    chip(g, CX, 1165, I.at('most', .5), 'MOST GROUPS SLIPPED', CORAL, INK, 380, 56, 24)
    badge(g, I, 'EARLY', stem='most')


def s7(g, u, I):          # the paused group's teal line stays high; two gold pause markers; HELD STEADY stamp
    perf_chart(g, u, I, True)
    chip(g, 300, 1165, I.at('paused', .5), '2 BRIEF PAUSES', GOLD, INK, 280, 56, 24)
    stamp(g, 670, 1160, I.at('held', .5), 'HELD STEADY', TEAL, 300, 30, rot=-.06)
    badge(g, I, 'EARLY', stem='group')


def s8(g, u, I):          # 2022 sticker; 22 study cards; stopwatch with an under-10-minute wedge
    sticker(g, 200, 690, out_back(clamp(u * 4)), '2022')
    p = ease(prog(u, 0, .6))
    for j in range(22):
        r, c = divmod(j, 6)
        q = clamp(p * 1.8 - j * .03)
        study_card(g, 140 + c * 62, 800 + r * 80, .5 * out_back(q), PAPER, (TEAL, GOLD, CORAL)[j % 3])
    q = I.at('short', .9)
    stopwatch(g, 690, 880, 150, ease(q) * 10 / 60)
    chip(g, 690, 1080, I.at('breaks', .5), 'UNDER 10 MIN', GOLD, INK, 250, 56, 25)
    chip(g, 300, 1160, I.at('twenty', .5), '2,335 PEOPLE', PANEL, '#FFFFFF', 250, 56, 25)
    badge(g, I, 'MIXED', stem='review')


def s9(g, u, I):          # ENERGY meter nudges up, FATIGUE meter nudges down; SMALL and SELF-REPORTED chips
    for k, (lab, v0, v1, col, stem) in enumerate((('ENERGY', .48, .58, TEAL, 'energized'), ('FATIGUE', .56, .46, CORAL, 'tired'))):
        x = 330 + k * 330
        q = I.at(stem, .9)
        g.card(x - 140, 650, 280, 450, DEEP, 28, border=EDGE)
        meter(g, x, 1040, 340, lerp(v0, v1, ease(q)), lab, col, w=100)
        with sat(g, x, 1040, 1):
            hh = (340 - 16) * v0
            g.ctx.move_to(-70, -8 - hh); g.ctx.line_to(70, -8 - hh); g.stroke('#FFFFFF', 4, .5, dash=[10, 8])
        if q > 0:
            if v1 > v0:
                g.arrow(x + 95, 900, x + 95, 830, TEAL, 8, 22, a=q)
            else:
                g.arrow(x + 95, 830, x + 95, 900, CORAL, 8, 22, a=q)
    chip(g, 330, 1165, I.at('bit', .5), 'A SMALL BOOST', GOLD, INK, 270, 56, 24)
    chip(g, 660, 1165, I.at('less', .5), 'SELF-REPORTED', PANEL, '#FFFFFF', 270, 56, 24)
    badge(g, I, 'MIXED', stem='felt')


def s10(g, u, I):         # OVERALL performance bar with a whisker crossing zero (NOT CLEAR); SHORTER vs LONGER breaks
    g.card(110, 640, 770, 480, DEEP, 30, border=EDGE)
    g.text(140, 700, 'PERFORMANCE BOOST', 24, '#FFFFFF', which='body', a=.75, align='l')
    g.text(850, 700, 'SHAPE ONLY', 18, '#FFFFFF', which='body', a=.5, align='r')
    base, H = 1000, 300
    g.ctx.move_to(150, base); g.ctx.line_to(860, base); g.stroke('#FFFFFF', 3, .6)
    g.ctx.move_to(470, 740); g.ctx.line_to(470, 1060); g.stroke('#FFFFFF', 2, .25, dash=[8, 8])
    p = ease(prog(u, 0, .45))
    x = 290
    hh = H * .16 / .6 * max(p, .03)
    g.rrect(x - 60, base - hh, 120, hh, 10); g.fill(FIG)
    if p > .5:
        a = clamp((p - .5) * 2)
        y0, y1 = base - H * .37 / .6, base + H * .04 / .6
        g.ctx.move_to(x, y0); g.ctx.line_to(x, y1); g.stroke('#FFFFFF', 5, a)
        g.ctx.move_to(x - 20, y0); g.ctx.line_to(x + 20, y0); g.stroke('#FFFFFF', 5, a)
        g.ctx.move_to(x - 20, y1); g.ctx.line_to(x + 20, y1); g.stroke('#FFFFFF', 5, a)
    g.text(x, base + 40, 'OVERALL', 22, '#FFFFFF', which='body', a=.85)
    q = I.at('longer', .8)
    for k, (lab, v, col) in enumerate((('SHORTER', .1, FIG), ('LONGER', .42, TEAL))):
        xx = 590 + k * 160
        h2 = H * v / .6 * max(ease(q), .03)
        g.rrect(xx - 55, base - h2, 110, h2, 12); g.fill(col)
        g.text(xx, base + 40, lab, 22, '#FFFFFF', which='body', a=.85)
    if q > 0:
        g.arrow(560, base - 60, 780, base - H * .42 / .6 - 40, GOLD, 6, 20, a=q)
    stamp(g, 290, 1150, I.at('clearly', .5), 'NOT CLEAR', CORAL, 260, 30, rot=-.06)
    chip(g, 670, 1155, I.at('breaks', .5), 'BREAK LENGTH', PANEL, '#FFFFFF', 260, 56, 24)
    badge(g, I, 'MIXED', stem='performance')


def clipcard(g, x, y, year, good, q, mark):
    with sat(g, x, y, lerp(.85, 1, ease_out(q)), alpha=clamp(q * 2)):
        g.shadow(0, 170, 150, 16, .35)
        g.rrect(-160, -150, 320, 310, 20); g.fill('#B98A5C')
        g.rrect(-142, -128, 284, 272, 12); g.fill(PAPER)
        g.rrect(-46, -164, 92, 36, 12); g.fill(GREY)
        g.text(0, -78, year + ' STUDY', 24, SCRIPT)
        g.text(0, -20, 'LESS TIRED' if good else 'TIRED FASTER', 26, TEAL if good else shade(CORAL, -.25))
        if mark > 0:
            (g.check if good else g.cross)(0, 50, .9 * out_back(mark), TEAL if good else CORAL)
        g.text(0, 126, 'SAME WORK DONE', 20, SCRIPT, which='body')


def s11(g, u, I):         # tomato timer labelled POMODORO; 2023 study (less tired) vs 2025 study (tired faster)
    tomato(g, CX, 740, .8 * out_back(clamp(u * 4)), turn=I.t * .5)
    chip(g, CX, 850, I.at('pomodoro', .5), 'POMODORO', TOMATO, '#FFFFFF', 210, 50, 24)
    m = I.at('studies', .6)
    clipcard(g, 290, 1020, '2023', True, I.at('two', .5), m)
    clipcard(g, 690, 1020, '2025', False, I.at('student', .5), m)
    badge(g, I, 'EARLY', stem='famous')


def s12(g, u, I):         # Volt fully recharged beside REFRESH (check) and FOCUS GUARANTEE (cross) cards
    mascots.draw(g, 'volt', 270, 1150, 250, I.t, 'wow')
    for k, (lab, good, stem) in enumerate((('REFRESH', True, 'refresh'), ('FOCUS GUARANTEE', False, 'guarantee'))):
        y = 700 + k * 230
        q = I.at('but', .5) if k else ease_out(clamp(u * 4))
        with sat(g, 670, y + 90, lerp(.85, 1, ease_out(q)), alpha=clamp(q * 2)):
            g.card(-200, -90, 400, 180, DEEP, 28, border=TEAL if good else CORAL)
            g.text(-170, 12, lab, 26 if good else 24, '#FFFFFF', align='l')
            m = I.at('refresh', .5) if good else I.at('focus', .6)
            if m > 0:
                (g.check if good else g.cross)(140, 0, .8 * out_back(m), TEAL if good else CORAL)
    chip(g, 670, 1160, I.at('may', .5), 'MAY HELP', GOLD, INK, 200, 56, 26)
    badge(g, I, 'MIXED', stem='breaks')


def battery_low(g, x, y, s, t):
    with sat(g, x, y, s):
        g.rrect(-50, -110, 100, 200, 20); g.fill(INK)
        g.rrect(-50, -110, 100, 200, 20); g.stroke(CORAL, 6)
        g.rrect(-22, -128, 44, 18, 6); g.fill(CORAL)
        g.rrect(-36, 50, 72, 26, 8); g.fill(CORAL, .6 + .4 * math.sin(t * 6))
    g.smoke(x, y - 150 * s, t, .8 * s, '#BBBBBB', .45, n=5, seed=3)


def s13(g, u, I):         # question: PLANNED (a day strip with gold break blocks) vs WHEN FRIED (a smoking low battery)
    g.rrect(CX - 170, 532, 340, 50, 25); g.fill(INK, .8)
    g.text(CX, 567, 'Not medical advice', 30, '#FFFFFF', which='body', a=.9)
    q1 = ease_out(clamp(u * 4))
    q2 = ease_out(prog(u, .12, .4))
    with sat(g, 285, 820, lerp(.85, 1, q1), alpha=q1):
        g.card(-170, -190, 340, 360, DEEP, 28, border=TEAL)
        for k in range(6):
            y = -140 + k * 42
            gold = k in (2, 5)
            g.rrect(-120, y, 240, 32, 10); g.fill(GOLD if gold else PANEL)
            if gold:
                pause_icon(g, 0, y + 16, .45, '#FFFFFF')
        g.text(0, 150, 'PLANNED', 28, TEAL, which='body')
    with sat(g, 695, 820, lerp(.85, 1, q2), alpha=q2):
        g.card(-170, -190, 340, 360, DEEP, 28, border=CORAL)
        g.text(0, 150, 'WHEN FRIED', 28, CORAL, which='body')
    if q2 > .3:
        battery_low(g, 695, 830, .9 * q2, I.t)
    mascots.draw(g, 'volt', CX, 1175, 170, I.t, 'think')
    g.qmark(CX + 130, 1050, 60, GOLD, a=.5 + .5 * math.sin(I.t * 4))


SHOTS = {i: f for i, f in enumerate((s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13))}
