"""Upgrade Daily #13: Do you really need 10,000 steps a day? Visual zone y 560-1180, centre x 490, art inside x 100-900."""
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
CREAM = '#F3E6C8'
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


def footprint(g, x, y, s, rot=0.0, col=TEAL, a=1.0):
    """One shoe print (sole + heel), pointing up at rot 0."""
    with sat(g, x, y, s, rot=rot, alpha=a):
        g.ellipse(0, -14, 15, 24); g.fill(col)
        g.ellipse(0, 22, 11, 13); g.fill(col)


def trail(g, pts, p, s=1.0, col=TEAL):
    """Alternating footprints along a list of (x, y); p reveals them in order."""
    n = len(pts)
    for k, (x, y) in enumerate(pts):
        q = clamp(p * n - k)
        if q <= 0:
            continue
        nx, ny = pts[min(k + 1, n - 1)]
        px, py = pts[max(k - 1, 0)]
        ang = math.atan2(nx - px, -(ny - py))
        side = -1 if k % 2 else 1
        ox, oy = math.cos(ang) * 16 * side, math.sin(ang) * 16 * side
        footprint(g, x + ox, y + oy, s * lerp(.6, 1, out_back(q)), ang, col, clamp(q * 2) * .9)


def counter_dev(g, x, y, s, text, col=GOLD, t=0.0, label='STEPS', glow=True):
    """A rounded step-counter device with a screen; (x, y) = centre."""
    with sat(g, x, y, s):
        if glow:
            g.glow(0, 0, 230, col, .3)
        g.rrect(-36, -176, 72, 50, 14); g.fill('#5E6B70')                     # belt clip
        g.rrect(-190, -140, 380, 280, 70); g.fill('#1A2A2E')
        g.rrect(-190, -140, 380, 280, 70); g.stroke(TEAL, 8)
        g.rrect(-150, -96, 300, 150, 26); g.fill('#071F22')
        g.rrect(-150, -96, 300, 150, 26); g.fill(col, .08)
        g.text(0, 10, text, 92, col)
        g.text(0, 102, label, 26, '#FFFFFF', which='body', a=.8)
        footprint(g, -118, 92, .55, -.3, TEAL, .9)
        footprint(g, 118, 92, .55, .3, TEAL, .9)


def sneaker(g, x, y, s):
    with sat(g, x, y, s):
        g.ctx.move_to(-90, 20); g.ctx.line_to(-90, -40); g.ctx.curve_to(-40, -50, -10, -10, 40, -6)
        g.ctx.curve_to(90, 0, 100, 20, 96, 30); g.ctx.line_to(-90, 30); g.ctx.close_path()
        g.fill(TEAL)
        g.rrect(-96, 22, 196, 18, 9); g.fill('#FFFFFF')
        for k in range(3):
            g.ctx.move_to(-50 + k * 22, -30 + k * 6); g.ctx.line_to(-34 + k * 22, -18 + k * 6)
        g.stroke(INK, 5)


def volt_walk(g, x, y, size, t, pose='idle'):
    s = size / 300
    mascots.draw(g, 'volt', x, y, size, t, pose)
    sneaker(g, x - 46 * s, y + 166 * s, .5 * s / .83)
    sneaker(g, x + 50 * s, y + 166 * s, .5 * s / .83)


def bust(g, x, y, s, col=FIG, a=1.0):
    """A faceless head-and-shoulders figure, (x, y) = base centre, ~200 px tall at s=1."""
    with sat(g, x, y, s, alpha=a):
        g.ctx.move_to(-80, 0); g.ctx.curve_to(-80, -80, -50, -100, 0, -100)
        g.ctx.curve_to(50, -100, 80, -80, 80, 0); g.ctx.close_path(); g.fill(shade(col, -.12))
        g.circle(0, -145, 48); g.fill(col)


def study_card(g, x, y, s, col=PAPER, top=TEAL):
    with sat(g, x, y, s):
        g.rrect(-45, -58, 90, 116, 12); g.fill(col, .95)
        g.rrect(-30, -40, 60, 9, 4); g.fill(top)
        for k in range(3):
            g.rrect(-30, -18 + k * 16, 60 - k * 12, 7, 3); g.fill(FIG)
        footprint(g, -10, 38, .42, -.2, GREY)
        footprint(g, 12, 30, .42, .2, GREY)


def heart(g, x, y, r, col=CORAL, a=1.0):
    g.ctx.move_to(x, y + r * .9)
    g.ctx.curve_to(x - r * 1.4, y - r * .1, x - r * .7, y - r * 1.2, x, y - r * .45)
    g.ctx.curve_to(x + r * .7, y - r * 1.2, x + r * 1.4, y - r * .1, x, y + r * .9)
    g.fill(col, a)


def axes(g, x0, x1, yb, top, ticks, label):
    g.ctx.move_to(x0, top); g.ctx.line_to(x0, yb); g.ctx.line_to(x1, yb); g.stroke('#FFFFFF', 4, .7)
    for fx, lab in ticks:
        x = lerp(x0, x1, fx)
        g.ctx.move_to(x, yb); g.ctx.line_to(x, yb + 12); g.stroke('#FFFFFF', 3, .6)
        g.text(x, yb + 46, lab, 24, '#FFFFFF', which='body', a=.8)
    with sat(g, x0 - 26, (top + yb) / 2, 1, rot=-math.pi / 2):
        g.text(0, 0, label, 22, '#FFFFFF', which='body', a=.75)


def sat_curve(k, f):
    """Saturating 0..1 curve; k sets how fast it levels off."""
    return (1 - math.exp(-k * f)) / (1 - math.exp(-k))


def draw_curve(g, x0, x1, yb, top, k, p, col, w=10, rising=True, a=1.0):
    pts = []
    n = max(int(60 * p), 2)
    for j in range(n + 1):
        f = p * j / n
        v = sat_curve(k, f)
        y = lerp(yb, top, v) if rising else lerp(top, yb - 20, v)
        pts.append((lerp(x0, x1, f), y))
    g.smooth(pts); g.stroke(col, w, a)
    return pts[-1]


def curve_y(x0, x1, yb, top, k, f, rising=True):
    v = sat_curve(k, f)
    return lerp(yb, top, v) if rising else lerp(top, yb - 20, v)


# ---------------------------------------------------------------- shots
def s0(g, u, I):          # poster: a big step counter reading 10,000, footprints climbing toward it, Volt striding
    trail(g, [(130 + k * 66, 1150 - k * 4) for k in range(8)], 1.0, .9)
    counter_dev(g, 320, 850, 1.08, '10,000', GOLD, I.t)
    g.qmark(575, 760, 110, GOLD, a=.75 + .25 * math.sin(I.t * 4))
    with sat(g, 320, 1060, 1, rot=-.05):
        g.pill(0, 0, 280, 60, CORAL, 'MARKETING?', INK, 30)
    volt_walk(g, 750, 930, 300, I.t, 'idle')
    badge(g, I, 'MIXED', stem='marketing')


def s1(g, u, I):          # a 1965 retro pedometer with a dial, labelled 10,000 STEPS METER
    p = ease_out(prog(u, 0, .4))
    with sat(g, 360, 880, lerp(.85, 1, p)):
        g.glow(0, 0, 230, GOLD, .25)
        g.rrect(-30, -205, 60, 50, 12); g.fill('#8FA3A8')
        g.ellipse(0, 0, 190, 170); g.fill(CREAM)
        g.ellipse(0, 0, 190, 170); g.stroke('#B89A62', 10)
        g.circle(0, -10, 120); g.fill('#FFFDF6')
        g.circle(0, -10, 120); g.stroke('#3A2A1A', 6)
        for k in range(10):
            ang = -math.pi + k / 9 * math.pi
            g.ctx.move_to(math.cos(ang) * 92, -10 + math.sin(ang) * 92)
            g.ctx.line_to(math.cos(ang) * 110, -10 + math.sin(ang) * 110); g.stroke('#3A2A1A', 6)
        ang = -math.pi + clamp(u / 2.5) * math.pi
        g.ctx.move_to(0, -10); g.ctx.line_to(math.cos(ang) * 96, -10 + math.sin(ang) * 96); g.stroke(CORAL, 9)
        g.circle(0, -10, 12); g.fill('#3A2A1A')
        g.text(0, 66, '10,000', 36, '#3A2A1A')
    with sat(g, 730, 760, out_back(max(ease_out(prog(u, .05, .5)), .002)), rot=.08):
        g.rrect(-110, -60, 220, 120, 20); g.fill(GOLD)
        g.text(0, 22, '1965', 64, INK)
    with sat(g, 730, 960, out_back(I.at('japanese', .5))):
        g.pill(0, 0, 190, 54, PANEL, 'JAPAN', '#FFFFFF', 26)
    with sat(g, CX, 1120, out_back(I.at('pedometer', .5))):
        g.pill(0, 0, 430, 62, GOLD, '"10,000 STEPS METER"', INK, 28)
    badge(g, I, 'MIXED', stem='likely')


def s2(g, u, I):          # a grid of faceless women busts fills in: 16,741 WOMEN, AVG AGE 72
    p = max(ease(prog(u, 0, .8)), .001)
    for j in range(18):
        q = clamp(p * 2.2 - j * .06)
        r, c = divmod(j, 6)
        x = 170 + c * 128 + (r % 2) * 20
        bust(g, x, 790 + r * 125, .55 * out_back(q), WARM[j % 5])
    with sat(g, 320, 1130, out_back(I.at('sixteen', .5))):
        g.pill(0, 0, 300, 62, GOLD, '16,741 WOMEN', INK, 28)
    with sat(g, 690, 1130, out_back(I.at('older', .5))):
        g.pill(0, 0, 260, 62, PANEL, 'AVG AGE 72', '#FFFFFF', 28)
    badge(g, I, 'MIXED', stem='tracked')


def s3(g, u, I):          # death-rate bars: ~2,700 steps tall coral, ~4,400 steps 41% shorter
    base, H = 1080, 330
    p = ease(prog(u, 0, .5))
    for j, (lab, col, frac) in enumerate((('~2,700 STEPS', CORAL, 1.0), ('~4,400 STEPS', TEAL, .59))):
        x = 300 + j * 380
        hh = H * frac * max(p, .02)
        g.rrect(x - 90, base - hh, 180, hh, 24); g.fill(col)
        g.text(x, base + 50, lab, 28, '#FFFFFF', which='body')
    g.ctx.move_to(150, base); g.ctx.line_to(830, base); g.stroke('#FFFFFF', 4, .6)
    g.text(CX, 680, 'DEATH RATE', 26, '#FFFFFF', which='body', a=.8)
    q = I.at('forty-one', .5)
    if q > 0:
        g.arrow(470, base - H + 40, 560, base - H * .59 - 30, GOLD, 8, 26, a=q)
    with sat(g, 680, base - H * .59 - 70, out_back(q)):
        g.pill(0, 0, 160, 62, GOLD, '-41%', INK, 32)
    badge(g, I, 'MIXED', stem='death')


def s4(g, u, I):          # benefit curve rises then levels off at ~7,500
    x0, x1, yb, top, k = 180, 860, 1060, 700, 4.2
    axes(g, x0, x1, yb, top, [(0, '0'), (.25, '2.5k'), (.5, '5k'), (.75, '7.5k'), (1, '10k')], 'BENEFIT')
    p = clamp(.15 + ease(prog(u, 0, .7)) * .85)
    ex, ey = draw_curve(g, x0, x1, yb, top, k, p, TEAL, 12)
    g.glow(ex, ey, 30, TEAL, .8)
    q = I.at('levelled', .6)
    xm = lerp(x0, x1, .75)
    if q > 0:
        g.ctx.move_to(xm, yb); g.ctx.line_to(xm, lerp(yb, top - 20, q)); g.stroke(GOLD, 6, .9, dash=[14, 10])
    with sat(g, xm, top - 50, out_back(I.at('seventy-five', .5))):
        g.pill(0, 0, 200, 56, GOLD, '~7,500', INK, 28)
    with sat(g, 360, 760, out_back(q)):
        g.pill(0, 0, 230, 52, PANEL, 'LEVELS OFF', '#FFFFFF', 24)
    badge(g, I, 'MIXED', stem='grew')


def s5(g, u, I):          # fifteen cohort cards: 15 COHORTS, ~47,000 ADULTS
    p = max(ease(prog(u, 0, .7)), .001)
    for j in range(15):
        q = clamp(p * 1.7 - j * .04)
        r, c = divmod(j, 5)
        study_card(g, 230 + c * 130, 720 + r * 135, out_back(q), PAPER, (TEAL, GOLD, CORAL)[j % 3])
    with sat(g, 320, 1135, out_back(I.at('pooled', .5))):
        g.pill(0, 0, 270, 60, GOLD, '15 COHORTS', INK, 28)
    with sat(g, 680, 1135, out_back(I.at('adults', .5))):
        g.pill(0, 0, 290, 60, PANEL, '~47,000 ADULTS', '#FFFFFF', 26)
    badge(g, I, 'STRONG', stem='analysis')


def risk_chart(g, u, I, focus):
    """Two falling risk curves: 60+ (gold) levels off by ~7k, under 60 (teal) by ~9k."""
    x0, x1, yb, top = 180, 860, 1060, 700
    axes(g, x0, x1, yb, top, [(0, '0'), (1 / 3, '4k'), (2 / 3, '8k'), (1, '12k')], 'RISK')
    lo, hi, col, lab = ((6, 8, GOLD, 'OVER 60') if focus == 'old' else (8, 10, TEAL, 'UNDER 60'))
    bx0, bx1 = lerp(x0, x1, lo / 12), lerp(x0, x1, hi / 12)
    q = ease(prog(u, 0, .5))
    g.rrect(bx0, top - 10, bx1 - bx0, (yb - top + 10) * max(q, .01), 10); g.fill(col, .18)
    p = clamp(.2 + ease(prog(u, 0, .6)) * .8)
    for kk, c, foc in ((5.2, GOLD, 'old'), (3.6, TEAL, 'young')):
        on = foc == focus
        draw_curve(g, x0, x1, yb, top, kk, p, c, 12 if on else 7, rising=False, a=1 if on else .35)
    stem = 'six' if focus == 'old' else 'eight'
    with sat(g, (bx0 + bx1) / 2, top - 46, out_back(I.at(stem, .5))):
        g.pill(0, 0, 190, 56, col, '%d-%dk' % (lo, hi), INK, 28)
    g.pill(770, 880, 220, 50, PANEL, lab, '#FFFFFF', 24)
    return col


def s6(g, u, I):
    risk_chart(g, u, I, 'old')
    badge(g, I, 'STRONG', stem='risk')


def s7(g, u, I):
    risk_chart(g, u, I, 'young')
    badge(g, I, 'STRONG', stem='under')


def s8(g, u, I):          # a wall of 57 small study cards, then a big ~7,000 steps pill
    p = max(ease(prog(u, 0, .6)), .001)
    for j in range(57):
        q = clamp(p * 2 - j * .02)
        r, c = divmod(j, 10)
        study_card(g, 180 + c * 70, 680 + r * 66, .5 * out_back(q), PAPER, (TEAL, GOLD, CORAL)[j % 3])
    with sat(g, 330, 1115, out_back(I.at('fifty-seven', .5))):
        g.pill(0, 0, 250, 58, PANEL, '57 STUDIES', '#FFFFFF', 26)
    with sat(g, 670, 1115, out_back(I.at('gains', .5))):
        g.pill(0, 0, 300, 66, GOLD, 'MOST BY ~7,000', INK, 28)
    badge(g, I, 'STRONG', stem='review')


def s9(g, u, I):          # death risk vs 2,000 steps: 7,000 and 10,000 bars almost equal (-47%)
    base, H = 1060, 340
    p = ease(prog(u, 0, .5))
    for j, (lab, col, frac) in enumerate((('2,000', CORAL, 1.0), ('7,000', TEAL, .53), ('10,000', TEAL, .52))):
        x = 230 + j * 260
        hh = H * frac * max(p, .02)
        g.rrect(x - 80, base - hh, 160, hh, 22); g.fill(col)
        g.text(x, base + 48, lab, 28, '#FFFFFF', which='body')
    g.ctx.move_to(120, base); g.ctx.line_to(860, base); g.stroke('#FFFFFF', 4, .6)
    g.text(230, base - H - 24, 'DEATH RISK', 24, '#FFFFFF', which='body', a=.8)
    q = I.at('drop', .5)
    for j in (1, 2):
        with sat(g, 230 + j * 260, base - H * .53 - 44, out_back(q)):
            g.pill(0, 0, 130, 50, PANEL, '-47%', '#FFFFFF', 24)
    with sat(g, 620, base - H * .53 - 120, out_back(I.at('matched', .5))):
        g.pill(0, 0, 230, 58, GOLD, 'ALMOST =', INK, 28)
    badge(g, I, 'STRONG', stem='death')


def s10(g, u, I):         # a big glowing step total beats a dimmed pace gauge
    n = int(lerp(2000, 7000, ease(prog(u, 0, .8))))
    counter_dev(g, 320, 880, .85, '{:,}'.format(n), TEAL, I.t, 'TOTAL STEPS')
    with sat(g, 320, 1100, out_back(I.at('total', .5))):
        g.pill(0, 0, 220, 56, TEAL, 'MATTERS', INK, 26)
    gx, gy, r = 710, 930, 130
    a = lerp(1, .45, I.at('pace', .8))
    g.ctx.arc(gx, gy, r, math.pi, math.tau); g.stroke(EDGE, 26, a)
    g.ctx.arc(gx, gy, r, math.pi, math.pi * 1.6); g.stroke(GOLD, 26, a * .8)
    ang = math.pi + math.pi * (.5 + .25 * math.sin(I.t * 2.2))
    g.ctx.move_to(gx, gy); g.ctx.line_to(gx + math.cos(ang) * r * .85, gy + math.sin(ang) * r * .85); g.stroke('#FFFFFF', 8, a)
    g.circle(gx, gy, 14); g.fill('#FFFFFF', a)
    g.text(gx, gy + 60, 'PACE', 30, '#FFFFFF', which='body', a=a)
    with sat(g, gx, 1100, out_back(I.at('matter', .5))):
        g.pill(0, 0, 220, 56, GREY, 'LESS CLEAR', '#FFFFFF', 24)
    g.text(515, 900, '>', 80, GOLD)
    badge(g, I, 'MIXED', stem='seemed')


def s11(g, u, I):         # rising scatter (LINKS) and a walker <-> heart loop with a question mark (NOT PROOF)
    g.card(120, 670, 400, 400, DEEP, 30, border=EDGE)
    g.ctx.move_to(160, 1030); g.ctx.line_to(160, 700); g.stroke('#FFFFFF', 3, .6)
    g.ctx.move_to(160, 1030); g.ctx.line_to(490, 1030); g.stroke('#FFFFFF', 3, .6)
    p = ease(prog(u, 0, .6))
    for k in range(18):
        fx = (k * 37 % 18) / 18
        fy = fx * .75 + .12 * math.sin(k * 2.3)
        if p * 18 > k:
            g.circle(185 + fx * 280, 1000 - fy * 260, 11); g.fill(TEAL, .9)
    g.text(320, 1065, 'STEPS', 22, '#FFFFFF', which='body', a=.75)
    with sat(g, 320, 1130, out_back(I.at('links', .5))):
        g.pill(0, 0, 170, 56, TEAL, 'LINKS', INK, 28)
    # walker and heart with arrows both ways
    q = I.at('follow', .6)
    bust(g, 640, 960, .85, WARM[0])
    heart(g, 820, 860, 56)
    if q > 0:
        g.arrow(700, 800, 770, 800, GOLD, 7, 22, a=q)
        g.arrow(770, 920, 700, 920, GOLD, 7, 22, a=q)
    g.qmark(735, 1030, 60, GOLD, a=.6 + .4 * math.sin(I.t * 4))
    with sat(g, 720, 1130, out_back(I.at('proof', .5)), rot=-.06):
        g.rrect(-140, -34, 280, 68, 12); g.stroke(CORAL, 6)
        g.text(0, 12, 'NOT PROOF', 32, CORAL)
    badge(g, I, 'MIXED', stem='studies')


def s12(g, u, I):         # footprints climb a step from 2,000 to 4,000: REAL GAINS
    g.rrect(140, 1000, 330, 70, 12); g.fill(PANEL)
    g.text(305, 1050, '2,000', 40, '#FFFFFF')
    h = lerp(.2, 1, ease(prog(u, 0, .5)))
    g.rrect(500, 1000 - 180 * h, 360, 70 + 180 * h, 12); g.fill(TEAL, .9)
    g.text(760, 1080 - 180 * h, '4,000', 40, INK)
    trail(g, [(200 + k * 70, (960, 960, 960, 960, 900, 830, 790, 790)[k]) for k in range(8)], clamp(.25 + ease(prog(u, 0, .8)) * .75), .9, GOLD)
    with sat(g, 680, 700, out_back(I.at('four', .5))):
        g.pill(0, 0, 260, 62, GOLD, 'REAL GAINS', INK, 30)
    with sat(g, 300, 740, out_back(I.at('going', .5))):
        g.arrow(-80, 60, 80, -40, GOLD, 10, 30)
    g.text(CX, 1130, 'VS 2,000 STEPS A DAY', 24, '#FFFFFF', which='body', a=.75)
    badge(g, I, 'STRONG', stem='even')


def s13(g, u, I):         # the question: Volt with a step counter ticking up, Not medical advice
    n = int(lerp(0, 6000, ease(prog(u, 0, 3.2))))
    counter_dev(g, 320, 880, .85, '{:,}'.format(n), GOLD, I.t, 'TODAY')
    volt_walk(g, 720, 920, 280, I.t, 'think')
    g.qmark(830, 700, 90, GOLD, a=.5 + .5 * math.sin(I.t * 4))
    trail(g, [(150 + k * 60, 1150 - k * 4) for k in range(9)], clamp(u / 2), .8)
    g.rrect(CX - 170, 532, 340, 50, 25); g.fill(INK, .8)
    g.text(CX, 567, 'Not medical advice', 30, '#FFFFFF', which='body', a=.9)


SHOTS = {i: f for i, f in enumerate((s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13))}
