"""Invented Daily #2: How burrs inspired Velcro. Visual zone y 520-1180, centre x 490."""
import math
import random

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, shade, mix

CX = 490
OR = '#FF8A1F'
CY = '#3DE8FF'
STEEL = '#C9D3DD'
STEEL_D = '#5D6A77'
RED = '#FF4D5A'
GREEN = '#5CFF9D'
GOLD = '#FFC93C'
SIL = '#1E3046'          # silhouette fill
DARK = '#0B1320'
BURR = '#7A5A2E'
BURR_L = '#B48A4E'
SPINE = '#D8B477'
PURPLE = '#B57BFF'
LEAF = '#3F8F5A'
LOOPC = '#8FE9FF'


def sat(g, x=0, y=0, s=1.0, **kw):
    """g.at with the scale kept off zero (a zero scale makes cairo's matrix singular)."""
    return g.at(x, y, s if abs(s) > .002 else .002, **kw)


def gizmo(g, x, y, size, t, pose='idle', look=(0, 0), a=1.0):
    mascots.draw(g, 'gizmo', x, y, size, t, pose, look, alpha=a)


# ------------------------------------------------------------------ drawing helpers
def burr(g, x, y, r, t=0.0, rot=0.0, a=1.0, n=34, seed=3):
    """A burdock burr: round seed head bristling with hooked spines."""
    R = random.Random(seed)
    with sat(g, x, y, 1, rot=rot, alpha=a):
        g.shadow(0, r * 1.05, r * .9, r * .18, .3)
        spines = []
        for k in range(n):
            ang = k * math.tau / n + R.uniform(-.08, .08)
            L = r * R.uniform(.55, .75)
            spines.append((ang, L))
        # back spines (darker), core, front spines
        for ang, L in spines[::2]:
            hook_spine(g, math.cos(ang) * r * .6, math.sin(ang) * r * .6, ang, L, r * .055, shade(SPINE, -.25))
        g.circle(0, 0, r * .72)
        g.paint(g.rgrad(-r * .25, -r * .3, r * 1.0, [(0, BURR_L), (.6, BURR), (1, shade(BURR, -.35))]))
        for k in range(18):
            ang = R.uniform(0, math.tau); d = R.uniform(0, r * .6)
            g.ctx.move_to(math.cos(ang) * d, math.sin(ang) * d)
            g.ctx.line_to(math.cos(ang) * (d + r * .14), math.sin(ang) * (d + r * .14))
        g.stroke(shade(SPINE, -.1), r * .04, .7)
        for ang, L in spines[1::2]:
            hook_spine(g, math.cos(ang) * r * .55, math.sin(ang) * r * .55, ang, L, r * .06, SPINE)
        g.ellipse(-r * .25, -r * .3, r * .22, r * .12); g.fill('#FFFFFF', .18)


def hook_spine(g, x, y, ang, L, w, col):
    """A straight spine ending in a little curled hook."""
    cx = g.ctx
    ex, ey = x + math.cos(ang) * L, y + math.sin(ang) * L
    cx.move_to(x, y); cx.line_to(ex, ey)
    g.stroke(col, w)
    hr = L * .12
    hx, hy = ex - math.cos(ang) * hr + math.cos(ang + math.pi / 2) * hr, ey - math.sin(ang) * hr + math.sin(ang + math.pi / 2) * hr
    cx.new_path()
    cx.arc(hx, hy, hr, ang - math.pi / 2, ang + math.pi * .75)
    g.stroke(col, w * .9)


def hook_down(g, x, y, L, r, col, w, a=1.0, d=1):
    """A J hook hanging from (x, y): straight down, curls back up on side d (+1 right, -1 left)."""
    cx = g.ctx
    cx.new_path()
    cx.move_to(x, y); cx.line_to(x, y + L)
    if d > 0:
        cx.arc_negative(x + r, y + L, r, math.pi, -math.pi * .25)
    else:
        cx.arc(x - r, y + L, r, 0, math.pi * 1.25)
    g.stroke(col, w, a)


def loop_up(g, x, y, h, wd, col, w, a=1.0, part='all'):
    """An upside-down U loop rising from base (x, y)."""
    cx = g.ctx
    cx.new_path()
    if part in ('all', 'back'):
        cx.move_to(x - wd / 2, y)
        cx.curve_to(x - wd / 2, y - h * 1.2, x + wd / 2, y - h * 1.2, x + wd / 2, y)
    if part == 'front':
        cx.move_to(x - wd * .18, y - h * .88)
        cx.curve_to(x + wd * .06, y - h * .92, x + wd * .2, y - h * .86, x + wd * .3, y - h * .8)
    g.stroke(col, w, a)


def strip(g, x, y, w, h, col, kind='hooks', t=0.0, a=1.0, n=None):
    """A Velcro strip seen from the side: base tape with hooks (down) or loops (up) along one edge."""
    g.rrect(x, y, w, h, 10)
    g.paint(g.lgrad(0, y, 0, y + h, [(0, shade(col, .2)), (1, shade(col, -.2))]))
    n = n or int(w / 34)
    for k in range(n):
        xx = x + 18 + k * (w - 36) / max(1, n - 1)
        if kind == 'hooks':
            hook_down(g, xx, y + h, 30, 9, shade(col, .35), 6, a, d=1 if k % 2 else -1)
        else:
            loop_up(g, xx, y, 34, 26 + 6 * math.sin(k * 1.7), shade(col, .4), 5, a)


def lens(g, x, y, r, rim=STEEL):
    g.glow(x, y, r * 1.35, CY, .18)
    g.circle(x, y, r + 22)
    g.paint(g.lgrad(x - r, y - r, x + r, y + r, [(0, '#E6ECF2'), (.5, '#9AA7B4'), (1, '#4E5B68')]))
    g.circle(x, y, r); g.fill('#0A1622')


def lens_glare(g, x, y, r):
    g.ctx.new_path(); g.ctx.arc(x, y, r - 16, math.pi * 1.1, math.pi * 1.45); g.stroke('#FFFFFF', 10, .18)


def silhouette(g, x, y, h, col=SIL, rim=CY, a=1.0, swing=0.0):
    """Stylised walker in a jacket, feet at (x, y). A flat silhouette with a rim light: no face."""
    s = h / 600
    cx = g.ctx
    with sat(g, x, y, s, alpha=a):
        g.shadow(0, 0, 110, 16, .3)
        for side in (-1, 1):
            with g.at(side * 30, -230, 1, rot=side * swing * .35):
                g.rrect(-24, 0, 48, 230, 20); g.fill(shade(col, -.25))
                g.rrect(-28, 206, 62, 28, 12); g.fill(shade(col, -.4))
        for side in (-1, 1):
            with g.at(side * 96, -420, 1, rot=side * .08 - side * swing * .3):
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
        cx.move_to(0, -455); cx.line_to(0, -220); g.stroke(rim, 3, .35)
        g.rrect(-18, -490, 36, 44, 10); g.fill(col)
        g.circle(0, -540, 64); g.fill(col, keep=True); g.stroke(rim, 4, .55)
        # hat brim and crown (a 1940s walking hat)
        g.ellipse(0, -585, 92, 16); g.fill(shade(col, -.2), keep=True); g.stroke(rim, 3, .45)
        g.rrect(-56, -640, 112, 58, 18); g.fill(shade(col, -.2), keep=True); g.stroke(rim, 3, .45)


def dog(g, x, y, s, t=0.0, col='#2A4160', rim=CY, walk=1.0, burrs=0.0, face=1):
    """Side-view dog silhouette, feet at y, facing right (face=1) or left (-1). burrs 0..1 adds burrs to the coat."""
    with sat(g, x, y, s, sx=s * face, sy=s):
        cx = g.ctx
        g.shadow(0, 0, 120, 12, .3)
        for k, lx in enumerate((-80, -55, 60, 85)):
            sw = math.sin(t * 9 + k * 1.6) * .3 * walk
            with g.at(lx, -95, 1, rot=sw):
                g.rrect(-12, 0, 24, 95, 10); g.fill(shade(col, -.2 if k % 2 else 0))
        # tail
        wag = math.sin(t * 8) * .3
        cx.move_to(-110, -150); cx.curve_to(-150, -170, -160 + 20 * wag, -210, -150 + 30 * wag, -235)
        g.stroke(col, 16)
        # body
        g.ellipse(0, -140, 125, 60)
        g.paint(g.lgrad(0, -200, 0, -80, [(0, shade(col, .15)), (1, shade(col, -.1))]), keep=True)
        g.stroke(rim, 3, .45)
        # neck + head
        cx.move_to(80, -170); cx.line_to(120, -235); g.stroke(col, 50)
        g.ellipse(140, -250, 52, 40); g.fill(col, keep=True); g.stroke(rim, 3, .45)
        g.ellipse(190, -238, 34, 22); g.fill(col)
        g.circle(222, -242, 8); g.fill(shade(col, -.4))
        cx.move_to(118, -280); cx.curve_to(100, -300, 96, -250, 110, -228)
        g.fill(shade(col, -.15))
        if burrs > 0:
            R = random.Random(8)
            for k in range(9):
                bx, by = R.uniform(-100, 100), R.uniform(-185, -100)
                p = clamp(burrs * 9 - k)
                if p > 0:
                    burr(g, bx, by, 15 * out_back(p), rot=k, n=14, seed=k)


def burdock(g, x, y, s, t=0.0, heads=1.0):
    """A burdock plant, ground at y: big leaves, stems, round burr heads with purple tufts."""
    with sat(g, x, y, s):
        cx = g.ctx
        for side, lr in ((-1, .3), (1, -.25), (-1, -.6)):
            with g.at(0, -30, 1, rot=side * (1.0 + .05 * math.sin(t * 1.3 + side)) + lr * .2):
                cx.new_path(); cx.move_to(0, 0)
                cx.curve_to(60, -60, 70, -230, 0, -300); cx.curve_to(-70, -230, -60, -60, 0, 0)
                g.paint(g.lgrad(-70, 0, 70, 0, [(0, shade(LEAF, .2)), (1, shade(LEAF, -.2))]))
                cx.move_to(0, -10); cx.line_to(0, -280); g.stroke(shade(LEAF, .35), 4, .7)
        stems = [(-110, -560), (0, -640), (120, -590), (-40, -470), (70, -480)]
        for k, (sx, sy) in enumerate(stems):
            sw = 6 * math.sin(t * 1.5 + k)
            cx.move_to(0, -40); cx.curve_to(sx * .3, -300, sx + sw, sy + 140, sx + sw, sy)
            g.stroke('#4E7A3A', 9)
        for k, (sx, sy) in enumerate(stems):
            p = clamp(heads * 5 - k)
            if p <= 0:
                continue
            sw = 6 * math.sin(t * 1.5 + k)
            burr(g, sx + sw, sy, 46 * out_back(p), rot=k * .7, n=22, seed=k + 20)
            for j in range(7):
                a_ = -math.pi / 2 + (j - 3) * .17
                cx.move_to(sx + sw, sy - 30 * p); cx.line_to(sx + sw + math.cos(a_) * 52 * p, sy - 30 * p + math.sin(a_) * 52 * p)
            g.stroke(PURPLE, 7, p)


def microscope(g, x, y, s, t=0.0, light=1.0, sample=True):
    """Classic lab microscope, base centre at (x, y)."""
    with sat(g, x, y, s):
        cx = g.ctx
        g.shadow(0, 0, 210, 22, .4)
        g.rrect(-190, -60, 380, 60, 24)
        g.paint(g.lgrad(0, -60, 0, 0, [(0, '#3A4E66'), (1, '#1C2A3A')]))
        # arm (C shape)
        cx.new_path(); cx.move_to(110, -60); cx.curve_to(210, -250, 190, -460, 60, -560)
        g.stroke('#2E4560', 58)
        cx.new_path(); cx.move_to(110, -60); cx.curve_to(210, -250, 190, -460, 60, -560)
        g.stroke('#6A86A6', 8, .5)
        # stage
        g.rrect(-150, -260, 270, 30, 8); g.fill('#5D6A77')
        g.rrect(-120, -268, 200, 10, 4); g.fill('#DDE6EE', .7)
        g.glow(-20, -250, 120, '#FFF4D6', .5 * light)
        if sample:
            burr(g, -20, -290, 20, rot=t * .2, n=18, seed=5)
        # light below stage
        g.circle(-20, -170, 26); g.fill('#FFF4D6', .4 + .5 * light)
        g.glow(-20, -170, 70, '#FFF4D6', .5 * light)
        # tube
        with g.at(-20, -340, 1, rot=-.32):
            g.rrect(-34, -330, 68, 290, 16)
            g.paint(g.lgrad(-34, 0, 34, 0, [(0, '#7E8B98'), (.45, '#EEF3F8'), (1, '#6B7885')]))
            g.rrect(-24, -40, 48, 50, 8); g.fill('#3A4652')
            g.rrect(-44, -380, 88, 60, 14); g.fill('#2E3A46')
            g.rrect(-40, -200, 80, 24, 6); g.fill(OR)
        # focus knob
        g.circle(150, -300, 38); g.fill('#3A4652', keep=True); g.stroke(STEEL, 4, .6)
        ang = t * 1.2
        cx.move_to(150, -300); cx.line_to(150 + math.cos(ang) * 26, -300 + math.sin(ang) * 26); g.stroke(OR, 6)


def hand(g, x, y, s, rot=0.0, pinch=0.0, col='#2A4160', rim=CY):
    """Faceless silhouette hand pinching (thumb and index), fingertips at (x, y), reaching from the lower right."""
    with sat(g, x, y, s, rot=rot):
        cx = g.ctx
        cx.new_path()
        cx.move_to(60, 10); cx.curve_to(140, 40, 260, 120, 360, 260)
        cx.line_to(250, 360); cx.curve_to(170, 250, 90, 150, 20, 90); cx.close_path()
        g.paint(g.lgrad(0, 0, 300, 300, [(0, shade(col, .15)), (1, shade(col, -.15))]), keep=True)
        g.stroke(rim, 3, .4)
        op = 26 * (1 - pinch)
        with g.at(30, 0, 1, rot=-.5):
            g.rrect(-18, -10 - op, 150, 40, 20); g.fill(shade(col, .1), keep=True); g.stroke(rim, 3, .5)
        with g.at(30, 40, 1, rot=.2):
            g.rrect(-12, -6 + op * .6, 140, 44, 22); g.fill(shade(col, .05), keep=True); g.stroke(rim, 3, .5)


def fabric(g, x, y, w, h, col='#2A4160', t=0.0, weave=True):
    g.rrect(x, y, w, h, 24)
    g.paint(g.lgrad(x, y, x + w, y + h, [(0, shade(col, .15)), (1, shade(col, -.15))]))
    if weave:
        with g.clip_rect(x, y, w, h, 24):
            for k in range(int(w / 18) + 1):
                g.ctx.move_to(x + k * 18, y); g.ctx.line_to(x + k * 18, y + h)
            g.stroke('#FFFFFF', 2, .06)
            for k in range(int(h / 18) + 1):
                g.ctx.move_to(x, y + k * 18); g.ctx.line_to(x + w, y + k * 18)
            g.stroke('#000000', 2, .1)


def interlock(g, x, y, r, t, press=1.0, tug=0.0):
    """The highlight: a macro lens on orange hooks dropping into cyan loops and catching them."""
    lens(g, x, y, r)
    with g.clip_rect(x - r, y - r, 2 * r, 2 * r, r):
        g.glow(x, y, r, CY, .12)
        base_y = y + r * .55
        # loop tape (bottom)
        g.rrect(x - r, base_y, 2 * r, r, 0)
        g.paint(g.lgrad(0, base_y, 0, base_y + 80, [(0, '#1D6C86'), (1, '#0E3A4C')]))
        # hook tape (top), comes down with press
        top = lerp(y - r * 1.05, y - r * .62, press) - tug * 26
        n = 5
        xs = [x - r * .72 + k * r * 1.44 / (n - 1) for k in range(n)]
        lh = r * .48
        stretch = 1 + tug * .22
        for k, lx in enumerate(xs):
            loop_up(g, lx + 22, base_y, lh * stretch, r * .3, LOOPC, 13, part='back')
        hL = (base_y - lh * .9) - (top + 40) + r * .02
        for k, lx in enumerate(xs):
            hx = lx + 22 - r * .15 + r * .0
            hook_down(g, hx, top + 40, max(10, hL * lerp(.55, 1, press)), r * .085, OR, 15, d=1)
        g.rrect(x - r, top - r, 2 * r, r + 40, 0)
        g.paint(g.lgrad(0, top - 60, 0, top + 40, [(0, '#8A4A12'), (1, '#C9600E')]))
        for k, lx in enumerate(xs):
            loop_up(g, lx + 22, base_y, lh * stretch, r * .3, LOOPC, 13, part='front')
        # catch sparks
        if press > .9:
            for k, lx in enumerate(xs):
                ph = (t * 1.3 + k * .27) % 1
                g.glow(lx + 22, base_y - lh * .95 * stretch, 26, '#FFFFFF', .45 * math.sin(ph * math.pi))
    lens_glare(g, x, y, r)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: giant burr, a Velcro strip peeling open, macro inset, Gizmo amazed
    g.glow(430, 820, 380, OR, .22)
    burr(g, 400, 790, 190, I.t, rot=I.t * .08, n=40)
    # peeling Velcro strips under the burr
    peel = .35 + .08 * math.sin(I.t * 1.5)
    with g.at(470, 1095, 1, rot=-.05):
        strip(g, -250, 10, 500, 40, '#1D6C86', 'loops', I.t, n=13)
        with g.at(-250, 0, 1, rot=-peel * .5):
            strip(g, 0, -40, 500, 40, '#C9600E', 'hooks', I.t, n=13)
    interlock(g, 745, 640, 120, I.t, press=1.0)
    gizmo(g, 790, 960, 200, I.t, 'wow', look=(-1, -.2))
    p = I.at('weed', .5)
    if p > 0:
        for k, (sx, sy) in enumerate(((180, 600), (610, 560), (180, 1000), (610, 980))):
            g.sparkle(sx, sy, 20 * out_back(p), '#FFFFFF', p * (.6 + .4 * math.sin(I.t * 5 + k)))


def hills(g, t):
    g.ctx.new_path(); g.ctx.move_to(110, 900)
    g.smooth([(110, 900), (230, 700), (360, 820), (520, 620), (700, 790), (880, 680)])
    g.ctx.line_to(880, 1180); g.ctx.line_to(110, 1180); g.ctx.close_path()
    g.paint(g.lgrad(0, 620, 0, 1180, [(0, '#2B4A63'), (1, '#16283A')]))
    for px, py in ((520, 620), (230, 700)):
        g.poly([(px, py), (px - 46, py + 60), (px + 44, py + 58)]); g.fill('#E6ECF2', .8)
    g.ctx.new_path()
    g.smooth([(110, 1000), (300, 940), (520, 990), (700, 930), (880, 970)])
    g.ctx.line_to(880, 1180); g.ctx.line_to(110, 1180); g.ctx.close_path()
    g.paint(g.lgrad(0, 930, 0, 1180, [(0, '#2F5D45'), (1, '#173326')]))
    for k, (tx, ty, ts) in enumerate(((160, 990, 1), (230, 975, .8), (820, 965, 1.1), (760, 980, .8))):
        g.poly([(tx, ty - 120 * ts), (tx - 34 * ts, ty), (tx + 34 * ts, ty)]); g.fill('#1F4A33')
        g.poly([(tx, ty - 150 * ts), (tx - 26 * ts, ty - 60 * ts), (tx + 26 * ts, ty - 60 * ts)]); g.fill('#2A5C40')


def s1(g, u, I):          # 1941: a faceless walker and his dog in the mountains
    with g.clip_rect(110, 560, 770, 620, 40):
        g.rrect(110, 560, 770, 620, 40); g.paint(g.lgrad(0, 560, 0, 1000, [(0, '#24405C'), (1, '#122236')]))
        g.sun(760, 660, 40, I.t, '#FFD27A')
        hills(g, I.t)
        drift = u * 14
        sw = math.sin(I.t * 4.5)
        silhouette(g, 330 + drift, 1150 + abs(sw) * -6, 440, col='#24405E', swing=sw)
        dog(g, 600 + drift, 1150, .8, I.t, col='#2A4A6E')
    pd = I.at('1941', .45)
    with sat(g, 740, 790, out_back(pd)):
        g.pill(0, 0, 200, 76, OR, '1941', DARK, 44, glow=OR)
    pn = I.at('george', .45)
    with sat(g, 490, 600, out_back(pn)):
        g.pill(0, 0, 400, 66, CY, 'GEORGE DE MESTRAL', DARK, 32)


def s2(g, u, I):          # home again: trouser leg and the dog's coat covered in burrs
    g.ctx.new_path(); g.ctx.move_to(150, 560); g.ctx.line_to(430, 560); g.ctx.line_to(410, 1080); g.ctx.line_to(170, 1080); g.ctx.close_path()
    g.paint(g.lgrad(150, 0, 430, 0, [(0, '#3A5A80'), (.5, '#2E4A6E'), (1, '#203852')]))
    g.ctx.move_to(300, 600); g.ctx.line_to(292, 1070); g.stroke('#4D6E96', 4, .5)
    g.rrect(150, 1060, 290, 30, 10); g.fill('#223A58')
    g.ctx.new_path(); g.ctx.move_to(150, 1090); g.ctx.curve_to(150, 1170, 420, 1175, 470, 1140); g.ctx.line_to(440, 1090); g.ctx.close_path()
    g.paint(g.lgrad(0, 1090, 0, 1170, [(0, '#5A3A22'), (1, '#2E1C10')]))
    dog(g, 690, 1130, 1.15, I.t, col='#3A5A80', walk=.2, burrs=I.at('covered', 1.4), face=-1)
    pb = I.at('covered', 1.4)
    R = random.Random(2)
    for k in range(9):
        bx, by = R.uniform(180, 400), R.uniform(680, 1120)
        p = clamp(pb * 9 - k)
        if p > 0:
            burr(g, bx, by, 26 * out_back(p), rot=k, n=18, seed=k + 40)
    pp = I.at('burrs', .45)
    with sat(g, 640, 600, out_back(pp)):
        g.pill(0, 0, 210, 66, BURR_L, 'BURRS', DARK, 36)


def s3(g, u, I):          # the burdock plant
    g.ellipse(490, 1150, 300, 30); g.fill('#1B3A2A')
    burdock(g, 490, 1160, .84, I.t, heads=prog(u, .1, 1.6))
    pb = I.at('burdock', .45)
    with sat(g, 490, 1110, out_back(pb)):
        g.pill(0, 0, 280, 66, GREEN, 'BURDOCK', DARK, 36)


def s4(g, u, I):          # most people just pick them off
    fabric(g, 150, 600, 680, 520, '#2E4A6E', I.t)
    R = random.Random(12)
    for k in range(5):
        burr(g, R.uniform(220, 520), R.uniform(700, 1060), 30, rot=k, n=18, seed=k + 60)
    pull = ease(prog(u, .4, 1.6))
    bx, by = 640, lerp(840, 700, pull)
    for k in range(4):
        g.ctx.move_to(610 + k * 20, 860); g.ctx.line_to(bx - 20 + k * 13, by + 20)
    g.stroke('#8FA6BF', 3, .7 * (1 - pull * .5))
    burr(g, bx, by, 40, rot=pull, n=20, seed=77)
    hand(g, bx + 26, by + 4, .62, rot=-.35, pinch=ease(prog(u, 0, .4)))
    po = I.at('off', .4)
    if po > 0:
        g.text(330, 650, 'pick... pick...', 44, '#FFFFFF', which='body', a=po * .8)


def s5(g, u, I):          # under the microscope
    light = .4 + .6 * I.at('microscope', .6)
    microscope(g, 430, 1160, 1.0, I.t, light)
    p = I.at('under', .6)
    for k in range(3):
        g.sparkle(700 + k * 50, 640 + k * 70, 14, CY, p * (.5 + .5 * math.sin(I.t * 4 + k)))
    gizmo(g, 760, 1040, 170, I.t, 'think', look=(-1, -.4))


def s6(g, u, I):          # inside the lens: the burr bristles with tiny hooks
    x, y, r = 490, 850, 300
    lens(g, x, y, r)
    z = lerp(1.0, 1.6, ease(prog(u, 0, 2.4)))
    with g.clip_rect(x - r, y - r, 2 * r, 2 * r, r):
        g.glow(x, y, r, '#FFF4D6', .12)
        g.circle(x - 40, y + 420 * z, 470 * z)
        g.paint(g.rgrad(x - 40, y + 300 * z, 520 * z, [(0, BURR_L), (1, BURR)]))
        ph = I.at('hooks', .9)
        for k in range(9):
            ang = -math.pi / 2 + (k - 4) * .2
            ox, oy = x - 40 + math.cos(ang) * 470 * z, y + 420 * z + math.sin(ang) * 470 * z
            L = 150 * z
            hook_spine(g, ox, oy, ang, L, 18 * z, SPINE)
            tip = (ox + math.cos(ang) * L, oy + math.sin(ang) * L)
            g.glow(tip[0], tip[1], 40, OR, .7 * ph * (.6 + .4 * math.sin(I.t * 4 + k)))
    lens_glare(g, x, y, r)
    with sat(g, 490, 1155, out_back(I.at('hooks', .45))):
        g.pill(0, 0, 330, 64, OR, 'TINY HOOKS', DARK, 34)


def s7(g, u, I):          # HIGHLIGHT: hooks catching loops, macro
    press = ease(prog(I.t, I.word('snagging') - .4, I.word('snagging') + .5))
    tug = max(0, math.sin((I.t - I.word('fabric')) * 3)) * clamp(I.t - I.word('fabric')) if I.t > I.word('fabric') else 0
    interlock(g, 490, 840, 310, I.t, press=press, tug=tug)
    ph = I.at('snag', .45)
    with sat(g, 230, 560, out_back(ph)):
        g.pill(0, 0, 170, 60, OR, 'HOOK', DARK, 32)
    pl = I.at('loops', .45)
    with sat(g, 750, 1140, out_back(pl)):
        g.pill(0, 0, 170, 60, LOOPC, 'LOOP', DARK, 32)


def s8(g, u, I):          # he copied it: hook strip and loop strip meet
    m = ease(prog(I.t, I.word('one') - .1, I.word('loops') + .2))
    gap = lerp(220, 0, m)
    strip(g, 170, 780 - gap, 640, 56, '#C9600E', 'hooks', I.t, n=16)
    strip(g, 170, 870 + gap * .3, 640, 56, '#1D6C86', 'loops', I.t, n=16)
    ph = I.at('hooks', .45)
    with sat(g, 300, lerp(660, 700, m) - gap * .4, out_back(ph)):
        g.pill(0, 0, 200, 60, OR, 'HOOKS', DARK, 32)
    pl = I.at('loops', .45)
    with sat(g, 680, 1050, out_back(pl)):
        g.pill(0, 0, 200, 60, LOOPC, 'LOOPS', DARK, 32)
    if m > .95:
        g.glow(490, 840, 300, CY, .15 * (1 + math.sin(I.t * 4)))


def s9(g, u, I):          # cotton wore out fast: fraying loops, wear meter
    wear = ease(prog(I.t, I.word('wore') - .3, I.word('fast') + .6))
    g.rrect(170, 900, 640, 60, 12)
    g.paint(g.lgrad(0, 900, 0, 960, [(0, '#F3EBDD'), (1, '#CFC3AE')]))
    R = random.Random(31)
    for k in range(14):
        lx = 200 + k * 44
        broken = R.random() < wear * 1.1
        if broken:
            for side in (-1, 1):
                g.ctx.move_to(lx + side * 12, 900)
                g.ctx.curve_to(lx + side * 14, 870, lx + side * 30, 860 + R.uniform(-10, 10), lx + side * 40, 846 + R.uniform(-20, 10))
            g.stroke('#EDE3D0', 5, .9)
            fx, fy = lx + R.uniform(-30, 30), 820 - wear * R.uniform(60, 220)
            g.ctx.move_to(fx, fy); g.ctx.curve_to(fx + 10, fy - 12, fx + 22, fy + 6, fx + 30, fy - 4)
            g.stroke('#F3EBDD', 3, .6 * (1 - wear * .4))
        else:
            loop_up(g, lx, 900, 46, 26, '#F3EBDD', 6)
    with sat(g, 490, 640, 1):
        g.pill(0, 0, 230, 66, '#F3EBDD', 'COTTON', DARK, 36)
    # wear meter
    g.rrect(230, 1060, 520, 34, 17); g.fill('#1A2C40')
    g.rrect(230, 1060, max(34, 520 * wear), 34, 17); g.fill(mix(GREEN, RED, wear))
    g.text(490, 1140, 'WORN OUT', 36, RED if wear > .7 else '#FFFFFF', a=.35 + .65 * wear)


def scissors(g, x, y, s, open_=0.0, rot=0.0):
    with sat(g, x, y, s, rot=rot):
        for side in (-1, 1):
            with g.at(0, 0, 1, rot=side * (.12 + .35 * open_)):
                g.poly([(0, -8), (-150, -4), (-150, 4), (0, 8)]); g.fill('#E6ECF2')
                g.ctx.new_path(); g.ctx.arc(70, side * 2, 30, 0, math.tau); g.stroke(OR, 12)
        g.circle(0, 0, 9); g.fill(STEEL_D)


def s10(g, u, I):         # nylon: snip the loops, they become hooks
    g.rrect(170, 930, 640, 60, 12)
    g.paint(g.lgrad(0, 930, 0, 990, [(0, '#2B8CA8'), (1, '#16566B')]))
    ts = I.word('snipped')
    n = 6
    for k in range(n):
        lx = 230 + k * 104
        cut_t = ts + .25 + k * .22
        c = ease(prog(I.t, cut_t, cut_t + .35))
        if c <= 0:
            loop_up(g, lx, 930, 110, 70, LOOPC, 11)
        else:
            # left leg stays, curls into a hook; right leg falls away
            g.ctx.new_path(); g.ctx.move_to(lx - 35, 930)
            g.ctx.curve_to(lx - 35, 800, lx + 20, 790, lx + 22, lerp(850, 830, c))
            g.stroke(OR if c > .5 else LOOPC, 11)
            g.ctx.new_path(); g.ctx.move_to(lx + 35, 930); g.ctx.line_to(lx + 35, 930 - 70 * (1 - c))
            g.stroke(LOOPC, 11, 1 - c)
            if c < 1:
                g.glow(lx + 28, 860, 40, '#FFFFFF', .6 * (1 - c))
    # scissors travel along the loops
    sx = lerp(180, 790, clamp((I.t - ts) / (.25 + n * .22 + .2)))
    op = abs(math.sin((I.t - ts) * 14)) if I.t > ts else .7
    scissors(g, sx, 860, .9, open_=op, rot=math.pi)
    pn = I.at('lasted', .45)
    with sat(g, 490, 640, out_back(pn)):
        g.pill(0, 0, 220, 66, CY, 'NYLON', DARK, 36, glow=CY)
    if I.t > ts + 1.6:
        with sat(g, 490, 1100, out_back(clamp((I.t - ts - 1.6) * 3))):
            g.pill(0, 0, 330, 62, OR, 'LOOP > HOOK', DARK, 32)


def s11(g, u, I):         # it took years; U.S. patent 1955
    py_ = prog(I.t, I.word('took') - .2, I.word('patent') - .2)
    if I.t < I.word('patent') - .2:
        with g.at(490, 840, 1):
            g.card(-200, -220, 400, 380, '#EEF3F8', 30)
            g.rrect(-200, -220, 400, 90, 30); g.fill(RED)
            g.counter(0, 80, 1941, 1955, py_, '{:.0f}', 120, DARK)
            g.text(0, -158, 'YEARS OF WORK', 34, '#FFFFFF')
        return
    p = ease_out(prog(I.t, I.word('patent') - .2, I.word('patent') + .4))
    with g.at(490, 850, lerp(.8, 1, p), rot=-.04):
        g.card(-230, -300, 460, 560, '#F5EEDC', 18, border='#C9B48A')
        g.text(0, -220, 'UNITED STATES PATENT', 28, '#5A4A2A')
        g.text(0, -175, 'Velvet type fabric', 30, '#2A2210', which='body')
        for k in range(6):
            g.rrect(-180, -130 + k * 34, 360 - (k % 3) * 60, 10, 5); g.fill('#B9A982', .7)
        strip(g, -150, 110, 300, 30, '#C9600E', 'hooks', I.t, n=8)
        strip(g, -150, 160, 300, 30, '#1D6C86', 'loops', I.t, n=8)
    ps = I.at('1955', .4)
    if ps > 0:
        with sat(g, 650, 1040, lerp(1.6, 1, out_back(ps)), rot=-.2):
            g.rrect(-150, -62, 300, 124, 22); g.fill(DARK, .5, keep=True); g.stroke(OR, 9)
            g.text(0, 26, '1955', 80, OR)


def word_card(g, x, y, s, word, part, icon, a=1.0, t=0.0):
    with sat(g, x, y, s, alpha=a):
        g.card(-170, -190, 340, 330, '#1A2C40', 30, border='#3A5878')
        if icon == 'velvet':
            g.rrect(-110, -150, 220, 140, 26)
            g.paint(g.lgrad(-110, -150, 110, -10, [(0, '#8C2B5A'), (.5, '#C2487E'), (1, '#6B1E44')]))
            for k in range(5):
                g.ctx.move_to(-90 + k * 45, -140); g.ctx.curve_to(-70 + k * 45, -100, -100 + k * 45, -60, -80 + k * 45, -20)
            g.stroke('#FFFFFF', 3, .15)
        else:
            g.ctx.new_path(); g.ctx.move_to(-90, -20); g.ctx.line_to(80, -150); g.stroke(STEEL, 14)
            g.ctx.new_path(); g.ctx.arc(80, -130, 20, -math.pi * .9, math.pi * .2); g.stroke(STEEL, 12)
            g.ctx.new_path(); g.ctx.move_to(-140, -40)
            for k in range(6):
                g.ctx.curve_to(-120 + k * 30, -90, -100 + k * 30, 0, -80 + k * 30, -40)
            g.stroke(OR, 6)
        g.font(46, 'head')
        w = g.tw(word, 46)
        g.text(-w / 2, 70, word, 46, '#FFFFFF', align='l')
        g.text(-w / 2, 70, part, 46, OR, align='l')


def s12(g, u, I):         # velours + crochet -> VELCRO
    pv = out_back(I.at('velour', .45))
    pc = out_back(I.at('crochet', .45))
    m = ease(prog(I.t, I.word('hook') - .2, I.word('hook') + .5))
    word_card(g, 300, 800 - 60 * m, lerp(.6, 1, pv) * (1 - .25 * m), 'VELOUR', 'VEL', 'velvet', clamp(pv * 2), I.t)
    word_card(g, 680, 800 - 60 * m, lerp(.6, 1, pc) * (1 - .25 * m), 'CROCHET', 'CRO', 'hook', clamp(pc * 2), I.t)
    if pc > .2:
        g.text(490, 820, '+', 80, CY, a=clamp(pc))
    if m > 0:
        with sat(g, 490, 1080, lerp(.6, 1, out_back(m)), alpha=clamp(m * 2)):
            g.glow(0, -30, 260, OR, .3)
            g.text(0, 0, '*VEL*CRO', 120, '#FFFFFF', outline=DARK, ow=10, accent=OR)


def capsule(g, t):
    g.rrect(140, 580, 700, 600, 50)
    g.paint(g.lgrad(0, 580, 0, 1180, [(0, '#3A4E66'), (1, '#1F2F42')]))
    g.circle(640, 740, 110); g.fill('#05070D', keep=True); g.stroke(STEEL, 10)
    with g.clip_rect(530, 630, 220, 220, 110):
        for k in range(30):
            R = random.Random(k)
            g.circle(R.uniform(530, 750), R.uniform(630, 850), R.uniform(1, 2.5)); g.fill('#FFFFFF', .7)
        g.moon(600, 760, 50)
    for r_ in range(2):
        for c in range(5):
            g.rrect(180 + c * 62, 640 + r_ * 70, 46, 46, 8); g.fill('#2A3B50')
            g.circle(203 + c * 62, 663 + r_ * 70, 9); g.fill((GREEN, OR, CY)[(r_ + c) % 3], .8)


def s13(g, u, I):         # NASA used it on Apollo: gear stuck to Velcro patches in a capsule
    capsule(g, I.t)
    p = ease(prog(u, .1, 1.4))
    items = ((260, 950, 'pen'), (450, 980, 'list'), (680, 1010, 'pouch'))
    for k, (ix, iy, kind) in enumerate(items):
        stick = clamp(p * 3 - k)
        fy = iy - 80 * (1 - stick) + math.sin(I.t * 1.5 + k) * 6 * (1 - stick)
        g.rrect(ix - 50, iy + 40, 100, 28, 6); g.fill('#C9600E')
        if stick > .95:
            g.glow(ix, iy + 54, 60, OR, .4)
        with g.at(ix, fy, 1, rot=(1 - stick) * (k - 1) * .5):
            if kind == 'pen':
                g.rrect(-14, -80, 28, 150, 12); g.fill('#DDE6EE'); g.rrect(-14, -80, 28, 30, 10); g.fill(OR)
            elif kind == 'list':
                g.rrect(-70, -80, 140, 160, 12); g.fill('#F5EEDC')
                for j in range(4):
                    g.rrect(-50, -50 + j * 30, 100, 8, 4); g.fill('#8E9AA6')
            else:
                g.rrect(-60, -70, 120, 140, 30); g.fill('#B8C3CE')
                g.rrect(-60, -70, 120, 30, 14); g.fill('#5D6A77')
    pa = I.at('apollo', .45)
    with sat(g, 300, 800, out_back(pa)):
        g.pill(0, 0, 240, 66, '#DDE6EE', 'APOLLO', DARK, 36)


def s14(g, u, I):         # not from NASA: it came from a burr
    pn = I.at('nasa', .45)
    pb = I.at('burr', .5)
    with sat(g, 490, 660, lerp(1, .8, pb), alpha=1 - .6 * pb):
        g.card(-210, -110, 420, 200, '#1A2C40', 30, border='#3A5878')
        g.text(0, 30, 'NASA?', 80, '#DDE6EE')
        if pn > 0:
            g.cross(150, -70, out_back(pn) * 1.2, RED)
    if pb > 0:
        g.glow(490, 990, 280, OR, .3 * pb)
        burr(g, 490, 990, 125 * out_back(pb), I.t, rot=I.t * .2, n=34)
        for k, (sx, sy) in enumerate(((240, 880), (750, 900), (300, 1120), (700, 1120))):
            g.sparkle(sx, sy, 20 * pb, '#FFFFFF', pb * (.6 + .4 * math.sin(I.t * 5 + k)))


def card_icon(g, x, y, kind, t, p):
    with sat(g, x, y, lerp(.5, 1, p), alpha=clamp(p * 2)):
        g.card(-105, -130, 210, 250, '#1A2C40', 34, border='#3A5878')
        if kind == 'burr':
            burr(g, 0, -5, 55, t, n=22)
        elif kind == 'leaf':
            cx = g.ctx
            cx.new_path(); cx.move_to(0, 70); cx.curve_to(80, 20, 70, -80, 0, -95); cx.curve_to(-70, -80, -80, 20, 0, 70)
            g.paint(g.lgrad(-70, 0, 70, 0, [(0, shade(LEAF, .3)), (1, shade(LEAF, -.1))]))
            cx.move_to(0, 70); cx.line_to(0, -85); g.stroke('#CFF5DA', 4, .6)
            for k in range(3):
                g.droplet(-25 + k * 25, -30 + (k % 2) * 30, 9, '#8FE9FF')
        else:
            g.qmark(0, 0, 150, OR, a=.7 + .3 * math.sin(t * 4))


def s15(g, u, I):         # what would you copy from nature?
    for k, (x, kind) in enumerate(((215, 'burr'), (490, 'leaf'), (765, 'what'))):
        card_icon(g, x, 760, kind, I.t, out_back(prog(u, .1 + k * .2, .55 + k * .2)))
    gizmo(g, 490, 1040, 215, I.t, 'think', look=(0, -.6))


SHOTS = {0: s0, 1: s1, 2: s2, 3: s3, 4: s4, 5: s5, 6: s6, 7: s7, 8: s8, 9: s9, 10: s10, 11: s11, 12: s12,
         13: s13, 14: s14, 15: s15}
