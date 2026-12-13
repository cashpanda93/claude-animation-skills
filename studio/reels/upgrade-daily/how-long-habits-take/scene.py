"""Upgrade Daily #7: How long a habit really takes. Visual zone y 560-1180, centre x 490, art inside x 100-955."""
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
APPLE = '#FF5D73'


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


def calendar(g, x, y, w, h, top, big, col=TEAL, a=1.0, size=None):
    """A tear-off calendar page centred at (x, y): coloured header with a label, a big number."""
    with sat(g, x, y, 1, alpha=a):
        g.card(-w / 2, -h / 2, w, h, PAPER, 26)
        g.rrect(-w / 2, -h / 2, w, h * .26, 26); g.fill(col)
        g.rrect(-w / 2, -h / 2 + h * .13, w, h * .13, 0); g.fill(col)
        for k in (-1, 1):
            g.rrect(k * w * .25 - 8, -h / 2 - 18, 16, 40, 8); g.fill('#5E6B70')
        g.text(0, -h / 2 + h * .19, top, h * .11, INK, which='body')
        g.text(0, h * .3, big, size or h * .46, INK)


def strike(g, x0, y0, x1, y1, p, col=CORAL, w=14):
    if p <= 0:
        return
    g.ctx.move_to(x0, y0); g.ctx.line_to(lerp(x0, x1, p), lerp(y0, y1, p)); g.stroke(col, w)


def flag(g, x, y, s, label, t, col=GOLD):
    with sat(g, x, y, s):
        g.rrect(-6, -170, 12, 190, 6); g.fill(PAPER)
        wave = 8 * math.sin(t * 3)
        g.ctx.move_to(6, -170)
        g.ctx.curve_to(60, -180 + wave, 100, -160 - wave, 150, -168 + wave)
        g.ctx.line_to(150, -88 + wave)
        g.ctx.curve_to(100, -80 - wave, 60, -100 + wave, 6, -90)
        g.ctx.close_path(); g.fill(col)
        g.text(78, -112, label, 44, INK)


def apple(g, x, y, r, col=APPLE):
    with sat(g, x, y, 1):
        g.circle(-r * .32, 0, r * .72); g.fill(col)
        g.circle(r * .32, 0, r * .72); g.fill(col)
        g.circle(-r * .3, -r * .25, r * .22); g.fill('#FFFFFF', .35)
        g.rrect(-4, -r * .95, 8, r * .4, 4); g.fill('#6B4A2E')
        g.ellipse(r * .25, -r * .8, r * .3, r * .14); g.fill('#5FD38D')


def clock(g, x, y, r, hh, mm, col=PAPER):
    g.circle(x, y, r); g.fill(PANEL)
    g.circle(x, y, r); g.stroke(col, 8)
    for k in range(12):
        a = k / 12 * math.tau
        g.ctx.move_to(x + math.cos(a) * r * .78, y + math.sin(a) * r * .78)
        g.ctx.line_to(x + math.cos(a) * r * .9, y + math.sin(a) * r * .9)
    g.stroke(col, 4, .8)
    for ang, L, w in (((hh % 12 + mm / 60) / 12, .5, 9), (mm / 60, .75, 6)):
        a = -math.pi / 2 + ang * math.tau
        g.ctx.move_to(x, y); g.ctx.line_to(x + math.cos(a) * r * L, y + math.sin(a) * r * L); g.stroke(col, w)
    g.circle(x, y, 7); g.fill(col)


def auto_curve(d, k=.045):
    """Automaticity 0..1 after d days (asymptote at ~66 days)."""
    return 1 - math.exp(-k * d)


def axes(g, x0, y0, x1, y1, xl, yl):
    g.ctx.move_to(x0, y1); g.ctx.line_to(x0, y0); g.ctx.line_to(x1, y0); g.stroke('#FFFFFF', 4, .6)
    g.text(x1, y0 + 44, xl, 26, '#FFFFFF', which='body', align='r', a=.85)
    g.text(x0 + 10, y1 - 14, yl, 26, '#FFFFFF', which='body', align='l', a=.85)


def book(g, x, y, s, rot=0.0):
    with sat(g, x, y, s, rot=rot):
        g.rrect(-150, -190, 300, 380, 18); g.fill('#7A4E2D')
        g.rrect(-140, -180, 290, 370, 14); g.fill('#EFE3C8')
        g.rrect(-160, -195, 300, 390, 18)
        g.paint(g.lgrad(-160, 0, 140, 0, [(0, '#5A3620'), (.12, '#8A5A34'), (1, '#9C6A3E')]))
        g.rrect(-130, -150, 240, 6, 3); g.fill(GOLD, .8)
        g.rrect(-130, 140, 240, 6, 3); g.fill(GOLD, .8)
        g.text(-10, 40, '21', 130, GOLD)
        g.rrect(-90, 80, 160, 14, 7); g.fill(GOLD, .6)


def streak(g, x0, y, n, misses, p, col=TEAL, step=48):
    """A row of n day dots, hollow where missed, revealed up to fraction p."""
    for k in range(n):
        q = clamp(p * n - k)
        if q <= 0:
            break
        x = x0 + k * step
        if k in misses:
            g.circle(x, y, 14); g.stroke(CORAL, 5, q)
        else:
            g.circle(x, y, 16 * out_back(q)); g.fill(col)


def card_icon(g, x, y, w, h, col=PAPER):
    g.card(x - w / 2, y - h / 2, w, h, col, 10)
    for k in range(3):
        g.rrect(x - w * .35, y - h * .25 + k * h * .2, w * .7 - (k % 2) * w * .2, h * .08, 3); g.fill(TEAL, .8)


def sneaker(g, x, y, s, col=SKY):
    with sat(g, x, y, s):
        g.ctx.move_to(-80, 20); g.ctx.line_to(-80, -40); g.ctx.curve_to(-60, -60, -30, -50, -20, -30)
        g.ctx.curve_to(10, -20, 60, -10, 80, 10); g.ctx.line_to(80, 20); g.ctx.close_path(); g.fill(col)
        g.rrect(-86, 16, 172, 18, 9); g.fill(PAPER)
        for k in range(3):
            g.ctx.move_to(-48 + k * 16, -44 + k * 6); g.ctx.line_to(-36 + k * 16, -30 + k * 6)
        g.stroke(PAPER, 5)


def hill_path(t):
    """Point on a rising path from lower left to upper right, t 0..1."""
    x = lerp(140, 880, t)
    y = lerp(1120, 700, t) - 60 * math.sin(t * math.pi)
    return x, y


# ---------------------------------------------------------------- shots
def s0(g, u, I):          # poster: day 21 struck out, a gold path running on to a 66 flag, Volt climbing
    calendar(g, 260, 1000, 250, 260, 'DAY', '21')
    strike(g, 175, 1080, 345, 960, 1.0)
    pts = [hill_path(f) for f in [k / 30 for k in range(31)]]
    pts = [(lerp(390, 820, k / 30), 1060 - 340 * (k / 30) ** .8 - 30 * math.sin(k / 30 * math.pi)) for k in range(31)]
    g.smooth(pts); g.stroke(GOLD, 10, .9, dash=[22, 16])
    g.glow(820, 650, 120, GOLD, .35)
    flag(g, 806, 740, 1.0, '66', I.t)
    vx, vy = pts[14]
    mascots.draw(g, 'volt', vx, vy - 40, 150, I.t, 'point')
    badge(g, I, 'MIXED', stem='longer')


def s1(g, u, I):          # an old book with 21 on the cover; NOT A HABIT STUDY stamp
    g.glow(380, 870, 260, GOLD, .15)
    book(g, 380, 860, 1.0, rot=-.06 + .02 * math.sin(I.t))
    for k in range(8):
        ph = (I.t * .2 + k * .37) % 1
        g.circle(250 + (k * 47) % 280, 1060 - ph * 420, 4); g.fill(PAPER, .5 * math.sin(ph * math.pi))
    q = I.at('study', .4)
    with sat(g, 700, 1090, lerp(1.5, 1, out_back(q)), rot=-.1, alpha=clamp(q * 2)):
        g.rrect(-200, -44, 400, 88, 14); g.stroke(CORAL, 8)
        g.text(0, 14, 'NOT A HABIT STUDY', 34, CORAL)
    badge(g, I, 'STRONG', stem='number')


def s2(g, u, I):          # a lunch clock cue leads to an apple on a plate: DAILY
    clock(g, 250, 860, 130, 12, 30 + 3 * math.sin(I.t))
    g.text(250, 1050, 'LUNCH', 32, '#FFFFFF', which='body')
    p = I.at('picked', .8)
    g.arrow(400, 860, lerp(400, 560, p) + 1, 860, GOLD, 10, 30, a=clamp(p * 2))
    g.ellipse(730, 950, 170, 50); g.fill(PAPER)
    g.ellipse(730, 945, 130, 34); g.fill('#C9D6D8')
    with sat(g, 730, 870, out_back(I.at('habit', .5))):
        apple(g, 0, 0, 90)
    with sat(g, 730, 1090, out_back(I.at('daily', .5))):
        g.pill(0, 0, 200, 60, TEAL, 'DAILY', INK, 32)
    badge(g, I, 'MIXED', stem='classic')


def s3(g, u, I):          # a HOW AUTOMATIC? slider; a day-by-day dot trail rises
    g.text(CX, 690, 'HOW AUTOMATIC?', 34, '#FFFFFF', which='body')
    g.rrect(180, 730, 620, 18, 9); g.fill(EDGE)
    p = ease(prog(u, .05, .95))
    g.rrect(180, 730, 620 * lerp(.08, .55, p), 18, 9); g.fill(GOLD)
    g.circle(180 + 620 * lerp(.08, .55, p), 739, 26); g.fill(PAPER)
    x0, y0, x1, y1 = 180, 1100, 820, 820
    axes(g, x0, y0, x1, y1, 'DAYS', '')
    n = int(4 + 26 * p)
    for k in range(n):
        d = k * 1.2
        g.circle(x0 + 20 + k * 20, y0 - 20 - 240 * auto_curve(d) - 8 * math.sin(k * 2.1), 8); g.fill(TEAL)
    badge(g, I, 'MIXED', stem='rated')


def s4(g, u, I):          # the automaticity curve levels off; 66-day marker, 21 marked early
    x0, y0, x1, y1 = 170, 1100, 880, 720
    axes(g, x0, y0, x1, y1, 'DAYS', 'AUTOMATIC')
    p = ease(prog(u, .0, .75))
    pts = []
    for k in range(int(4 + 56 * p)):
        d = k * 2
        pts.append((x0 + d * 6, y0 - 330 * auto_curve(d)))
    if len(pts) > 1:
        g.smooth(pts); g.stroke(GOLD, 9)
    for d, lab, col in ((21, '21', CORAL), (66, '66', TEAL)):
        x = x0 + d * 6
        g.ctx.move_to(x, y0); g.ctx.line_to(x, y0 - 330 * auto_curve(d)); g.stroke(col, 4, .8, dash=[10, 10])
        g.text(x, y0 + 44, lab, 30, col)
    with sat(g, x0 + 66 * 6 + 150, 920, out_back(I.at('sixty', .5))):
        g.pill(0, 0, 230, 62, TEAL, '~66 DAYS', INK, 32)
    badge(g, I, 'MIXED', stem='typically')


def s5(g, u, I):          # a wide range: dots from 18 to 254 days, median 66 in the middle
    x0, x1, y = 160, 900, 1020
    g.rrect(x0, y - 8, x1 - x0, 16, 8); g.fill(EDGE)
    sc = lambda d: x0 + (d - 18) / (254 - 18) * (x1 - x0)
    q = max(I.at('eighteen', .8), ease(prog(u, 0, .3)))
    r = I.at('estimated', .8)
    days = [18, 24, 30, 35, 40, 44, 48, 52, 55, 58, 62, 64, 66, 68, 72, 77, 84, 92, 104, 120, 140, 170, 210, 254]
    for k, d in enumerate(days):
        vis = q if d <= 66 else r
        a = clamp(vis * 3 - k * .05)
        g.circle(sc(d), y - 50 - (k % 4) * 34, 13); g.fill(GOLD if d == 66 else TEAL, a)
    g.text(sc(18), y + 56, '18', 40, CORAL, a=clamp(q * 2))
    g.text(sc(254), y + 56, '254?', 40, CORAL, a=clamp(r * 2))
    g.ctx.move_to(sc(66), y + 10); g.ctx.line_to(sc(66), 760); g.stroke(GOLD, 4, .8, dash=[10, 10])
    g.text(sc(66), 740, 'TYPICAL', 26, GOLD, which='body')
    g.text(CX, 1130, 'DAYS TO LEVEL OFF', 28, '#FFFFFF', which='body', a=.85)
    badge(g, I, 'MIXED', stem='eighteen')


def s6(g, u, I):          # bars: eating habits vs exercise habits (about 1.5 times as long)
    base = 1060
    q = I.at('longer', 1.0)
    for j, (lab, h, col) in enumerate((('EATING', 180, TEAL), ('EXERCISE', lerp(180, 270, q), SKY))):
        x = 340 + j * 300
        g.rrect(x - 85, base - h, 170, h, 24); g.fill(col)
        g.text(x, base + 46, lab, 30, '#FFFFFF', which='body')
    apple(g, 340, base - 180 - 70, 55)
    sneaker(g, 640, base - lerp(180, 270, q) - 50, .9)
    g.ctx.move_to(160, base); g.ctx.line_to(820, base); g.stroke('#FFFFFF', 4, .6)
    g.text(340, 690, 'DAYS TO HABIT', 28, '#FFFFFF', which='body', a=.85)
    with sat(g, 820, 760, out_back(I.at('fifty', .5))):
        g.pill(0, 0, 150, 60, GOLD, '1.5x', INK, 34)
    badge(g, I, 'EARLY', stem='exercise')


def s7(g, u, I):          # streak rows: one missed day still strong; many misses weaker
    p = ease(prog(u, .02, .5))
    streak(g, 160, 760, 14, {6}, p)
    q = I.at('lots', .8)
    streak(g, 160, 990, 14, {1, 3, 4, 6, 8, 9, 11, 12}, max(q, .001))
    with sat(g, CX, 860, out_back(I.at('barely', .5))):
        g.pill(0, 0, 250, 56, TEAL, '1 MISS: FINE', INK, 28)
    with sat(g, CX, 1090, out_back(I.at('misses', .5))):
        g.pill(0, 0, 300, 56, CORAL, 'MANY: WEAKER', INK, 28)
    badge(g, I, 'EARLY', stem='missing')


def s8(g, u, I):          # a staircase whose steps shrink: big early gains, then a plateau
    x, y = 170, 1110
    steps = [130, 90, 62, 42, 28, 18, 10, 6, 3]
    p = ease(prog(u, .0, .8))
    pts = [(x, y)]
    for k, h in enumerate(steps):
        if p * len(steps) < k:
            break
        y -= h
        pts.append((x, y)); x += 78; pts.append((x, y))
        g.rrect(x - 74, y, 70, 1110 - y, 8); g.fill(TEAL, .95 if k < 2 else .4)
        if k < 2:
            g.arrow(x - 39, y + h + 20, x - 39, y + 30, GOLD, 8, 22)
    g.smooth(pts); g.stroke(GOLD, 6, .6)
    with sat(g, 330, 700, out_back(I.at('biggest', .5))):
        g.pill(0, 0, 280, 58, GOLD, 'BIG EARLY GAINS', INK, 26)
    with sat(g, 750, 830, out_back(I.at('slowed', .5))):
        g.pill(0, 0, 200, 58, SKY, 'PLATEAU', INK, 28)
    badge(g, I, 'EARLY', stem='early')


def s9(g, u, I):          # twenty study cards line up; 2+ MONTHS
    p = max(I.at('twenty', 1.2), ease(prog(u, 0, .45)))
    for j in range(20):
        q = clamp(p * 1.6 - j * .04)
        with sat(g, 200 + (j % 5) * 100, 720 + (j // 5) * 110, out_back(q)):
            card_icon(g, 0, 0, 70, 90)
    calendar(g, 800, 860, 190, 220, 'MONTHS', '2+', GOLD, size=90)
    with sat(g, 800, 1060, out_back(I.at('months', .5))):
        g.pill(0, 0, 230, 58, GOLD, 'OFTEN LONGER', INK, 26)
    badge(g, I, 'MIXED', stem='review')


def s10(g, u, I):         # morning sun card and a self-picked card with a check
    for x, lab in ((280, 'MORNING'), (700, 'YOUR PICK')):
        g.card(x - 170, 680, 340, 400, DEEP, 36, border=EDGE)
        g.text(x, 1040, lab, 36, '#FFFFFF')
    m = I.at('morning', .8)
    with g.clip_rect(110, 680, 340, 300, 36):
        g.sun(280, lerp(960, 840, m), 70, I.t)
    g.rrect(120, 930, 320, 8, 4); g.fill(GOLD, .7)
    c = I.at('choose', .6)
    for k in range(3):
        on = k == 1
        with sat(g, 700 + (k - 1) * 96, lerp(860, 820, c * on), 1.0):
            g.rrect(-40, -55, 80, 110, 12); g.fill(GOLD if on else EDGE)
    if c > 0:
        with sat(g, 700, 740, out_back(c)):
            g.circle(0, 0, 36); g.fill(TEAL)
            g.check(0, 2, .75, INK)
    badge(g, I, 'EARLY', stem='morning')


def s11(g, u, I):         # Volt partway up a long path at day 21: ON SCHEDULE
    pts = [hill_path(k / 40) for k in range(41)]
    g.smooth(pts); g.stroke(GOLD, 10, .5, dash=[22, 16])
    p = .32
    g.smooth(pts[:int(40 * p) + 1]); g.stroke(GOLD, 10)
    flag(g, 868, 720, .8, '66', I.t)
    vx, vy = hill_path(p)
    mascots.draw(g, 'volt', vx, vy - 70, 140, I.t, 'wave')
    calendar(g, 230, 760, 160, 170, 'DAY', '21', CORAL)
    with sat(g, 600, 1080, out_back(I.at('schedule', .5))):
        g.pill(0, 0, 290, 64, TEAL, 'ON SCHEDULE', INK, 32)
    badge(g, I, 'MIXED', stem='hard')


def s12(g, u, I):         # the question: a big DAY 1 page, Volt waving, Not medical advice
    g.glow(CX, 850, 260, TEAL, .2)
    calendar(g, CX, 850, 300, 320, 'DAY', '1')
    mascots.draw(g, 'volt', 760, 1080, 160, I.t, 'think')
    g.qmark(840, 990, 80, GOLD, a=.5 + .5 * math.sin(I.t * 4))
    g.rrect(CX - 170, 532, 340, 50, 25); g.fill(INK, .8)
    g.text(CX, 567, 'Not medical advice', 30, '#FFFFFF', which='body', a=.9)


SHOTS = {0: s0, 1: s1, 2: s2, 3: s3, 4: s4, 5: s5, 6: s6, 7: s7, 8: s8, 9: s9, 10: s10, 11: s11, 12: s12}
