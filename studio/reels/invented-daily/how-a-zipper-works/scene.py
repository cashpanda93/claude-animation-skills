"""Invented Daily #3: How a zipper really works. Visual zone y 520-1180, centre x 490."""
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
BRASS = '#E0B24A'
BRASS_D = '#8E6A1E'
TAPE = '#2B4A6E'
SIL = '#1E3046'
DARK = '#0B1320'


def sat(g, x=0, y=0, s=1.0, **kw):
    """g.at with the scale kept off zero (a zero scale makes cairo's matrix singular)."""
    return g.at(x, y, s if abs(s) > .002 else .002, **kw)


def gizmo(g, x, y, size, t, pose='idle', look=(0, 0), a=1.0):
    mascots.draw(g, 'gizmo', x, y, size, t, pose, look, alpha=a)


# ------------------------------------------------------------------ zipper parts
def tooth(g, x, y, w, h, rot=0.0, col=BRASS, glow=0.0, side=1):
    """One zipper tooth seen from the front, centred at (x, y), pointing toward +x when side=1."""
    with g.at(x, y, 1, rot=rot, sx=side, sy=1):
        if glow > 0:
            g.glow(w * .3, 0, w * 1.2, OR, .6 * glow)
        g.rrect(-w / 2, -h / 2, w, h, h * .35)
        g.paint(g.lgrad(0, -h / 2, 0, h / 2, [(0, shade(col, .4)), (.45, col), (1, shade(col, -.35))]))
        g.circle(w * .28, 0, h * .26); g.fill(shade(col, .25))
        g.rrect(-w / 2 + 4, -h / 2 + 3, w * .7, h * .22, h * .1); g.fill('#FFFFFF', .25)


def zipper(g, x, y0, y1, sy, t, pitch=46, w=70, spread=.38, tw=None, glow_y=None, slider=True, sl_s=1.0, cut=False,
           mid_glow=0.0, side_glow=0.0):
    """Vertical zipper centred on x from y0 (top) to y1. Closed below the slider at sy, open in a V above it."""
    tw = tw or w
    th = pitch * .78
    for side in (-1, 1):
        pts = []
        for yy in range(int(y0), int(y1) + 1, 10):
            d = max(0, sy - yy) * spread
            pts.append((x + side * (d + tw * .55), yy))
        g.ctx.new_path(); g.ctx.move_to(*pts[0])
        for p in pts[1:]:
            g.ctx.line_to(*p)
        far = [(x + side * (max(0, sy - yy) * spread + tw * .55 + 90), yy) for yy in range(int(y1), int(y0) - 1, -10)]
        for p in far:
            g.ctx.line_to(*p)
        g.ctx.close_path()
        g.paint(g.lgrad(x, 0, x + side * 200, 0, [(0, shade(TAPE, .15)), (1, shade(TAPE, -.2))]))
        g.ctx.new_path()
        for k, p in enumerate(far[::3]):
            (g.ctx.move_to if k == 0 else g.ctx.line_to)(p[0] - side * 12, p[1])
        g.stroke('#6E8CB0', 2, .5, dash=[8, 8])
    n = int((y1 - y0) / pitch) + 1
    for k in range(n):
        for side in (-1, 1):
            yy = y0 + k * pitch + (pitch / 2 if side > 0 else 0)
            if yy > y1:
                continue
            d = max(0, sy - yy) * spread
            rot = -side * math.atan(spread) * clamp((sy - yy) / 40) if yy < sy else 0
            gl = 0.0
            if glow_y is not None:
                gl = clamp(1 - abs(yy - glow_y) / 70)
            tooth(g, x + side * (d + tw * .12), yy, tw, th, rot=rot if side > 0 else -rot, col=BRASS, glow=gl, side=-side)
    if slider:
        slider_body(g, x, sy, sl_s, t, cut=cut, mid_glow=mid_glow, side_glow=side_glow)


def slider_body(g, x, y, s, t, cut=False, mid_glow=0.0, side_glow=0.0, a=1.0):
    """The slider: a tapered steel body with a pull tab. cut=True shows the Y channel and its wedges."""
    with sat(g, x, y, s, alpha=a):
        g.shadow(0, 90, 120, 18, .35)
        g.ctx.new_path()
        g.ctx.move_to(-120, -70); g.ctx.line_to(120, -70); g.ctx.line_to(84, 90); g.ctx.line_to(-84, 90); g.ctx.close_path()
        if cut:
            g.fill('#9AA7B4', .35, keep=True); g.stroke(STEEL, 6)
            # Y channel: two arms from the top corners meeting the single channel below
            for side in (-1, 1):
                g.ctx.move_to(side * 92, -70); g.ctx.line_to(side * 18, 40); g.ctx.line_to(side * 18, 90)
            g.stroke(CY, 5, .8)
            # side wedges (inclined edges)
            for side in (-1, 1):
                g.poly([(side * 120, -70), (side * 104, -70), (side * 30, 50), (side * 46, 52)])
                g.fill(OR, .55 + .45 * side_glow)
                if side_glow > 0:
                    g.glow(side * 75, -10, 70, OR, .5 * side_glow)
            # middle wedge (the plow)
            g.poly([(0, 8), (-30, -70), (30, -70)])
            g.fill(GREEN if mid_glow > 0 else '#DDE6EE', .7 + .3 * mid_glow)
            if mid_glow > 0:
                g.glow(0, -30, 80, GREEN, .6 * mid_glow)
        else:
            g.paint(g.lgrad(-120, 0, 120, 0, [(0, '#7E8B98'), (.4, '#EEF3F8'), (1, '#6B7885')]), keep=True)
            g.stroke(STEEL_D, 4)
        # pull tab
        g.rrect(-34, 60, 68, 150, 30)
        g.paint(g.lgrad(-34, 0, 34, 0, [(0, '#8C99A6'), (.45, '#F2F6FA'), (1, '#7A8794')]), keep=True); g.stroke(STEEL_D, 4)
        g.rrect(-14, 150, 28, 40, 14); g.fill(DARK, .7)
        g.circle(0, 50, 18); g.fill(STEEL_D)


def macro_tooth(g, x, y, s, col=BRASS, flip=False, label=0.0):
    """Big side-profile tooth: a round hook (nub) on top, a matching hollow underneath."""
    with sat(g, x, y, s, sy=-s if flip else s, sx=s):
        g.shadow(0, 110, 130, 16, .3)
        g.ctx.new_path()
        g.ctx.move_to(-140, 60); g.ctx.line_to(-140, -10); g.ctx.curve_to(-140, -40, -110, -50, -70, -50)
        g.ctx.line_to(70, -50); g.ctx.curve_to(110, -50, 140, -40, 140, -10); g.ctx.line_to(140, 60); g.ctx.close_path()
        g.paint(g.lgrad(0, -50, 0, 60, [(0, shade(col, .4)), (.5, col), (1, shade(col, -.35))]))
        # hook: a round nub on top
        g.ellipse(40, -58, 44, 30)
        g.paint(g.rgrad(28, -72, 60, [(0, shade(col, .5)), (1, shade(col, -.1))]))
        # hollow: a dimple underneath (cut into the base)
        g.ellipse(40, 60, 46, 30); g.fill(shade(col, -.6))
        g.ellipse(40, 66, 40, 22); g.fill(DARK, .8)
        g.rrect(-120, -40, 180, 12, 6); g.fill('#FFFFFF', .25)


def silhouette(g, x, y, h, col=SIL, rim=CY, a=1.0, arm=0.0):
    """Stylised engineer in a jacket, feet at (x, y). A flat silhouette with a rim light: no face."""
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
        cx.move_to(-40, -455); cx.line_to(0, -380); cx.line_to(40, -455); g.stroke(rim, 3, .4)
        g.rrect(-18, -490, 36, 44, 10); g.fill(col)
        g.circle(0, -540, 64); g.fill(col, keep=True); g.stroke(rim, 4, .55)


def patent(g, x, y, s, t, year, title, a=1.0, rot=-.04):
    with sat(g, x, y, s, rot=rot, alpha=a):
        g.card(-230, -300, 460, 560, '#F5EEDC', 18, border='#C9B48A')
        g.text(0, -220, 'UNITED STATES PATENT', 28, '#5A4A2A')
        g.text(0, -175, title, 30, '#2A2210', which='body')
        for k in range(5):
            g.rrect(-180, -130 + k * 34, 360 - (k % 3) * 60, 10, 5); g.fill('#B9A982', .7)
        with g.clip_rect(-180, 50, 360, 170, 10):
            for k in range(9):
                for side in (-1, 1):
                    yy = 60 + k * 22 + (11 if side > 0 else 0)
                    tooth(g, side * 8, yy, 40, 16, col='#8E7A4A', side=-side)


def boot(g, x, y, s, t, kind='clasp', zip_p=0.0, col='#3A2A1E'):
    """A tall boot, sole at y, toe pointing right. kind 'clasp' (row of clasps) or 'galosh' (rubber, zipper)."""
    with sat(g, x, y, s):
        cx = g.ctx
        g.shadow(20, 0, 200, 18, .35)
        cx.new_path()
        cx.move_to(-110, -560); cx.line_to(60, -560); cx.line_to(70, -170)
        cx.curve_to(150, -150, 230, -110, 240, -40); cx.line_to(240, 0); cx.line_to(-130, 0)
        cx.line_to(-120, -300); cx.close_path()
        g.paint(g.lgrad(-130, 0, 240, 0, [(0, shade(col, .25)), (.5, col), (1, shade(col, -.3))]), keep=True)
        g.stroke(shade(col, .45), 4, .6)
        g.rrect(-140, -24, 390, 30, 12); g.fill(shade(col, -.45))
        if kind == 'clasp':
            for k in range(8):
                yy = -520 + k * 52
                g.rrect(30, yy, 44, 26, 8); g.fill(STEEL, keep=True); g.stroke(STEEL_D, 3)
                g.circle(62, yy + 13, 6); g.fill(STEEL_D)
            g.rrect(18, -540 + 60 * math.sin(t * .8) + 200, 68, 50, 12); g.fill(OR)
        else:
            zy0, zy1 = -540, -120
            sy = lerp(zy1, zy0, zip_p)
            g.ctx.move_to(40, zy0); g.ctx.line_to(40, zy1); g.stroke(DARK, 34)
            for k in range(int((zy1 - zy0) / 16)):
                yy = zy0 + k * 16
                op = 0 if yy > sy else clamp((sy - yy) / 60) * 14
                g.rrect(40 - 13 - op, yy, 12, 9, 3); g.fill(BRASS)
                g.rrect(40 + 1 + op, yy + 8, 12, 9, 3); g.fill(BRASS)
            slider_body(g, 40, sy, .28, t)


def fair(g, t):
    """1893-style exposition hall: white columns, a dome, banners."""
    g.rrect(140, 740, 700, 420, 16); g.fill('#EEF3F8', .12)
    g.ctx.new_path(); g.ctx.arc(490, 760, 130, math.pi, 0); g.ctx.close_path()
    g.paint(g.lgrad(360, 0, 620, 0, [(0, '#C9D3DD'), (.5, '#F4F7FA'), (1, '#9AA7B4')]))
    g.rrect(470, 600, 40, 40, 8); g.fill('#DDE6EE')
    g.poly([(140, 790), (840, 790), (490, 700)]); g.fill('#DDE6EE', .9)
    g.rrect(140, 790, 700, 34, 6); g.fill('#C9D3DD')
    for k in range(8):
        cxk = 175 + k * 90
        g.rrect(cxk - 16, 824, 32, 280, 6)
        g.paint(g.lgrad(cxk - 16, 0, cxk + 16, 0, [(0, '#B8C3CE'), (.5, '#F4F7FA'), (1, '#9AA7B4')]))
    g.rrect(130, 1100, 720, 40, 8); g.fill('#B8C3CE')
    for k, col in enumerate((OR, CY, GOLD, RED, GREEN)):
        bx = 200 + k * 150
        g.poly([(bx, 600), (bx + 50, 600), (bx + 50, 660), (bx + 25, 645), (bx, 660)])
        g.fill(col, .8)
        g.ctx.move_to(bx, 600); g.ctx.line_to(bx, 700); g.stroke('#8E9AA6', 3)


def ruler(g, x, y, w, t):
    g.rrect(x, y, w, 70, 10)
    g.paint(g.lgrad(0, y, 0, y + 70, [(0, '#FFE6A8'), (1, '#E8C46A')]))
    for k in range(17):
        xx = x + 20 + k * (w - 40) / 16
        h = 40 if k % 16 == 0 else 28 if k % 8 == 0 else 20 if k % 4 == 0 else 12
        g.ctx.move_to(xx, y); g.ctx.line_to(xx, y + h)
    g.stroke('#5A4A2A', 3)
    g.text(x + 20, y + 62, '0', 22, '#5A4A2A', align='c')
    g.text(x + w - 20, y + 62, '1 in', 22, '#5A4A2A', align='c')


def item_card(g, x, y, kind, t, p):
    with sat(g, x, y, lerp(.5, 1, p), alpha=clamp(p * 2)):
        g.card(-110, -140, 220, 270, '#1A2C40', 34, border='#3A5878')
        cxk = g.ctx
        if kind == 'jacket':
            cxk.new_path()
            cxk.move_to(-40, -100); cxk.line_to(-80, -80); cxk.line_to(-90, 90); cxk.line_to(90, 90); cxk.line_to(80, -80); cxk.line_to(40, -100)
            cxk.curve_to(20, -80, -20, -80, -40, -100); cxk.close_path()
            g.paint(g.lgrad(-90, 0, 90, 0, [(0, '#C9600E'), (.5, OR), (1, '#A84E0A')]))
            g.ctx.move_to(0, -84); g.ctx.line_to(0, 90); g.stroke(DARK, 8)
            for k in range(14):
                g.rrect(-6 if k % 2 else 0, -80 + k * 12, 6, 6, 2); g.fill(BRASS)
            g.rrect(-8, -10, 16, 34, 6); g.fill(STEEL)
        elif kind == 'jeans':
            cxk.new_path()
            cxk.move_to(-70, -100); cxk.line_to(70, -100); cxk.line_to(84, 100); cxk.line_to(14, 100); cxk.line_to(0, -10)
            cxk.line_to(-14, 100); cxk.line_to(-84, 100); cxk.close_path()
            g.paint(g.lgrad(-80, 0, 80, 0, [(0, '#2E5C9A'), (1, '#1C3A66')]))
            g.rrect(-70, -100, 140, 22, 4); g.fill('#244C80')
            g.ctx.move_to(0, -78); g.ctx.line_to(0, -20); g.stroke(BRASS, 6)
            g.circle(0, -90, 7); g.fill(GOLD)
        else:
            g.rrect(-80, -80, 160, 180, 40)
            g.paint(g.lgrad(-80, 0, 80, 0, [(0, '#1D8F6E'), (1, '#126048')]))
            g.ctx.new_path(); g.ctx.arc(0, -80, 40, math.pi, 0); g.stroke('#126048', 14)
            g.ctx.new_path(); g.ctx.arc(0, 20, 60, math.pi * 1.1, math.pi * 1.9); g.stroke(BRASS, 6)
            g.rrect(30, -38, 12, 26, 4); g.fill(STEEL)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: a giant zipper half open, glowing teeth, Gizmo at the tab
    g.glow(430, 850, 380, OR, .22)
    sy = 860 + 18 * math.sin(I.t * 1.2)
    zipper(g, 420, 540, 1180, sy, I.t, pitch=52, tw=84, spread=.42, glow_y=sy - 20)
    g.glow(420, sy - 40, 120, '#FFF4D6', .35)
    gizmo(g, 790, 980, 210, I.t, 'wow', look=(-1, -.2))
    p = I.at('wedge', .5)
    if p > 0:
        for k, (sx, sy2) in enumerate(((230, 620), (640, 600), (240, 1080), (650, 1100))):
            g.sparkle(sx, sy2, 20 * out_back(p), '#FFFFFF', p * (.6 + .4 * math.sin(I.t * 5 + k)))


def s1(g, u, I):          # macro: every tooth has a hook and a hollow
    p = ease_out(prog(u, 0, .6))
    macro_tooth(g, 470, 860, lerp(1.2, 1.5, p))
    ph = I.at('hook', .45)
    if ph > 0:
        g.glow(530, 770, 90, OR, .5 * ph)
        g.arrow(700, 640, 560, 750, OR, 8, 26, a=ph)
        with sat(g, 760, 610, out_back(ph)):
            g.pill(0, 0, 170, 60, OR, 'HOOK', DARK, 32)
    pl = I.at('hollow', .45)
    if pl > 0:
        g.glow(530, 960, 90, CY, .5 * pl)
        g.arrow(260, 1110, 470, 975, CY, 8, 26, a=pl)
        with sat(g, 240, 1140, out_back(pl)):
            g.pill(0, 0, 200, 60, CY, 'HOLLOW', DARK, 32)


def s2(g, u, I):          # two offset rows
    m = ease(prog(u, .3, 2.0))
    pitch = 96
    for k in range(7):
        x = 190 + k * pitch
        tooth(g, x, lerp(700, 800, m), 70, 70, rot=math.pi / 2, side=1, col=BRASS, glow=.35 * I.at('offset', .5) * (k % 2))
        tooth(g, x + pitch / 2, lerp(980, 880, m), 70, 70, rot=-math.pi / 2, side=1, col=BRASS)
    g.rrect(130, lerp(610, 710, m), 720, 60, 10); g.fill(TAPE)
    g.rrect(130, lerp(1010, 910, m), 720, 60, 10); g.fill(TAPE)
    po = I.at('offset', .5)
    for k in range(3):
        x = 190 + (k * 2 + 1) * pitch
        g.ctx.move_to(x, 760); g.ctx.line_to(x - pitch / 2, 920)
    g.stroke(CY, 4, .5 * po, dash=[10, 10])
    with sat(g, 490, 1150, out_back(po)):
        g.pill(0, 0, 250, 60, CY, 'OFFSET', DARK, 32)


def s3(g, u, I):          # the slider is a set of wedges (cutaway)
    p = ease_out(prog(u, 0, .6))
    zipper(g, 490, 540, 1180, 820, I.t, pitch=52, tw=84, spread=.42, sl_s=lerp(1.4, 1.9, p), cut=True,
           side_glow=I.at('wedges', .5), mid_glow=I.at('wedges', .5) * .6)
    pw = I.at('wedges', .45)
    with sat(g, 760, 640, out_back(pw)):
        g.pill(0, 0, 220, 60, OR, 'WEDGES', DARK, 32, glow=OR)


def s4(g, u, I):          # HIGHLIGHT: pull up, the side wedges press the teeth together at an angle
    t0 = I.word('up') - .1
    sy = lerp(960, 640, ease(prog(I.t, t0, t0 + 3.6)))
    zipper(g, 490, 540, 1180, sy, I.t, pitch=52, tw=84, spread=.42, sl_s=1.0, cut=True,
           side_glow=.6 + .4 * math.sin(I.t * 6), glow_y=sy + 40)
    pa = I.at('angle', .45)
    if pa > 0:
        for side in (-1, 1):
            g.arrow(490 + side * 260, sy - 140, 490 + side * 120, sy - 30, OR, 8, 26, a=pa)
    g.arrow(820, 1050, 820, 760, CY, 10, 30, a=.8)


def s5(g, u, I):          # snap: each hook drops into the next hollow
    t0 = I.word('snaps') - .2
    for k in range(3):
        x = 230 + k * 260
        p = ease(prog(I.t, t0 + k * .32, t0 + k * .32 + .3))
        macro_tooth(g, x, 1000, .75)
        macro_tooth(g, x, lerp(720, 897, p), .75, col=shade(BRASS, -.08))
        if p > .95:
            k2 = clamp((I.t - t0 - k * .32 - .3) * 4)
            g.glow(x + 30, 955, 80, OR, .6 * k2)
            g.sparkle(x + 30, 955, 30 * k2, '#FFFFFF', .9)


def s6(g, u, I):          # pull down: the middle wedge pries them apart
    t0 = I.word('down') - .1
    sy = lerp(660, 960, ease(prog(I.t, t0, t0 + 3.2)))
    zipper(g, 490, 540, 1180, sy, I.t, pitch=52, tw=84, spread=.42, sl_s=1.0, cut=True,
           mid_glow=.6 + .4 * math.sin(I.t * 6), glow_y=sy - 50)
    g.arrow(820, 760, 820, 1050, CY, 10, 30, a=.8)
    pm = I.at('middle', .45)
    with sat(g, 230, 640, out_back(pm)):
        g.pill(0, 0, 250, 60, GREEN, 'MIDDLE WEDGE', DARK, 28)


def s7(g, u, I):          # so who invented it?
    zipper(g, 640, 560, 1160, 900 + 30 * math.sin(I.t), I.t, pitch=40, tw=60, spread=.35, sl_s=.7)
    gizmo(g, 300, 960, 240, I.t, 'think', look=(1, -.3))
    g.qmark(420, 660, 120, OR, a=.6 + .4 * math.sin(I.t * 4))


def s8(g, u, I):          # 1893: Judson's clasp locker on a boot; zooms onto the clasps mid-line
    z = ease(prog(I.t, I.word('clasp') - .2, I.word('clasp') + .8))
    with g.clip_rect(120, 520, 760, 660, 40):
        with g.at(lerp(0, -326, z), lerp(0, -595, z), lerp(1, 1.7, z)):
            boot(g, 430, 1160, 1.0, I.t, 'clasp')
    py = I.at('1893', .45)
    with sat(g, 760, 640, out_back(py)):
        g.pill(0, 0, 200, 76, OR, '1893', DARK, 44, glow=OR)
    pj = I.at('whitcomb', .45)
    with sat(g, 720, 1110, out_back(pj)):
        g.pill(0, 0, 340, 62, CY, 'WHITCOMB JUDSON', DARK, 30)


def s9(g, u, I):          # the Chicago World's Fair: walkers pass the booth by
    fair(g, I.t)
    g.rrect(380, 990, 220, 130, 14); g.fill('#5A3A22', keep=True); g.stroke(OR, 3, .5)
    g.rrect(370, 968, 240, 32, 10); g.fill(OR)
    boot(g, 470, 978, .17, I.t, 'clasp')
    for k, (x0, sp) in enumerate(((290, -45), (690, 45))):
        silhouette(g, x0 + sp * u, 1175, 260, col='#2A4160')
    pc = I.at('hardly', .5)
    if pc > 0:
        g.text(560, 940, 'zzz', 54, CY, a=pc * (.6 + .4 * math.sin(I.t * 3)))
    with sat(g, 490, 1150, out_back(I.at('chicago', .45))):
        g.pill(0, 0, 300, 56, GOLD, 'CHICAGO 1893', DARK, 28)


def s10(g, u, I):         # Gideon Sundback redesigns it at a drafting table
    g.ctx.new_path(); g.ctx.move_to(380, 980); g.ctx.line_to(860, 900); g.ctx.line_to(860, 940); g.ctx.line_to(380, 1020); g.ctx.close_path()
    g.fill('#3A5878')
    g.ctx.move_to(450, 1010); g.ctx.line_to(430, 1170); g.ctx.move_to(800, 940); g.ctx.line_to(820, 1170); g.stroke('#3A5878', 14)
    with g.at(620, 820, 1, rot=-.16):
        g.rrect(-220, -170, 440, 300, 10); g.fill('#1B4F8A')
        for k in range(10):
            g.ctx.move_to(-220, -170 + k * 30); g.ctx.line_to(220, -170 + k * 30)
        g.stroke('#FFFFFF', 1, .12)
        dp = ease(prog(u, .2, 2.4))
        for k in range(int(9 * dp)):
            for side in (-1, 1):
                yy = -130 + k * 26 + (13 if side > 0 else 0)
                g.rrect(side * 8 - 18 if side < 0 else 8 - 2, yy, 20, 14, 4)
        g.stroke('#DDEEFF', 2, .9)
        g.ctx.move_to(-180, 100); g.ctx.line_to(-180 + 360 * dp, 100); g.stroke('#DDEEFF', 2, .7)
    silhouette(g, 250, 1170, 480, arm=.4 * ease(prog(u, 0, .8)))
    pn = I.at('gideon', .45)
    with sat(g, 490, 600, out_back(pn)):
        g.pill(0, 0, 380, 62, CY, 'GIDEON SUNDBACK', DARK, 30)


def s11(g, u, I):         # about ten teeth per inch instead of four
    ruler(g, 170, 700, 640, I.t)
    ruler(g, 170, 960, 640, I.t)
    for k in range(4):
        tooth(g, 230 + k * 175, 660, 120, 60, rot=math.pi / 2, col=shade(BRASS, -.2), side=1)
    pt = I.at('ten', 1.2)
    n = 10
    for k in range(n):
        p = clamp(pt * n - k)
        if p > 0:
            with sat(g, 205 + k * 63, 920, out_back(p)):
                tooth(g, 0, 0, 70, 40, rot=math.pi / 2, col=BRASS, side=1)
    g.text(860, 690, '4', 54, '#FFFFFF', align='c', a=.8)
    with sat(g, 490, 1110, lerp(.7, 1, out_back(clamp(pt * 2)))):
        g.counter(0, 0, 4, 10, pt, '~{:.0f} PER INCH', 64, OR, outline=DARK, ow=8)


def s12(g, u, I):         # patent in 1917
    p = ease_out(prog(u, 0, .5))
    patent(g, 490, 850, lerp(.8, 1, p), I.t, 1917, 'Separable fastener')
    ps = I.at('1917', .4)
    if ps > 0:
        with sat(g, 650, 1040, lerp(1.6, 1, out_back(ps)), rot=-.2):
            g.rrect(-150, -62, 300, 124, 22); g.fill(DARK, .5, keep=True); g.stroke(OR, 9)
            g.text(0, 26, '1917', 80, OR)


def s13(g, u, I):         # 1923: rubber boots, named for the zip
    pz = ease(prog(I.t, I.word('named') - .2, I.word('zipper') + .3))
    boot(g, 400, 1160, 1.0, I.t, 'galosh', zip_p=pz, col='#2E3A44')
    py = I.at('1923', .45)
    with sat(g, 230, 620, out_back(py)):
        g.pill(0, 0, 200, 76, OR, '1923', DARK, 44, glow=OR)
    ps = I.at('sound', .5)
    pzz = max(ps, I.at('zipper', .5))
    if pzz > 0:
        with sat(g, 710, 700, lerp(.5, 1, out_back(pzz)), rot=-.15):
            g.glow(0, -20, 200, OR, .35)
            g.text(0, 0, 'ZIP!', 130, '#FFFFFF', outline=DARK, ow=10)
        for k in range(4):
            g.ctx.move_to(610 + k * 10, 800 + k * 40); g.ctx.line_to(700 + k * 30, 820 + k * 50)
        g.stroke(CY, 6, .7 * pzz)


def s14(g, u, I):         # how many zippers are you wearing?
    for k, (x, kind) in enumerate(((215, 'jacket'), (490, 'jeans'), (765, 'bag'))):
        item_card(g, x, 760, kind, I.t, out_back(prog(u, .1 + k * .2, .55 + k * .2)))
    gizmo(g, 490, 1050, 210, I.t, 'think', look=(0, -.6))
    g.qmark(640, 1000, 90, OR, a=.6 + .4 * math.sin(I.t * 4))


SHOTS = {0: s0, 1: s1, 2: s2, 3: s3, 4: s4, 5: s5, 6: s6, 7: s7, 8: s8, 9: s9, 10: s10, 11: s11, 12: s12,
         13: s13, 14: s14}
