"""Invented Daily #18: Why elevators don't just fall. Visual zone y 520-1180, centre x 490.

Otis's 1854 platform (wagon spring + toothed rails) on one otis_rig() helper; the modern governor,
rope and rail-gripping safeties on car(), governor() and rails() helpers. Real people are faceless silhouettes."""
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
STEEL = '#B9C4CF'
WOOD = '#9A6A3A'
ROPE = '#D9B77A'


def sat(g, x=0, y=0, s=1.0, **kw):
    return g.at(x, y, s if abs(s) > .002 else .002, **kw)


def gizmo(g, x, y, size, t, pose='idle', look=(0, 0), a=1.0):
    mascots.draw(g, 'gizmo', x, y, size, t, pose, look, alpha=a)


def dur(I):
    st = I.spec['starts']
    return (st[I.k + 1] - st[I.k]) if I.k + 1 < len(st) else 4.0


def sparks(g, x, y, t, n=8, r=60, col=GOLD, a=1.0, seed=3):
    rnd = random.Random(seed)
    for k in range(n):
        ph = (t * 2.2 + rnd.random()) % 1
        an = rnd.uniform(-math.pi, 0) if rnd.random() < .7 else rnd.uniform(0, math.pi)
        d = r * ph
        x1, y1 = x + math.cos(an) * d, y + math.sin(an) * d + 40 * ph * ph
        g.ctx.move_to(x1, y1); g.ctx.line_to(x1 - math.cos(an) * 14, y1 - math.sin(an) * 14)
        g.stroke(col, 4, a * (1 - ph))
    g.glow(x, y, r * .8, col, .35 * a)


# ------------------------------------------------------------------ Otis's 1854 rig (local units)
RIN = 150            # rail inner faces at x = +-RIN
TOP = -430           # crossbeam
FLOOR = 200          # platform deck
BAR = -50            # spring crossbar (spring end height at plat 0)
HW = 108             # spring half width when bent
PITCH = 44
T0 = -16             # first tooth top below the spring ends


def teeth_rail(g, side, y0, y1, glow_at=None, ga=0.0, col='#C9A070'):
    """side -1 = left rail (teeth point right), +1 = right rail."""
    xin = side * RIN
    xo = xin + side * 34
    g.rrect(min(xin, xo), y0, 34, y1 - y0, 6)
    g.paint(g.lgrad(min(xin, xo), 0, max(xin, xo), 0, [(0, shade(col, .1)), (1, shade(col, -.25))]))
    k0 = math.ceil((y0 - T0) / PITCH)
    k1 = math.floor((y1 - 30 - T0) / PITCH)
    for k in range(k0, k1 + 1):
        yt = T0 + k * PITCH
        g.poly([(xin, yt), (xin - side * 20, yt), (xin, yt + 32)])
        g.fill(shade(col, -.1))
        g.ctx.move_to(xin, yt); g.ctx.line_to(xin - side * 20, yt); g.stroke(shade(col, .3), 2)
        if glow_at is not None and abs(yt - glow_at) < 2 and ga > 0:
            g.glow(xin - side * 12, yt, 46, OR, .6 * ga)


def wagon_spring(g, y, bend, col=STEEL, glow=0.0):
    """Leaf spring sitting on the crossbar; ends at y, centre pulled up by bend. Returns end x."""
    hw = HW + 36 * (1 - bend)
    yc = y - 46 * bend
    for j, (dw, dy) in enumerate(((0, 0), (-18, 11), (-36, 22))):
        x0, x1 = -hw - dw, hw + dw
        g.ctx.move_to(x0, y - dy * .2 + dy * .0)
        g.ctx.curve_to(-hw * .45, yc * 1 + (yc - y) * .33 + dy, hw * .45, yc + (yc - y) * .33 + dy, x1, y - dy * .2)
        g.stroke(shade(col, -.15 * j), 11 - j * 2)
    for side in (-1, 1):
        g.circle(side * hw, y, 9); g.fill(shade(col, .2))
    if glow > 0:
        g.glow(0, yc, 150, CY, .3 * glow)
    return hw


def rider(g, x, y, h, a=1.0, hat=True, arm=0.0, rim=CY):
    """Faceless figure, feet at (x, y)."""
    s = h / 600
    cx = g.ctx
    col = SIL
    with sat(g, x, y, s, alpha=a):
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
        if hat:
            g.rrect(-95, -598, 190, 22, 10); g.fill(shade(col, -.3))
            g.rrect(-60, -700, 120, 110, 12); g.fill(shade(col, -.3), keep=True); g.stroke(rim, 3, .5)


def otis_rig(g, cx, cy, s, t, plat=0.0, bend=1.0, cut=0.0, who='rider', glow_tooth=0.0, spring_glow=0.0,
             rails_y=(-470, 300), a=1.0, arm=0.0, hat_off=0.0):
    """Open hoist platform between two toothed rails. plat = drop in local px; cut 0..1 = rope parted and recoiling."""
    with g.clip_rect(0, 515, 1080, 675, 0), sat(g, cx, cy, s, alpha=a):
        g.shadow(0, rails_y[1] + 10, 260, 18, .35)
        for side in (-1, 1):
            teeth_rail(g, side, rails_y[0], rails_y[1], glow_at=T0 if glow_tooth else None, ga=glow_tooth)
        # top crossbeam + pulley
        g.rrect(-RIN - 40, TOP - 30, 2 * RIN + 80, 34, 8); g.fill('#7A5634')
        g.circle(0, TOP + 22, 30); g.fill('#5A6B7C', keep=True); g.stroke('#2A3B4C', 5)
        g.circle(0, TOP + 22, 8); g.fill(DARK)
        py = plat
        sy = BAR + py
        yc = sy - 46 * bend
        # rope
        if cut <= 0:
            g.ctx.move_to(0, TOP + 22); g.ctx.line_to(0, yc - 10); g.stroke(ROPE, 9)
        else:
            mid = lerp(yc - 10, TOP + 22, .5)
            up = ease_out(clamp(cut)) * 120
            # upper piece shoots up and swings
            g.ctx.move_to(0, TOP + 22)
            g.ctx.line_to(14 * math.sin(t * 9) * cut, mid - 20 - up)
            g.stroke(ROPE, 9)
            # lower piece goes slack, coiling on the spring
            sl = ease_out(clamp(cut))
            g.ctx.move_to(0, yc - 10)
            g.ctx.curve_to(40 * sl, yc - 60, -50 * sl, mid + 40 + 60 * sl, 30 * sl, mid + 30 + 90 * sl)
            g.stroke(ROPE, 9)
            for k in range(3):
                an = -1.2 + k * .6
                g.ctx.move_to(30 * sl, mid + 30 + 90 * sl)
                g.ctx.line_to(30 * sl + 18 * math.cos(an), mid + 30 + 90 * sl - 18 * abs(math.sin(an)) - 6)
                g.stroke(ROPE, 4)
        # frame: posts, crossbar, deck
        for side in (-1, 1):
            g.rrect(side * 118 - 9, sy, 18, FLOOR - BAR, 4); g.fill('#6A4A2E')
        g.rrect(-128, sy - 2, 256, 18, 6); g.fill('#7A5634')
        hw = wagon_spring(g, sy - 4, bend, glow=spring_glow)
        g.circle(0, yc - 8, 11); g.fill('#8E9AA6', keep=True); g.stroke(DARK, 3)
        g.rrect(-140, FLOOR + py, 280, 26, 6)
        g.paint(g.lgrad(0, FLOOR + py, 0, FLOOR + py + 26, [(0, '#B07A44'), (1, '#7A4E28')]))
        for k in range(1, 6):
            g.ctx.move_to(-140 + k * 47, FLOOR + py + 2); g.ctx.line_to(-140 + k * 47, FLOOR + py + 24)
            g.stroke('#5A3418', 2, .6)
        if who == 'rider':
            with sat(g, 0, 0, 1, alpha=1):
                rider(g, -30, FLOOR + py, 185, arm=arm)
        elif who == 'crates':
            for k, (x, w, h) in enumerate(((-90, 90, 80), (10, 110, 110), (-60, 70, 60))):
                yb = FLOOR + py - (0 if k < 2 else 80)
                g.rrect(x, yb - h, w, h, 6); g.fill('#B88A55', keep=True); g.stroke('#6A4A2E', 3)
                g.ctx.move_to(x + 6, yb - h + 6); g.ctx.line_to(x + w - 6, yb - 6); g.stroke('#6A4A2E', 2, .6)
    return hw


def crowd(g, y, t, cheer=0.0, n=9, x0=70, x1=900, a=1.0, seed=5):
    rnd = random.Random(seed)
    for k in range(n):
        x = lerp(x0, x1, k / (n - 1)) + rnd.uniform(-18, 18)
        h = rnd.uniform(.8, 1.05)
        hop = cheer * abs(math.sin(t * 6 + k)) * 10
        yy = y - hop
        col = shade(SIL, rnd.uniform(-.15, .1))
        with sat(g, x, yy, h, alpha=a):
            g.rrect(-62, -70, 124, 110, 40); g.fill(col)
            g.circle(0, -108, 40); g.fill(col, keep=True); g.stroke(CY, 3, .35)
            if k % 3 == 1:
                g.rrect(-50, -146, 100, 14, 6); g.fill(shade(SIL, -.35))
                g.rrect(-30, -206, 60, 64, 8); g.fill(shade(SIL, -.35))
            if cheer > 0 and k % 2 == 0:
                for side in (-1, 1):
                    g.ctx.move_to(side * 50, -50); g.ctx.line_to(side * 70, -50 - 90 * cheer)
                    g.stroke(col, 26, cheer)


def palace(g, a=1.0):
    """Glass-and-iron exhibition hall with a big dome, faint, behind everything."""
    with sat(g, 0, 0, 1, alpha=a):
        g.rrect(40, 820, 900, 360, 16)
        g.paint(g.lgrad(0, 820, 0, 1180, [(0, '#1E3550'), (1, '#0E1C2C')]))
        g.ctx.arc(490, 820, 300, math.pi, 0); g.ctx.close_path()
        g.paint(g.rgrad(430, 640, 340, [(0, '#2D4F72'), (1, '#152A40')]))
        for k in range(1, 8):
            an = math.pi + k * math.pi / 8
            g.ctx.move_to(490, 820); g.ctx.line_to(490 + 300 * math.cos(an), 820 + 300 * math.sin(an))
            g.stroke('#5A86AE', 2, .5)
        for r in (100, 200):
            g.ctx.arc(490, 820, r, math.pi, 0); g.stroke('#5A86AE', 2, .5)
        g.rrect(470, 500, 40, 30, 6); g.fill('#5A86AE', .6)
        for k in range(10):
            x = 70 + k * 88
            g.ctx.arc(x + 40, 900, 34, math.pi, 0); g.stroke('#5A86AE', 3, .45)
            g.ctx.move_to(x + 6, 900); g.ctx.line_to(x + 6, 1180); g.stroke('#5A86AE', 2, .35)
        g.glow(490, 700, 300, CY, .12)


def bubble(g, x, y, w, h, text, size, p, col=PAPER, tail=(-1, 1)):
    if p <= 0:
        return
    with sat(g, x, y, out_back(p)):
        g.card(-w / 2, -h / 2, w, h, col, 30)
        g.poly([(tail[0] * w * .15, h / 2 - 4), (tail[0] * w * .3, h / 2 + 46), (tail[0] * w * .02, h / 2 - 4)])
        g.fill(col)
        g.text(0, size * .36, text, size, DARK)


# ------------------------------------------------------------------ modern elevator
RAILC = '#8E9AA6'


def rails(g, cx, half, y0, y1):
    for side in (-1, 1):
        x = cx + side * half
        g.rrect(x - 7, y0, 14, y1 - y0, 4)
        g.paint(g.lgrad(x - 7, 0, x + 7, 0, [(0, '#C9D4DE'), (1, '#5A6878')]))
        g.rrect(x + side * 7 - (12 if side > 0 else 0), y0, 12, y1 - y0, 3); g.fill('#4A5868')


def car(g, cx, cy, w, h, t, wedge=0.0, lit=1.0, lever=0.0, inside=None, glow=0.0, show_lever=True):
    """Cab centred at (cx, cy). wedge 0..1 = safeties driven up into the rails."""
    x0, y0 = cx - w / 2, cy - h / 2
    # crosshead and sling
    g.rrect(x0 - 16, y0 - 34, w + 32, 26, 6); g.fill('#5A6878')
    for side in (-1, 1):
        g.rrect(cx + side * (w / 2 + 2) - 8, y0 - 30, 16, h + 60, 4); g.fill('#4A5868')
    g.rrect(x0 - 16, y0 + h + 8, w + 32, 26, 6); g.fill('#5A6878')
    # cab
    g.rrect(x0, y0, w, h, 14)
    g.paint(g.lgrad(x0, 0, x0 + w, 0, [(0, '#C9D4DE'), (.5, '#E6EDF3'), (1, '#8E9AA6')]))
    g.rrect(x0 + 22, y0 + 26, w - 44, h - 52, 10)
    g.paint(g.lgrad(0, y0, 0, y0 + h, [(0, mix('#18324A', '#2B6C8A', lit)), (1, '#10263A')]))
    g.glow(cx, y0 + 40, w * .5, CY, .25 * lit)
    if inside:
        inside()
    g.ctx.move_to(cx, y0 + 26); g.ctx.line_to(cx, y0 + h - 26); g.stroke('#8E9AA6', 3, .8)
    if glow > 0:
        g.rrect(x0, y0, w, h, 14); g.stroke(GREEN, 7, glow)
    # safeties: housings at the bottom corners, wedges ride up into the rails
    for side in (-1, 1):
        hx = cx + side * (w / 2 + 2)
        hy = y0 + h + 8
        g.rrect(hx - 22, hy - 4, 44, 60, 8); g.fill('#3A4858', keep=True); g.stroke('#22303E', 3)
        wy = hy + 50 - 34 * ease(wedge)
        xi = hx + side * 10
        g.poly([(xi, wy), (xi + side * 14, wy - 26), (xi + side * 14, wy + 22), (xi, wy + 22)])
        g.fill(mix('#8E9AA6', OR, clamp(wedge * 1.5)))
        if wedge > .6:
            g.glow(xi + side * 12, wy, 50, OR, .5 * (wedge - .6) / .4)
    # lever to the governor rope
    lx = cx + w / 2 + 2
    ang = -.25 - .5 * ease(lever)
    if show_lever:
        g.ctx.move_to(lx, y0 + 30); g.ctx.line_to(lx + 64 * math.cos(ang), y0 + 30 + 64 * math.sin(ang))
        g.stroke('#D7DEE6', 8)
    return lx + 64 * math.cos(ang), y0 + 30 + 64 * math.sin(ang)


def cables(g, cx, x_top, y_top, y_car, n=4, spread=60, snapped=None, t=0.0, lit=None):
    for k in range(n):
        xb = cx + (k - (n - 1) / 2) * spread / max(1, n - 1) * 2
        xt = x_top + (k - (n - 1) / 2) * 10
        col = '#AEB9C4'
        if lit is not None and k < lit:
            col = GOLD
        if snapped is not None and k == snapped:
            continue
        g.ctx.move_to(xt, y_top); g.ctx.line_to(xb, y_car); g.stroke(col, 6)


def governor(g, x, y, r, ang, fling=0.0, locked=0.0, a=1.0):
    """Governor sheave: stationary toothed ring, spinning wheel with two hinged flyweights."""
    with sat(g, x, y, 1, alpha=a):
        g.shadow(0, r + 24, r * .9, 12, .35)
        g.circle(0, 0, r * 1.18); g.fill('#2A3B4C', keep=True); g.stroke('#4A6684', 4)
        for k in range(16):
            an = k * math.tau / 16
            g.poly([(r * 1.04 * math.cos(an), r * 1.04 * math.sin(an)),
                    (r * .92 * math.cos(an + .2), r * .92 * math.sin(an + .2)),
                    (r * 1.04 * math.cos(an + .3), r * 1.04 * math.sin(an + .3))])
            g.fill(mix('#6B7C8D', RED, locked))
        with g.at(0, 0, 1, rot=ang):
            g.circle(0, 0, r * .86); g.fill('#16283A', keep=True); g.stroke('#8E9AA6', r * .07)
            for k in range(4):
                an = k * math.pi / 2 + math.pi / 4
                g.ctx.move_to(0, 0); g.ctx.line_to(r * .8 * math.cos(an), r * .8 * math.sin(an))
                g.stroke('#5A6B7C', r * .05)
            for side in (-1, 1):
                sw = (.15 + 1.0 * fling)
                px, py = side * r * .25, side * -r * .05
                ex = px + side * r * .55 * math.cos(sw * side * -1 + (0 if side > 0 else 0))
                ey = py + r * .55 * math.sin(sw) * side
                ex = side * lerp(r * .3, r * .78, fling)
                ey = side * lerp(r * .38, r * .12, fling)
                g.ctx.move_to(px, py); g.ctx.line_to(ex, ey); g.stroke('#C9D4DE', r * .08)
                g.circle(ex, ey, r * .17)
                g.paint(g.rgrad(ex - r * .05, ey - r * .05, r * .2, [(0, shade(OR, .3)), (1, shade(OR, -.25))]))
                if locked > 0:
                    g.glow(ex, ey, r * .4, RED, .5 * locked)
            g.circle(0, 0, r * .12); g.fill('#D7DEE6')
        if locked > 0:
            g.circle(0, 0, r * 1.18); g.stroke(RED, 6, locked)


def gauge(g, x, y, r, v, a=1.0, label='SPEED'):
    """Half dial, v 0..1 (green to red)."""
    with sat(g, x, y, 1, alpha=a):
        g.rrect(-r - 22, -r - 22, 2 * r + 44, r + 92, 18); g.fill(DARK, .85, keep=True); g.stroke('#4A6684', 3)
        for k in range(20):
            f0, f1 = k / 20, (k + 1) / 20
            g.ctx.arc(0, 0, r * .8, math.pi + f0 * math.pi, math.pi + f1 * math.pi)
            g.stroke(mix(GREEN, RED, clamp((f0 - .45) / .4)), r * .16, cap=0)
        an = math.pi + clamp(v) * math.pi
        g.ctx.move_to(0, 0); g.ctx.line_to(r * .82 * math.cos(an), r * .82 * math.sin(an)); g.stroke('#FFFFFF', 6)
        g.circle(0, 0, 10); g.fill('#FFFFFF')
        g.text(0, 50, label, 26, '#FFFFFF', which='body')


def speed_lines(g, x0, x1, y0, y1, t, a=1.0, n=9, seed=2):
    rnd = random.Random(seed)
    for k in range(n):
        x = rnd.uniform(x0, x1)
        L = rnd.uniform(60, 140)
        y = y0 + ((rnd.random() + t * 1.8) % 1) * (y1 - y0)
        g.ctx.move_to(x, y); g.ctx.line_to(x, y - L); g.stroke('#FFFFFF', 3, .35 * a)


# ------------------------------------------------------------------ modern shaft layout
SCX, SCY, SW, SH = 470, 860, 270, 330


def shaft_bg(g, x0=250, x1=700, y0=530, y1=1185):
    g.rrect(x0, y0, x1 - x0, y1 - y0, 16)
    g.paint(g.lgrad(x0, 0, x1, 0, [(0, '#0D1828'), (.5, '#14263A'), (1, '#0D1828')]))
    for k in range(6):
        yy = y0 + 40 + k * 110
        g.ctx.move_to(x0 + 10, yy); g.ctx.line_to(x1 - 10, yy); g.stroke('#22384F', 2, .6)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: snapped cable whipping up, wedges gripping the rails, Gizmo inside
    S = 1.0
    cy = SCY + 40
    with g.clip_rect(0, 515, 1080, 672, 0), sat(g, 0, 30, S):
        shaft_bg(g, 220, 720, 380, 1300)
        rails(g, SCX, SW / 2 + 30, 380, 1300)
        top = cy - SH / 2 - 34
        for dx in (-24, 8, 30):
            g.ctx.move_to(SCX + dx * .4, 380); g.ctx.line_to(SCX + dx, top); g.stroke('#AEB9C4', 6)
        # the snapped cable: a stub on the car and a frayed end whipping up
        g.ctx.move_to(SCX - 22, top); g.ctx.line_to(SCX - 30, top - 40); g.stroke('#AEB9C4', 6)
        wv = math.sin(I.t * 6)
        ex, ey = SCX - 140 + 25 * wv, 590 + 10 * wv
        g.ctx.move_to(SCX - 8, 400)
        g.ctx.curve_to(SCX - 30 + 20 * wv, 500, SCX - 170 - 20 * wv, 520, ex, ey)
        g.stroke(GOLD, 10)
        for k in range(6):
            an = 1.0 + k * .3
            g.ctx.move_to(ex, ey); g.ctx.line_to(ex + 34 * math.cos(an), ey + 34 * math.sin(an)); g.stroke(GOLD, 5)
        sparks(g, ex + 10, ey + 30, I.t, n=9, r=80, col=GOLD, seed=9)
        for k in range(5):
            an = -1.0 - k * .28
            g.ctx.move_to(SCX - 30, top - 40); g.ctx.line_to(SCX - 30 + 24 * math.cos(an), top - 40 + 24 * math.sin(an))
            g.stroke('#AEB9C4', 4)
        sparks(g, SCX - 30, top - 50, I.t, n=6, r=50, col=GOLD, seed=12)
        with sat(g, 135, ey - 30, 1 + .06 * math.sin(I.t * 5)):
            g.pill(0, 0, 160, 56, RED, 'SNAP!', '#FFFFFF', 28, glow=RED)
        car(g, SCX, cy, SW, SH, I.t, wedge=1, lit=1, show_lever=False,
            inside=lambda: gizmo(g, SCX, cy + 24, 160, I.t, 'wow', look=(0, -.6)))
        for side in (-1, 1):
            sparks(g, SCX + side * (SW / 2 + 30), cy + SH / 2 + 40, I.t, n=12, r=95, col=OR, seed=4 + side)
    gauge(g, 845, 640, 74, .3 + .06 * math.sin(I.t * 3))
    with sat(g, 845, 1090, 1 + .05 * math.sin(I.t * 5)):
        g.pill(0, 0, 190, 70, GREEN, 'SAFE!', DARK, 34, glow=GREEN)


def s1(g, u, I):          # early hoists on ropes
    d = dur(I)
    fr = ease(prog(u, d * .45, d * .85))
    otis_rig(g, 470, 860, .8, I.t, who='crates', rails_y=(-470, 300))
    # fraying rope highlight near the pulley
    ry = 860 + (-300) * .8
    g.glow(470, ry, 70, RED, .4 * fr)
    for k in range(5):
        an = -2.4 + k * .4
        g.ctx.move_to(470, ry); g.ctx.line_to(470 + 30 * fr * math.cos(an) * 1.4, ry + 30 * fr * math.sin(an) + 10)
        g.stroke(ROPE, 3, fr)
    with sat(g, 250, 590, out_back(I.at('hoists', .45))):
        g.pill(0, 0, 230, 56, PAPER, 'HOISTS', DARK, 28)
    with sat(g, 720, ry, out_back(I.at('snap', .45))):
        g.pill(0, 0, 230, 62, RED, 'SNAP?!', '#FFFFFF', 30, glow=RED)
    if fr > 0:
        g.cross(800, 1060, 1.1 * out_back(fr), RED)


def s2(g, u, I):          # 1854, Crystal Palace, Otis rises
    d = dur(I)
    palace(g, .9)
    rise = ease(prog(u, 0, d * .8))
    otis_rig(g, 490, 880, .62, I.t, who='rider', plat=-150 * rise)
    crowd(g, 1180, I.t, cheer=0)
    with sat(g, 200, 600, out_back(I.at('1854', .45))):
        g.pill(0, 0, 190, 66, OR, '1854', DARK, 36, glow=OR)
    with sat(g, 760, 600, out_back(I.at('otis', .45))):
        g.pill(0, 0, 280, 56, PAPER, 'ELISHA OTIS', DARK, 26)
    with sat(g, 760, 680, out_back(I.at('york', .45))):
        g.pill(0, 0, 250, 50, CY, 'NEW YORK', DARK, 24)


def s3(g, u, I):          # the rope is cut
    tc = I.word('cut')
    pc = clamp((I.t - tc) / .5)
    palace(g, .5)
    otis_rig(g, 490, 870, .72, I.t, who='rider', cut=pc)
    # axe swings in from the right and bites the rope
    sw = ease(prog(I.t, tc - .55, tc))
    ry = 870 + (-260) * .72
    with sat(g, 490 + 40, ry, 1, rot=lerp(-1.4, 0, sw), alpha=clamp(prog(u, 0, .3))):
        g.rrect(20, -12, 260, 24, 10); g.fill('#8A5A30')
        g.poly([(0, -50), (60, -40), (60, 40), (0, 50), (-14, 0)])
        g.paint(g.lgrad(-14, 0, 60, 0, [(0, '#E6EDF3'), (1, '#7A8794')]))
    if pc > 0:
        sparks(g, 490, ry, I.t, n=9, r=70, col=GOLD, a=1 - .6 * pc)
    with sat(g, 220, 620, out_back(I.at('cut', .45))):
        g.pill(0, 0, 170, 70, RED, 'CUT!', '#FFFFFF', 36, glow=RED)
    crowd(g, 1185, I.t, a=.9, n=7, x0=90, x1=880)


def s4(g, u, I):          # drops a few inches and stops
    d = dur(I)
    td = I.word('dropped')
    pf = clamp((I.t - td) / .35)
    drop = 34 * pf * pf
    bounce = 4 * math.sin(clamp((I.t - td - .35) / .5) * math.pi * 3) * (1 - clamp((I.t - td - .35) / .5)) if pf >= 1 else 0
    plat = drop + bounce
    palace(g, .4)
    s = 1.05
    cx, cy = 490, 760
    otis_rig(g, cx, cy, s, I.t, who='rider', cut=1, bend=1 - pf, plat=plat, glow_tooth=pf, rails_y=(-260, 330))
    # inch marks
    pm = ease(I.at('few', .5))
    if pm > 0:
        y0 = cy + (BAR) * s
        g.ctx.move_to(cx + 220, y0); g.ctx.line_to(cx + 220, y0 + 34 * s); g.stroke(GOLD, 6, pm)
        for yy in (y0, y0 + 34 * s):
            g.ctx.move_to(cx + 200, yy); g.ctx.line_to(cx + 240, yy); g.stroke(GOLD, 6, pm)
        with sat(g, cx + 330, y0 - 70, out_back(pm)):
            g.pill(0, 0, 230, 56, GOLD, 'A FEW INCHES', DARK, 24)
    ps = ease(I.at('stopped', .5))
    if ps > 0:
        g.check(800, 1040, 1.4 * out_back(ps), GREEN)
        with sat(g, 250, 1120, out_back(ps)):
            g.pill(0, 0, 220, 62, GREEN, 'STOPPED', DARK, 30, glow=GREEN)


def s5(g, u, I):          # "All safe, gentlemen!"
    palace(g, .7)
    pc = ease(I.at('safe', .6))
    otis_rig(g, 330, 880, .62, I.t, who='rider', cut=1, bend=0, plat=34, arm=.9 * pc)
    crowd(g, 1185, I.t, cheer=pc, n=7, x0=120, x1=900, seed=8)
    bubble(g, 690, 690, 400, 130, 'ALL SAFE!', 58, I.at('said', .5), tail=(-1, 1))
    if pc > 0:
        for k in range(6):
            an = k * math.tau / 6 + I.t
            g.sparkle(690 + 230 * math.cos(an), 690 + 90 * math.sin(an), 14, GOLD, pc)
    with sat(g, 690, 830, out_back(I.at('story', .45))):
        g.pill(0, 0, 280, 50, PAPER, 'THE STORY GOES', DARK, 22)


def s6(g, u, I):          # wagon spring held bent by the rope
    s = 1.55
    cx, cy = 490, 930
    pw = I.at('wagon', .6)
    with sat(g, 0, 0, 1):
        otis_rig(g, cx, cy, s, I.t, who='none', spring_glow=pw, rails_y=(-300, 140))
    yc = cy + (BAR - 46) * s
    pp = I.at('pull', .5)
    a = .6 + .4 * math.sin(I.t * 6)
    if pp > 0:
        g.arrow(cx + 60, yc + 10, cx + 60, yc - 110, OR, 8, 26, a=pp * a)
        with sat(g, cx + 200, yc - 70, out_back(pp)):
            g.pill(0, 0, 210, 54, OR, 'ROPE PULLS', DARK, 24)
    with sat(g, cx, cy + 260 * .0 + 170, out_back(pw)):
        g.pill(0, 0, 300, 62, CY, 'WAGON SPRING', DARK, 28, glow=CY)
    with sat(g, 220, 600, out_back(I.at('bent', .45))):
        g.pill(0, 0, 180, 52, PAPER, 'BENT', DARK, 26)


def s7(g, u, I):          # rope snaps, spring flies straight
    s = 1.55
    cx, cy = 490, 930
    ts = I.word('snapped')
    pc = clamp((I.t - ts) / .5)
    pst = ease(clamp((I.t - I.word('straight')) / .3))
    otis_rig(g, cx, cy, s, I.t, who='none', cut=pc, bend=1 - pst, rails_y=(-300, 140))
    if pst > 0:
        for side in (-1, 1):
            x = cx + side * (HW + 36) * s
            g.arrow(x - side * 120, cy + BAR * s - 40, x - side * 10, cy + BAR * s - 40, GOLD, 7, 24, a=pst)
    with sat(g, 760, 600, out_back(I.at('snapped', .45))):
        g.pill(0, 0, 200, 62, RED, 'SNAP!', '#FFFFFF', 32, glow=RED)
    with sat(g, cx, 1130, out_back(pst)):
        g.pill(0, 0, 260, 58, GOLD, 'STRAIGHT!', DARK, 28, glow=GOLD)


def s8(g, u, I):          # ends jam into the teeth (zoom on the left rail)
    s = 2.3
    cx, cy = 760, 860
    tj = I.word('jammed')
    pf = clamp((I.t - tj) / .3)
    otis_rig(g, cx, cy, s, I.t, who='none', cut=1, bend=0, plat=34 * pf * pf, glow_tooth=ease(I.at('teeth', .5)),
             rails_y=(-170, 120))
    if pf >= 1:
        sparks(g, cx - (HW + 36) * s, cy + (BAR + 34) * s, I.t, n=8, r=70, col=OR, a=1 - clamp((I.t - tj - .3) / 1.2))
    with sat(g, 300, 1130, out_back(I.at('teeth', .45))):
        g.pill(0, 0, 230, 60, OR, 'TEETH', DARK, 30, glow=OR)
    with sat(g, 620, 590, out_back(I.at('rails', .45))):
        g.pill(0, 0, 250, 54, PAPER, 'LOCKED', DARK, 26)


def modern(g, I, cy=SCY, gov_ang=0.0, fling=0.0, locked=0.0, lever=0.0, wedge=0.0, lit_gov=0.0, rope_hi=0.0,
           inside=None, speed=0.0):
    shaft_bg(g)
    rails(g, SCX, SW / 2 + 30, 530, 1185)
    # machine sheave at top
    g.circle(SCX, 560, 34); g.fill('#5A6B7C', keep=True); g.stroke('#2A3B4C', 5)
    cables(g, SCX, SCX, 560, cy - SH / 2 - 34, n=4, spread=40)
    lx, ly = car(g, SCX, cy, SW, SH, I.t, wedge=wedge, lever=lever, inside=inside)
    # governor at the top right, rope loop down the side
    gx, gy, gr = 760, 610, 62
    rx = gx - gr
    col = mix('#D7DEE6', GOLD, rope_hi)
    g.ctx.move_to(rx, gy); g.ctx.line_to(rx, 1185); g.stroke(col, 5)
    g.ctx.move_to(gx + gr, gy); g.ctx.line_to(gx + gr, 1185); g.stroke('#D7DEE6', 5, .7)
    g.ctx.move_to(lx, ly); g.ctx.line_to(rx, ly); g.stroke('#D7DEE6', 5)
    g.circle(rx, ly, 9); g.fill(col)
    if lit_gov > 0:
        g.glow(gx, gy, 120, CY, .35 * lit_gov)
    governor(g, gx, gy, gr, gov_ang, fling=fling, locked=locked)
    if speed > 0:
        speed_lines(g, SCX - SW / 2 + 10, SCX + SW / 2 - 10, 540, 1180, I.t, a=speed)
    return gx, gy, gr, rx, ly


def s9(g, u, I):          # today: the governor
    pg = I.at('governor', .6)
    modern(g, I, gov_ang=I.t * 2, fling=.1, lit_gov=pg + .0)
    with sat(g, 760, 760, out_back(pg)):
        g.pill(0, 0, 250, 58, CY, 'GOVERNOR', DARK, 28, glow=CY)
    with sat(g, 760, 830, out_back(I.at('speed', .45))):
        g.pill(0, 0, 250, 48, PAPER, 'SPEED SENSOR', DARK, 22)
    with sat(g, 160, 600, out_back(I.at('today', .45))):
        g.pill(0, 0, 170, 56, OR, 'TODAY', DARK, 28)
    gizmo(g, 140, 1090, 120, I.t, 'idle', look=(1, -.3))


def s10(g, u, I):         # too fast: flyweights fling outward
    d = dur(I)
    tf = I.word('fling')
    v = clamp(prog(u, 0, d * .8))
    fl = ease(clamp((I.t - tf + .3) / .6))
    spin = 2 + 10 * v
    ang = I.t * spin
    governor(g, 520, 880, 230, ang, fling=fl, locked=0)
    gauge(g, 170, 640, 80, .2 + .75 * v, label='SPEED')
    with sat(g, 780, 600, out_back(I.at('fast', .45))):
        g.pill(0, 0, 220, 60, RED, 'TOO FAST', '#FFFFFF', 28, glow=RED)
    with sat(g, 520, 1160, out_back(fl)):
        g.pill(0, 0, 300, 56, OR, 'WEIGHTS FLY OUT', DARK, 24, glow=OR)


def s11(g, u, I):         # locks the rope, yanks the brakes
    d = dur(I)
    tl = I.word('locks')
    pl = ease(clamp((I.t - tl) / .3))
    py = ease(I.at('yanks', .4))
    gx, gy, gr, rx, ly = modern(g, I, gov_ang=I.t * 9 * (1 - pl) + 9 * tl * pl, fling=1, locked=pl, lever=py,
                                wedge=.5 * py, rope_hi=pl, speed=1 - .6 * py)
    if pl > 0:
        with sat(g, 830, 790, out_back(pl)):
            g.pill(0, 0, 220, 54, RED, 'ROPE LOCKS', '#FFFFFF', 22, glow=RED)
    if py > 0:
        a = .6 + .4 * math.sin(I.t * 8)
        g.arrow(rx - 26, ly + 120, rx - 26, ly + 10, GOLD, 8, 26, a=py * a)
        with sat(g, 830, 900, out_back(py)):
            g.pill(0, 0, 170, 60, GOLD, 'YANK!', DARK, 30, glow=GOLD)
    with sat(g, SCX, 1150, out_back(I.at('brakes', .45))):
        g.pill(0, 0, 250, 52, OR, 'SAFETY BRAKES', DARK, 22)


def s12(g, u, I):         # wedges grip the rail, car stops (close-up on the left safety)
    tg = I.word('grip')
    pg = ease(clamp((I.t - tg + .35) / .45))
    stop = clamp((I.t - tg) / .6)
    s = 2.7
    fx, fy = SCX - SW / 2 - 2, SCY + SH / 2 + 38          # left safety housing
    X, Y = 360, 830
    shake = (1 - stop) * 3 * math.sin(I.t * 40) if pg > .5 else 0
    with g.clip_rect(0, 515, 1080, 672, 0):
        with sat(g, X - fx * s, Y - fy * s + shake, s):
            shaft_bg(g, 100, 800, 400, 1400)
            car(g, SCX, SCY, SW, SH, I.t, wedge=.4 + .6 * pg, show_lever=False)
            rails(g, SCX, SW / 2 + 30, 400, 1400)
            xr = SCX - SW / 2 - 23
            if pg > .5:
                g.ctx.move_to(xr, fy - 40); g.ctx.line_to(xr, fy + 30); g.stroke(OR, 5, (pg - .5) * 2)
        if stop < 1:
            speed_lines(g, 120, 900, 520, 1180, I.t, a=(1 - stop) * (1 - .5 * pg), n=12)
        if pg > .5:
            sparks(g, X - 60, Y, I.t, n=12, r=110, col=OR, a=1 - .6 * stop, seed=7)
    with sat(g, 640, 600, out_back(I.at('steel', .45))):
        g.pill(0, 0, 260, 56, PAPER, 'STEEL WEDGE', DARK, 24)
    if pg > .3:
        g.arrow(560, 640, X - 20, Y - 46, PAPER, 6, 22, a=clamp(pg))
    with sat(g, 640, 1110, out_back(I.at('stops', .45))):
        g.pill(0, 0, 220, 64, GREEN, 'STOPPED', DARK, 30, glow=GREEN)
    if I.word('stops') <= I.t:
        g.check(820, 1110, 1.0 * out_back(I.at('stops', .45)), GREEN)
    with sat(g, 200, 1110, out_back(I.at('rails', .45))):
        g.pill(0, 0, 150, 52, STEEL, 'RAIL', DARK, 24)


def s13(g, u, I):         # many spare cables
    d = dur(I)
    n = 8
    lit = int(clamp(prog(u, .2, d * .75)) * n + .001)
    shaft_bg(g)
    rails(g, SCX, SW / 2 + 30, 530, 1185)
    g.circle(SCX, 570, 70); g.fill('#5A6B7C', keep=True); g.stroke('#2A3B4C', 6)
    g.circle(SCX, 570, 16); g.fill(DARK)
    cables(g, SCX, SCX, 600, 900 - SH / 2 - 34, n=n, spread=110, lit=lit)
    car(g, SCX, 920, SW, SH, I.t)
    with sat(g, 790, 760, out_back(I.at('elevators', .45))):
        g.text(0, 0, str(max(1, lit)), 120, GOLD, which='body')
    with sat(g, 790, 830, out_back(I.at('many', .45))):
        g.pill(0, 0, 190, 50, GOLD, 'CABLES', DARK, 24)
    with sat(g, SCX, 1150, out_back(I.at('spare', .45))):
        g.pill(0, 0, 260, 58, CY, 'EXTRA BACKUP', DARK, 26, glow=CY)


def s14(g, u, I):         # would you have stood there?
    palace(g, .5)
    otis_rig(g, 340, 860, .6, I.t, who='rider', rails_y=(-470, 300))
    g.qmark(720, 820, 220, OR, a=.7 + .3 * math.sin(I.t * 4))
    for k in range(5):
        an = k * math.tau / 5 + I.t * .6
        g.sparkle(720 + 160 * math.cos(an), 780 + 110 * math.sin(an), 12, GOLD, .7)
    with sat(g, 620, 1080, out_back(I.at('would', .45))):
        g.pill(0, 0, 150, 60, GREEN, 'YES!', DARK, 28)
    with sat(g, 800, 1080, out_back(I.at('platform', .45))):
        g.pill(0, 0, 150, 60, RED, 'NOPE', '#FFFFFF', 28)
    gizmo(g, 840, 640, 120, I.t, 'think', look=(-1, .2))


SHOTS = {0: s0, 1: s1, 2: s2, 3: s3, 4: s4, 5: s5, 6: s6, 7: s7, 8: s8, 9: s9,
         10: s10, 11: s11, 12: s12, 13: s13, 14: s14}
