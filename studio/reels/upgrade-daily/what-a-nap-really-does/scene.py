"""Upgrade Daily #2: What a nap really does. Visual zone y 560-1180, centre x 490, art inside x 100-955."""
import math
from contextlib import contextmanager

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, shade

CX = 490
TEAL = '#2EF2D0'
GOLD = '#FFC857'
CORAL = '#FF9A7A'
SUN = '#FFD24A'
INK = '#021A1C'
DEEP = '#0B3D42'
NIGHT = '#0A1F3A'
SKY = '#5C7BA8'
PILLOW = '#E8F1F2'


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
    """Arc of a ring from start to start+frac (turns, 0 = 12 o'clock)."""
    if frac <= 0:
        return
    g.ctx.new_sub_path()
    g.ctx.arc(x, y, r, -math.pi / 2 + start * math.tau, -math.pi / 2 + (start + frac) * math.tau)
    g.stroke(col, w, a)


def timer(g, x, y, r, frac, t, col=TEAL, over=0.0, label=None, track='#123E42'):
    """Nap timer: a dark disc, a track ring, a teal arc for frac, a gold overrun arc."""
    g.glow(x, y, r * 1.6, col, .25)
    g.circle(x, y, r * .86)
    g.paint(g.rgrad(x - r * .3, y - r * .3, r * 1.3, [(0, shade(INK, .14)), (1, INK)]))
    ring(g, x, y, r, 1.0, track, w=r * .12)
    ring(g, x, y, r, frac, col, w=r * .12)
    if over > 0:
        ring(g, x, y, r, over, GOLD, w=r * .12, start=frac)
    end = frac + over
    a = -math.pi / 2 + end * math.tau
    g.circle(x + math.cos(a) * r, y + math.sin(a) * r, r * .09); g.fill('#FFFFFF')
    if label:
        g.text(x, y + r * .16, label, r * .42, '#FFFFFF')


def zz(g, x, y, t, a=1.0, s=1.0):
    """Three Zs drifting up and fading."""
    for k in range(3):
        ph = (t * .45 + k / 3) % 1
        g.text(x + 40 * s * ph + k * 6, y - 120 * s * ph, 'z' if k % 2 else 'Z', (34 + 18 * k) * s, '#FFFFFF',
               a=a * math.sin(ph * math.pi))


def pillow(g, x, y, s=1.0, col=PILLOW):
    with sat(g, x, y, s):
        g.shadow(0, 58, 190, 18, .3)
        g.ctx.move_to(-190, -40)
        g.ctx.curve_to(-120, -70, 120, -70, 190, -40)
        g.ctx.curve_to(215, 0, 215, 20, 190, 50)
        g.ctx.curve_to(120, 75, -120, 75, -190, 50)
        g.ctx.curve_to(-215, 20, -215, 0, -190, -40)
        g.paint(g.vgrad(-60, 70, [(0, '#FFFFFF'), (1, shade(col, -.12))]))
        g.ctx.move_to(-120, 10); g.ctx.curve_to(-60, 30, 60, 30, 120, 10); g.stroke(shade(col, -.2), 4, .6)


def meter(g, x, y, w, h, lvl, col=TEAL, label=None):
    """Vertical charge meter with a cap."""
    g.rrect(x - w / 2, y - h, w, h, 18); g.fill(INK, .9)
    g.rrect(x - w / 2, y - h, w, h, 18); g.stroke(col, 5, .8)
    g.rrect(x - w * .2, y - h - 18, w * .4, 18, 6); g.fill('#7C8A90')
    fh = (h - 16) * clamp(lvl)
    if fh > 1:
        g.rrect(x - w / 2 + 8, y - 8 - fh, w - 16, fh, 12)
        g.paint(g.vgrad(y - h, y, [(0, '#7DFFE9'), (1, '#12B89C')]) if col == TEAL else g.vgrad(y - h, y, [(0, shade(col, .3)), (1, col)]))
    if label:
        g.text(x, y + 46, label, 30, '#FFFFFF', which='body')


def silhouette(g, x, y, h, col='#0F2E33', a=1.0, cap=False):
    """Faceless person silhouette, (x, y) = feet centre."""
    s = h / 600
    with g.at(x, y, s, alpha=a):
        g.rrect(-80, -440, 160, 260, 70); g.fill(col)
        g.rrect(-70, -230, 140, 230, 40); g.fill(col)
        g.blob(0, -520, 70, col, grad=False)
        if cap:
            g.rrect(-78, -598, 156, 44, 18); g.fill(shade(col, .25))
            g.rrect(-90, -566, 120, 14, 6); g.fill(shade(col, .25))


def plane(g, x, y, s, t=0.0, col='#E8F1F2'):
    with sat(g, x, y, s):
        g.ctx.move_to(-220, 0)
        g.ctx.curve_to(-200, -40, 160, -40, 220, -6)
        g.ctx.curve_to(240, 6, 230, 22, 200, 26)
        g.ctx.line_to(-200, 26)
        g.ctx.close_path()
        g.paint(g.vgrad(-40, 30, [(0, '#FFFFFF'), (1, shade(col, -.2))]))
        g.poly([(-20, 0), (60, 0), (-60, 120), (-110, 120)]); g.fill(shade(col, -.25))
        g.poly([(-170, -10), (-130, -10), (-180, -90), (-210, -90)]); g.fill(shade(col, -.25))
        for k in range(7):
            g.circle(-120 + k * 38, -6, 7); g.fill(SKY)
        g.ctx.move_to(170, -22); g.ctx.curve_to(190, -26, 206, -18, 212, -8); g.stroke(NIGHT, 8)
        g.circle(230 + 10 * math.sin(t * 20), 6, 4); g.fill(CORAL, .5 + .5 * math.sin(t * 6))


def alarm(g, x, y, s, t, ring_=0.0):
    shake = math.sin(t * 40) * .12 * ring_
    with sat(g, x, y, s, rot=shake):
        for side in (-1, 1):
            g.circle(side * 52, -78, 30); g.fill(GOLD)
        g.circle(0, 0, 92); g.fill(CORAL)
        g.circle(0, 0, 74); g.fill('#FFFFFF')
        g.ctx.move_to(0, 0); g.ctx.line_to(0, -50); g.stroke(INK, 9)
        g.ctx.move_to(0, 0); g.ctx.line_to(34, 10); g.stroke(INK, 9)
        for side in (-1, 1):
            g.ctx.move_to(side * 50, 80); g.ctx.line_to(side * 66, 108); g.stroke(CORAL, 12)
    if ring_ > .1:
        for side in (-1, 1):
            for k in range(2):
                r = (110 + k * 26) * s
                g.ctx.new_sub_path()
                g.ctx.arc(x, y, r, (-.5 + side * .32) * math.pi - .25, (-.5 + side * .32) * math.pi + .25)
                g.stroke(GOLD, 7, ring_ * .8)


def stopwatch(g, x, y, s, frac):
    with sat(g, x, y, s):
        g.rrect(-16, -118, 32, 26, 6); g.fill('#B8C4C6')
        g.circle(0, 0, 92); g.fill('#E8F1F2')
        g.circle(0, 0, 76); g.fill(INK)
        ring(g, 0, 0, 62, frac, TEAL, w=14)
        a = -math.pi / 2 + frac * math.tau
        g.ctx.move_to(0, 0); g.ctx.line_to(math.cos(a) * 58, math.sin(a) * 58); g.stroke('#FFFFFF', 7)


def bolt(g, x, y, s, col=GOLD):
    with sat(g, x, y, s):
        g.poly([(14, -80), (-40, 14), (0, 14), (-18, 84), (44, -16), (4, -16)])
        g.fill(col)


def smiley(g, x, y, s, col=TEAL):
    with sat(g, x, y, s):
        g.circle(0, 0, 70); g.fill(col)
        g.circle(-24, -16, 9); g.fill(INK); g.circle(24, -16, 9); g.fill(INK)
        g.ctx.arc(0, 4, 36, .15 * math.pi, .85 * math.pi); g.stroke(INK, 9)


def bed(g, x0, y, w, col='#3A5A5E', blanket='#2E8C85'):
    g.rrect(x0, y, w, 100, 24); g.fill(col)
    g.rrect(x0, y + 90, 26, 80, 10); g.fill('#26383A'); g.rrect(x0 + w - 26, y + 90, 26, 80, 10); g.fill('#26383A')
    g.rrect(x0 + 24, y - 54, 130, 70, 32); g.fill('#F2F7F6')
    g.rrect(x0 + 190, y - 60, w - 190, 90, 38); g.fill(blanket)


# ---------------------------------------------------------------- shots
def s0(g, u, I):          # poster: Volt asleep on a pillow inside a nap timer; the long overrun glows gold
    r = 300
    x, y = CX, 900
    frac = .28
    over = .42 * I.at('long', 1.0)
    timer(g, x, y, r, frac * clamp(.7 + .3 * ease(prog(u, 0, 1.2))), I.t, over=over)
    ring(g, x, y, r, .42, GOLD, w=r * .12, start=frac, a=.45)
    pillow(g, x, y + 130, 1.0)
    mascots.draw(g, 'volt', x, y, 230, I.t, 'sleep')
    zz(g, x + 90, y - 120, I.t, s=1.2)
    p = 1.0
    with sat(g, x - 250, y - 230, out_back(p)):
        g.pill(0, 0, 190, 62, TEAL, 'SHORT', INK, 32)
    q = clamp(.85 + .15 * I.at('backfire', .5))
    with sat(g, x + 250, y + 230, out_back(q)):
        g.pill(0, 0, 190, 62, GOLD, 'TOO LONG', INK, 30)


def s1(g, u, I):          # three benefits pop in on their words: alertness, mood, reaction time
    items = (('alertness', 'ALERT', 225), ('mood', 'MOOD', CX), ('reaction', 'REACTION', 755))
    for stem, lab, x in items:
        p = I.at(stem, .5)
        with sat(g, x, 880, lerp(.4, 1, out_back(p)), alpha=clamp(p * 2)):
            g.card(-115, -170, 230, 330, DEEP, 34, border=TEAL)
            if stem == 'alertness':
                bolt(g, 0, -30, 1.2)
            elif stem == 'mood':
                smiley(g, 0, -30, 1.0)
            else:
                stopwatch(g, 0, -30, .9, ease(prog(I.t - I.word('reaction'), 0, 1.5)) * .8)
            g.text(0, 118, lab, 32, '#FFFFFF', which='body')
    mascots.draw(g, 'volt', CX, 1150, 120, I.t, 'wow' if I.at('reaction') > .5 else 'idle')
    badge(g, I, 'STRONG', stem='lift')


def s2(g, u, I):          # ten-minute timer, then an alertness meter that jumps right away
    p = ease(prog(I.t - I.word('ten'), 0, 1.0))
    timer(g, 330, 870, 190, p * (10 / 60), I.t, label='10 min')
    q = I.at('helped', .9)
    meter(g, 760, 1080, 130, 380, lerp(.25, .9, q), label='ALERTNESS')
    if q > .5:
        g.arrow(640, 900, 680, 860, TEAL, 10, 26)
        for k in range(3):
            g.sparkle(760 + 80 * math.cos(I.t * 2 + k * 2), 720 + 30 * math.sin(I.t * 2 + k * 2), 12, '#FFFFFF', q)
    with sat(g, 200, 1110, out_back(I.at('lab', .5))):
        g.rrect(-60, -76, 120, 152, 14); g.fill('#E8F1F2')
        g.rrect(-26, -88, 52, 22, 8); g.fill('#7C8A90')
        for k in range(4):
            g.rrect(-42, -40 + k * 26, 84 - (k % 2) * 26, 10, 5); g.fill(TEAL, .7)
    badge(g, I, 'STRONG', stem='lab')


def s3(g, u, I):          # a timeline: the boost glows from the nap out to about 2.5 hours
    x0, x1, y = 150, 860, 960
    g.ctx.move_to(x0, y); g.ctx.line_to(x1, y); g.stroke('#FFFFFF', 5, .6)
    for h in range(4):
        x = lerp(x0, x1, h / 3)
        g.ctx.move_to(x, y - 14); g.ctx.line_to(x, y + 14); g.stroke('#FFFFFF', 4, .6)
        g.text(x, y + 62, f'{h} h', 32, '#FFFFFF', which='body', a=.85)
    f = ease(prog(I.t - I.word('boost'), 0, 2.2)) * (2.5 / 3)
    xe = lerp(x0, x1, f)
    if f > 0:
        g.rrect(x0, y - 120, xe - x0, 90, 30)
        g.paint(g.lgrad(x0, 0, x1, 0, [(0, '#7DFFE9'), (1, '#12B89C')]))
        g.glow(xe, y - 75, 90, TEAL, .5)
    with sat(g, x0 + 10, y - 220, .9):
        pillow(g, 0, 40, .35)
        mascots.draw(g, 'volt', 0, 10, 110, I.t, 'sleep')
    mascots.draw(g, 'volt', clamp(xe, x0 + 120, x1), y - 230, 130, I.t, 'wow' if f > .5 else 'idle')
    p = I.at('half', .6)
    with sat(g, lerp(x0, x1, 2.5 / 3), 1110, out_back(p)):
        g.pill(0, 0, 240, 70, GOLD, '~2.5 h', INK, 38)
    badge(g, I, 'EARLY', stem='lasted')


def s4(g, u, I):          # sleep stages as a staircase: a dot sinks from light sleep down to deep sleep
    steps = [('AWAKE', 660), ('LIGHT', 820), ('DEEP', 1040)]
    x0, x1 = 150, 880
    g.rrect(x0 - 20, 980, x1 - x0 + 40, 140, 24); g.fill('#123E5A', .7)
    for lab, y in steps:
        g.ctx.move_to(x0, y); g.ctx.line_to(x1, y); g.stroke('#FFFFFF', 2, .25, dash=[10, 12])
        g.text(x0 + 10, y - 16, lab, 30, '#FFFFFF', which='body', align='l', a=.9)
    f = ease(prog(u, .2, 3.2))
    pts = [(x0, 660), (x0 + 120, 660), (x0 + 180, 820), (x0 + 420, 820), (x0 + 480, 1040), (x1, 1040)]
    n = max(2, int(2 + f * (len(pts) - 2)))
    seg = pts[:n]
    g.ctx.move_to(*seg[0])
    for p in seg[1:]:
        g.ctx.line_to(*p)
    g.stroke(TEAL, 10)
    px, py = seg[-1]
    g.glow(px, py, 60, TEAL, .6); g.circle(px, py, 16); g.fill('#FFFFFF')
    d = I.at('deep', .6)
    with sat(g, 760, 1150, out_back(d)):
        g.pill(0, 0, 220, 60, SKY, '30+ MIN', '#FFFFFF', 30)
    with sat(g, 740, 740, out_back(I.at('longer', .5))):
        timer(g, 0, 0, 90, .5, I.t, col=GOLD, track='#2A3A3A')
    badge(g, I, 'STRONG', stem='sink')


def s5(g, u, I):          # sleep inertia: alarm rings, Volt wakes into a fog, GROGGY
    rg = I.at('wake', .3) * (1 - I.at('groggy', .8))
    alarm(g, 230, 800, .9, I.t, ring_=clamp(rg * 1.5))
    fog = I.at('groggy', 1.0)
    mascots.draw(g, 'volt', 620, 960, 230, I.t, 'think' if fog > .3 else 'sleep')
    for k in range(5):
        ang = k / 5 * math.tau + I.t * .5
        g.cloud(620 + math.cos(ang) * 150, 880 + math.sin(ang) * 70, .9, '#C9D6D8', .55 * fog)
    p = I.at('inertia', .5)
    with sat(g, 620, 1180, out_back(p)):
        g.pill(0, 0, 250, 64, SKY, 'GROGGY', '#FFFFFF', 32)
    badge(g, I, 'STRONG', stem='groggy')


def s6(g, u, I):          # the fog drifts off as a half-hour dial fills; a sun comes out
    f = ease(prog(u, .2, 2.6))
    g.sun(780, 720, 60 * f + 1, I.t, SUN)
    timer(g, 330, 880, 170, f * .5, I.t, label='~30 min')
    mascots.draw(g, 'volt', 700, 1020, 200, I.t, 'wow' if f > .8 else 'idle')
    for k in range(4):
        cx = 690 + (k - 1.5) * 70 + f * (k - 1.5) * 120
        g.cloud(cx, 930 + (k % 2) * 60, .8, '#C9D6D8', .6 * (1 - f))
    badge(g, I, 'STRONG', stem='often')


def s7(g, u, I):          # a long-haul jet over a night ocean; two faceless pilots in the cockpit window
    g.rrect(110, 610, 845, 560, 36)
    g.paint(g.vgrad(610, 1170, [(0, NIGHT), (1, '#123E5A')]))
    with g.clip_rect(110, 610, 845, 560, 36):
        for k in range(18):
            g.circle(130 + (k * 97) % 800, 640 + (k * 53) % 260, 2.5); g.fill('#FFFFFF', .4 + .4 * math.sin(I.t * 3 + k))
        g.moon(820, 690, 34)
        for k in range(6):
            yy = 1060 + k * 22
            g.ctx.move_to(110, yy)
            for xx in range(110, 960, 40):
                g.ctx.line_to(xx, yy + 6 * math.sin(xx * .03 + I.t * 2 + k))
            g.stroke('#2E6E8E', 3, .5)
        dx = 40 * math.sin(I.t * .6)
        plane(g, 540 + dx, 800, 1.2, I.t)
    p = I.at('pilots', .6)
    with sat(g, 300, 1100, out_back(p)):
        g.card(-150, -110, 300, 180, '#0E2238', 28, border=TEAL)
        silhouette(g, -60, 60, 170, '#2B5560', cap=True)
        silhouette(g, 60, 60, 170, '#2B5560', cap=True)
    with sat(g, 720, 1100, out_back(I.at('nasa', .5))):
        g.pill(0, 0, 250, 64, TEAL, 'NASA STUDY', INK, 30)
    badge(g, I, 'STRONG', stem='tested')


def s8(g, u, I):          # 40-minute rest window, 26 minutes of it asleep
    x, y, r = CX, 895, 230
    w = I.at('forty', .9)
    ring(g, x, y, r, (40 / 60) * w, '#2B5560', w=46)
    s = ease(prog(I.t - I.word('slept'), 0, 1.4))
    ring(g, x, y, r, (26 / 60) * s, TEAL, w=46, start=6 / 60)
    g.glow(x, y, r * 1.3, TEAL, .2 * s)
    g.circle(x, y, r * .78); g.fill(INK, .9)
    mascots.draw(g, 'volt', x, y + 30, 170, I.t, 'sleep' if s > .1 else 'idle')
    if s > .1:
        zz(g, x + 70, y - 70, I.t, a=s)
    with sat(g, 230, 1160, out_back(w)):
        g.pill(0, 0, 250, 60, '#2B5560', '40 MIN REST', '#FFFFFF', 28)
    with sat(g, 760, 1160, out_back(I.at('twenty', .5))):
        g.pill(0, 0, 230, 70, TEAL, '~26 min', INK, 38)
    badge(g, I, 'STRONG', stem='given')


def s9(g, u, I):          # NAP vs NO NAP panels: sleepiness spikes, twice as many without the nap
    for k, (lab, n, col) in enumerate((('NAP', 4, TEAL), ('NO NAP', 8, CORAL))):
        x0 = 120 + k * 420
        g.card(x0, 640, 400, 500, DEEP, 30, border=col)
        g.text(x0 + 200, 700, lab, 36, col)
        silhouette(g, x0 + 90, 1110, 230, '#2B5560', cap=True)
        p = ease(prog(I.t - I.word('late'), .2, 2.4))
        base = 1000
        for j in range(8):
            xx = x0 + 170 + j * 26
            g.ctx.move_to(xx, base); g.ctx.line_to(xx, base - 6); g.stroke('#FFFFFF', 4, .3)
        for j in range(n):
            q = clamp(p * n - j)
            if q <= 0:
                continue
            xx = x0 + 170 + (j * 26 if n == 8 else j * 52)
            h = (60 + 70 * ((j * 37) % 5) / 5) * out_back(q)
            g.rrect(xx - 8, base - h, 16, h, 8); g.fill(col)
    t2 = I.at('twice', .5)
    with sat(g, 740, 1180, out_back(t2)):
        g.pill(0, 0, 160, 70, GOLD, '2x', INK, 44)
    badge(g, I, 'STRONG', stem='sleepiness')


def s10(g, u, I):         # a late-afternoon nap, then Volt wide awake at night beside a 2 AM clock
    g.card(110, 620, 380, 540, '#FFD9A8', 34)
    with g.clip_rect(110, 620, 380, 540, 34):
        g.ctx.rectangle(110, 620, 380, 540)
        g.paint(g.vgrad(620, 1160, [(0, '#FFB27A'), (1, '#FFE3B0')]))
        g.sun(390, lerp(720, 820, ease(prog(u, 0, 2))), 50, I.t, '#FF9A5A')
        pillow(g, 300, 1060, .7)
        mascots.draw(g, 'volt', 300, 990, 130, I.t, 'sleep')
        zz(g, 360, 920, I.t, s=.8)
    with sat(g, 300, 680, out_back(I.at('late', .5))):
        g.pill(0, 0, 220, 56, CORAL, 'LATE NAP', INK, 28)
    q = I.at('night', .6)
    g.card(530, 620, 410, 540, '#0E2238', 34)
    with g.clip_rect(530, 620, 410, 540, 34):
        g.moon(860, 700, 34)
        bed(g, 560, 1020, 350, blanket='#1F4E6E')
        mascots.draw(g, 'volt', 735, 900 + 40 * (1 - q), 140, I.t, 'wow' if q > .3 else 'idle')
    with sat(g, 640, 720, out_back(I.at('harder', .5))):
        g.rrect(-80, -40, 160, 80, 16); g.fill(INK)
        g.text(0, 16, '2:00', 44, CORAL)
    badge(g, I, 'MIXED', stem='harder')


def s11(g, u, I):         # a balance: a full night of sleep outweighs a nap
    tilt = .22 * I.at('replaces', 1.2)
    x, y = CX, 820
    g.poly([(x - 40, 1150), (x + 40, 1150), (x, y)]); g.fill('#7C8A90')
    with g.at(x, y, 1, rot=tilt):
        g.rrect(-330, -12, 660, 24, 12); g.fill('#B8C4C6')
    for side in (-1, 1):
        px = x + side * 320 * math.cos(tilt)
        py = y + side * 320 * math.sin(tilt)
        g.ctx.move_to(px, py); g.ctx.line_to(px - 80, py + 120); g.ctx.move_to(px, py); g.ctx.line_to(px + 80, py + 120)
        g.stroke('#B8C4C6', 4)
        g.ellipse(px, py + 124, 110, 22); g.fill('#B8C4C6')
        if side < 0:
            pillow(g, px, py + 92, .35)
            g.text(px, py + 200, 'NAP', 32, '#FFFFFF', which='body')
        else:
            g.moon(px, py + 50, 50)
            g.text(px, py + 200, 'NIGHT SLEEP', 32, TEAL, which='body')
    badge(g, I, 'STRONG', stem='replaces')


def s12(g, u, I):         # echo of the hook: a short timer, the alarm, Volt wakes fully charged
    x, y, r = CX, 880, 280
    f = ease(prog(u, 0, 1.4))
    timer(g, x, y, r, .28 * f, I.t)
    wake = I.at('early', .6)
    pillow(g, x, y + 120, .9)
    mascots.draw(g, 'volt', x, y + 10 - 40 * wake, 190, I.t, 'wow' if wake > .3 else 'sleep')
    if wake < .3:
        zz(g, x + 80, y - 110, I.t)
    for k in range(8):
        ang = k / 8 * math.tau + I.t * .5
        g.sparkle(x + math.cos(ang) * 220 * wake, y + math.sin(ang) * 180 * wake, 12, '#FFFFFF', wake)
    with sat(g, x - 250, y - 240, out_back(I.at('short', .5))):
        g.pill(0, 0, 180, 60, TEAL, 'SHORT', INK, 32)
    with sat(g, x + 250, y - 240, out_back(wake)):
        g.pill(0, 0, 180, 60, GOLD, 'EARLY', INK, 32)


def s13(g, u, I):         # the question: POWER NAPPER or NAP SKIPPER, Volt thinking, Not medical advice
    for x, lab, which in ((280, 'NAPPER', 'napper'), (700, 'SKIPPER', 'skipper')):
        hot = I.at(which, .5)
        with sat(g, x, 800, lerp(1, 1.06, hot)):
            g.card(-170, -200, 340, 380, DEEP, 36, border=TEAL if hot > .5 else '#1E6B6E')
            if which == 'napper':
                pillow(g, 0, 0, .55)
                zz(g, 40, -40, I.t, s=.8)
                bolt(g, -90, -90, .5)
            else:
                mascots.draw(g, 'volt', 0, -30, 130, I.t, 'wow')
            g.text(0, 140, lab, 40, '#FFFFFF')
    mascots.draw(g, 'volt', CX, 1080, 190, I.t, 'think')
    g.qmark(CX + 120, 990, 90, GOLD, a=.5 + .5 * math.sin(I.t * 4))
    g.rrect(CX - 170, 532, 340, 50, 25); g.fill(INK, .8)
    g.text(CX, 567, 'Not medical advice', 30, '#FFFFFF', which='body', a=.9)


SHOTS = {0: s0, 1: s1, 2: s2, 3: s3, 4: s4, 5: s5, 6: s6, 7: s7, 8: s8, 9: s9, 10: s10, 11: s11, 12: s12, 13: s13}
