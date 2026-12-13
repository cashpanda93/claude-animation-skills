"""Invented Daily #20: How Wi-Fi sends data through the air. Visual zone y 520-1180, centre x 490."""
import math
import random

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, shade, mix

OR = '#FF8A1F'
CY = '#3DE8FF'
RED = '#FF4D5A'
GREEN = '#5CFF9D'
GOLD = '#FFC93C'
DARK = '#0B1320'
PAPER = '#F5EEDC'
STEEL = '#B9C4CF'
BRICK = '#B5553C'
PANEL = '#16243A'
TAU = math.tau


def sat(g, x=0, y=0, s=1.0, **kw):
    return g.at(x, y, s if abs(s) > .002 else .002, **kw)


def gizmo(g, x, y, size, t, pose='idle', look=(0, 0), a=1.0):
    mascots.draw(g, 'gizmo', x, y, size, t, pose, look, alpha=a)


def dur(I):
    st = I.spec['starts']
    return (st[I.k + 1] - st[I.k]) if I.k + 1 < len(st) else 4.0


# ------------------------------------------------------------------ props
def router(g, x, y, s, t, a=1.0, glow=1.0):
    """Sleek router, bottom centre at (x, y)."""
    with sat(g, x, y, s, alpha=a):
        g.shadow(0, 0, 170, 16, .4)
        for k, (ax, rot) in enumerate(((-110, -.22), (0, 0), (110, .22))):
            with g.at(ax, -70, 1, rot=rot):
                g.rrect(-9, -150, 18, 150, 9)
                g.paint(g.lgrad(-9, 0, 9, 0, [(0, '#2A3644'), (.5, '#5A6878'), (1, '#1E2832')]))
                g.circle(0, -150, 11); g.fill('#3A4654')
        g.rrect(-160, -84, 320, 84, 22)
        g.paint(g.lgrad(0, -84, 0, 0, [(0, '#3A4858'), (1, '#141C26')]))
        g.rrect(-160, -84, 320, 14, 7); g.fill('#56657A', .7)
        for k in range(5):
            on = .4 + .6 * (math.sin(t * 7 + k * 1.7) > -.2)
            col = CY if k < 4 else GREEN
            g.circle(-90 + k * 45, -36, 7); g.fill(col, on)
            if glow > 0:
                g.glow(-90 + k * 45, -36, 22, col, .3 * on * glow)


def rings(g, x, y, t, col=CY, r0=70, r1=520, n=5, a=1.0, speed=.45, a0=-2.5, a1=-.64, w=9):
    """Expanding radio arcs from (x, y)."""
    for k in range(n):
        ph = (t * speed + k / n) % 1
        r = lerp(r0, r1, ph)
        al = a * (1 - ph) ** .8 * min(1, ph * 6)
        if al <= .01:
            continue
        g.ctx.new_path(); g.ctx.arc(x, y, r, a0, a1)
        g.stroke(col, w + 10, al * .25)
        g.ctx.new_path(); g.ctx.arc(x, y, r, a0, a1)
        g.stroke(col, w, al)


def sine(g, x0, x1, y, amp, wl, phase, col, w=8, a=1.0, amp_fn=None, glow=True):
    n = max(24, int(abs(x1 - x0) / 4))
    pts = []
    for i in range(n + 1):
        x = lerp(x0, x1, i / n)
        A = amp_fn(x) if amp_fn else amp
        pts.append((x, y - A * math.sin(TAU * (x - x0) / wl + phase)))
    if glow:
        g.poly(pts, close=False); g.stroke(col, w + 12, .18 * a)
    g.poly(pts, close=False); g.stroke(col, w, a)


def bars(g, x, y, level, col=GREEN, a=1.0, s=1.0):
    """Signal bars, bottom left at (x, y)."""
    for k in range(4):
        h = (k + 1) * 26 * s
        g.rrect(x + k * 30 * s, y - h, 20 * s, h, 5 * s)
        g.fill(col if k < level else '#3A5878', a)


def phone(g, x, y, s, t, inner=None, rot=0.0, a=1.0):
    W, H = 300, 540
    with sat(g, x, y, s, rot=rot, alpha=a):
        g.shadow(0, H / 2 + 10, W * .5, 18, .4)
        g.rrect(-W / 2 - 14, -H / 2 - 14, W + 28, H + 28, 46)
        g.paint(g.lgrad(-W / 2, 0, W / 2, 0, [(0, '#3A4654'), (.5, '#6B7885'), (1, '#2E3A46')]))
        g.rrect(-W / 2, -H / 2, W, H, 34)
        g.paint(g.lgrad(0, -H / 2, 0, H / 2, [(0, '#12233A'), (1, '#0A1626')]))
        if inner:
            with g.clip_rect(-W / 2, -H / 2, W, H, 34):
                inner(g)
        g.rrect(-40, -H / 2 - 4, 80, 14, 7); g.fill('#05090F')


def phone_bars(level, col=GREEN, spin=None):
    def f(gg):
        bars(gg, -60, 40, level, col, s=1.3)
        if spin is not None:
            for k in range(8):
                an = spin * 5 + k * TAU / 8
                gg.circle(30 * math.cos(an), 130 + 30 * math.sin(an), 7); gg.fill('#FFFFFF', (k + 1) / 9)
    return f


def laptop(g, x, y, s, a=1.0, lit=0.0):
    with sat(g, x, y, s, alpha=a):
        g.shadow(0, 0, 150, 14, .35)
        g.rrect(-120, -190, 240, 160, 14); g.fill('#3A4654')
        g.rrect(-108, -178, 216, 136, 8); g.fill(mix('#12233A', '#1E4A66', lit))
        g.poly([(-150, 0), (150, 0), (125, -30), (-125, -30)]); g.fill('#6B7885')


def tv(g, x, y, s, a=1.0, lit=0.0):
    with sat(g, x, y, s, alpha=a):
        g.shadow(0, 0, 130, 12, .35)
        g.rrect(-20, -50, 40, 50, 6); g.fill('#3A4654')
        g.rrect(-90, -10, 180, 14, 7); g.fill('#3A4654')
        g.rrect(-150, -220, 300, 175, 12); g.fill('#2A3644')
        g.rrect(-140, -210, 280, 155, 8); g.fill(mix('#12233A', '#1E4A66', lit))


def brick_wall(g, x, y0, y1, w, a=1.0):
    g.rrect(x, y0, w, y1 - y0, 6); g.fill(shade(BRICK, -.15), a)
    row = 0
    yy = y0 + 4
    while yy < y1 - 4:
        off = 0 if row % 2 == 0 else -w * .45
        xx = x + 4 + off
        while xx < x + w - 4:
            bx0, bx1 = max(xx, x + 4), min(xx + w * .86, x + w - 4)
            if bx1 - bx0 > 6:
                g.rrect(bx0, yy, bx1 - bx0, min(30, y1 - 4 - yy), 4); g.fill(shade(BRICK, .05 * ((row * 3 + int(xx)) % 3 - 1)), a)
            xx += w * .9
        yy += 36
        row += 1


def gauge(g, x, y, r, v, col=GREEN, a=1.0):
    """Speed gauge, centre bottom at (x, y), v 0..1."""
    g.ctx.new_path(); g.ctx.arc(x, y, r, math.pi, TAU); g.stroke('#2A3B52', 22, a)
    g.ctx.new_path(); g.ctx.arc(x, y, r, math.pi, math.pi + math.pi * clamp(v)); g.stroke(col, 22, a)
    an = math.pi + math.pi * clamp(v)
    g.ctx.move_to(x, y); g.ctx.line_to(x + (r - 26) * math.cos(an), y + (r - 26) * math.sin(an))
    g.stroke('#FFFFFF', 7, a)
    g.circle(x, y, 14); g.fill('#FFFFFF', a)


def bit(g, x, y, b, size=40, a=1.0):
    g.text(x, y, b, size, OR if b == '1' else CY, which='body', a=a)


def panel(g, x=50, y=560, w=880, h=610):
    g.rrect(x, y, w, h, 28)
    g.paint(g.lgrad(0, y, 0, y + h, [(0, '#1A2C40'), (1, '#0E1A28')]))


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: router rings, bits to a phone, a wall dims the rest
    panel(g)
    g.rrect(50, 1080, 880, 90, 0); g.fill('#122030')               # floor
    brick_wall(g, 600, 575, 1160, 70)
    rx, ry = 230, 900
    g.rrect(110, 900, 240, 24, 8); g.fill('#5A3A20')                # shelf
    with g.clip_rect(50, 560, 550, 610, 28):
        rings(g, rx, ry - 110, I.t, CY, 70, 560, 6, 1.0, .4, a0=-2.6, a1=.9)
    with g.clip_rect(670, 560, 260, 610, 0):
        rings(g, rx, ry - 110, I.t, CY, 70, 560, 6, .4, .4, a0=-2.6, a1=.9, w=4)
    router(g, rx, ry, .7, I.t)
    phone(g, 470, 990, .42, I.t, inner=phone_bars(4), rot=.08)
    R = random.Random(7)
    for k in range(8):
        ph = (I.t * .45 + k / 8) % 1
        bx = lerp(rx + 40, 470, ph)
        by = lerp(ry - 120, 900, ph) - 120 * math.sin(math.pi * ph)
        bit(g, bx, by, R.choice('10'), 42, a=min(1, (1 - ph) * 4))
    with sat(g, 300, 615, 1):
        g.pill(0, 0, 330, 60, OR, '2.4 / 5 / 6 GHz', DARK, 30, glow=OR)
    with sat(g, 790, 650, 1):
        g.pill(0, 0, 170, 54, RED, 'WEAK', '#FFFFFF', 28)
    bars(g, 730, 820, 1, RED, s=1.3)
    gizmo(g, 790, 1080, 120, I.t, 'wow', look=(-1, -.3))


def chirp_points(x0, x1, y, amp, k0, k1, ph):
    n = int((x1 - x0) / 3)
    pts, phase = [], ph
    for i in range(n + 1):
        s = i / n
        k = k0 * math.exp(math.log(k1 / k0) * s)
        phase += k * (x1 - x0) / n
        pts.append((x0 + s * (x1 - x0), y - amp * math.sin(phase)))
    return pts


def s1(g, u, I):          # radio waves: invisible cousins of light
    pb = ease(prog(u, 0, .7))
    x0, x1 = 90, 890
    with g.clip_rect(x0, 600, lerp(0, x1 - x0, pb) + 1, 400, 0):
        pts = chirp_points(x0, x1, 790, 90, TAU / 300, TAU / 22, -I.t * 6)
        g.poly(pts, close=False); g.stroke(CY, 20, .18)
        g.poly(pts, close=False); g.stroke(CY, 7)
    # spectrum bar
    g.rrect(x0, 940, x1 - x0, 70, 35)
    g.paint(g.lgrad(x0, 0, x1, 0, [(0, '#24405C'), (.62, '#2E3E5A'), (.7, '#7A2AFF'), (.76, '#2A6BFF'),
                                     (.82, '#2AD46B'), (.88, '#FFE14A'), (.94, '#FF8A1F'), (1, '#FF3A3A')]))
    g.text(260, 1062, 'RADIO', 34, STEEL)
    g.text(780, 1062, 'LIGHT', 34, GOLD)
    pr = out_back(I.at('radio', .45))
    with sat(g, 230, 900, pr):
        g.pill(0, 0, 210, 52, CY, 'WI-FI', DARK, 28, glow=CY)
    pi = ease(I.at('invisible', .5))
    if pi > 0:
        with sat(g, 400, 1130, out_back(pi)):
            g.pill(0, 0, 280, 58, PAPER, 'INVISIBLE', DARK, 28)
        # eye with a slash over the radio side
        with sat(g, 560, 975, pi):
            g.ellipse(0, 0, 44, 24); g.fill('#FFFFFF')
            g.circle(0, 0, 13); g.fill(DARK)
            g.ctx.move_to(-46, 26); g.ctx.line_to(46, -26); g.stroke(RED, 8)
    pl = ease(I.at('light', .5))
    if pl > 0:
        g.glow(780, 975, 160, GOLD, .35 * pl)
        for k in range(5):
            g.sparkle(700 + k * 40, 930 - 30 * math.sin(k + I.t * 3), 10, '#FFFFFF', pl * .9)
        with sat(g, 760, 1130, out_back(pl)):
            g.pill(0, 0, 260, 58, GOLD, 'SAME FAMILY', DARK, 26)


def s2(g, u, I):          # router and phone chat both ways
    rx, px = 220, 730
    router(g, rx, 1080, .6, I.t)
    phone(g, px, 900, .5, I.t, inner=phone_bars(4))
    rings(g, rx, 980, I.t, CY, 60, 420, 4, .9, .5, a0=-1.1, a1=.5, w=7)
    rings(g, px - 40, 900, I.t + .3, OR, 60, 380, 4, .8, .5, a0=math.pi - .6, a1=math.pi + .9, w=7)
    for k in range(5):
        ph = (I.t * .5 + k / 5) % 1
        g.circle(lerp(rx + 70, px - 100, ph), 850 - 70 * math.sin(math.pi * ph), 12); g.fill(CY, .9)
        ph2 = (I.t * .5 + k / 5 + .1) % 1
        g.circle(lerp(px - 100, rx + 70, ph2), 960 + 60 * math.sin(math.pi * ph2), 10); g.fill(OR, .9)
    pr = out_back(I.at('radio', .45))
    with sat(g, px, 1120, pr):
        g.pill(0, 0, 260, 54, CY, 'RADIO TOO', DARK, 26)
    pc = out_back(I.at('chat', .45))
    with sat(g, 300, 640, pc):
        g.card(-90, -55, 180, 100, PAPER, 30)
        g.poly([(-30, 40), (10, 40), (-40, 80)]); g.fill(PAPER)
        g.text(0, 14, 'HI!', 46, DARK)
    with sat(g, 640, 600, out_back(clamp(I.since('chat') * 2 - .6) if I.word('chat') else 0)):
        g.card(-100, -55, 200, 100, CY, 30)
        g.poly([(30, 40), (-10, 40), (50, 80)]); g.fill(CY)
        g.text(0, 14, 'HEY!', 46, DARK)


def s3(g, u, I):          # messages become ones and zeros
    pb = out_back(prog(u, 0, .5))
    with sat(g, 490, 650, pb):
        g.card(-150, -70, 300, 130, PAPER, 40)
        g.poly([(-40, 56), (10, 56), (-60, 100)]); g.fill(PAPER)
        g.text(0, 22, 'HI!', 64, DARK)
    pa = ease(prog(u, .4, .8))
    if pa > 0:
        g.arrow(490, 760, 490, 820, GOLD, 10, 30, a=pa)
    bits = '0100100001001001'
    st = I.since('ones') if I.word('ones') else -1
    for i, b in enumerate(bits):
        p = out_back(clamp(st * 6 - i * .5)) if st >= 0 else 0
        if p <= 0:
            continue
        x = 220 + (i % 8) * 88
        y = 900 + (i // 8) * 130
        with sat(g, x, y, p):
            g.rrect(-38, -50, 76, 100, 14); g.fill(DARK if b == '1' else PAPER, keep=True); g.stroke('#3A5878', 3)
            g.text(0, 22, b, 56, OR if b == '1' else DARK, which='body')
    with sat(g, 150, 650, out_back(I.at('zero', .45))):
        g.pill(0, 0, 160, 54, OR, 'BITS', DARK, 28)
    for k, ch in enumerate('HI'):
        with sat(g, 110, 885 + k * 130, out_back(clamp(st * 2 - .4 - k * .8)) if st >= 0 else 0):
            g.pill(0, 0, 76, 60, GOLD, ch, DARK, 32)


SEGS = ((110, 0.0, '00'), (110, math.pi, '01'), (55, 0.0, '10'), (55, math.pi, '11'))


def s4(g, u, I):          # code bits by tweaking timing (phase) and strength (amplitude)
    x0, x1, y, wl = 90, 890, 860, 100
    seg = (x1 - x0) / 4
    pm = ease(I.at('tweak', .9))
    for k, (A, ph, lab) in enumerate(SEGS):
        sx0 = x0 + k * seg
        amp = lerp(80, A, pm)
        phs = lerp(0, ph, pm)
        col = mix(CY, (OR, CY, GOLD, GREEN)[k], pm)
        sine(g, sx0, sx0 + seg, y, amp, wl, phs - I.t * 0, col, 8)
        if pm > .1:
            with sat(g, sx0 + seg / 2, 650, out_back(clamp(pm * 4 - k * .7))):
                g.rrect(-62, -38, 124, 76, 14); g.fill(PANEL, keep=True); g.stroke(col, 4)
                g.text(0, 20, lab, 46, col, which='body')
    g.ctx.move_to(x0, y); g.ctx.line_to(x1, y); g.stroke('#3A5878', 2, dash=[10, 10])
    for k in range(1, 4):
        xx = x0 + k * seg
        g.ctx.move_to(xx, y - 140); g.ctx.line_to(xx, y + 140); g.stroke('#3A5878', 3, .7)
    pt = out_back(I.at('timing', .45))
    if pt > 0:
        xx = x0 + seg
        g.arrow(xx - 60, 1040, xx + 60, 1040, OR, 8, 24, a=pt)
        with sat(g, xx, 1110, pt):
            g.pill(0, 0, 220, 56, OR, 'TIMING', DARK, 28, glow=OR)
    ps = out_back(I.at('strength', .45))
    if ps > 0:
        xx = x0 + 2.5 * seg
        g.arrow(xx + 150, y, xx + 150, y - 105, GOLD, 8, 24, a=ps)
        g.arrow(xx + 150, y, xx + 150, y + 105, GOLD, 8, 24, a=ps)
        with sat(g, xx + 30, 1110, ps):
            g.pill(0, 0, 250, 56, GOLD, 'STRENGTH', DARK, 28, glow=GOLD)


def s5(g, u, I):          # 2.4, 5 or 6 gigahertz
    cards = (('two', '2.4', 180, CY), ('five', '5', 105, GOLD), ('six', '6', 80, OR))
    for k, (w, lab, wl, col) in enumerate(cards):
        p = I.at(w, .5)
        if k == 0:
            p = max(p, ease(prog(u, .1, .5)))
        p = out_back(p)
        x = 200 + k * 290
        with sat(g, x, 880, p):
            g.card(-125, -200, 250, 380, PANEL, 30, border=col)
            g.text(0, -80, lab, 96, col)
            g.text(0, -20, 'GHz', 34, STEEL)
            with g.clip_rect(-110, 20, 220, 150, 0):
                sine(g, -110, 110, 95, 45, wl, -I.t * 8, col, 6)
    pg = out_back(I.at('giga', .45))
    with sat(g, 490, 1140, pg):
        g.pill(0, 0, 300, 58, PAPER, '3 RADIO BANDS', DARK, 28)


def stopwatch(g, x, y, r, t, a=1.0):
    g.rrect(x - 22, y - r - 46, 44, 34, 8); g.fill(STEEL, a)
    g.circle(x, y, r + 14); g.fill('#3A4654', a)
    g.circle(x, y, r); g.fill(PAPER, a)
    for k in range(12):
        an = k * TAU / 12
        g.ctx.move_to(x + (r - 10) * math.cos(an), y + (r - 10) * math.sin(an))
        g.ctx.line_to(x + (r - 28) * math.cos(an), y + (r - 28) * math.sin(an))
        g.stroke(DARK, 5, a)
    an = -math.pi / 2 + t * TAU / 4
    g.ctx.move_to(x, y); g.ctx.line_to(x + (r - 24) * math.cos(an), y + (r - 24) * math.sin(an))
    g.stroke(RED, 7, a)
    g.circle(x, y, 10); g.fill(DARK, a)


def s6(g, u, I):          # billions of wiggles every second
    stopwatch(g, 230, 880, 130, I.t)
    g.text(230, 1090, '1 SECOND', 34, STEEL)
    with g.clip_rect(400, 780, 500, 200, 0):
        sine(g, 400, 900, 880, 70, 26, -I.t * 30, CY, 5)
    pb = ease(I.at('billion', 1.6))
    v = int(2.4e9 * pb)
    g.text(650, 720, '{:,}'.format(v), 58, OR, which='body')
    g.text(650, 1040, 'WIGGLES / SECOND', 30, STEEL)
    pw = out_back(I.at('wiggle', .45))
    with sat(g, 650, 1120, pw):
        g.pill(0, 0, 330, 58, CY, 'AT 2.4 GHz', DARK, 28, glow=CY)


def s7(g, u, I):          # channels are lanes on a highway
    y0, lane = 720, 120
    g.rrect(60, y0 - 20, 840, 3 * lane + 40, 20); g.fill('#1E2A38')
    for k in range(1, 3):
        g.ctx.move_to(170, y0 + k * lane); g.ctx.line_to(900, y0 + k * lane)
        g.stroke(GOLD, 6, .8, dash=[40, 30])
    g.ctx.move_to(60, y0 - 20); g.ctx.line_to(900, y0 - 20); g.stroke('#FFFFFF', 5, .7)
    g.ctx.move_to(60, y0 + 3 * lane + 20); g.ctx.line_to(900, y0 + 3 * lane + 20); g.stroke('#FFFFFF', 5, .7)
    pc = ease(I.at('channel', .6))
    cols = (CY, OR, GREEN)
    for k, ch in enumerate(('1', '6', '11')):
        cy = y0 + k * lane + lane / 2
        g.rrect(70, cy - 40, 90, 80, 14); g.fill(cols[k], .25 + .75 * pc)
        g.text(115, cy + 12, 'CH ' + ch if pc > .5 else '', 26, DARK, which='body')
        with g.clip_rect(170, y0 - 20, 730, 3 * lane + 40, 0):
            sp = (130, 190, 160)[k]
            for j in range(4):
                x = 170 + ((I.t * sp + j * 230 + k * 90) % 920) - 120
                g.rrect(x, cy - 32, 120, 64, 16); g.fill(cols[k])
                g.text(x + 60, cy + 12, ('0110', '1001', '1100', '0101')[(j + k) % 4], 30, DARK, which='body')
    pl = out_back(I.at('lane', .45))
    with sat(g, 490, 620, pl):
        g.pill(0, 0, 300, 58, GOLD, 'LANES = CHANNELS', DARK, 26, glow=GOLD)
    with sat(g, 490, 1140, out_back(I.at('highway', .45))):
        g.pill(0, 0, 300, 54, PAPER, 'ONE BAND', DARK, 26)


def s8(g, u, I):          # listen first, then take turns
    y = 1060
    g.rrect(80, y - 30, 820, 60, 30); g.fill('#1E2A38')
    g.ctx.move_to(110, y); g.ctx.line_to(870, y); g.stroke(GOLD, 5, .7, dash=[30, 24])
    g.text(140, y + 80, 'ONE CHANNEL', 28, STEEL, align='l')
    pl = ease(I.at('listen', .5))
    st = I.since('turns') if I.word('turns') else -1
    active = int(st * 1.6) % 3 if st >= 0 else -1
    devs = ((210, 'laptop'), (490, 'phone'), (770, 'tv'))
    for k, (x, kind) in enumerate(devs):
        lit = 1.0 if k == active else 0.0
        if kind == 'laptop':
            laptop(g, x, 900, .9, lit=lit)
        elif kind == 'phone':
            phone(g, x, 820, .28, I.t, inner=phone_bars(3))
        else:
            tv(g, x, 910, .8, lit=lit)
        if pl > 0 and active < 0:
            for j in range(3):
                g.circle(x - 30 + j * 30, 640 + 6 * math.sin(I.t * 6 + j), 10); g.fill('#FFFFFF', pl * .9)
        if active >= 0:
            if k == active:
                ph = (st * 1.6) % 1
                g.circle(x, lerp(930, y, ease_out(ph)), 16); g.fill(GREEN)
                g.glow(x, 800, 90, GREEN, .3)
                with sat(g, x, 640, 1):
                    g.pill(0, 0, 150, 50, GREEN, 'TALK', DARK, 26)
            else:
                with sat(g, x, 640, 1):
                    g.pill(0, 0, 150, 50, '#2A3B52', 'WAIT', '#FFFFFF', 26)
    with sat(g, 640, y + 70, out_back(I.at('listen', .45))):
        g.pill(0, 0, 300, 52, CY, 'LISTEN FIRST', DARK, 26)


def house(g, x0, y0, x1, y1, roof=90, col='#1A2C40'):
    g.poly([(x0, y0 + roof), ((x0 + x1) / 2, y0), (x1, y0 + roof), (x1, y1), (x0, y1)])
    g.fill(col, keep=True); g.stroke('#3A5878', 6)


def s9(g, u, I):          # why do walls slow it down?
    house(g, 90, 580, 890, 1150)
    brick_wall(g, 470, 680, 1146, 60)
    rx, ry = 250, 1040
    g.rrect(150, ry, 200, 20, 6); g.fill('#5A3A20')
    with g.clip_rect(94, 600, 376, 548, 0):
        rings(g, rx, ry - 90, I.t, CY, 60, 500, 5, 1.0, .45, a0=-2.8, a1=.3)
    with g.clip_rect(530, 600, 356, 548, 0):
        rings(g, rx, ry - 90, I.t, CY, 60, 500, 5, .22, .45, a0=-2.8, a1=.3, w=4)
    router(g, rx, ry, .55, I.t)
    phone(g, 710, 930, .4, I.t, inner=phone_bars(1, RED, spin=I.t))
    pw = out_back(I.at('walls', .45))
    with sat(g, 500, 660, pw):
        g.pill(0, 0, 160, 54, BRICK, 'WALL', '#FFFFFF', 28)
    g.qmark(720, 720, 120, OR, a=ease(prog(u, .3, .8)) * (.7 + .3 * math.sin(I.t * 4)))


def s10(g, u, I):         # concrete, metal, water soak up or bounce the waves
    rows = (('concrete', 680, '#8A8F96', 'CONCRETE'), ('metal', 875, '#C9D3DD', 'METAL'), ('water', 1070, '#2E8BD8', 'WATER'))
    for k, (w, y, col, lab) in enumerate(rows):
        p = ease(I.at(w, .5))
        if k == 0:
            p = max(p, ease(prog(u, 0, .4)))
        if p <= 0:
            continue
        a = p
        sine(g, 90, 360, y, 50, 90, -I.t * 8, CY, 7, a=a)
        bx = 380
        if w == 'concrete':
            g.rrect(bx, y - 60, 110, 120, 10); g.fill(col, a)
            for j in range(6):
                g.circle(bx + 25 + (j % 3) * 30, y - 30 + (j // 3) * 60, 7); g.fill('#5A5F66', a)
            sine(g, 510, 860, y, 18, 90, -I.t * 8, CY, 5, a=a * .6, glow=False)
        elif w == 'metal':
            g.rrect(bx, y - 60, 60, 120, 8)
            g.paint(g.lgrad(bx, 0, bx + 60, 0, [(0, '#8E9AA6'), (.5, '#F3F6F9'), (1, '#7A8692')]))
            for j in range(3):
                ph = (I.t * .8 + j / 3) % 1
                g.ctx.new_path(); g.ctx.arc(bx - 10, y, 30 + 90 * ph, math.pi * .7, math.pi * 1.3)
                g.stroke(OR, 6, a * (1 - ph))
        else:
            g.rrect(bx, y - 60, 110, 120, 14); g.fill(col, .75 * a, keep=True); g.stroke('#BFE8FF', 5, a)
            g.rrect(bx + 6, y - 40, 98, 12, 6); g.fill('#BFE8FF', .5 * a)
            for j in range(4):
                bb = (I.t * .6 + j / 4) % 1
                g.circle(bx + 30 + j * 18, y + 50 - bb * 90, 6); g.fill('#FFFFFF', .7 * a * (1 - bb))
            sine(g, 510, 700, y, 10, 90, -I.t * 8, CY, 4, a=a * .35, glow=False)
        g.text(90, y - 72, lab, 28, STEEL, align='l', a=a)
    ps = out_back(I.at('soak', .45))
    with sat(g, 800, 1070, ps):
        g.pill(0, 0, 200, 54, CY, 'SOAKED UP', DARK, 24)
    pb = out_back(I.at('bounce', .45))
    with sat(g, 680, 875, pb):
        g.pill(0, 0, 220, 56, OR, 'BOUNCE!', DARK, 28, glow=OR)


def s11(g, u, I):         # distance: the signal spreads out and fades
    rx, ry = 170, 900
    router(g, rx, ry + 90, .5, I.t)
    for k in range(6):
        ph = (I.t * .35 + k / 6) % 1
        r = lerp(70, 760, ph)
        al = (1 - ph) ** 1.2
        for j in range(14):
            an = -1.1 + 2.2 * j / 13
            x, y = rx + r * math.cos(an), ry - 10 + r * math.sin(an)
            if 60 < x < 900 and 570 < y < 1150:
                g.circle(x, y, 9); g.fill(CY, al)
    pd = ease(prog(u, .2, dur(I) - .4))
    px = lerp(380, 780, pd)
    lvl = 4 if pd < .3 else 3 if pd < .55 else 2 if pd < .8 else 1
    phone(g, px, 860, .36, I.t, inner=phone_bars(lvl, GREEN if lvl > 2 else GOLD if lvl == 2 else RED))
    g.arrow(300, 1110, lerp(330, 860, pd), 1110, GOLD, 8, 26)
    with sat(g, 420, 620, out_back(I.at('distance', .45))):
        g.pill(0, 0, 240, 54, GOLD, 'DISTANCE', DARK, 26)
    with sat(g, 760, 620, out_back(I.at('spread', .45))):
        g.pill(0, 0, 250, 54, CY, 'SPREADS OUT', DARK, 24)
    with sat(g, 780, 1040, out_back(I.at('fades', .45))):
        g.pill(0, 0, 160, 50, RED, 'FADES', '#FFFFFF', 24)


def constellation(g, cx, cy, n, size, jitter, col, t, a=1.0):
    R = random.Random(n * 31 + int(t * 8))
    g.rrect(cx - size / 2 - 20, cy - size / 2 - 20, size + 40, size + 40, 20); g.fill(PANEL, a)
    step = size / (n - 1) if n > 1 else 0
    for i in range(n):
        for j in range(n):
            x = cx - size / 2 + i * step
            y = cy - size / 2 + j * step
            r = (size / n) * .22
            for _ in range(3 if jitter > 0 else 1):
                g.circle(x + R.gauss(0, jitter), y + R.gauss(0, jitter), r); g.fill(col, a * (.5 if jitter > 0 else 1))


def s12(g, u, I):         # weak signal: switch to a slower, sturdier code
    pw = ease(I.at('weak', .8))
    constellation(g, 260, 800, 8, 280, 4 + 14 * pw, OR, I.t)
    g.text(260, 1010, 'FAST CODE', 30, OR)
    if pw > .5:
        g.cross(260, 800, 1.6, RED)
    ps = ease(I.at('switch', .6))
    with sat(g, 720, 800, ps):
        constellation(g, 0, 0, 2, 200, 0, GREEN, I.t)
    if ps > 0:
        g.text(720, 1010, 'STURDY CODE', 30, GREEN, a=ps)
        g.arrow(440, 800, 560, 800, GOLD, 10, 30, a=ps)
    pc = ease(I.at('sturd', .5))
    if pc > 0:
        g.check(720, 650, 1.1 * pc, GREEN)
    v = lerp(.9, .45, ease(I.at('slow', .8)))
    gauge(g, 490, 1150, 95, v, GOLD if v < .6 else GREEN)
    g.text(490, 1035, 'SPEED', 24, STEEL)


def s13(g, u, I):         # higher bands carry more data, fade sooner
    wx = 470
    brick_wall(g, wx, 600, 1150, 60)
    sine(g, 230, wx, 760, 70, 210, -I.t * 4, CY, 8)
    sine(g, wx + 60, 890, 760, 50, 210, -I.t * 4 + TAU * (wx + 60 - 230) / 210, CY, 7, a=.8)
    ph = ease(I.at('high', .5))
    fade = ease(I.at('fade', .8))
    endx = lerp(890, 680, fade)

    def af(x):
        return 70 if x < wx else lerp(70, 8, clamp((x - wx - 60) / max(40, endx - wx - 60)))
    sine(g, 230, wx, 1000, 70, 46, -I.t * 4, OR, 7, a=.5 + .5 * ph)
    sine(g, wx + 60, endx, 1000, 30 + 40 * (1 - fade), 46, -I.t * 4, OR, 6, a=(.5 + .5 * ph) * (1 - .5 * fade),
         amp_fn=lambda x: af(x) * (1 - fade) + lerp(28, 4, clamp((x - wx - 60) / max(40, endx - wx - 60))) * fade)
    g.pill(130, 760, 170, 54, CY, '2.4 GHz', DARK, 26)
    g.pill(130, 1000, 170, 54, OR, '6 GHz', DARK, 26)
    with sat(g, 300, 900, out_back(I.at('data', .45))):
        g.pill(0, 0, 230, 52, GOLD, 'MORE DATA', DARK, 24)
    with sat(g, 720, 660, out_back(prog(u, .2, .6))):
        g.pill(0, 0, 220, 52, GREEN, 'GOES FAR', DARK, 24)
    if fade > 0:
        with sat(g, 760, 1110, out_back(fade)):
            g.pill(0, 0, 230, 52, RED, 'FADES SOON', '#FFFFFF', 24)


def s14(g, u, I):         # where's your dead spot?
    x0, y0, x1, y1 = 80, 590, 720, 1150
    g.rrect(x0, y0, x1 - x0, y1 - y0, 20); g.fill('#10202F')
    rx, ry = 220, 720
    with g.clip_rect(x0, y0, x1 - x0, y1 - y0, 20):
        g.circle(rx, ry, 760)
        g.paint(g.rgrad(rx, ry, 760, [(0, (0.36, 1.0, 0.62, .55)), (.45, (1.0, 0.79, 0.24, .4)),
                                      (.75, (1.0, 0.3, 0.35, .35)), (1, (1.0, 0.3, 0.35, .35))]))
    # interior walls
    for (ax, ay, bx, by) in ((400, y0, 400, 880), (400, 980, 400, y1), (x0, 880, 300, 880), (400, 880, x1, 880)):
        g.ctx.move_to(ax, ay); g.ctx.line_to(bx, by); g.stroke('#C9D3DD', 12)
    g.rrect(x0, y0, x1 - x0, y1 - y0, 20); g.stroke('#C9D3DD', 14)
    router(g, rx, ry + 40, .35, I.t)
    dx, dy = 610, 1060
    pp = .6 + .4 * math.sin(I.t * 5)
    g.glow(dx, dy, 90, RED, .4 * pp)
    g.cross(dx, dy, 1.0, RED)
    with sat(g, 560, 960, out_back(I.at('dead', .45))):
        g.pill(0, 0, 220, 52, RED, 'DEAD SPOT', '#FFFFFF', 24)
    gizmo(g, 820, 1100, 110, I.t, 'think', look=(-.8, -.2))


SHOTS = {0: s0, 1: s1, 2: s2, 3: s3, 4: s4, 5: s5, 6: s6, 7: s7, 8: s8, 9: s9,
         10: s10, 11: s11, 12: s12, 13: s13, 14: s14}
