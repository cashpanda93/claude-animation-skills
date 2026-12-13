"""Upgrade Daily #5: What a cold shower really does. Visual zone y 560-1180, centre x 490, art inside x 100-955."""
import math
from contextlib import contextmanager

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, shade

CX = 490
TEAL = '#2EF2D0'
GOLD = '#FFC857'
CORAL = '#FF9A7A'
ICE = '#8FD8FF'
ICE2 = '#4FA8E8'
WARM = '#FF9A5A'
INK = '#021A1C'
DEEP = '#0B3D42'
HEART = '#FF5D73'
CHROME = '#C9D6D8'
SKY = '#5C7BA8'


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


def showerhead(g, x, y, s=1.0):
    with sat(g, x, y, s):
        g.rrect(-12, -170, 24, 120, 10); g.fill(CHROME)
        g.ctx.move_to(0, -170); g.ctx.curve_to(0, -220, 60, -230, 120, -220); g.stroke(CHROME, 24)
        g.ctx.move_to(-110, 0); g.ctx.curve_to(-100, -70, 100, -70, 110, 0); g.ctx.close_path()
        g.paint(g.lgrad(-110, 0, 110, 0, [(0, '#8A9BA0'), (.5, '#F2F7F6'), (1, '#7C8A90')]))
        g.rrect(-112, -6, 224, 18, 9); g.fill('#5E6B70')
        for k in range(7):
            g.circle(-84 + k * 28, 4, 4); g.fill(INK)


def spray(g, x, y, w, h, t, col=ICE, a=1.0, n=28):
    """Falling water drops below a shower head at (x, y)."""
    for k in range(n):
        ph = (t * 1.3 + k * .37) % 1
        dx = ((k * 53) % 100 / 100 - .5) * w * (.4 + ph * .8)
        yy = y + ph * h
        g.ctx.move_to(x + dx, yy); g.ctx.line_to(x + dx * 1.04, yy + 26)
        g.stroke(col, 6, a * (1 - ph * .6))


def thermo(g, x, y, s, level, col=ICE2):
    """A thermometer, level 0..1."""
    with sat(g, x, y, s):
        g.rrect(-26, -200, 52, 240, 26); g.fill('#E8F1F2')
        g.circle(0, 60, 46); g.fill('#E8F1F2')
        g.circle(0, 60, 32); g.fill(col)
        h = 200 * clamp(level)
        g.rrect(-12, 40 - h, 24, h + 10, 12); g.fill(col)
        for k in range(5):
            g.rrect(10, -170 + k * 40, 20, 5, 2); g.fill('#7C8A90')


def snowflake(g, x, y, r, col='#FFFFFF', a=1.0, rot=0.0):
    with sat(g, x, y, 1, rot=rot):
        for k in range(6):
            ang = k / 6 * math.tau
            g.ctx.move_to(0, 0); g.ctx.line_to(math.cos(ang) * r, math.sin(ang) * r)
            mx, my = math.cos(ang) * r * .6, math.sin(ang) * r * .6
            for side in (-1, 1):
                g.ctx.move_to(mx, my); g.ctx.line_to(mx + math.cos(ang + side * .8) * r * .3, my + math.sin(ang + side * .8) * r * .3)
        g.stroke(col, max(2, r * .12), a)


def heart(g, x, y, s, beat=0.0, col=HEART):
    with sat(g, x, y, s * (1 + .1 * beat)):
        g.glow(0, 0, 150, col, .3 + .3 * beat)
        g.ctx.move_to(0, 70)
        g.ctx.curve_to(-120, -10, -90, -110, 0, -60)
        g.ctx.curve_to(90, -110, 120, -10, 0, 70)
        g.ctx.close_path()
        g.paint(g.rgrad(-30, -40, 140, [(0, shade(col, .3)), (1, shade(col, -.2))]))


def beat_at(t, rate):
    ph = (t * rate) % 1
    return math.exp(-((ph - .1) / .06) ** 2)


def people(g, x0, y0, cols, rows, p, col=TEAL, step=34):
    """A grid of tiny person icons filling to fraction p."""
    n = cols * rows
    for k in range(n):
        q = clamp(p * n - k)
        if q <= 0:
            break
        x, y = x0 + (k % cols) * step, y0 + (k // cols) * step
        g.circle(x, y - 8, 7); g.fill(col, q)
        g.rrect(x - 8, y, 16, 14, 6); g.fill(col, q)


def card_icon(g, x, y, w, h, col='#E8F1F2'):
    g.card(x - w / 2, y - h / 2, w, h, col, 12)
    for k in range(3):
        g.rrect(x - w * .35, y - h * .25 + k * h * .2, w * .7 - (k % 2) * w * .2, h * .08, 3); g.fill(TEAL, .8)


def lifering(g, x, y, r, t):
    with sat(g, x, y, 1, rot=.1 * math.sin(t)):
        for k in range(8):
            a0 = k / 8 * math.tau
            g.ctx.new_sub_path(); g.ctx.arc(0, 0, r, a0, a0 + math.tau / 8)
            g.stroke('#FFFFFF' if k % 2 else CORAL, r * .42)


def warn(g, x, y, s, col=GOLD):
    with sat(g, x, y, s):
        g.poly([(0, -90), (100, 80), (-100, 80)]); g.fill(col)
        g.rrect(-10, -40, 20, 70, 8); g.fill(INK)
        g.circle(0, 55, 11); g.fill(INK)


def muscle_arm(g, x, y, s, flex=1.0, col='#E8A27A'):
    with sat(g, x, y, s):
        g.rrect(-150, -30, 170, 70, 34); g.fill(shade(col, -.1))
        g.ctx.save(); g.ctx.translate(-20, -20); g.ctx.rotate(-1.1 * flex)
        g.rrect(-30, -170, 70, 190, 34); g.fill(col)
        g.circle(5, -180, 44); g.fill(shade(col, -.05))
        g.ctx.restore()
        g.ellipse(-60, -45 - 25 * flex, 70, 40 + 25 * flex); g.fill(shade(col, .08))


def dumbbell(g, x, y, s):
    with sat(g, x, y, s):
        g.rrect(-110, -12, 220, 24, 10); g.fill('#B8C4C6')
        for side in (-1, 1):
            g.rrect(side * 110 - 22, -70, 44, 140, 14); g.fill('#5E6B70')
            g.rrect(side * 150 - 16, -50, 32, 100, 12); g.fill('#7C8A90')


# ---------------------------------------------------------------- shots
def s0(g, u, I):          # poster: icy water blasts a gasping Volt, frost sparkles, thermometer plunging
    g.glow(CX, 900, 360, ICE, .2)
    showerhead(g, CX - 40, 730, 1.0)
    spray(g, CX - 40, 745, 260, 360, I.t, ICE, n=36)
    mascots.draw(g, 'volt', CX - 40, 1010, 240, I.t, 'wow')
    for k in range(7):
        ang = k / 7 * math.tau + I.t * .4
        snowflake(g, CX - 40 + math.cos(ang) * 230, 940 + math.sin(ang) * 150, 18, '#FFFFFF', .8, I.t)
    thermo(g, 830, 900, 1.05, .14 + .04 * math.sin(I.t * 2))
    g.arrow(890, 760, 890, 980, ICE, 10, 28)


def s1(g, u, I):          # skin temperature drops; a COLD SHOCK alarm pops
    p = I.at('drop', 1.0)
    thermo(g, 260, 900, 1.15, lerp(.75, .15, p), col=lerp_col(p))
    g.card(420, 680, 470, 420, '#F2C9A0', 34)
    with g.clip_rect(420, 680, 470, 420, 34):
        for k in range(6):
            g.ctx.move_to(440, 720 + k * 70); g.ctx.curve_to(560, 700 + k * 70, 700, 740 + k * 70, 870, 715 + k * 70)
        g.stroke(shade('#F2C9A0', -.15), 4, .7)
        for k in range(9):
            ph = (I.t * .9 + k / 9) % 1
            snowflake(g, 450 + (k * 53) % 420, 680 + ph * 420, 20, ICE2, p * math.sin(ph * math.pi), I.t)
    q = I.at('shock', .5)
    with sat(g, 655, 1140, out_back(q)):
        g.pill(0, 0, 300, 66, ICE2, 'COLD SHOCK', '#FFFFFF', 34)
    badge(g, I, 'STRONG', stem='sudden')


def lerp_col(p):
    return ICE2 if p > .5 else CORAL


def s2(g, u, I):          # three reflexes pop in: gasp, fast breathing, racing heart
    items = (('gasp', 'GASP', 220), ('breathing', 'FAST BREATHS', CX), ('racing', 'RACING HEART', 760))
    for stem, lab, x in items:
        p = I.at(stem, .5)
        with sat(g, x, 880, lerp(.4, 1, out_back(p)), alpha=clamp(p * 2)):
            g.card(-115, -180, 230, 360, DEEP, 32, border=ICE)
            if stem == 'gasp':
                mascots.draw(g, 'volt', 0, -10, 150, I.t, 'wow')
            elif stem == 'breathing':
                for k in range(3):
                    pts = [(-80 + j * 8, -60 + k * 50 + 14 * math.sin(j * .9 + I.t * 10)) for j in range(21)]
                    g.smooth(pts); g.stroke(ICE, 7)
            else:
                heart(g, 0, -20, .7, beat_at(I.t, 2.4))
            g.text(0, 140, lab, 26, '#FFFFFF', which='body')
    badge(g, I, 'STRONG', stem='reflex')


def s3(g, u, I):          # cold open water with a warning sign and a life ring
    g.rrect(110, 640, 845, 530, 34)
    g.paint(g.vgrad(640, 1170, [(0, '#1F4E6E'), (1, '#0A1F3A')]))
    with g.clip_rect(110, 640, 845, 530, 34):
        for k in range(8):
            yy = 860 + k * 40
            g.ctx.move_to(110, yy)
            for xx in range(110, 970, 30):
                g.ctx.line_to(xx, yy + 10 * math.sin(xx * .025 + I.t * 2 + k))
            g.stroke(ICE, 4, .35)
        lifering(g, 700, 960 + 10 * math.sin(I.t * 2), 80, I.t)
    p = I.at('risk', .6)
    warn(g, 330, 800, out_back(clamp(.3 + p)) * 1.0)
    badge(g, I, 'STRONG', stem='reflex')


def s4(g, u, I):          # a grid of tiny people fills up: about three thousand adults
    p = ease(prog(u, .2, 2.6))
    people(g, 150, 690, 18, 10, p, TEAL, 40)
    with sat(g, CX, 1130, out_back(I.at('thousand', .5))):
        g.pill(0, 0, 340, 72, GOLD, '~3,000 ADULTS', INK, 36)
    badge(g, I, 'MIXED', stem='dutch')


def s5(g, u, I):          # a shower timeline: a long warm bar, then a cold tail of 30 to 90 seconds
    x0, x1, y = 150, 900, 1000
    p = ease(prog(u, .1, 1.4))
    xw = lerp(x0, 700, p)
    g.rrect(x0, y - 40, xw - x0, 80, 40)
    g.paint(g.lgrad(x0, 0, 700, 0, [(0, '#FFC36A'), (1, WARM)]))
    q = I.at('thirty', 1.2)
    if q > 0:
        g.rrect(700, y - 40, lerp(0, x1 - 700, q), 80, 40)
        g.paint(g.lgrad(700, 0, x1, 0, [(0, ICE), (1, ICE2)]))
    g.text(400, y + 90, 'WARM', 34, WARM)
    g.text(800, y + 90, '30-90 s COLD', 30, ICE, which='body')
    showerhead(g, 300, 780, .6)
    spray(g, 300, 790, 120, 120, I.t, WARM, .8, 14)
    showerhead(g, 800, 780, .6)
    spray(g, 800, 790, 120, 120, I.t, ICE, q, 14)
    badge(g, I, 'MIXED', stem='warm')


def bars2(g, labels, vals, cols, ps, base=1100, x0=300, gap=320, w=170, top=None):
    for j, (lab, h, col, p) in enumerate(zip(labels, vals, cols, ps)):
        x = x0 + j * gap
        hh = h * out_back(p)
        if hh > 1:
            g.rrect(x - w / 2, base - hh, w, hh, 22); g.fill(col)
        g.text(x, base + 46, lab, 30, '#FFFFFF', which='body')
    g.ctx.move_to(140, base); g.ctx.line_to(900, base); g.stroke('#FFFFFF', 4, .6)


def s6(g, u, I):          # sick days off work: normal showers vs cold-finish showers, about 29% fewer
    q = I.at('fewer', 1.0)
    bars2(g, ['NORMAL', 'COLD FINISH'], [380, lerp(380, 270, q)], [WARM, ICE], [1.0, 1.0])
    g.text(CX, 690, 'SICK DAYS OFF WORK', 30, '#FFFFFF', which='body', a=.85)
    with sat(g, 780, 760, out_back(I.at('twenty', .5))):
        g.pill(0, 0, 190, 70, GOLD, '-29%', INK, 40)
    with sat(g, 500, 760, out_back(I.at('reported', .5))):
        g.pill(0, 0, 220, 52, SKY, 'SELF-REPORTED', '#FFFFFF', 22)
    badge(g, I, 'MIXED', stem='reported')


def s7(g, u, I):          # days of illness: the two bars stay level, SAME
    q = I.at('illness', .8)
    bars2(g, ['NORMAL', 'COLD FINISH'], [300, 300], [WARM, ICE], [1.0, q])
    g.text(CX, 690, 'DAYS OF ILLNESS', 30, '#FFFFFF', which='body', a=.85)
    if q > .5:
        g.ctx.move_to(200, 800); g.ctx.line_to(780, 800); g.stroke(GOLD, 6, .9, dash=[16, 12])
        with sat(g, CX, 760, out_back(prog(q, .5, 1))):
            g.pill(0, 0, 170, 56, GOLD, 'SAME', INK, 30)
    badge(g, I, 'MIXED', stem='didn')


def molecule(g, x, y, s, t, col=GOLD):
    with sat(g, x, y, s, rot=.1 * math.sin(t)):
        pts = [(math.cos(k / 6 * math.tau) * 70, math.sin(k / 6 * math.tau) * 70) for k in range(6)]
        g.poly(pts, close=True); g.stroke(col, 10)
        g.ctx.move_to(70, 0); g.ctx.line_to(140, -40); g.ctx.line_to(200, 0); g.stroke(col, 10)
        for k in (1, 3):
            g.ctx.move_to(*pts[k]); g.ctx.line_to(pts[k][0] * 1.6, pts[k][1] * 1.6); g.stroke(col, 10)
        for px, py in pts:
            g.circle(px, py, 12); g.fill('#FFFFFF')


def s8(g, u, I):          # the dopamine hype: a big molecule, a megaphone, then ONE SMALL STUDY
    g.glow(CX, 860, 280, GOLD, .25)
    molecule(g, CX - 60, 860, 1.3, I.t)
    with sat(g, CX, 1100, out_back(I.at('dopamine', .5))):
        g.pill(0, 0, 260, 64, GOLD, 'DOPAMINE', INK, 34)
    q = I.at('small', .5)
    with sat(g, 760, 700, out_back(q), rot=-.12):
        g.rrect(-150, -44, 300, 88, 16); g.fill(CORAL)
        g.text(0, 14, '1 SMALL STUDY', 32, INK)
    badge(g, I, 'EARLY', stem='comes')


def s9(g, u, I):          # blood vessel with dopamine dots rising; brain beside it with a question mark
    p = I.at('raised', 1.2)
    g.rrect(120, 980, 460, 120, 60)
    g.paint(g.vgrad(980, 1100, [(0, '#D8566A'), (1, '#8E2A3A')]))
    for k in range(int(4 + 10 * p)):
        ph = (I.t * .3 + k * .618) % 1
        g.circle(lerp(150, 550, ph), 1040 + ((k % 3) - 1) * 26, 11); g.fill(GOLD)
    g.text(350, 1150, 'BLOOD', 30, '#FFFFFF', which='body')
    with sat(g, 350, 880, out_back(p)):
        g.arrow(0, 40, 0, -60, GOLD, 12, 34)
    g.blob(760, 860, 140, '#F4A3B4')
    for j in range(5):
        g.ctx.move_to(670 + j * 40, 780); g.ctx.curve_to(690 + j * 40, 830, 660 + j * 40, 880, 690 + j * 40, 940)
    g.stroke(shade('#F4A3B4', -.3), 6, .7)
    q = I.at('brain', .6)
    g.qmark(760, 860, 140 * out_back(q) + 1, INK, a=q)
    g.text(760, 1060, 'BRAIN', 30, '#FFFFFF', which='body')
    with sat(g, 760, 1120, out_back(I.at('measured', .5))):
        g.pill(0, 0, 250, 50, CORAL, 'NOT MEASURED', INK, 24)
    badge(g, I, 'EARLY', stem='cold')


def s10(g, u, I):         # a review of eleven studies; a stress gauge dips at the 12-hour mark
    for j in range(11):
        p = clamp(I.at('review', 1.0) * 1.5 - j * .08)
        with sat(g, 170 + (j % 4) * 80, 720 + (j // 4) * 120, out_back(p)):
            card_icon(g, 0, 0, 60, 96)
    x0, x1, y = 500, 900, 1060
    g.ctx.move_to(x0, 780); g.ctx.line_to(x0, y); g.ctx.line_to(x1, y); g.stroke('#FFFFFF', 4, .6)
    q = ease(prog(I.t - I.word('twelve'), 0, 1.4))
    pts = []
    for k in range(41):
        f = k / 40
        dip = 120 * math.exp(-((f - .5) / .12) ** 2) * q
        pts.append((lerp(x0, x1, f), 840 + dip))
    g.smooth(pts); g.stroke(GOLD, 8)
    g.text(lerp(x0, x1, .5), y + 46, '12 h', 30, '#FFFFFF', which='body')
    g.text(x0 + 10, 760, 'STRESS', 28, '#FFFFFF', which='body', align='l', a=.85)
    with sat(g, 330, 1130, out_back(I.at('thin', .5))):
        g.pill(0, 0, 230, 54, CORAL, 'THIN DATA', INK, 26)
    badge(g, I, 'MIXED', stem='review')


def s11(g, u, I):         # strength gains: active recovery vs cold bath; cold bars shorter
    dumbbell(g, 270, 860 - 30 * math.sin(I.t * 2) ** 2, 1.0)
    with sat(g, 270, 1060, out_back(I.at('cold', .5))):
        g.rrect(-50, -50, 100, 100, 18); g.fill(ICE, .85)
        g.rrect(-30, -32, 34, 34, 10); g.fill('#FFFFFF', .6)
    q = I.at('dampened', 1.0)
    base = 1110
    for j, (lab, h, col) in enumerate((('ACTIVE', 330, TEAL), ('COLD BATH', lerp(330, 220, q), ICE))):
        x = 580 + j * 200
        g.rrect(x - 65, base - h, 130, h, 20); g.fill(col)
        g.text(x, base + 44, lab, 26, '#FFFFFF', which='body')
    g.text(680, 720, 'MUSCLE GAINS', 30, '#FFFFFF', which='body', a=.85)
    badge(g, I, 'MIXED', stem='strength')


def s12(g, u, I):         # echo: the shower and Volt; JOLT pops, CURE-ALL gets crossed out
    showerhead(g, 330, 700, .9)
    spray(g, 330, 715, 200, 320, I.t, ICE)
    mascots.draw(g, 'volt', 330, 1000, 210, I.t, 'wow')
    j = I.at('jolt', .5)
    with sat(g, 740, 780, out_back(j)):
        g.pill(0, 0, 220, 80, ICE2, 'JOLT', '#FFFFFF', 44)
        bolt_pts = [(70, -90), (40, -40), (62, -40), (40, 10), (96, -54), (72, -54), (90, -90)]
        g.poly([(x, y - 20) for x, y in bolt_pts]); g.fill(GOLD)
    c = I.at('cure', .5)
    with sat(g, 740, 960, out_back(c)):
        g.pill(0, 0, 260, 70, '#3A5A5E', 'CURE', '#FFFFFF', 40)
        g.ctx.move_to(-140, 30); g.ctx.line_to(140, -30); g.stroke(CORAL, 12)


def s13(g, u, I):         # the question: COLD or WARM finish, Volt thinking, Not medical advice
    for x, lab, which in ((280, 'COLD', 'cold'), (700, 'WARM', 'warm')):
        hot = I.at('cold', .5) if which == 'cold' else .0
        with sat(g, x, 800, lerp(1, 1.06, hot)):
            g.card(-170, -200, 340, 380, DEEP, 36, border=ICE if which == 'cold' and hot > .5 else '#1E6B6E')
            if which == 'cold':
                snowflake(g, 0, -40, 80, ICE, 1, I.t * .3)
            else:
                for k in range(3):
                    pts = [(-50 + k * 50 + 12 * math.sin(j * .8 + I.t * 2), -100 + j * 14) for j in range(10)]
                    g.smooth(pts); g.stroke(WARM, 10)
            g.text(0, 140, lab, 44, '#FFFFFF')
    mascots.draw(g, 'volt', CX, 1080, 190, I.t, 'think')
    g.qmark(CX + 120, 990, 90, GOLD, a=.5 + .5 * math.sin(I.t * 4))
    g.rrect(CX - 170, 532, 340, 50, 25); g.fill(INK, .8)
    g.text(CX, 567, 'Not medical advice', 30, '#FFFFFF', which='body', a=.9)


SHOTS = {0: s0, 1: s1, 2: s2, 3: s3, 4: s4, 5: s5, 6: s6, 7: s7, 8: s8, 9: s9, 10: s10, 11: s11, 12: s12, 13: s13}
