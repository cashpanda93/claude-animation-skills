"""Invented Daily #15: How a QR code stores data. Visual zone y 520-1180, centre x 490.

Every QR pattern here is a stylised random grid with three finder squares: deliberately not a real,
scannable code (no timing, format or valid data), so it links nowhere."""
import math
import random

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, shade, mix

OR = '#FF8A1F'
CY = '#3DE8FF'
RED = '#FF4D5A'
GREEN = '#5CFF9D'
GOLD = '#FFC93C'
SIL = '#1E3046'
DARK = '#0B1320'
PAPER = '#F5EEDC'
BOX = '#C8955A'
STEEL = '#B9C4CF'

N = 21                      # modules per side (stylised)


def sat(g, x=0, y=0, s=1.0, **kw):
    return g.at(x, y, s if abs(s) > .002 else .002, **kw)


def gizmo(g, x, y, size, t, pose='idle', look=(0, 0), a=1.0):
    mascots.draw(g, 'gizmo', x, y, size, t, pose, look, alpha=a)


def dur(I):
    st = I.spec['starts']
    return (st[I.k + 1] - st[I.k]) if I.k + 1 < len(st) else 4.0


# ------------------------------------------------------------------ the stylised code
FINDERS = ((0, 0), (0, N - 7), (N - 7, 0))


def in_finder(r, c, pad=1):
    for (fr, fc) in FINDERS:
        if fr - pad <= r < fr + 7 + pad and fc - pad <= c < fc + 7 + pad:
            return (fr, fc)
    return None


def finder_on(r, c):
    f = in_finder(r, c, 0)
    if not f:
        return False
    dr, dc = r - f[0], c - f[1]
    ring = max(abs(dr - 3), abs(dc - 3))
    return ring in (3, 0, 1)


def make_grid(seed=15):
    R = random.Random(seed)
    grid = [[False] * N for _ in range(N)]
    for r in range(N):
        for c in range(N):
            if in_finder(r, c, 0):
                grid[r][c] = finder_on(r, c)
            elif in_finder(r, c, 1):
                grid[r][c] = False          # light separator
            else:
                grid[r][c] = R.random() < .5
    return grid


GRID = make_grid()


def spare(r, c):
    """Modules shown as 'backup data' (a scattered interleave, not real codewords)."""
    return not in_finder(r, c, 1) and (r * 7 + c * 3) % 5 == 0


def qr(g, cx, cy, size, reveal=1.0, a=1.0, fglow=0.0, spare_a=0.0, logo=0.0, hole=None,
       dark=DARK, light=PAPER, bits=0.0, t=0.0):
    """Stylised QR pattern centred at (cx, cy), size = grid width in px."""
    m = size / N
    x0, y0 = cx - size / 2, cy - size / 2
    q = m * 1.6
    g.shadow(cx, cy + size / 2 + q + 6, size * .5, 16, .35 * a)
    g.rrect(x0 - q, y0 - q, size + 2 * q, size + 2 * q, m * 1.2); g.fill(light, a)
    for r in range(N):
        for c in range(N):
            if hole and hole[0] <= r <= hole[1] and hole[0] <= c <= hole[1]:
                continue
            order = (r + c) / (2 * N - 2)
            if order > reveal:
                continue
            on = GRID[r][c]
            fx, fy = x0 + c * m, y0 + r * m
            if on:
                col = dark
                if spare_a > 0 and spare(r, c):
                    col = mix(dark, CY, spare_a)
                g.rrect(fx + .5, fy + .5, m - 1, m - 1, m * .18); g.fill(col, a)
            elif spare_a > 0 and spare(r, c):
                g.rrect(fx + m * .3, fy + m * .3, m * .4, m * .4, m * .1); g.fill(CY, a * spare_a * .7)
            if bits > 0 and not in_finder(r, c, 1) and (r + c) % 2 == 0:
                g.text(fx + m / 2, fy + m * .72, '1' if on else '0', m * .62, light if on else dark,
                       which='body', a=a * bits)
    if fglow > 0:
        for (fr, fc) in FINDERS:
            fx, fy = x0 + fc * m, y0 + fr * m
            g.glow(fx + 3.5 * m, fy + 3.5 * m, 6 * m, OR, .35 * fglow * a)
            g.rrect(fx - m * .4, fy - m * .4, 7.8 * m, 7.8 * m, m * .9); g.stroke(OR, max(3, m * .35), fglow * a)
            g.rrect(fx + 2 * m, fy + 2 * m, 3 * m, 3 * m, m * .3); g.fill(OR, fglow * a * .9)
    if logo > 0:
        with sat(g, cx, cy, out_back(logo)):
            g.rrect(-3.4 * m, -3.4 * m, 6.8 * m, 6.8 * m, m * 1.4); g.fill(light, a)
            g.circle(0, 0, 2.7 * m); g.fill(OR, a)
            gear(g, 0, 0, 1.6 * m, '#FFFFFF', rot=t * .8)
            g.circle(0, 0, .6 * m); g.fill(OR, a)


def gear(g, x, y, r, col, rot=0.0, a=1.0, teeth=8):
    with sat(g, x, y, 1, rot=rot, alpha=a):
        for k in range(teeth):
            with g.at(0, 0, 1, rot=k * math.tau / teeth):
                g.rrect(-r * .22, -r * 1.25, r * .44, r * .5, r * .08); g.fill(col)
        g.circle(0, 0, r); g.fill(col)
        g.circle(0, 0, r * .4); g.fill(shade(col, -.45))


def brackets(g, cx, cy, half, col=CY, a=1.0, w=8):
    L = half * .35
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = cx + sx * half, cy + sy * half
            g.ctx.move_to(x, y - sy * L); g.ctx.line_to(x, y); g.ctx.line_to(x - sx * L, y)
            g.stroke(col, w, a)


def scan_line(g, x0, x1, y, col=RED, a=1.0):
    g.glow((x0 + x1) / 2, y, (x1 - x0) * .5, col, .18 * a)
    g.ctx.move_to(x0, y); g.ctx.line_to(x1, y); g.stroke(col, 10, .35 * a)
    g.ctx.move_to(x0, y); g.ctx.line_to(x1, y); g.stroke('#FFD0D0', 3, a)


def barcode(g, x, y, w, h, seed=3, a=1.0, hot=False):
    R = random.Random(seed)
    g.rrect(x - 12, y - 10, w + 24, h + 20, 6); g.fill(PAPER if not hot else '#FFF6D8', a)
    xx = x
    while xx < x + w - 4:
        bw = R.choice((2, 3, 4, 6, 8))
        g.rrect(xx, y, bw, h, 0); g.fill(DARK, a)
        xx += bw + R.choice((3, 4, 6, 8))


def parts_box(g, x, y, s, t, label=None, codes=0, hot=-1):
    """Cardboard parts box, bottom centre (x, y). label: callable(g) drawn on the face at local (0, -170)."""
    with sat(g, x, y, s):
        g.shadow(0, 0, 230, 20, .4)
        g.poly([(-200, -330), (-140, -390), (260, -390), (200, -330)])
        g.fill(shade(BOX, .2))
        g.poly([(200, -330), (260, -390), (260, -60), (200, 0)])
        g.fill(shade(BOX, -.3))
        g.rrect(-200, -330, 400, 330, 6)
        g.paint(g.lgrad(-200, 0, 200, 0, [(0, shade(BOX, -.08)), (1, shade(BOX, .06))]))
        g.rrect(-200, -330, 400, 26, 0); g.fill('#A87843', .7)        # tape
        g.rrect(-30, -330, 60, 120, 0); g.fill('#D9B07A', .7)
        if label:
            label(g)
        for k in range(codes):
            px, py = ((-175, -275), (25, -275), (-175, -165), (25, -165), (-75, -70))[k]
            barcode(g, px, py, 150, 60, seed=k + 4, hot=(k == hot))


def spark_plug(g, x, y, s, rot=0.0):
    with sat(g, x, y, s, rot=rot):
        g.rrect(-18, -120, 36, 70, 10); g.fill('#F3F6F9')
        for k in range(3):
            g.rrect(-24, -100 + k * 18, 48, 6, 3); g.fill('#D7DEE6')
        g.rrect(-28, -50, 56, 40, 6); g.fill('#8E9AA6')
        g.rrect(-14, -10, 28, 50, 4); g.fill('#B9C4CF')
        g.rrect(-4, 40, 8, 18, 2); g.fill('#6B7885')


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


def silhouette(g, x, y, h, col=SIL, rim=CY, a=1.0, arm=0.0):
    """Faceless figure, feet at (x, y)."""
    s = h / 600
    cx = g.ctx
    with sat(g, x, y, s, alpha=a):
        g.shadow(0, 0, 110, 16, .3)
        for side in (-1, 1):
            g.rrect(side * 34 - 24, -230, 48, 230, 20); g.fill(shade(col, -.25))
        for side in (-1, 1):
            rot = .12 if side < 0 else -.12 - arm
            with g.at(side * 96, -420, 1, rot=rot):
                g.rrect(-24, 0, 48, 210, 24); g.fill(shade(col, .08))
                g.circle(0, 214, 24); g.fill(shade(col, .15))
        cx.new_path()
        cx.move_to(-70, -455)
        cx.curve_to(-110, -450, -118, -420, -118, -380)
        cx.line_to(-110, -215); cx.line_to(110, -215); cx.line_to(118, -380)
        cx.curve_to(118, -420, 110, -450, 70, -455)
        cx.close_path()
        g.paint(g.lgrad(-120, 0, 120, 0, [(0, shade(col, .12)), (1, shade(col, -.1))]), keep=True)
        g.stroke(rim, 4, .55)
        g.rrect(-18, -490, 36, 44, 10); g.fill(col)
        g.circle(0, -540, 64); g.fill(col, keep=True); g.stroke(rim, 4, .55)


def qr_label(size=150, **kw):
    def f(g):
        g.rrect(-size / 2 - 22, -175 - size / 2 - 22, size + 44, size + 44, 10); g.fill('#FFFFFF', .9)
        qr(g, 0, -175, size, **kw)
    return f


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: car-parts box with a glowing QR, scanner brackets lock on
    gear(g, 180, 760, 70, STEEL, rot=I.t * .5)
    gear(g, 790, 700, 46, GOLD, rot=-I.t * .7)
    spark_plug(g, 820, 960, 1.1, rot=.5)
    parts_box(g, 460, 1150, 1.05, I.t)
    cx, cy, sz = 460, 880, 300
    g.rrect(cx - sz / 2 - 30, cy - sz / 2 - 30, sz + 60, sz + 60, 16); g.fill('#FFFFFF', .95)
    qr(g, cx, cy, sz, fglow=.6 + .4 * math.sin(I.t * 3) ** 2)
    pb = ease(prog(u, .1, .8))
    brackets(g, cx, cy, lerp(260, 200, pb), CY, .9)
    sy = cy - sz / 2 + (sz * ((I.t * .45) % 1))
    scan_line(g, cx - 210, cx + 210, sy, a=.9)
    R = random.Random(2)
    for k in range(9):
        ph = (I.t * .35 + k / 9) % 1
        bx = R.uniform(260, 680)
        g.text(bx, lerp(700, 560, ph), R.choice('10'), 40, CY if k % 2 else OR, which='body', a=.8 * (1 - ph))
    gizmo(g, 150, 1110, 130, I.t, 'wow', look=(1, -.4))


def conveyor(g, t, speed=1.0):
    g.rrect(30, 1030, 920, 40, 14); g.fill('#3A4D62')
    for k in range(12):
        x = 60 + k * 78
        g.circle(x, 1050, 14); g.fill('#6B7885')
        an = t * 6 * speed
        g.ctx.move_to(x, 1050); g.ctx.line_to(x + 12 * math.cos(an), 1050 + 12 * math.sin(an)); g.stroke('#22303F', 4)
    for xx in (80, 900):
        g.rrect(xx - 12, 1070, 24, 110, 6); g.fill('#2A3B52')


def s1(g, u, I):          # 1994: Japan's Denso Wave wants faster scanning
    # factory wall
    g.rrect(40, 560, 900, 450, 26)
    g.paint(g.lgrad(0, 560, 0, 1010, [(0, '#1A2C40'), (1, '#10202F')]))
    for k in range(4):
        g.rrect(90 + k * 220, 600, 160, 110, 10); g.fill(GOLD, .25)
    conveyor(g, I.t)
    off = (I.t * 90) % 300
    for k in range(4):
        x = -150 + off + k * 300
        if -100 < x < 1080:
            with g.clip_rect(30, 600, 920, 440, 0):
                parts_box(g, x, 1030, .5, I.t)
    with sat(g, 250, 790, out_back(I.at('1994', .45))):
        g.pill(0, 0, 200, 66, OR, '1994', DARK, 36)
    with sat(g, 480, 790, out_back(I.at('japan', .45))):
        g.pill(0, 0, 190, 58, PAPER, 'JAPAN', DARK, 30)
    with sat(g, 720, 790, out_back(I.at('denso', .45))):
        g.pill(0, 0, 260, 58, CY, 'DENSO WAVE', DARK, 28)
    pf = out_back(I.at('faster', .5))
    with sat(g, 490, 900, pf):
        g.pill(0, 0, 300, 58, GREEN, 'FASTER!', DARK, 30, glow=GREEN)


def s2(g, u, I):          # several barcodes on each box, scanned one by one
    d = dur(I)
    pc = ease(prog(u, 0, .5))
    hot = int(clamp((u - .8) / max(.4, (d - 1.0) / 5), 0, 4.99)) if u > .8 else -1
    parts_box(g, 420, 1130, 1.15, I.t, codes=int(lerp(1, 5, pc) + .5), hot=hot)
    if hot >= 0:
        px, py = ((-175, -275), (25, -275), (-175, -165), (25, -165), (-75, -70))[hot]
        tx, ty = 420 + (px + 75) * 1.15, 1130 + (py + 30) * 1.15
        scan_line(g, tx - 100, tx + 100, ty)
        g.ctx.move_to(800, 640); g.ctx.line_to(tx + 90, ty); g.stroke('#FF6B6B', 4, .4)
        for k in range(hot):
            ppx, ppy = ((-175, -275), (25, -275), (-175, -165), (25, -165), (-75, -70))[k]
            g.check(420 + (ppx + 140) * 1.15, 1130 + (ppy + 10) * 1.15, .7, GREEN)
    # scanner gun
    with sat(g, 820, 620, 1.0, rot=.5):
        g.rrect(-30, 30, 60, 170, 26); g.fill('#3A4652')
        g.rrect(-110, -55, 220, 110, 40)
        g.paint(g.lgrad(0, -55, 0, 55, [(0, '#6B7885'), (1, '#2E3A46')]))
        g.rrect(-120, -36, 28, 72, 10); g.fill(RED, .9)
    with sat(g, 230, 600, out_back(I.at('several', .45))):
        g.pill(0, 0, 300, 56, OR, '5 BARCODES', DARK, 28)
    with sat(g, 760, 1120, out_back(I.at('one', .45))):
        g.pill(0, 0, 260, 56, RED, 'ONE BY ONE', '#FFFFFF', 26)


def s3(g, u, I):          # a barcode holds only about twenty characters
    pb = ease(prog(u, 0, .6))
    with sat(g, 490, 720, pb):
        R = random.Random(11)
        xx = -330
        g.rrect(-360, -110, 720, 230, 14); g.fill(PAPER)
        while xx < 330:
            bw = R.choice((4, 6, 8, 12, 16))
            g.rrect(xx, -80, bw, 170, 0); g.fill(DARK)
            xx += bw + R.choice((5, 7, 10, 14))
    pt = ease(prog(I.since('only') if I.word('only') else u, 0, 1.4))
    n = int(lerp(0, 20, pt))
    chars = 'PART-7731-A9-GEAR-04'
    for i in range(20):
        x = 120 + (i % 10) * 75
        y = 920 + (i // 10) * 92
        g.rrect(x - 32, y - 40, 64, 78, 12)
        g.fill('#16243A', keep=True); g.stroke(CY if i < n else '#3A5878', 3)
        if i < n:
            g.text(x, y + 14, chars[i], 40, '#FFFFFF', which='body')
    ptw = out_back(I.at('twenty', .45))
    with sat(g, 490, 1150, ptw):
        g.pill(0, 0, 300, 64, OR, '~20 CHARS', DARK, 32, glow=OR)


def s4(g, u, I):          # a grid of tiny squares
    pr = ease(prog(u, .1, dur(I) - .3))
    qr(g, 490, 860, 520, reveal=pr * 1.05)
    with sat(g, 490, 560, out_back(I.at('grid', .45))):
        g.pill(0, 0, 220, 56, CY, '2D GRID', DARK, 28)
    pm = out_back(I.at('squares', .45))
    if pm > 0:
        m = 520 / N
        x0, y0 = 490 - 260, 860 - 260
        fx, fy = x0 + 12 * m, y0 + 10 * m
        g.rrect(fx - 6, fy - 6, m + 12, m + 12, 6); g.stroke(OR, 5, pm)
        g.arrow(fx + m + 120, fy - 140, fx + m + 14, fy - 10, OR, 8, 26, a=pm)
        with sat(g, fx + m + 160, fy - 170, pm):
            g.pill(0, 0, 210, 52, OR, 'MODULE', DARK, 26)


def s5(g, u, I):          # black = 1, white = 0
    # zoomed patch 6x6 from the grid
    r0, c0, K = 9, 8, 5
    m = 120
    x0, y0 = 490 - K * m / 2, 870 - K * m / 2
    pb = ease(I.at('one', .6))
    pw = ease(I.at('zero', .6))
    g.rrect(x0 - 20, y0 - 20, K * m + 40, K * m + 40, 20); g.fill(PAPER)
    for r in range(K):
        for c in range(K):
            on = GRID[r0 + r][c0 + c]
            fx, fy = x0 + c * m, y0 + r * m
            if on:
                g.rrect(fx + 3, fy + 3, m - 6, m - 6, 14); g.fill(DARK)
                if pb > 0:
                    g.text(fx + m / 2, fy + m * .7, '1', 64 * out_back(pb), OR, which='body', a=pb)
            elif pw > 0:
                g.text(fx + m / 2, fy + m * .7, '0', 64 * out_back(pw), CY, which='body', a=pw)
    with sat(g, 260, 560, out_back(I.at('black', .45))):
        g.pill(0, 0, 240, 56, DARK, 'BLACK = 1', OR, 28)
    with sat(g, 720, 560, out_back(I.at('white', .45))):
        g.pill(0, 0, 240, 56, PAPER, 'WHITE = 0', DARK, 28)


def link_icon(g, x, y, s, col):
    with sat(g, x, y, s, rot=-.6):
        for dx in (-34, 34):
            g.rrect(dx - 44, -22, 88, 44, 22); g.stroke(col, 12)


def s6(g, u, I):          # bits spell letters, numbers, links
    bits = '01001000'
    pb = ease(prog(u, 0, .9))
    for i, b in enumerate(bits):
        x = 160 + i * 94
        p = out_back(clamp(pb * 8 - i))
        with sat(g, x, 640, p):
            g.rrect(-38, -46, 76, 92, 12); g.fill(DARK if b == '1' else PAPER, keep=True); g.stroke('#3A5878', 3)
            g.text(0, 20, b, 50, OR if b == '1' else DARK, which='body')
    pa = ease(prog(u, .9, 1.4))
    if pa > 0:
        g.arrow(490, 710, 490, 770, GOLD, 10, 30, a=pa)
        with sat(g, 490, 800, out_back(pa)):
            g.pill(0, 0, 160, 60, GOLD, '= H', DARK, 34)
    items = (('letters', 'ABC', OR), ('numbers', '123', CY), ('links', None, GREEN))
    for k, (w, txt, col) in enumerate(items):
        p = out_back(I.at(w, .5))
        with sat(g, 200 + k * 290, 1000, p):
            g.card(-120, -110, 240, 200, '#16243A', 30, border=col)
            if txt:
                g.text(0, 20, txt, 64, col)
            else:
                link_icon(g, 0, -10, .9, col)
            g.text(0, 70, w.upper(), 26, '#B9C4CF')


def s7(g, u, I):          # scanners look for the three corner squares
    pv = ease(prog(u, 0, .6))
    pc = ease(I.at('corner', .6))
    qr(g, 490, 860, 520, fglow=pc)
    brackets(g, 490, 860, lerp(360, 300, pv), CY, .8)
    sy = 860 - 260 + 520 * ((I.t * .5) % 1)
    scan_line(g, 210, 770, sy, a=.6 * (1 - pc * .6))
    with sat(g, 490, 1182, out_back(I.at('three', .45))):
        g.pill(0, 0, 320, 58, OR, 'FINDER SQUARES', DARK, 26, glow=OR)
    if pc > .5:
        for (fr, fc) in FINDERS:
            m = 520 / N
            g.sparkle(230 + fc * m + 3.5 * m, 600 + fr * m + 3.5 * m, 18, '#FFFFFF', .9 * pc)


def s8(g, u, I):          # 1:1:3:1:1
    d = dur(I)
    m = 76
    cx, cy = 490, 790
    x0 = cx - 3.5 * m
    # one big finder pattern
    g.rrect(x0 - 30, cy - 3.5 * m - 30, 7 * m + 60, 7 * m + 60, 20); g.fill(PAPER)
    g.rrect(x0, cy - 3.5 * m, 7 * m, 7 * m, 18); g.fill(DARK)
    g.rrect(x0 + m, cy - 2.5 * m, 5 * m, 5 * m, 12); g.fill(PAPER)
    g.rrect(x0 + 2 * m, cy - 1.5 * m, 3 * m, 3 * m, 10); g.fill(DARK)
    pl = ease(prog(u, .1, .6))
    scan_line(g, x0 - 40, lerp(x0 - 40, x0 + 7 * m + 40, pl), cy, a=.9)
    segs = ((0, 1, '1', OR), (1, 1, '1', CY), (2, 3, '3', OR), (5, 1, '1', CY), (6, 1, '1', OR))
    for k, (st, w, lab, col) in enumerate(segs):
        p = out_back(prog(u, .4 + k * (d - .9) / 5 * .9, .75 + k * (d - .9) / 5 * .9))
        if p <= 0:
            continue
        a0, a1 = x0 + st * m + 4, x0 + (st + w) * m - 4
        yb = cy + 3.5 * m + 80
        with sat(g, (a0 + a1) / 2, yb, p):
            g.rrect(-(a1 - a0) / 2, -12, a1 - a0, 24, 10); g.fill(col)
            g.text(0, 84, lab, 76, col, which='body')
        g.ctx.move_to((a0 + a1) / 2, cy + 3.5 * m + 36); g.ctx.line_to((a0 + a1) / 2, yb - 14)
        g.stroke(col, 3, .6 * p)


def s9(g, u, I):          # that ratio rarely appears in print
    with sat(g, 400, 850, 1, rot=-.04):
        g.card(-300, -300, 600, 600, PAPER, 14)
        g.rrect(-260, -260, 520, 50, 6); g.fill(DARK)
        g.text(0, -222, 'THE DAILY PAGE', 34, PAPER)
        R = random.Random(4)
        for j in range(12):
            w = R.uniform(300, 520)
            g.rrect(-260, -180 + j * 36, w if j % 4 != 3 else w * .6, 14, 7); g.fill('#B9A982')
        g.rrect(60, -170, 200, 150, 8); g.fill('#D9CFB2')
    # magnifier sweeping
    ph = I.t * .9
    mx, my = 400 + 170 * math.sin(ph), 850 + 120 * math.sin(ph * 1.7)
    g.circle(mx, my, 110); g.fill('#E8FBFF', .18, keep=True); g.stroke(STEEL, 14)
    with g.at(mx, my, 1, rot=.8):
        g.rrect(100, -16, 150, 32, 14); g.fill('#5A3A20')
    pr = ease(I.at('rarely', .6))
    for k, (x, y) in enumerate(((250, 700), (520, 980), (330, 1040))):
        if pr > k * .3:
            g.cross(x, y, .9, RED)
    with sat(g, 780, 640, out_back(I.at('ratio', .45))):
        g.pill(0, 0, 220, 56, OR, '1:1:3:1:1', DARK, 28)
    with sat(g, 760, 1100, out_back(I.at('print', .45))):
        g.pill(0, 0, 290, 58, GOLD, 'RARE IN PRINT', DARK, 26, glow=GOLD)


def s10(g, u, I):         # spot it from any angle
    rot = math.sin(I.t * 1.2) * .9 + I.t * .6
    with sat(g, 490, 840, 1, rot=rot):
        qr(g, 0, 0, 420, fglow=.9)
    # three scan lines through the finders, all reading the same ratio
    pa = ease(I.at('angle', .5))
    brackets(g, 490, 840, 320, CY, .8)
    with sat(g, 490, 1150, out_back(I.at('any', .45))):
        g.pill(0, 0, 280, 60, GREEN, 'ANY ANGLE', DARK, 30, glow=GREEN)
    if pa > 0:
        g.check(820, 620, 1.3 * pa, GREEN)
    for k, (an) in enumerate((.0, 2.1, 4.2)):
        a = .6 * (.5 + .5 * math.sin(I.t * 4 + an))
        g.sparkle(490 + 330 * math.cos(an + I.t), 840 + 330 * math.sin(an + I.t), 12, CY, a)


def s11(g, u, I):         # spare backup data woven in
    ps = ease(I.at('spare', .8))
    qr(g, 490, 850, 500, spare_a=ps)
    with sat(g, 490, 560, out_back(I.at('clever', .45))):
        g.pill(0, 0, 340, 58, OR, 'ERROR CORRECTION', DARK, 24, glow=OR)
    with sat(g, 490, 1150, out_back(I.at('backup', .45))):
        g.pill(0, 0, 280, 58, CY, 'BACKUP DATA', DARK, 28, glow=CY)


def stain(g, x, y, r, t, a=1.0):
    """Coffee spill: soft blotches, a translucent body and a darker drying ring."""
    R = random.Random(9)
    for k in range(7):
        an = k * math.tau / 7 + .4
        rr = r * R.uniform(.35, .55)
        g.circle(x + r * .55 * math.cos(an), y + r * .5 * math.sin(an), rr); g.fill('#8A5A30', .55 * a)
    g.circle(x, y, r * .78); g.fill('#9A6A3A', .75 * a)
    g.circle(x, y, r * .8); g.stroke('#5A3418', 10, .7 * a)
    g.ellipse(x - r * .25, y - r * .3, r * .22, r * .1); g.fill('#FFFFFF', .18 * a)
    for k in range(3):                      # small splash drops
        g.circle(x - r * (1.0 + .18 * k), y - r * (.7 - .35 * k), r * (.09 - .02 * k)); g.fill('#7A4A26', .8 * a)


def s12(g, u, I):         # ~30% damage and it still scans
    d = dur(I)
    pd = ease(prog(u, .2, d * .75))
    qr(g, 460, 850, 460)
    # coffee stain + tear in the bottom-right
    stain(g, 590, 960, 150 * pd + 1, I.t, a=pd)
    # meter
    pm = ease(I.at('thirty', .8))
    g.rrect(780, 600, 56, 420, 28); g.fill('#16243A', keep=True); g.stroke('#3A5878', 4)
    hh = 400 * .3 * pm
    g.rrect(788, 1010 - hh, 40, hh, 18); g.fill(RED)
    if pm > 0:
        g.text(808, 1070, '%d%%' % int(30 * pm), 40, RED, which='body')
    ok = ease(prog(u, d - 1.2, d - .7))
    if ok > 0:
        with sat(g, 460, 1160, out_back(ok)):
            g.pill(0, 0, 300, 60, GREEN, 'STILL SCANS', DARK, 28, glow=GREEN)
    with sat(g, 300, 570, out_back(I.at('top', .45))):
        g.pill(0, 0, 220, 54, OR, 'LEVEL H', DARK, 28)


def s13(g, u, I):         # a logo in the middle
    pl = ease(I.at('logo', .6))
    qr(g, 490, 860, 500, logo=pl, hole=(7, 13) if pl > .2 else None, t=I.t)
    with sat(g, 490, 560, out_back(I.at('hide', .45))):
        g.pill(0, 0, 330, 56, OR, 'LOGO = "ERRORS"', DARK, 24)
    if pl > .5:
        for k in range(6):
            an = k * math.tau / 6 + I.t
            g.sparkle(490 + 300 * math.cos(an), 860 + 300 * math.sin(an), 12, GOLD, .8)
        g.check(830, 1100, 1.1, GREEN)


def s14(g, u, I):         # free for anyone
    pt = ease(prog(u, 0, .6))
    # ticket, menu, poster each with a code
    things = ((210, 820, -.12, 'TICKET', CY), (490, 790, 0, 'MENU', GOLD), (770, 820, .12, 'POSTER', OR))
    for k, (x, y, r, lab, col) in enumerate(things):
        p = out_back(clamp(pt * 3 - k))
        with sat(g, x, y, p, rot=r):
            g.card(-120, -170, 240, 340, PAPER, 18, border=col)
            g.text(0, -120, lab, 30, DARK)
            qr(g, 0, 30, 150)
    pf = out_back(I.at('free', .5))
    with sat(g, 490, 1100, pf):
        g.pill(0, 0, 320, 70, GREEN, 'FREE TO USE', DARK, 34, glow=GREEN)
    with sat(g, 490, 570, out_back(I.at('anyone', .45))):
        g.pill(0, 0, 360, 56, PAPER, 'PATENT SHARED', DARK, 26)


def s15(g, u, I):         # weirdest place you've scanned one?
    def screen(gg):
        gg.rrect(-150, -270, 300, 540, 0); gg.fill('#0A1626')
        qr(gg, 0, -20, 190)
        brackets(gg, 0, -20, 130, CY, .9, 6)
    phone(g, 330, 850, .9, I.t, inner=screen, rot=-.08)
    g.qmark(720, 800, 200, OR, a=.7 + .3 * math.sin(I.t * 4))
    for k in range(5):
        an = k * math.tau / 5 + I.t * .6
        g.sparkle(720 + 170 * math.cos(an), 760 + 110 * math.sin(an), 12, GOLD, .7)
    gizmo(g, 760, 1100, 110, I.t, 'think', look=(-.8, -.3))


SHOTS = {0: s0, 1: s1, 2: s2, 3: s3, 4: s4, 5: s5, 6: s6, 7: s7, 8: s8, 9: s9,
         10: s10, 11: s11, 12: s12, 13: s13, 14: s14, 15: s15}
