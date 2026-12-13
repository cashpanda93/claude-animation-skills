"""Invented Daily #1: The microwave was invented by accident. Visual zone y 520-1180, centre x 490."""
import math
import random

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, shade, mix

CX = 490
OR = '#FF8A1F'
CY = '#3DE8FF'
STEEL = '#C9D3DD'
STEEL_D = '#5D6A77'
COPPER = '#D9824A'
CHOC = '#5E3219'
CHOC_L = '#8A4E2A'
CREAM = '#FFF4D6'
RED = '#FF4D5A'
GREEN = '#5CFF9D'
GOLD = '#FFC93C'
SIL = '#1E3046'          # silhouette fill
DARK = '#0B1320'


def sat(g, x=0, y=0, s=1.0, **kw):
    """g.at with the scale kept off zero (a zero scale makes cairo's matrix singular)."""
    return g.at(x, y, s if abs(s) > .002 else .002, **kw)


# ------------------------------------------------------------------ drawing helpers
def waves(g, x, y, ang, t, col=CY, a=1.0, r0=40, r1=320, n=4, spread=.7, w=8, speed=.9):
    """Arcs travelling outward from (x, y) in direction ang."""
    if a <= 0:
        return
    for k in range(n):
        ph = (t * speed + k / n) % 1
        r = lerp(r0, r1, ph)
        g.ctx.new_path()
        g.ctx.arc(x, y, r, ang - spread / 2, ang + spread / 2)
        g.stroke(col, w, a * math.sin(ph * math.pi))


def magnetron(g, x, y, s, t, glow=1.0):
    """End-on cavity magnetron: copper anode with eight keyhole cavities on a finned block."""
    with sat(g, x, y, s):
        g.glow(0, 0, 260, OR, .3 * glow)
        g.rrect(-150, -150, 300, 300, 34)
        g.paint(g.lgrad(-150, -150, 150, 150, [(0, '#D5DEE7'), (.5, '#9AA7B4'), (1, '#55616E')]), keep=True)
        g.stroke('#3E4A56', 5)
        for k in range(-4, 5):
            g.ctx.move_to(-136, k * 30); g.ctx.line_to(-124, k * 30)
            g.ctx.move_to(124, k * 30); g.ctx.line_to(136, k * 30)
        g.stroke('#3E4A56', 4, .7)
        g.circle(0, 0, 122)
        g.paint(g.rgrad(-40, -45, 190, [(0, '#FFC58F'), (.5, COPPER), (1, '#7A3E1A')]))
        for i in range(8):
            a_ = i * math.tau / 8 + math.pi / 8
            with g.at(0, 0, 1, rot=a_):
                g.rrect(36, -6, 46, 12, 4); g.fill('#2A1608')
                g.circle(84, 0, 18); g.fill('#2A1608')
        g.circle(0, 0, 44); g.fill('#2A1608')
        g.glow(0, 0, 80, '#FFB36B', .75 * glow)
        for i in range(4):
            a_ = t * 3 + i * math.tau / 4
            g.ctx.new_path(); g.ctx.arc(0, 0, 30, a_, a_ + .9)
            g.stroke(CY, 5, .85 * glow)
        g.circle(0, 0, 14); g.fill('#FFE2B8')


def candy_bar(g, x, y, s, melt=0.0, rot=0.0, t=0.0):
    """Chocolate bar half out of a plain orange wrapper; melt 0..1 softens the squares and grows drips."""
    with sat(g, x, y, s, rot=rot):
        g.shadow(0, 70 + melt * 30, 150, 14, .3)
        sag = melt * 20
        cx = g.ctx
        cx.new_path()
        cx.move_to(-135, -50); cx.line_to(30, -50); cx.line_to(30, 50)
        cx.curve_to(-20, 50 + sag, -90, 50 + sag * 1.3, -135, 50 + sag * .5)
        cx.close_path()
        g.paint(g.lgrad(0, -50, 0, 60, [(0, CHOC_L), (1, CHOC)]))
        for r in range(2):
            for i in range(3):
                g.rrect(-126 + i * 50, -42 + r * 44, 40, 36, 9)
                g.fill(shade(CHOC_L, .12), (1 - melt) * .9)
        drips = ((-112, 1.0), (-72, .55), (-34, .85), (8, .4))
        for k, (dx, ln) in enumerate(drips):
            L = melt * 95 * ln * (1 + .06 * math.sin(t * 2 + k))
            if L > 2:
                g.rrect(dx - 9, 38, 18, 14 + L, 9); g.fill(CHOC)
                g.circle(dx, 50 + L, 12); g.fill(CHOC)
                g.circle(dx - 3, 46 + L, 3.5); g.fill('#FFFFFF', .35)
        g.ellipse(-80, -30, 40, 7); g.fill('#FFFFFF', .18)
        # wrapper: no logo, just stripes
        cx.new_path()
        cx.move_to(10, -62); cx.line_to(150, -62)
        for k in range(6):
            cx.line_to(160 if k % 2 == 0 else 150, -62 + (k + 1) * 124 / 6)
        cx.line_to(10, 62); cx.close_path()
        g.paint(g.lgrad(0, -62, 0, 62, [(0, '#FFB25C'), (.5, OR), (1, '#C9600E')]))
        g.rrect(10, -16, 142, 32, 4); g.fill(CY, .85)
        g.rrect(10, -62, 8, 124, 3); g.fill('#FFFFFF', .35)


def popcorn(g, x, y, s, rot=0.0, a=1.0):
    with sat(g, x, y, s, rot=rot, alpha=a):
        for dx, dy, r in ((-14, -6, 20), (12, -12, 18), (16, 10, 17), (-8, 14, 16), (0, -2, 18)):
            g.blob(dx, dy, r, CREAM)
        g.circle(5, 6, 7); g.fill(GOLD)


def kernel(g, x, y, s, rot=0.0):
    with sat(g, x, y, s, rot=rot):
        cx = g.ctx
        cx.new_path(); cx.move_to(0, 16); cx.curve_to(-16, 6, -14, -16, 0, -16); cx.curve_to(14, -16, 16, 6, 0, 16)
        g.paint(g.rgrad(-4, -6, 24, [(0, '#FFE58A'), (1, '#E08A10')]))
        g.circle(0, 11, 4); g.fill(CREAM)


def silhouette(g, x, y, h, col=SIL, rim=CY, a=1.0, arm=0.0):
    """Stylised engineer in a lab coat, feet at (x, y). A flat silhouette with a rim light: no face."""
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
        cx.line_to(-126, -175); cx.line_to(126, -175); cx.line_to(118, -380)
        cx.curve_to(118, -420, 110, -450, 70, -455)
        cx.close_path()
        g.paint(g.lgrad(-120, 0, 120, 0, [(0, shade(col, .12)), (1, shade(col, -.1))]), keep=True)
        g.stroke(rim, 4, .55)
        cx.move_to(-40, -455); cx.line_to(0, -350); cx.line_to(40, -455)
        cx.move_to(0, -350); cx.line_to(0, -180)
        g.stroke(rim, 3, .4)
        g.rrect(36, -330, 52, 42, 8); g.stroke(rim, 3, .4)
        g.rrect(-18, -490, 36, 44, 10); g.fill(col)
        g.circle(0, -540, 64); g.fill(col, keep=True); g.stroke(rim, 4, .55)
        cx.new_path(); cx.arc(0, -548, 66, math.pi * 1.08, math.pi * 1.92); g.stroke(rim, 6, .25)


def old_oven(g, x, y, s, t=0.0, glow=0.0, a=1.0, sy=1.0):
    """The first commercial microwave oven, about 6 ft tall: bottom centre at (x, y), 600 px tall at s=1."""
    with sat(g, x, y, s, alpha=a):
        with g.at(0, 0, 1, sx=1 / sy if sy != 1 else 1, sy=sy):
            g.shadow(0, 0, 175, 20, .4)
            g.rrect(-150, -40, 300, 40, 8); g.fill('#2E3A46')
            g.rrect(-140, -600, 280, 565, 22)
            g.paint(g.lgrad(-140, 0, 140, 0, [(0, '#7E8B98'), (.35, '#E6ECF2'), (.7, '#B8C3CE'), (1, '#6B7885')]), keep=True)
            g.stroke(STEEL_D, 5)
            for k in range(7):
                g.rrect(-102 + k * 30, -575, 14, 64, 6); g.fill('#4A5662')
            g.rrect(-118, -490, 236, 210, 16)
            g.paint(g.lgrad(0, -490, 0, -280, [(0, '#C3CDD7'), (1, '#8E9AA6')]), keep=True); g.stroke(STEEL_D, 4)
            g.rrect(-88, -462, 150, 124, 10); g.fill('#101820')
            g.glow(-13, -400, 110, OR, .7 * glow)
            g.rrect(80, -440, 16, 80, 8); g.fill('#3A4652')
            for k in range(3):
                kx = -70 + k * 70
                g.circle(kx, -232, 21); g.fill('#2E3A46')
                ang = t * .6 + k * 2
                g.ctx.move_to(kx, -232); g.ctx.line_to(kx + math.cos(ang) * 15, -232 + math.sin(ang) * 15)
                g.stroke(OR, 5)
            g.rrect(-118, -190, 236, 132, 12); g.fill('#9AA6B2')
            for k in range(4):
                g.ctx.move_to(-96, -168 + k * 28); g.ctx.line_to(96, -168 + k * 28)
            g.stroke('#6B7885', 4)
            # water-cooling pipe on the side
            g.ctx.move_to(140, -170); g.ctx.line_to(176, -170); g.ctx.line_to(176, -20)
            g.stroke('#7E8B98', 14)


def microwave(g, x, y, s, t, glow=1.0, food=True, timer='0:30'):
    """A modern countertop microwave, centred at (x, y); 500 x 310 at s=1."""
    with sat(g, x, y, s):
        g.shadow(0, 162, 260, 22, .4)
        g.rrect(-250, -155, 500, 310, 28)
        g.paint(g.lgrad(0, -155, 0, 155, [(0, '#EEF3F8'), (.5, '#C3CDD7'), (1, '#8E9AA6')]), keep=True)
        g.stroke(STEEL_D, 5)
        g.rrect(-228, -132, 336, 264, 18); g.fill('#0B1A2A')
        with g.clip_rect(-216, -120, 312, 240, 12):
            g.glow(-60, 10, 260, OR, .55 * glow)
            g.glow(-60, 30, 150, '#FFD27A', .35 * glow)
            if food:
                g.ellipse(-60, 92, 128, 22); g.fill('#DDE6EE', .35 + .3 * glow)
                g.ctx.new_path(); g.ctx.arc(-60, 40, 70, 0, math.pi); g.ctx.close_path()
                g.paint(g.lgrad(-130, 0, 10, 0, [(0, '#E8EEF4'), (1, '#9AA7B4')]))
                g.ellipse(-60, 42, 70, 13); g.fill('#E8743B')
                g.smoke(-60, 20, t, .5, '#FFFFFF', .25 * glow, 4, 3)
            for i in range(-216, 100, 18):
                for j in range(-120, 125, 18):
                    g.circle(i, j, 2.2)
            g.fill('#000000', .25)
            g.ctx.move_to(-200, -110); g.ctx.line_to(-120, -110); g.ctx.line_to(-190, 40)
            g.ctx.close_path(); g.fill('#FFFFFF', .06)
        g.rrect(122, -132, 108, 264, 14); g.fill('#26323E')
        g.rrect(136, -116, 80, 40, 7); g.fill('#05111B')
        g.text(176, -86, timer, 26, CY)
        for r in range(3):
            for c in range(3):
                g.rrect(138 + c * 26, -58 + r * 30, 20, 22, 5); g.fill('#8E9AA6', .8)
        g.rrect(138, 48, 76, 34, 10); g.fill(OR)
        g.rrect(138, 92, 76, 26, 8); g.fill('#5D6A77')


def molecule(g, x, y, s, ang=0.0, heat=0.0, a=1.0):
    """Water molecule: red oxygen, two white hydrogens."""
    with sat(g, x, y, s, rot=ang, alpha=a):
        if heat > 0:
            g.glow(0, 10, 130, OR, .55 * heat)
        pts = [(side * math.sin(.91) * 64, math.cos(.91) * 64) for side in (-1, 1)]
        for hx, hy in pts:
            g.ctx.move_to(0, 0); g.ctx.line_to(hx, hy)
        g.stroke('#C9D3DD', 12)
        for hx, hy in pts:
            g.blob(hx, hy, 28, '#F2F6FA')
        g.blob(0, 0, 44, mix('#FF5A4D', '#FFB03B', heat * .5))
        g.ellipse(-14, -16, 12, 7); g.fill('#FFFFFF', .4)


def thermometer(g, x, y0, y1, level, a=1.0):
    g.rrect(x - 26, y1, 52, y0 - y1, 26); g.fill('#EEF3F8', .95 * a)
    g.circle(x, y0, 46); g.fill('#EEF3F8', a)
    g.circle(x, y0, 34); g.fill(RED, a)
    top = lerp(y0 - 20, y1 + 24, clamp(level))
    g.rrect(x - 13, top, 26, y0 - top, 13); g.fill(RED, a)
    for k in range(6):
        yy = lerp(y0 - 60, y1 + 30, k / 5)
        g.ctx.move_to(x + 30, yy); g.ctx.line_to(x + 48, yy)
    g.stroke('#EEF3F8', 4, .7 * a)


def stamp(g, x, y, s, word, col=RED, rot=-.18):
    with sat(g, x, y, s, rot=rot):
        g.font(96, 'head')
        w = g.ctx.text_extents(word).x_advance
        g.rrect(-w / 2 - 34, -70, w + 68, 130, 22); g.fill(DARK, .55, keep=True)
        g.stroke(col, 10)
        g.text(0, 30, word, 96, col)


def food_disc(g, x, y, r, mode='out', f=0.0):
    """Cross-section of a thick round food. mode 'out': heat ring from outside reaching inward to fraction f.
    mode 'in' (the myth): hot core of radius fraction f."""
    g.shadow(x, y + r + 12, r * .95, 22, .35)
    g.circle(x, y, r + 16)
    g.paint(g.rgrad(x - r * .3, y - r * .3, r * 1.4, [(0, '#E0A458'), (1, '#9A5A22')]))
    hot, warm, cool = '#FF5A2A', '#FFB03B', '#D9CDB4'
    f = clamp(f)
    if mode == 'out':
        edge = clamp(1 - f, .02, .98)
        stops = [(0, cool), (max(0, edge - .12), cool), (edge, warm), (1, hot)]
    else:
        c = clamp(f, .02, .9)
        stops = [(0, hot), (c * .6, hot), (c, warm), (min(1, c + .14), cool), (1, cool)]
    g.circle(x, y, r)
    g.paint(g.rgrad(x, y, r, stops))
    R = random.Random(4)
    for _ in range(26):
        a_ = R.uniform(0, math.tau); d = R.uniform(0, r * .85)
        g.ellipse(x + math.cos(a_) * d, y + math.sin(a_) * d, R.uniform(5, 11), R.uniform(3, 7))
    g.fill('#FFFFFF', .18)


def gizmo(g, x, y, size, t, pose='idle', look=(0, 0), a=1.0):
    mascots.draw(g, 'gizmo', x, y, size, t, pose, look, alpha=a)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: glowing microwave, popcorn bursting, melting candy bar, Gizmo amazed
    g.glow(610, 860, 400, OR, .28)
    R = random.Random(11)
    n = 16
    flights = [(R.uniform(500, 680), R.uniform(-230, 230), R.uniform(-900, -650), (k * 7 % n) / n, R.uniform(-3, 3))
               for k in range(n)]

    def fly(front):
        for k, (x0, vx, vy, ph0, spin) in enumerate(flights):
            if (k % 3 == 0) != front:
                continue
            ph = (u * .42 + ph0) % 1
            tt = ph * 1.1
            px, py = x0 + vx * tt, 735 + vy * tt + 900 * tt * tt
            popcorn(g, px, py, 1.1 if front else .95, spin * tt, clamp(ph * 10) * clamp((1 - ph) * 4))
    fly(False)
    microwave(g, 610, 870, .84, I.t, glow=1.0, timer='0:00')
    fly(True)
    g.ellipse(610, 1140, 170, 28); g.fill('#EEF3F8', .9)
    candy_bar(g, 600, 1090, .86, melt=.55 + .25 * ease(prog(u, 0, 2.5)), t=I.t)
    gizmo(g, 210, 930, 250, I.t, 'wow', look=(1, 0))
    p = I.at('accident', .5)
    if p > 0:
        for k, (sx, sy) in enumerate(((380, 640), (860, 680), (330, 1120), (880, 1100))):
            g.sparkle(sx, sy, 22 * out_back(p), '#FFFFFF', p * (.6 + .4 * math.sin(I.t * 5 + k)))


def s1(g, u, I):          # 1940s radar: engineer silhouette beside a radar scope console
    g.card(420, 640, 470, 470, '#152536', 40, border='#2E4A66')
    sx, sy, sr = 655, 830, 160
    g.circle(sx, sy, sr + 14); g.fill('#0A1622')
    g.circle(sx, sy, sr); g.paint(g.rgrad(sx, sy, sr, [(0, '#0E3A3A'), (1, '#06171C')]))
    for k in (1, 2, 3):
        g.ctx.new_path(); g.ctx.arc(sx, sy, sr * k / 3.2, 0, math.tau)
    g.ctx.move_to(sx - sr, sy); g.ctx.line_to(sx + sr, sy); g.ctx.move_to(sx, sy - sr); g.ctx.line_to(sx, sy + sr)
    g.stroke(CY, 2, .3)
    ang = I.t * 2.2
    for k in range(12):
        a0 = ang - k * .06
        g.ctx.move_to(sx, sy); g.ctx.arc(sx, sy, sr, a0 - .06, a0); g.ctx.close_path()
        g.fill(CY, .3 * (1 - k / 12))
    g.ctx.move_to(sx, sy); g.ctx.line_to(sx + math.cos(ang) * sr, sy + math.sin(ang) * sr); g.stroke(CY, 4)
    p = I.at('radar', .5)
    for k, (bx, by) in enumerate(((60, -70), (-80, 40), (30, 95), (-50, -95))):
        g.glow(sx + bx, sy + by, 22, GREEN, p * (.5 + .5 * math.sin(I.t * 4 + k)))
        g.circle(sx + bx, sy + by, 7); g.fill(GREEN, p)
    for k in range(4):
        g.circle(500 + k * 80, 1050, 18); g.fill('#2E3A46')
        g.ctx.move_to(500 + k * 80, 1050); g.ctx.line_to(500 + k * 80 + 12 * math.cos(k * 1.7), 1050 + 12 * math.sin(k * 1.7))
        g.stroke(OR, 4)
    silhouette(g, 255, 1170, 540, arm=.35 * ease(prog(u, .2, 1.0)))
    pd = I.at('1940', .45)
    with sat(g, 655, 600, out_back(pd)):
        g.pill(0, 0, 200, 70, OR, '1940s', DARK, 38)
    pn = I.at('percy', .45)
    with sat(g, 275, 595, out_back(pn)):
        g.pill(0, 0, 330, 66, CY, 'PERCY SPENCER', DARK, 32)


def s2(g, u, I):          # the magnetron, sending out microwaves
    p = ease_out(prog(u, 0, .6))
    wa = I.at('micro', .6)
    waves(g, 490, 820, 0, I.t, CY, .35 + .65 * wa, 200, 450, n=4, spread=.9, w=9)
    waves(g, 490, 820, math.pi, I.t, CY, .35 + .65 * wa, 200, 450, n=4, spread=.9, w=9)
    magnetron(g, 490, 820, lerp(.9, 1.2, p), I.t, glow=.6 + .4 * I.at('tube', .6))
    pl = I.at('magnet', .5)
    with sat(g, 490, 1115, lerp(.6, 1, out_back(pl)), alpha=clamp(pl * 2)):
        g.text(0, 0, 'MAGNETRON', 66, OR, outline=DARK, ow=8)


def s3(g, u, I):          # close-up: lab coat pocket, the candy bar melts near the magnetron
    g.rrect(150, 560, 640, 640, 60)
    g.paint(g.lgrad(150, 0, 790, 0, [(0, '#2A4160'), (1, '#18283C')]))
    g.ctx.move_to(330, 560); g.ctx.line_to(470, 820); g.ctx.line_to(470, 1180)
    g.stroke(CY, 4, .35)
    for k in range(3):
        g.circle(470, 900 + k * 100, 10); g.fill('#8FA6BF', .6)
    magnetron(g, 830, 650, .42, I.t, .9)
    melt = max(.45 * I.at('pocket', 1.2), lerp(.45, 1, I.at('melt', 1.0)) if I.at('melt', 1.0) > 0 else 0)
    waves(g, 830, 650, math.pi * .78, I.t, CY, .55 + .45 * I.at('pocket', .5), 80, 330, n=4, spread=.8, w=7, speed=1.1)
    g.rrect(520, 860, 230, 50, 12); g.fill('#0F1B29')
    candy_bar(g, 630, 832, .95, melt=melt * .7, rot=-.1, t=I.t)
    g.rrect(510, 885, 250, 220, 26)
    g.paint(g.lgrad(0, 885, 0, 1105, [(0, '#355276'), (1, '#24395A')]), keep=True)
    g.stroke(CY, 3, .45)
    R = random.Random(7)
    for k in range(5):
        dx = R.uniform(540, 720); ln = R.uniform(.4, 1)
        L = melt * 150 * ln
        if L > 2:
            g.rrect(dx - 8, 885, 16, L, 8); g.fill(CHOC, .9)
            g.circle(dx, 885 + L, 11); g.fill(CHOC, .9)
    pp = I.at('pocket', .4)
    if pp > 0 and melt < .05:
        g.glow(635, 960, 170, OR, .3 * pp)
    if melt > .3:
        for k in range(3):
            ph = (I.t * .7 + k / 3) % 1
            g.glow(560 + k * 70, 790 - ph * 140, 30, '#FFFFFF', .35 * math.sin(ph * math.pi))


def s4(g, u, I):          # next test: a bag of popcorn kernels held up to the magnetron
    magnetron(g, 720, 760, .62, I.t, 1.0)
    waves(g, 720, 760, math.pi * .9, I.t, CY, .85, 110, 360, n=4, spread=.7, w=7, speed=1.2)
    bx, by = 360, 860
    g.rrect(100, by - 10, bx - 160, 84, 40); g.fill(SIL, keep=True); g.stroke(CY, 3, .4)
    g.rrect(100, by - 22, 46, 108, 14); g.fill(shade(SIL, .1))
    g.ctx.new_path()
    g.ctx.move_to(bx - 110, by - 120); g.ctx.line_to(bx + 110, by - 120); g.ctx.line_to(bx + 90, by + 130); g.ctx.line_to(bx - 90, by + 130)
    g.ctx.close_path()
    g.paint(g.lgrad(bx - 110, 0, bx + 110, 0, [(0, '#E7C795'), (1, '#B98E52')]))
    for k in range(5):
        g.ctx.move_to(bx - 100 + k * 50, by - 110); g.ctx.line_to(bx - 80 + k * 42, by + 120)
    g.stroke('#9C7440', 2, .35)
    jit = clamp(u / 1.6)
    R = random.Random(5)
    for k in range(16):
        kx = bx + R.uniform(-90, 90); ky = by - 120 - R.uniform(0, 40)
        kx += math.sin(I.t * 40 + k * 3) * 5 * jit; ky += math.cos(I.t * 37 + k) * 5 * jit
        kernel(g, kx, ky, 1.3, R.uniform(-1, 1))
    g.ellipse(bx - 92, by + 32, 40, 48); g.fill(shade(SIL, .15), keep=True); g.stroke(CY, 3, .4)
    pp = I.at('popcorn', .5)
    if pp > 0:
        g.qmark(520, 640, 120, OR, a=pp * (.6 + .4 * math.sin(I.t * 5)))


def lab_room(g, t):
    for row, yy in enumerate((640, 800)):
        g.rrect(120, yy, 760, 16, 6); g.fill('#3A4E66')
        R = random.Random(row + 2)
        x = 150
        while x < 840:
            w = R.uniform(40, 70); h = R.uniform(60, 110)
            col = R.choice((CY, OR, GREEN, '#B57BFF', '#FFD24A'))
            g.rrect(x, yy - h, w, h, 14); g.fill('#DDE6EE', .25)
            g.rrect(x + 4, yy - h * .55, w - 8, h * .55 - 2, 10); g.fill(col, .65)
            x += w + R.uniform(20, 46)
    g.rrect(110, 1050, 780, 40, 10); g.fill('#5D6A77')
    g.rrect(140, 1090, 34, 90, 8); g.fill('#3A4652'); g.rrect(826, 1090, 34, 90, 8); g.fill('#3A4652')


def s5(g, u, I):          # popcorn bursts all over the lab
    lab_room(g, I.t)
    magnetron(g, 490, 980, .45, I.t, 1.0)
    t0 = I.word('popped') - .08
    tt = I.t - t0
    R = random.Random(21)
    if tt < 0:
        for k in range(10):
            kernel(g, 430 + k * 13, 1040 + math.sin(I.t * 40 + k) * 4, 1.0, k)
        return
    g.glow(490, 960, 300, '#FFF4D6', .5 * clamp(1 - tt * 1.5))
    for k in range(46):
        ang = R.uniform(-math.pi * .95, -math.pi * .05)
        sp = R.uniform(450, 1150)
        spin = R.uniform(-6, 6)
        x = 490 + math.cos(ang) * sp * tt
        y = 960 + math.sin(ang) * sp * tt + 1100 * tt * tt
        x = clamp(x, 140, 860)
        y = min(y, 1036)
        popcorn(g, x, y, R.uniform(.9, 1.4), spin * min(tt, .8))


def s6(g, u, I):          # 1947: the first microwave oven, in a showroom spotlight
    g.ctx.new_path(); g.ctx.move_to(420, 520); g.ctx.line_to(560, 520); g.ctx.line_to(760, 1170); g.ctx.line_to(220, 1170)
    g.ctx.close_path(); g.fill('#FFFFFF', .06)
    g.ellipse(490, 1160, 300, 34); g.fill('#2A3E55')
    p = out_back(prog(u, 0, .6))
    old_oven(g, 490, 1160, .95 * lerp(.6, 1, p), I.t, glow=.6, a=clamp(p * 2))
    ps = I.at('sale', .45)
    ps = max(ps, I.at('1947', .45))
    with sat(g, 790, 660, out_back(ps)):
        g.pill(0, 0, 220, 84, OR, '1947', DARK, 50, glow=OR)
    for k in range(5):
        g.sparkle(200 + k * 150, 600 + (k % 2) * 80, 12, '#FFFFFF', ps * (.5 + .5 * math.sin(I.t * 3 + k)))


def s7(g, u, I):          # about 6 ft tall, about 750 lb: oven beside a person for scale
    pw = I.at('pound', .35)
    bounce = 1 - .06 * math.sin(clamp(pw) * math.pi)
    old_oven(g, 420, 1160, .95, I.t, glow=.3, sy=bounce)
    silhouette(g, 745, 1160, 520, col='#26405E')
    ph = I.at('six', .8)
    x = 235
    top = 1160 - 600 * .95
    g.ctx.move_to(x + 20, 1160); g.ctx.line_to(x, 1160); g.ctx.line_to(x, lerp(1160, top, ph)); g.ctx.line_to(x + 20, lerp(1160, top, ph))
    g.stroke(OR, 7)
    with sat(g, x, 880, out_back(I.at('feet', .45))):
        g.pill(0, 0, 170, 70, OR, '~6 FT', DARK, 38)
    with sat(g, 745, 585, out_back(I.at('seven', .45))):
        g.pill(0, 0, 250, 78, CY, '~750 LB', DARK, 42, glow=CY)
    if pw > 0:
        for k in (-1, 1):
            g.ctx.move_to(420 + k * 160, 1168); g.ctx.line_to(420 + k * 190, 1175); g.ctx.line_to(420 + k * 215, 1168)
            g.stroke('#8FA6BF', 4, pw * .8)


def s8(g, u, I):          # cost thousands of dollars: swinging price tag and coin stacks
    pc = I.at('dollar', 1.0)
    for side, x in ((-1, 205), (1, 775)):
        n = int(2 + 7 * pc)
        for k in range(n):
            yy = 1150 - k * 26
            g.ellipse(x, yy, 72, 20); g.paint(g.lgrad(x - 72, 0, x + 72, 0, [(0, '#C98A12'), (.5, '#FFE27A'), (1, '#C98A12')]))
            g.ellipse(x, yy - 4, 60, 13); g.fill('#FFD24A')
    rot = .12 * math.sin(I.t * 2.2) * math.exp(-u * .6)
    pin = (490, 560)
    g.ctx.move_to(*pin); g.ctx.line_to(490 + math.sin(rot) * 140, 560 + math.cos(rot) * 140); g.stroke('#DDE6EE', 4)
    g.circle(*pin, 10); g.fill('#DDE6EE')
    with sat(g, 490, 560, 1, rot=rot):
        g.ctx.new_path()
        g.ctx.move_to(0, 120); g.ctx.line_to(220, 200); g.ctx.line_to(220, 520); g.ctx.line_to(-220, 520); g.ctx.line_to(-220, 200)
        g.ctx.close_path()
        g.paint(g.lgrad(0, 120, 0, 520, [(0, '#FFE0B8'), (1, '#F3B978')]), keep=True)
        g.stroke('#C9600E', 6)
        g.circle(0, 180, 16); g.fill('#0B1320')
        g.text(0, 380, '$$$$', 140, '#C9600E')
        pt = I.at('thousand', .45)
        with sat(g, 0, 460, out_back(pt)):
            g.text(0, 18, 'THOUSANDS', 50, DARK)


def s9(g, u, I):          # how does yours work? today's kitchen microwave, Gizmo wondering
    for i in range(7):
        for j in range(4):
            g.rrect(130 + i * 108, 580 + j * 100, 100, 92, 10); g.fill('#DDE6EE', .07)
    g.rrect(110, 1000, 780, 36, 10); g.fill('#B8C3CE')
    g.rrect(130, 1036, 740, 140, 12); g.fill('#22354B')
    for k in range(3):
        g.rrect(150 + k * 245, 1056, 225, 100, 10); g.stroke('#3A5878', 3)
    on = I.at('work', .6)
    microwave(g, 590, 860, .74, I.t, glow=on, food=True, timer='1:00' if on > .5 else '0:00')
    gizmo(g, 225, 890, 230, I.t, 'think', look=(1, -.3))
    g.qmark(330, 650, 110, OR, a=.6 + .4 * math.sin(I.t * 4))


BOX = (170, 610, 830, 1090)


def bounce_path(n=11):
    x0, y0, x1, y1 = BOX
    x, y = 760, 660
    dx, dy = -.78, .62
    pts = [(x, y)]
    for _ in range(n):
        tx = ((x0 - x) / dx) if dx < 0 else ((x1 - x) / dx)
        ty = ((y0 - y) / dy) if dy < 0 else ((y1 - y) / dy)
        tm = min(tx, ty)
        x, y = x + dx * tm, y + dy * tm
        if tx < ty:
            dx = -dx
        else:
            dy = -dy
        pts.append((x, y))
    return pts


def s10(g, u, I):         # cutaway: microwaves bounce around the metal box
    x0, y0, x1, y1 = BOX
    g.rrect(x0 - 24, y0 - 24, x1 - x0 + 48, y1 - y0 + 48, 30)
    g.paint(g.lgrad(x0, 0, x1, 0, [(0, '#7E8B98'), (.5, '#E6ECF2'), (1, '#7E8B98')]))
    g.rrect(x0, y0, x1 - x0, y1 - y0, 14); g.fill('#0E1C2B')
    g.rrect(700, y0, 130, 70, 8); g.fill('#9AA6B2')
    magnetron(g, 765, 644, .2, I.t, 1)
    g.ellipse(490, 1060, 170, 22); g.fill('#DDE6EE', .5)
    g.ctx.new_path(); g.ctx.arc(490, 1010, 80, 0, math.pi); g.ctx.close_path(); g.fill('#E8EEF4')
    g.ellipse(490, 1012, 80, 14); g.fill('#E8743B')
    pts = bounce_path()
    segs = list(zip(pts, pts[1:]))
    lens = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in segs]
    total = sum(lens)
    reach = total * clamp(u / 2.6) + 1
    cx = g.ctx
    first = True
    acc = 0
    head = pts[0]
    for (a, b), L in zip(segs, lens):
        if acc >= reach:
            break
        n = max(2, int(L / 8))
        ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L
        for i in range(n + 1):
            d = L * i / n
            if acc + d > reach:
                break
            w = 12 * math.sin((acc + d) / 22 - I.t * 10)
            px, py = a[0] + ux * d - uy * w, a[1] + uy * d + ux * w
            (cx.move_to if first else cx.line_to)(px, py); first = False
            head = (px, py)
        acc += L
    g.stroke(CY, 6, .9)
    g.glow(head[0], head[1], 50, CY, .8)
    pm = I.at('metal', .45)
    with sat(g, 490, 1150, out_back(pm)):
        g.pill(0, 0, 330, 62, STEEL, 'METAL WALLS', DARK, 32)


def s11(g, u, I):         # zoom into food: water molecules flip back and forth with the field
    cx_, cy_, r = 490, 830, 300
    g.circle(cx_, cy_, r + 18); g.fill('#B8C3CE')
    g.circle(cx_, cy_, r); g.paint(g.rgrad(cx_, cy_, r, [(0, '#1E4D6E'), (1, '#0E2A40')]))
    fl = I.at('flip', .6)
    osc = math.sin(I.t * math.tau * 1.6)
    with g.clip_rect(cx_ - r, cy_ - r, 2 * r, 2 * r, r):
        R = random.Random(9)
        for k, (mx, my) in enumerate(((-150, -140), (90, -170), (-40, 0), (170, 40), (-170, 130), (60, 170))):
            base = R.uniform(-2.5, 2.5)
            ang = lerp(base, osc * 1.2, fl)
            molecule(g, cx_ + mx, cy_ + my, .85, ang)
    for side in (-1, 1):
        x = cx_ + side * (r + 70)
        d = osc * fl
        if abs(d) > .1:
            g.arrow(x, cy_ + 90 * d, x, cy_ - 90 * d, OR, 10, 30, a=min(1, abs(d) * 1.5))
    pw = I.at('water', .45)
    with sat(g, 490, 515 + 40, out_back(pw)):
        g.pill(0, 0, 200, 64, CY, 'H2O', DARK, 38)


def s12(g, u, I):         # about 2.45 billion flips a second
    p = I.at('billion', 1.2)
    sp = lerp(4, 30, ease(prog(u, 0, 1.2)))
    ang = math.sin(I.t * sp) * 1.1
    for k in range(1, 4):
        molecule(g, 490, 790, 1.9, ang - k * .18 * math.copysign(1, math.cos(I.t * sp)), a=.18)
    molecule(g, 490, 790, 1.9, ang)
    for k in range(2):
        g.ctx.new_path(); g.ctx.arc(490, 790, 220 + k * 30, -2.2 + k * .3, -.9 + k * .3); g.stroke(CY, 6, .5)
        g.ctx.new_path(); g.ctx.arc(490, 790, 220 + k * 30, .9 - k * .3, 2.2 - k * .3); g.stroke(CY, 6, .5)
    with sat(g, 490, 1090, lerp(.8, 1, out_back(clamp(p * 2)))):
        g.counter(0, 0, 0, 2.45, p, '{:.2f} BILLION', 86, OR, outline=DARK, ow=8)
        g.text(0, 62, 'FLIPS PER SECOND', 40, '#FFFFFF', which='body', outline=DARK, ow=5)


def s13(g, u, I):         # all that jiggling makes heat: molecules glow, thermometer rises, steam
    hp = I.at('heat', .9)
    heat = clamp(.25 + u / 2.2) * .6 + .4 * hp
    R = random.Random(13)
    for k in range(7):
        a_ = k * math.tau / 7; d = 0 if k == 0 else 150
        if k == 0:
            mx, my = 400, 760
        else:
            mx, my = 400 + math.cos(a_) * d, 760 + math.sin(a_) * d * .8
        jx = math.sin(I.t * 31 + k * 2) * 9 * heat; jy = math.cos(I.t * 27 + k) * 9 * heat
        molecule(g, mx + jx, my + jy, .62, R.uniform(-3, 3) + math.sin(I.t * 20 + k) * .5, heat=heat)
    g.ctx.new_path(); g.ctx.arc(400, 1040, 150, 0, math.pi); g.ctx.close_path()
    g.paint(g.lgrad(250, 0, 550, 0, [(0, '#E8EEF4'), (1, '#9AA7B4')]))
    g.ellipse(400, 1042, 150, 24); g.fill('#E8743B')
    g.smoke(400, 1010, I.t, .9, '#FFFFFF', .3 + .3 * heat, 6, 2)
    thermometer(g, 790, 1110, 600, .2 + .7 * heat)


def s14(g, u, I):         # myth: it does not cook from the inside out
    f = ease(prog(u, 0, 1.4))
    food_disc(g, 490, 840, 260, 'in', .2 + .6 * f)
    for k in range(8):
        a_ = k * math.tau / 8
        r0, r1 = 70, 200
        g.arrow(490 + math.cos(a_) * r0, 840 + math.sin(a_) * r0, 490 + math.cos(a_) * r1, 840 + math.sin(a_) * r1,
                '#FFFFFF', 7, 22, a=.55 * f)
    pm = I.at('inside', .5)
    if pm > 0:
        stamp(g, 490, 840, lerp(1.6, 1, out_back(pm)), 'MYTH', RED)


def s15(g, u, I):         # truth: outer layers heat first, then heat moves inward
    f = ease(prog(u, .2, 2.8))
    food_disc(g, 490, 840, 250, 'out', lerp(.06, .55, f))
    for k in range(8):
        a_ = k * math.tau / 8 + .4
        waves(g, 490 + math.cos(a_) * 380, 840 + math.sin(a_) * 380, a_ + math.pi, I.t, CY, .6, 0, 110, n=3, spread=.6, w=6)
    pi = I.at('inward', .6)
    for k in range(6):
        a_ = k * math.tau / 6
        g.arrow(490 + math.cos(a_) * 225, 840 + math.sin(a_) * 225, 490 + math.cos(a_) * 120, 840 + math.sin(a_) * 120,
                '#FFFFFF', 8, 26, a=pi)
    po = I.at('outer', .45)
    with sat(g, 490, 1150, out_back(po)):
        g.pill(0, 0, 320, 62, GREEN, 'OUTSIDE IN', DARK, 34)


def s16(g, u, I):         # echo: one melted candy bar, popcorn orbiting, Gizmo amazed
    g.glow(490, 820, 360, OR, .3 + .1 * math.sin(I.t * 2))
    for k in range(8):
        a_ = I.t * .6 + k * math.tau / 8
        popcorn(g, 470 + math.cos(a_) * 330, 800 + math.sin(a_) * 210, 1.2, a_)
    candy_bar(g, 470, 800, 1.45, melt=.3 + .5 * I.at('melt', 1.2), t=I.t)
    gizmo(g, 790, 1030, 190, I.t, 'wow', look=(-1, -.4))
    pc = I.at('candy', .5)
    for k, (sx, sy) in enumerate(((230, 640), (720, 600), (210, 1020))):
        g.sparkle(sx, sy, 20 * out_back(pc), '#FFFFFF', pc * (.6 + .4 * math.sin(I.t * 5 + k)))


def egg(g, x, y, s):
    with sat(g, x, y, s):
        g.ctx.new_path(); g.ctx.move_to(0, -62); g.ctx.curve_to(44, -62, 52, 20, 0, 52); g.ctx.curve_to(-52, 20, -44, -62, 0, -62)
        g.paint(g.rgrad(-15, -20, 80, [(0, '#FFFFFF'), (1, '#E8D9C0')]))
        g.ellipse(-14, -26, 10, 16); g.fill('#FFFFFF', .7)


def s17(g, u, I):         # question: what would you have tested first?
    items = ((215, 'popcorn'), (490, 'egg'), (765, 'what'))
    for k, (x, kind) in enumerate(items):
        p = out_back(prog(u, .1 + k * .2, .55 + k * .2))
        with sat(g, x, 760, lerp(.5, 1, p), alpha=clamp(p * 2)):
            g.card(-105, -150, 210, 280, '#1A2C40', 34, border='#3A5878')
            if kind == 'popcorn':
                for dx, dy in ((-30, -10), (25, -30), (10, 30), (-20, 45)):
                    popcorn(g, dx, dy, 1.3, dx * .05)
            elif kind == 'egg':
                egg(g, 0, 0, 1.3)
            else:
                g.qmark(0, 0, 160, OR, a=.7 + .3 * math.sin(I.t * 4))
    gizmo(g, 490, 1035, 215, I.t, 'think', look=(0, -.6))


SHOTS = {0: s0, 1: s1, 2: s2, 3: s3, 4: s4, 5: s5, 6: s6, 7: s7, 8: s8, 9: s9, 10: s10, 11: s11, 12: s12,
         13: s13, 14: s14, 15: s15, 16: s16, 17: s17}
