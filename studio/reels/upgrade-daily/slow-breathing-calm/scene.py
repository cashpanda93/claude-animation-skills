"""Upgrade Daily #4: Why slow breathing calms you. Visual zone y 560-1180, centre x 490, art inside x 100-955."""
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
LUNG = '#F4A3B4'
HEART = '#FF5D73'
NERVE = '#FFE08A'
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


def ring(g, x, y, r, frac, col, w=22, start=0.0, a=1.0):
    if frac <= 0:
        return
    g.ctx.new_sub_path()
    g.ctx.arc(x, y, r, -math.pi / 2 + start * math.tau, -math.pi / 2 + (start + frac) * math.tau)
    g.stroke(col, w, a)


def lungs(g, x, y, s, fill=.5, t=0.0):
    """Two lung lobes with a trachea; fill 0..1 inflates them."""
    k = lerp(.82, 1.08, fill)
    with sat(g, x, y, s):
        g.glow(0, 20, 260 * k, LUNG, .25)
        for side in (-1, 1):
            with g.at(side * 28, -60, 1, sx=side * k, sy=k):
                g.ctx.move_to(0, -20)
                g.ctx.curve_to(60, -80, 150, -20, 160, 100)
                g.ctx.curve_to(168, 200, 120, 250, 60, 240)
                g.ctx.curve_to(20, 236, 0, 200, 0, 140)
                g.ctx.close_path()
                g.paint(g.vgrad(-80, 250, [(0, shade(LUNG, .15)), (1, shade(LUNG, -.22))]))
                for j in range(3):
                    g.ctx.move_to(10, 20 + j * 30); g.ctx.curve_to(50, 40 + j * 40, 80, 70 + j * 40, 110, 80 + j * 50)
                g.stroke(shade(LUNG, -.35), 5, .6)
        g.rrect(-16, -190, 32, 140, 14); g.fill('#E8D6DA')
        for j in range(5):
            g.rrect(-20, -180 + j * 26, 40, 8, 4); g.fill(shade(LUNG, -.2), .7)
        g.ctx.move_to(0, -60); g.ctx.line_to(-30, -20); g.ctx.move_to(0, -60); g.ctx.line_to(30, -20)
        g.stroke('#E8D6DA', 14)


def heart(g, x, y, s, beat=0.0, col=HEART):
    sc = s * (1 + .08 * beat)
    with sat(g, x, y, sc):
        g.glow(0, 0, 150, col, .3 + .3 * beat)
        g.ctx.move_to(0, 70)
        g.ctx.curve_to(-120, -10, -90, -110, 0, -60)
        g.ctx.curve_to(90, -110, 120, -10, 0, 70)
        g.ctx.close_path()
        g.paint(g.rgrad(-30, -40, 140, [(0, shade(col, .3)), (1, shade(col, -.2))]))
        g.ctx.move_to(-50, -50); g.ctx.curve_to(-70, -40, -70, -10, -60, 0); g.stroke('#FFFFFF', 8, .5)


def beat_at(t, rate):
    """0..1 pulse that peaks once per beat at the given beats-per-second."""
    ph = (t * rate) % 1
    return math.exp(-((ph - .1) / .06) ** 2)


def ecg(g, x0, x1, y, t, gaps, col=TEAL, amp=70, w=6, a=1.0, scroll=True):
    """ECG strip: spikes at cumulative positions given by gaps (in px)."""
    xs, x = [], x0 + 30
    off = (t * 120) % gaps[0] if scroll else 0
    i = 0
    while x < x1 + 200:
        xs.append(x - off)
        x += gaps[i % len(gaps)]
        i += 1
    g.ctx.move_to(x0, y)
    for sx in xs:
        if sx < x0 or sx > x1 - 40:
            continue
        g.ctx.line_to(sx - 16, y)
        g.ctx.line_to(sx - 8, y + amp * .15)
        g.ctx.line_to(sx, y - amp)
        g.ctx.line_to(sx + 8, y + amp * .35)
        g.ctx.line_to(sx + 18, y)
    g.ctx.line_to(x1, y)
    g.stroke(col, w, a)


def ribbon(g, x0, y0, x1, y1, p, t, col=TEAL, w=18):
    """A soft breath ribbon from (x0, y0) toward (x1, y1), drawn to fraction p."""
    if p <= 0:
        return
    n = 40
    pts = []
    for k in range(int(n * p) + 1):
        f = k / n
        pts.append((lerp(x0, x1, f), lerp(y0, y1, f) + 26 * math.sin(f * 7 - t * 3) * f))
    if len(pts) > 1:
        g.smooth(pts); g.stroke(col, w, .35)
        g.smooth(pts); g.stroke('#FFFFFF', w * .3, .5)


def watch(g, x, y, r, n, p, t, col=TEAL):
    """A one-minute dial with n breath ticks lighting up in turn to fraction p."""
    g.circle(x, y, r + 26); g.fill('#E8F1F2')
    g.circle(x, y, r); g.fill(INK)
    g.rrect(x - 24, y - r - 60, 48, 34, 8); g.fill('#B8C4C6')
    for k in range(n):
        a = -math.pi / 2 + k / n * math.tau
        lit = clamp(p * n - k)
        g.circle(x + math.cos(a) * r * .8, y + math.sin(a) * r * .8, r * .07); g.fill(col if lit > 0 else '#1E4E52')
    a = -math.pi / 2 + p * math.tau
    g.ctx.move_to(x, y); g.ctx.line_to(x + math.cos(a) * r * .62, y + math.sin(a) * r * .62); g.stroke('#FFFFFF', 8)
    g.circle(x, y, 10); g.fill('#FFFFFF')


def pedal(g, x, y, s, press=0.0):
    """A car brake pedal: floor plate, hinged arm, wide rubber pad."""
    with sat(g, x, y, s):
        g.rrect(-120, 120, 240, 30, 12); g.fill('#3A4A50')
        g.circle(60, 118, 18); g.fill('#7C8A90')
        with g.at(60, 118, 1, rot=-.15 + .35 * press):
            g.ctx.move_to(0, 0); g.ctx.curve_to(-20, -80, -60, -130, -80, -170); g.stroke('#7C8A90', 22)
            with g.at(-80, -175, 1, rot=-.5):
                g.rrect(-80, -40, 160, 80, 22); g.fill('#B8C4C6')
                for j in range(4):
                    g.rrect(-62, -28 + j * 16, 124, 8, 4); g.fill('#3A4A50')
        g.text(0, 200, 'BRAKE', 32, '#FFFFFF', which='body')


# ---------------------------------------------------------------- shots
def s0(g, u, I):          # poster: lungs breathe a long ribbon out toward a heart whose beats spread wider
    lungs(g, 290, 850, 1.1, fill=lerp(.85, .3, ease(prog(u, 0, 3.0))), t=I.t)
    ribbon(g, 370, 690, 730, 760, clamp(.8 + .2 * ease(prog(u, 0, 1.5))), I.t, w=28)
    heart(g, 760, 830, 1.15, beat_at(I.t, .9))
    g.rrect(140, 1050, 800, 120, 26); g.fill(INK, .75)
    ecg(g, 160, 920, 1125, I.t, [190, 240, 300, 370], TEAL, 55, 7, scroll=False)
    g.pill(760, 990, 210, 56, GOLD, 'SLOWER', INK, 30)
    mascots.draw(g, 'volt', 880, 660, 120, I.t, 'sleep')


def s1(g, u, I):          # inhale: lungs fill, the heart's beats bunch up, FASTER
    f = ease(prog(I.t - I.word('breathe'), 0, 1.6))
    lungs(g, 300, 860, .95, fill=f, t=I.t)
    g.arrow(300, 640, 300, 700, TEAL, 10, 28, a=1 - f * .5)
    q = I.at('speeds', .5)
    heart(g, 740, 800, .9, beat_at(I.t, lerp(.9, 1.6, q)))
    g.rrect(140, 1050, 800, 120, 26); g.fill(INK, .7)
    ecg(g, 160, 920, 1110, I.t, [lerp(250, 150, q)], CORAL if q > .5 else TEAL, 55)
    with sat(g, 740, 980, out_back(q)):
        g.pill(0, 0, 200, 60, CORAL, 'FASTER', INK, 30)
    badge(g, I, 'STRONG', stem='speeds')


def s2(g, u, I):          # exhale: lungs empty, beats spread out, SLOWER
    f = ease(prog(I.t - I.word('breathe'), 0, 1.6))
    lungs(g, 300, 860, .95, fill=1 - f, t=I.t)
    ribbon(g, 330, 700, 600, 660, f, I.t)
    q = I.at('slows', .6)
    heart(g, 740, 800, .9, beat_at(I.t, lerp(1.6, .8, q)))
    g.rrect(140, 1050, 800, 120, 26); g.fill(INK, .7)
    ecg(g, 160, 920, 1110, I.t, [lerp(150, 290, q)], TEAL, 55)
    with sat(g, 740, 980, out_back(q)):
        g.pill(0, 0, 200, 60, TEAL, 'SLOWER', INK, 30)
    badge(g, I, 'STRONG', stem='slows')


def s3(g, u, I):          # the vagus nerve runs from the brain down to the heart; a brake pedal presses
    g.blob(300, 700, 90, '#F4A3B4')
    for j in range(4):
        g.ctx.move_to(240 + j * 30, 650); g.ctx.curve_to(250 + j * 30, 680, 230 + j * 30, 700, 255 + j * 30, 730)
    g.stroke(shade('#F4A3B4', -.3), 5, .7)
    g.text(420, 690, 'BRAIN', 28, '#FFFFFF', which='body', align='l', a=.85)
    p = I.at('vagus', 1.2)
    pts = [(300, 780), (330, 860), (280, 940), (340, 1010), (420, 1060)]
    n = max(2, int(2 + p * 3))
    g.smooth(pts[:n]); g.stroke(NERVE, 12)
    g.glow(*pts[n - 1], 50, NERVE, .6 * p)
    for k in range(4):
        ph = (I.t * .8 + k / 4) % 1
        idx = ph * (n - 1)
        a, b = pts[int(idx)], pts[min(int(idx) + 1, n - 1)]
        fr = idx - int(idx)
        g.circle(lerp(a[0], b[0], fr), lerp(a[1], b[1], fr), 8); g.fill('#FFFFFF', p * math.sin(ph * math.pi))
    br = I.at('brake', .5)
    heart(g, 480, 1060, .65, beat_at(I.t, lerp(1.4, .8, br)))
    pedal(g, 760, 860, 1.1, press=br)
    with sat(g, 160, 860, out_back(I.at('nerve', .5))):
        g.pill(0, 0, 150, 52, NERVE, 'VAGUS', INK, 26)
    badge(g, I, 'STRONG', stem='vagus')


def s4(g, u, I):          # a one-minute dial with 12 to 20 breath ticks
    p = ease(prog(I.t - I.word('twelve'), -.3, 2.0))
    watch(g, CX - 80, 900, 220, 16, p, I.t)
    with sat(g, 820, 760, out_back(I.at('twelve', .5))):
        g.pill(0, 0, 230, 70, TEAL, '12-20', INK, 40)
    g.text(820, 830, 'breaths / min', 30, '#FFFFFF', which='body', a=.85)
    mascots.draw(g, 'volt', 820, 1040, 150, I.t, 'idle')
    badge(g, I, 'STRONG', stem='rest')


def s5(g, u, I):          # the same dial with fewer than ten slow ticks
    p = ease(prog(I.t - I.word('slow'), 0, 2.6))
    watch(g, CX - 80, 900, 220, 6, p, I.t, col=GOLD)
    with sat(g, 820, 760, out_back(I.at('fewer', .5))):
        g.pill(0, 0, 230, 70, GOLD, 'UNDER 10', INK, 34)
    g.text(820, 830, 'breaths / min', 30, '#FFFFFF', which='body', a=.85)
    mascots.draw(g, 'volt', 820, 1040, 150, I.t, 'sleep')
    badge(g, I, 'STRONG', stem='slow')


def s6(g, u, I):          # heart-rate traces: small ripples with fast breathing, big swells with slow breathing
    x0, x1 = 150, 900
    g.rrect(120, 640, 840, 230, 26); g.fill(INK, .7)
    g.rrect(120, 900, 840, 270, 26); g.fill(INK, .7)
    g.text(150, 690, 'FAST BREATHING', 28, '#FFFFFF', which='body', align='l', a=.8)
    g.text(150, 950, 'SLOW BREATHING', 28, TEAL, which='body', align='l')
    pts = [(lerp(x0, x1, k / 80), 790 + 14 * math.sin(k / 80 * 28 + I.t * 3)) for k in range(81)]
    g.smooth(pts); g.stroke('#FFFFFF', 6, .7)
    q = I.at('bigger', 1.0)
    pts = [(lerp(x0, x1, k / 80), 1060 + lerp(14, 80, q) * math.sin(k / 80 * 9 + I.t * 1.2)) for k in range(81)]
    g.smooth(pts); g.stroke(TEAL, 8)
    if q > .5:
        g.arrow(880, 1060, 880, 990, GOLD, 6, 18, a=q)
        g.arrow(880, 1060, 880, 1130, GOLD, 6, 18, a=q)
    badge(g, I, 'STRONG', stem='studies')


def s7(g, u, I):          # Volt calm on a cushion, a calm meter sliding from tense to calm
    p = I.at('calmer', 1.0)
    g.ellipse(CX - 120, 1100, 180, 40); g.fill('#2E8C85')
    mascots.draw(g, 'volt', CX - 120, 960, 230, I.t, 'sleep' if p > .4 else 'idle')
    for k in range(3):
        r = 120 + k * 60 + 20 * math.sin(I.t * 1.2 + k)
        g.ctx.new_sub_path(); g.ctx.arc(CX - 120, 940, r, 0, math.tau); g.stroke(TEAL, 3, .25 * p)
    x, y0, y1 = 790, 700, 1120
    g.rrect(x - 40, y0, 80, y1 - y0, 40)
    g.paint(g.vgrad(y0, y1, [(0, CORAL), (.5, GOLD), (1, TEAL)]))
    yy = lerp(y0 + 50, y1 - 50, ease(p))
    g.circle(x, yy, 46); g.fill('#FFFFFF'); g.circle(x, yy, 30); g.fill(INK)
    g.text(x + 70, y0 + 30, 'TENSE', 28, CORAL, which='body', align='l')
    g.text(x + 70, y1 - 10, 'CALM', 28, TEAL, which='body', align='l')
    badge(g, I, 'MIXED', stem='report')


def s8(g, u, I):          # twelve trial cards, then a stress bar that drops a modest notch
    for j in range(12):
        p = clamp(I.at('twelve', 1.2) * 1.4 - j * .07)
        x = 160 + (j % 6) * 72
        y = 700 + (j // 6) * 120
        with sat(g, x, y, out_back(p)):
            g.card(-28, -46, 56, 92, '#E8F1F2', 10)
            for k in range(3):
                g.rrect(-18, -26 + k * 18, 36 - (k % 2) * 10, 6, 3); g.fill(TEAL, .8)
    with sat(g, 380, 1000, out_back(I.at('pooled', .5))):
        g.pill(0, 0, 220, 56, TEAL, '12 TRIALS', INK, 28)
    base = 1150
    q = I.at('eased', 1.0)
    for j, (lab, h, col) in enumerate((('BEFORE', 360, CORAL), ('AFTER', lerp(360, 290, q), GOLD))):
        x = 690 + j * 160
        g.rrect(x - 55, base - h, 110, h, 18); g.fill(col)
        g.text(x, base + 40, lab, 26, '#FFFFFF', which='body')
    g.text(770, 760, 'STRESS', 30, '#FFFFFF', which='body', a=.85)
    m = I.at('modestly', .5)
    with sat(g, 850, 820, out_back(m)):
        g.pill(0, 0, 200, 52, GOLD, 'MODEST', INK, 26)
    badge(g, I, 'MIXED', stem='pooled')


def s9(g, u, I):          # a single small study clipboard and a sighing Volt
    with sat(g, 300, 880, out_back(I.at('small', .5))):
        g.card(-150, -200, 300, 400, '#E8F1F2', 24)
        g.rrect(-50, -218, 100, 40, 10); g.fill('#7C8A90')
        for k in range(6):
            g.rrect(-110, -130 + k * 44, 220 - (k % 3) * 50, 14, 7); g.fill(TEAL, .75)
        g.text(0, 170, '1 STUDY', 34, INK)
    s = I.at('sigh', .8)
    mascots.draw(g, 'volt', 720, 940, 220, I.t, 'sleep' if s > .3 else 'idle')
    ribbon(g, 720, 860, 900, 700, s, I.t)
    with sat(g, 720, 1130, out_back(s)):
        g.pill(0, 0, 260, 60, CORAL, 'CYCLIC SIGH', INK, 30)
    badge(g, I, 'EARLY', stem='small')


def s10(g, u, I):         # the breath pattern: up, a little more up, a long slow fall; a dot traces it
    x0, x1, yb, yt = 150, 900, 1090, 700
    g.rrect(120, 660, 840, 510, 30); g.fill(INK, .65)
    pts = [(x0, yb), (x0 + 160, yt + 90), (x0 + 210, yt + 80), (x0 + 270, yt), (x1, yb)]
    g.smooth(pts); g.stroke('#1E6B6E', 12)
    f = ease(prog(I.t - I.word('deep'), 0, I.word('exhale') - I.word('deep') + 1.0))
    seg = []
    for k in range(101):
        fr = k / 100
        if fr > f:
            break
        if fr < .2:
            seg.append((lerp(x0, x0 + 160, fr / .2), lerp(yb, yt + 90, ease(fr / .2))))
        elif fr < .3:
            q = (fr - .2) / .1
            seg.append((lerp(x0 + 160, x0 + 270, q), lerp(yt + 90, yt, ease(q))))
        else:
            q = (fr - .3) / .7
            seg.append((lerp(x0 + 270, x1, q), lerp(yt, yb, ease(q))))
    if len(seg) > 1:
        g.smooth(seg); g.stroke(TEAL, 12)
        g.glow(*seg[-1], 50, TEAL, .6); g.circle(*seg[-1], 16); g.fill('#FFFFFF')
    for stem, lab, x, y, col in (('deep', 'IN', x0 + 90, yt + 120, TEAL), ('sip', 'SIP', x0 + 240, yt - 40, TEAL),
                                 ('exhale', 'LONG OUT', 680, 860, GOLD)):
        with sat(g, x, y, out_back(I.at(stem, .5))):
            g.pill(0, 0, 60 + len(lab) * 22, 52, col, lab, INK, 26)
    badge(g, I, 'EARLY', stem='deep')


def s11(g, u, I):         # mood change bars: meditation vs cyclic sighing, sighing higher
    base = 1110
    g.ctx.move_to(170, base); g.ctx.line_to(880, base); g.stroke('#FFFFFF', 4, .6)
    for j, (lab, h, col, stem) in enumerate((('MEDITATION', 170, SKY, 'month'), ('CYCLIC SIGH', 300, TEAL, 'lifted'))):
        x = 340 + j * 340
        p = I.at(stem, 1.0)
        hh = h * out_back(p)
        g.rrect(x - 85, base - hh, 170, hh, 22); g.fill(col)
        g.text(x, base + 44, lab, 28, '#FFFFFF', which='body')
    g.text(CX, 700, 'MOOD BOOST', 30, '#FFFFFF', which='body', a=.85)
    with sat(g, 230, 690, out_back(I.at('five', .5))):
        g.pill(0, 0, 200, 52, GOLD, '5 MIN / DAY', INK, 24)
    with sat(g, 760, 690, out_back(I.at('month', .5))):
        g.pill(0, 0, 170, 52, GOLD, '1 MONTH', INK, 24)
    badge(g, I, 'EARLY', stem='lifted')


def s12(g, u, I):         # echo of the hook: lungs breathe out, the heart follows with slower beats
    f = ease(prog(u, 0, 3.0))
    lungs(g, 300, 860, .9, fill=1 - f, t=I.t)
    ribbon(g, 360, 720, 740, 760, f, I.t)
    fo = I.at('follows', .8)
    heart(g, 740, 840, .95 + .1 * fo, beat_at(I.t, lerp(1.3, .8, fo)))
    for k in range(6):
        ang = k / 6 * math.tau + I.t * .5
        g.sparkle(740 + math.cos(ang) * 170 * fo, 840 + math.sin(ang) * 130 * fo, 10, '#FFFFFF', fo)
    g.rrect(140, 1060, 800, 110, 26); g.fill(INK, .7)
    ecg(g, 160, 920, 1115, I.t, [lerp(160, 300, f)], TEAL, 50)


def s13(g, u, I):         # try it now: a breathing circle grows and shrinks, Volt follows along
    ph = (math.sin(I.t * 1.1) + 1) / 2
    r = lerp(140, 230, ph)
    g.glow(CX, 860, r * 1.5, TEAL, .3)
    g.circle(CX, 860, r); g.fill(DEEP, .9)
    g.ctx.new_sub_path(); g.ctx.arc(CX, 860, r, 0, math.tau); g.stroke(TEAL, 8)
    g.text(CX, 875, 'BREATHE IN' if math.cos(I.t * 1.1) > 0 else 'BREATHE OUT', 34, '#FFFFFF', which='body')
    mascots.draw(g, 'volt', 830, 1070, 160, I.t, 'think' if I.at('change') > .3 else 'sleep')
    g.qmark(150, 1050, 100, GOLD, a=I.at('change', .5) * (.5 + .5 * math.sin(I.t * 4)))
    g.rrect(CX - 170, 532, 340, 50, 25); g.fill(INK, .8)
    g.text(CX, 567, 'Not medical advice', 30, '#FFFFFF', which='body', a=.9)


SHOTS = {0: s0, 1: s1, 2: s2, 3: s3, 4: s4, 5: s5, 6: s6, 7: s7, 8: s8, 9: s9, 10: s10, 11: s11, 12: s12, 13: s13}
