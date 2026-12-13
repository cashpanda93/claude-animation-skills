"""Invented Daily #19: The first traffic light exploded. Visual zone y 520-1180, centre x 490.

London 1868: J. P. Knight's gas-lit semaphore signal outside Parliament, worked by a police constable,
on one signal() helper (iron pillar, two semaphore arms, red/green gas lantern, cutaway gas fill, burst).
Real people are faceless silhouettes. The explosion stays calm: a flash, glass sparks and smoke, nothing graphic."""
import math
import random

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, shade, mix

OR = '#FF8A1F'
CY = '#3DE8FF'
RED = '#FF4D5A'
GREEN = '#5CFF9D'
AMBER = '#FFB21F'
GOLD = '#FFC93C'
SIL = '#1E3046'
DARK = '#0B1320'
PAPER = '#F5EEDC'
IRON = '#2E5546'
GAS = '#D8F27A'
LAMP_RED = '#FF5A4A'
LAMP_GREEN = '#4DFF9A'

PX0, PY0, PW, PH = 60, 525, 860, 658      # scene panel


def sat(g, x=0, y=0, s=1.0, **kw):
    return g.at(x, y, s if abs(s) > .002 else .002, **kw)


def gizmo(g, x, y, size, t, pose='idle', look=(0, 0), a=1.0):
    mascots.draw(g, 'gizmo', x, y, size, t, pose, look, alpha=a)


def dur(I):
    st = I.spec['starts']
    return (st[I.k + 1] - st[I.k]) if I.k + 1 < len(st) else 4.0


# ------------------------------------------------------------------ backdrop
def panel(g, night=0.0, stars=True):
    g.rrect(PX0, PY0, PW, PH, 28)
    top = mix('#2E4A6E', '#0A1426', night)
    mid = mix('#3A3F5E', '#101C30', night)
    g.paint(g.lgrad(0, PY0, 0, PY0 + PH, [(0, top), (.7, mid), (1, '#0B1320')]))
    if stars and night > .3:
        rnd = random.Random(4)
        for k in range(26):
            x, y = rnd.uniform(PX0 + 20, PX0 + PW - 20), rnd.uniform(PY0 + 20, PY0 + 330)
            g.circle(x, y, rnd.uniform(1.5, 3.2)); g.fill('#FFFFFF', .5 * night * rnd.uniform(.4, 1))


def clip(g):
    return g.clip_rect(PX0, PY0, PW, PH, 28)


def westminster(g, x, ground, s, a=.8, lit=1.0, building=True):
    """Clock tower and a gothic roofline, faint silhouette."""
    col = '#182A40'
    with sat(g, x, ground, s, alpha=a):
        if building:
            g.rrect(-520, -250, 1040, 250, 6); g.fill(shade(col, .05))
            for k in range(21):
                xx = -520 + k * 52
                g.poly([(xx, -250), (xx + 10, -292), (xx + 20, -250)]); g.fill(shade(col, .05))
            rnd = random.Random(2)
            for r in range(2):
                for k in range(16):
                    xx = -490 + k * 64
                    if abs(xx) < 90:
                        continue
                    g.rrect(xx, -210 + r * 100, 18, 44, 9)
                    g.fill(mix('#2A3E58', '#FFC66A', lit * rnd.uniform(.2, .8)), .8)
        g.rrect(-58, -540, 116, 540, 4)
        g.paint(g.lgrad(-58, 0, 58, 0, [(0, shade(col, .12)), (1, shade(col, -.1))]))
        for k in range(1, 4):
            g.ctx.move_to(-58 + k * 29, -520); g.ctx.line_to(-58 + k * 29, -10); g.stroke('#2D4562', 2, .7)
        g.rrect(-74, -680, 148, 140, 6); g.fill(shade(col, .08))
        g.glow(0, -610, 90, '#FFD98A', .35 * lit)
        g.circle(0, -610, 50); g.fill(mix('#2D4562', '#FFE7B0', .85 * lit), keep=True); g.stroke('#0F1C2C', 5)
        g.ctx.move_to(0, -610); g.ctx.line_to(0, -645); g.stroke(DARK, 5)
        g.ctx.move_to(0, -610); g.ctx.line_to(24, -600); g.stroke(DARK, 5)
        g.rrect(-62, -770, 124, 90, 4); g.fill(col)
        for k in range(3):
            g.rrect(-48 + k * 34, -755, 22, 56, 11); g.fill('#0C1828')
        g.poly([(-66, -770), (0, -960), (66, -770)]); g.fill(shade(col, -.05))
        for side in (-1, 1):
            g.poly([(side * 66 - 10, -770), (side * 66, -830), (side * 66 + 10, -770)]); g.fill(col)
        g.circle(0, -968, 8); g.fill(GOLD, .7)


def street(g, y=1080, night=0.0):
    """Pavement edge at y, cobbled road below to the panel bottom."""
    g.rrect(PX0, y - 22, PW, 26, 0); g.fill(mix('#5A6878', '#33404E', night))
    g.rrect(PX0, y + 4, PW, PY0 + PH - y, 0)
    g.paint(g.lgrad(0, y, 0, PY0 + PH, [(0, mix('#2A3442', '#18202A', night)), (1, '#10161E')]))
    rnd = random.Random(6)
    for r in range(4):
        yy = y + 18 + r * 24
        off = (r % 2) * 22
        for k in range(22):
            xx = PX0 + off + k * 44 + rnd.uniform(-3, 3)
            g.rrect(xx, yy, 36, 16, 7); g.fill('#3A4656', .35 + .1 * rnd.random())


# ------------------------------------------------------------------ people (faceless)
def figure(g, x, y, h, a=1.0, hat='top', larm=.12, rarm=-.12, front_r=False, rim=CY, flip=False):
    """Faceless figure, feet at (x, y). hat: 'top', 'helmet' (police custodian helmet) or None.
    larm/rarm are rotations of the arms hanging from the shoulders (radians)."""
    s = h / 600
    cx = g.ctx
    col = SIL

    def arm(side, rot):
        with g.at(side * 96, -420, 1, rot=rot):
            g.rrect(-24, 0, 48, 210, 24); g.fill(shade(col, .08) if side < 0 else shade(col, .12))
            g.circle(0, 214, 24); g.fill(shade(col, .18))

    with sat(g, x, y, s, alpha=a, sx=-s if flip else s, sy=s):
        for side in (-1, 1):
            g.rrect(side * 34 - 24, -230, 48, 230, 20); g.fill(shade(col, -.25))
            g.rrect(side * 34 - 30, -18, 60, 18, 8); g.fill(shade(col, -.4))
        arm(-1, larm)
        if not front_r:
            arm(1, rarm)
        cx.new_path()
        cx.move_to(-70, -455)
        cx.curve_to(-110, -450, -118, -420, -118, -380)
        cx.line_to(-110, -215); cx.line_to(110, -215); cx.line_to(118, -380)
        cx.curve_to(118, -420, 110, -450, 70, -455)
        cx.close_path()
        g.paint(g.lgrad(-120, 0, 120, 0, [(0, shade(col, .12)), (1, shade(col, -.1))]), keep=True)
        g.stroke(rim, 4, .55)
        if hat == 'helmet':
            for k in range(4):
                g.circle(0, -400 + k * 50, 7); g.fill('#B9C4CF', .8)
        g.rrect(-18, -490, 36, 44, 10); g.fill(col)
        g.circle(0, -540, 64); g.fill(col, keep=True); g.stroke(rim, 4, .55)
        if hat == 'top':
            g.rrect(-95, -598, 190, 22, 10); g.fill(shade(col, -.3))
            g.rrect(-60, -700, 120, 110, 12); g.fill(shade(col, -.3), keep=True); g.stroke(rim, 3, .5)
        elif hat == 'helmet':
            cx.new_path()
            cx.move_to(-74, -560)
            cx.curve_to(-80, -660, -40, -712, 0, -712)
            cx.curve_to(40, -712, 80, -660, 74, -560)
            cx.close_path()
            g.paint(g.lgrad(-80, 0, 80, 0, [(0, '#22344C'), (1, '#0E1A2A')]), keep=True)
            g.stroke(rim, 3, .5)
            g.rrect(-86, -572, 172, 18, 9); g.fill('#0E1A2A')
            g.circle(0, -720, 13); g.fill('#B9C4CF')
            g.star(0, -620, 22, '#D7DEE6', n=8, inner=.6)
        if front_r:
            arm(1, rarm)


# ------------------------------------------------------------------ horse and carriage
def carriage(g, x, y, s, t, a=1.0, flip=False, run=1.0, col='#6A2E3A'):
    """Horse-drawn cab facing right (flip for left), ground at y."""
    with sat(g, x, y, s, alpha=a, sx=-s if flip else s, sy=s):
        g.shadow(0, 6, 300, 14, .3)
        # carriage body
        g.rrect(-300, -280, 210, 170, 24)
        g.paint(g.lgrad(0, -280, 0, -110, [(0, shade(col, .15)), (1, shade(col, -.25))]))
        g.rrect(-280, -262, 90, 70, 12); g.fill('#F2C66A', .55)
        g.rrect(-300, -292, 210, 22, 10); g.fill(shade(col, -.35))
        g.ctx.move_to(-300, -150); g.ctx.line_to(-90, -150); g.stroke(GOLD, 4, .8)
        # driver
        with sat(g, -125, -292, .32):
            g.rrect(-60, -230, 120, 230, 40); g.fill(SIL)
            g.circle(0, -290, 60); g.fill(SIL, keep=True); g.stroke(CY, 6, .4)
            g.rrect(-80, -350, 160, 18, 8); g.fill(shade(SIL, -.3))
            g.rrect(-50, -440, 100, 96, 10); g.fill(shade(SIL, -.3))
        # wheel
        ang = -t * 6 * run
        for wx, wr in ((-200, 82),):
            g.circle(wx, -wr, wr); g.stroke('#2A1A12', 12)
            for k in range(8):
                an = ang + k * math.pi / 4
                g.ctx.move_to(wx, -wr); g.ctx.line_to(wx + wr * math.cos(an), -wr + wr * math.sin(an))
                g.stroke('#8A5A30', 5)
            g.circle(wx, -wr, 12); g.fill(GOLD)
        # shafts
        g.ctx.move_to(-110, -170); g.ctx.line_to(90, -150); g.stroke('#5A3418', 8)
        # horse
        hc = '#3A4A5E'
        bob = 4 * math.sin(t * 12 * run) * run
        for k, (lx, ph) in enumerate(((60, 0), (90, math.pi), (190, math.pi * .5), (220, math.pi * 1.5))):
            sw = .45 * math.sin(t * 12 * run + ph) * run
            with g.at(lx, -150 + bob, 1, rot=sw):
                g.rrect(-9, 0, 18, 150, 8); g.fill(shade(hc, -.2 if k % 2 else .0))
                g.rrect(-12, 138, 24, 14, 5); g.fill('#141C26')
        g.ellipse(140, -185 + bob, 115, 55)
        g.paint(g.lgrad(0, -240, 0, -130, [(0, shade(hc, .2)), (1, shade(hc, -.15))]), keep=True)
        g.stroke(CY, 3, .35)
        g.poly([(200, -215 + bob), (250, -300 + bob), (285, -290 + bob), (250, -190 + bob)])
        g.fill(shade(hc, .1))
        with g.at(285, -290 + bob, 1, rot=.55):
            g.ellipse(14, 10, 46, 22); g.fill(shade(hc, .12))
        g.poly([(252, -308 + bob), (262, -338 + bob), (272, -304 + bob)]); g.fill(shade(hc, .1))
        g.ctx.move_to(30, -200 + bob); g.ctx.curve_to(0, -190, -5, -150, 10, -110)
        g.stroke('#1A2430', 14)
        g.rrect(150, -205 + bob, 40, 50, 6); g.fill('#5A3418', .8)


# ------------------------------------------------------------------ the 1868 signal
H_ARM = -770
H_LAMP = -875


def signal(g, x, y, s, t, arm=0.0, lamp=None, on=0.0, burst=0.0, cut=0.0, gas=0.0, crank=None,
           grow=1.0, broken=False, flame=0.0, a=1.0, arm_out=1.0):
    """Gas-lit semaphore signal, base at (x, y). arm 0 = straight out (stop), 1 = tilted down (caution).
    lamp = lantern colour, on = glow; cut = see-through pillar with gas filling to level gas (0..1)."""
    with sat(g, x, y, s, alpha=a, sx=s, sy=s * max(.002, grow)):
        g.shadow(0, 6, 120, 12, .35)
        # plinth
        g.rrect(-90, -132, 180, 20, 6); g.fill('#3E6B58')
        g.rrect(-80, -116, 160, 116, 10)
        g.paint(g.lgrad(-80, 0, 80, 0, [(0, shade(IRON, .2)), (.5, shade(IRON, .05)), (1, shade(IRON, -.3))]))
        g.rrect(-62, -96, 124, 70, 8); g.stroke(GOLD, 3, .55)
        # shaft
        g.poly([(-36, -132), (-24, -700), (24, -700), (36, -132)])
        g.paint(g.lgrad(-36, 0, 36, 0, [(0, shade(IRON, .25)), (.45, shade(IRON, .05)), (1, shade(IRON, -.35))]))
        if cut > 0:
            # see-through hollow interior
            g.poly([(-26, -140), (-17, -692), (17, -692), (26, -140)])
            g.fill('#08121C', .85 * cut)
            if gas > 0:
                top = lerp(-140, -692, gas)
                w_at = lambda yy: lerp(26, 17, (yy + 140) / -552)  # noqa: E731
                g.ctx.move_to(-26, -140)
                g.ctx.line_to(-w_at(top), top)
                for k in range(9):
                    xx = lerp(-w_at(top), w_at(top), (k + 1) / 9)
                    g.ctx.line_to(xx, top + 6 * math.sin(t * 5 + k))
                g.ctx.line_to(26, -140)
                g.ctx.close_path()
                g.paint(g.lgrad(0, -140, 0, top, [(0, (0.85, 0.95, 0.48, .75 * cut)), (1, (0.85, 0.95, 0.48, .35 * cut))]))
                rnd = random.Random(3)
                for k in range(10):
                    ph = (t * .5 + rnd.random()) % 1
                    yy = lerp(-150, top, ph)
                    g.circle(rnd.uniform(-12, 12), yy, 4 + 3 * ph); g.fill(GAS, .55 * cut * (1 - ph * .5))
            g.poly([(-36, -132), (-24, -700), (24, -700), (36, -132)])
            g.stroke(CY, 4, .7 * cut)
        for yy, w in ((-300, 33), (-520, 29)):
            g.rrect(-w - 4, yy, 2 * w + 8, 16, 6); g.fill(GOLD, .85)
        # crank
        if crank is not None:
            hx, hy = 44, -200
            g.circle(hx, hy, 26); g.fill('#5A6B7C', keep=True); g.stroke('#22303E', 4)
            ex, ey = hx + 34 * math.cos(crank), hy + 34 * math.sin(crank)
            g.ctx.move_to(hx, hy); g.ctx.line_to(ex, ey); g.stroke('#C9D4DE', 9)
            g.circle(ex, ey, 9); g.fill('#E6EDF3')
        # arm box
        g.rrect(-46, -812, 92, 112, 10)
        g.paint(g.lgrad(-46, 0, 46, 0, [(0, shade(IRON, .2)), (1, shade(IRON, -.3))]))
        g.rrect(-52, -820, 104, 14, 6); g.fill(GOLD, .85)
        # semaphore arms
        ang = lerp(0, .62, ease(clamp(arm)))
        for side in (-1, 1):
            rot = side * ang + (1 - arm_out) * side * 1.35
            with g.at(side * 44, H_ARM, 1, rot=rot):
                x0 = 0 if side > 0 else -250
                g.rrect(x0, -18, 250, 36, 8)
                g.paint(g.lgrad(0, -18, 0, 18, [(0, '#FF6A5A'), (1, '#C2303A')]))
                sx0 = 180 if side > 0 else -210
                g.rrect(sx0, -18, 30, 36, 0); g.fill('#F5EEDC')
                g.rrect(x0, -18, 250, 36, 8); g.stroke('#5A1018', 3, .6)
            g.circle(side * 44, H_ARM, 11); g.fill('#E6EDF3')
        # lantern
        g.rrect(-54, -838, 108, 20, 6); g.fill('#22303E')
        lc = lamp or '#2A3B4C'
        if not broken:
            if on > 0:
                g.glow(0, H_LAMP, 210, lc, .55 * on)
            g.rrect(-42, -918, 84, 82, 8)
            g.paint(g.rgrad(0, H_LAMP, 60, [(0, mix('#2A3B4C', '#FFFFFF', .7 * on)), (.45, mix('#2A3B4C', lc, on)),
                                              (1, mix('#1A2836', lc, .6 * on))]))
            if flame > 0:
                g.flame(0, -850, .28 * flame, t, a=flame)
        else:
            g.rrect(-42, -918, 84, 82, 8); g.fill('#141E28')
            for (x0, y0, x1, y1) in ((-42, -900, -10, -870), (-10, -870, -30, -840), (42, -910, 12, -880),
                                     (12, -880, 30, -846)):
                g.ctx.move_to(x0, y0); g.ctx.line_to(x1, y1); g.stroke('#5A6B7C', 3)
        for xx in (-42, 0, 42):
            g.ctx.move_to(xx, -918); g.ctx.line_to(xx, -836); g.stroke('#22303E', 6)
        g.poly([(-60, -918), (0, -985), (60, -918)])
        g.paint(g.lgrad(0, -985, 0, -918, [(0, '#3E5568'), (1, '#1E2C3A')]))
        g.circle(0, -995, 11); g.fill(GOLD)
    if burst > 0:
        explosion(g, x, y + H_LAMP * s * grow, burst, t, s)


def explosion(g, x, y, p, t, s=1.0):
    """Calm burst: a soft flash, an expanding ring, glass glints and grey smoke. p 0..1."""
    k = s / .62
    g.glow(x, y, (300 - 120 * p) * k, '#FFE7A0', .85 * (1 - p) + .15)
    g.glow(x, y, 160 * k, OR, .5 * (1 - p) + .1)
    g.circle(x, y, (60 + 240 * p) * k); g.stroke(OR, 8 * (1 - p) + 1, .8 * (1 - p))
    rnd = random.Random(11)
    for i in range(12):
        an = rnd.uniform(0, math.tau)
        d = (40 + rnd.uniform(160, 300) * p) * k
        xx, yy = x + math.cos(an) * d, y + math.sin(an) * d + 160 * p * p * k
        with g.at(xx, yy, k, rot=t * 3 + i):
            g.poly([(-9, -5), (8, -9), (10, 6), (-6, 8)])
            g.fill(GOLD if i % 3 else '#BFE8FF', 1 - .7 * p)
    sm = clamp(p * 3)
    for i in range(6):
        an = -math.pi / 2 + (i - 2.5) * .45
        d = (90 + 120 * p) * k
        g.glow(x + math.cos(an) * d, y + math.sin(an) * d * .8 - 60 * p * k, (70 + 60 * p) * k, '#9AA6B2', .45 * sm)


# ------------------------------------------------------------------ other props
def gas_wisps(g, x, y, t, a=1.0, h=200, n=7, seed=2):
    rnd = random.Random(seed)
    for k in range(n):
        ph = (t * .45 + k / n) % 1
        xx = x + rnd.uniform(-20, 20) + 22 * math.sin(ph * 6 + k)
        g.glow(xx, y - ph * h, 22 + 30 * ph, GAS, .55 * a * math.sin(ph * math.pi))


def bulb(g, x, y, s, a=1.0, t=0.0):
    with sat(g, x, y, s, alpha=a):
        g.glow(0, 0, 120, GOLD, .45 + .1 * math.sin(t * 5))
        g.circle(0, 0, 46); g.fill('#FFE37A')
        g.rrect(-22, 40, 44, 34, 6); g.fill('#B9C4CF')
        g.ctx.move_to(-12, 10); g.ctx.curve_to(-12, -14, 12, -14, 12, 10); g.stroke('#E0A21F', 5)
        for k in range(7):
            an = -math.pi + k * math.pi / 6
            g.ctx.move_to(70 * math.cos(an), 70 * math.sin(an)); g.ctx.line_to(92 * math.cos(an), 92 * math.sin(an))
            g.stroke(GOLD, 6)


def locomotive(g, x, y, s, t, run=1.0, flip=False):
    with sat(g, x, y, s, sx=-s if flip else s, sy=s):
        g.shadow(0, 6, 240, 14, .35)
        g.rrect(-250, -260, 120, 200, 12); g.fill('#244A3C')
        g.rrect(-236, -240, 92, 70, 8); g.fill('#F2C66A', .6)
        g.rrect(-262, -276, 144, 22, 8); g.fill('#12261E')
        g.rrect(-140, -200, 300, 120, 56)
        g.paint(g.lgrad(0, -200, 0, -80, [(0, '#3E7A62'), (1, '#1C3A2E')]))
        for xx in (-60, 40):
            g.rrect(xx, -200, 14, 120, 4); g.fill(GOLD, .8)
        g.rrect(90, -290, 40, 92, 6); g.fill('#12261E')
        g.rrect(80, -300, 60, 18, 6); g.fill('#12261E')
        g.circle(0, -212, 24); g.fill(GOLD, .9)
        g.poly([(160, -80), (220, -40), (160, -40)]); g.fill('#5A6878')
        g.rrect(-260, -70, 430, 20, 6); g.fill('#12261E')
        for k, wx in enumerate((-190, -60, 60)):
            r = 50 if k == 0 else 44
            g.circle(wx, -r - 4, r); g.fill('#1A1E24', keep=True); g.stroke('#8A2A2A', 8)
            for j in range(6):
                an = -t * 5 * run + j * math.pi / 3
                g.ctx.move_to(wx, -r - 4); g.ctx.line_to(wx + r * math.cos(an), -r - 4 + r * math.sin(an))
                g.stroke('#5A6878', 4)
        g.ctx.move_to(-190 + 30 * math.cos(-t * 5 * run), -54 + 30 * math.sin(-t * 5 * run))
        g.ctx.line_to(60 + 30 * math.cos(-t * 5 * run), -48 + 30 * math.sin(-t * 5 * run))
        g.stroke('#B9C4CF', 8)
        for k in range(4):
            ph = (t * .6 * max(run, .25) + k / 4) % 1
            g.cloud(110 - 120 * ph, -330 - 160 * ph, .45 + .5 * ph, '#DDE5EC', .55 * (1 - ph))


def rail_signal(g, x, y, h, arm, s=1.0):
    """Railway semaphore post: arm 0 = down (clear), 1 = horizontal (stop)."""
    with sat(g, x, y, s):
        g.rrect(-10, -h, 20, h, 6); g.fill('#5A6878')
        g.rrect(-30, -16, 60, 16, 4); g.fill('#3A4858')
        with g.at(0, -h + 40, 1, rot=lerp(.8, 0, ease(arm))):
            g.rrect(0, -16, 170, 32, 6); g.fill('#E8303A')
            g.rrect(120, -16, 24, 32, 0); g.fill('#F5EEDC')
        g.circle(0, -h + 40, 10); g.fill('#E6EDF3')


def die(g, x, y, s, rot, n):
    pips = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)],
            4: [(-1, -1), (1, -1), (-1, 1), (1, 1)], 5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)],
            6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]}
    with sat(g, x, y, s, rot=rot):
        g.shadow(0, 70, 50, 10, .3)
        g.rrect(-55, -55, 110, 110, 22)
        g.paint(g.lgrad(-55, -55, 55, 55, [(0, '#FFFFFF'), (1, '#D7DEE6')]))
        for px, py in pips[n]:
            g.circle(px * 26, py * 26, 10); g.fill(DARK)


def stamp(g, x, y, text, col, p, rot=-.18, w=330, h=110, size=64):
    if p <= 0:
        return
    s = lerp(1.8, 1.0, ease_out(p))
    with sat(g, x, y, s, rot=rot, alpha=clamp(p * 2)):
        g.rrect(-w / 2, -h / 2, w, h, 16); g.stroke(col, 10)
        g.rrect(-w / 2 + 12, -h / 2 + 12, w - 24, h - 24, 10); g.fill(col, .12)
        g.text(0, size * .36, text, size, col)


def modern_light(g, x, y, s, t, on=None, a=1.0, bolt=0.0):
    """Electric three-lamp traffic light centred at (x, y). on: 0 red, 1 amber, 2 green, None = cycle."""
    if on is None:
        on = int(t / 1.1) % 3
    with sat(g, x, y, s, alpha=a):
        g.rrect(-14, 270, 28, 260, 6); g.fill('#3A4858')
        g.shadow(0, 290, 120, 14, .35)
        g.rrect(-110, -290, 220, 580, 40)
        g.paint(g.lgrad(-110, 0, 110, 0, [(0, '#2A3442'), (.5, '#1A222C'), (1, '#0E141A')]))
        g.rrect(-110, -290, 220, 580, 40); g.stroke('#4A5868', 4)
        for k, col in enumerate((RED, AMBER, GREEN)):
            cy = -180 + k * 180
            lit = 1.0 if k == on else 0.0
            g.poly([(-90, cy - 74), (90, cy - 74), (70, cy - 104), (-70, cy - 104)]); g.fill('#0A0E14')
            if lit:
                g.glow(0, cy, 170, col, .55)
            g.circle(0, cy, 70)
            g.paint(g.rgrad(-18, cy - 18, 80, [(0, mix(col, '#FFFFFF', .55 if lit else .0)),
                                                (1, shade(col, -.2) if lit else shade(col, -.82))]))
        if bolt > 0:
            with sat(g, 170, -230, out_back(bolt)):
                g.glow(0, 0, 90, CY, .5)
                g.poly([(10, -60), (-30, 10), (-2, 10), (-14, 64), (34, -10), (6, -10), (22, -60)]); g.fill(CY)


def newspaper(g, x, y, s, hi, t, rot=0.0):
    with sat(g, x, y, s, rot=rot):
        g.card(-300, -280, 600, 560, PAPER, 14)
        g.text(0, -192, 'THE TIMES', 70, '#1A1A1A')
        g.ctx.move_to(-270, -168); g.ctx.line_to(270, -168); g.stroke('#1A1A1A', 4)
        g.text(0, -138, 'LONDON  -  DECEMBER 1868', 22, '#3A3A3A', which='body')
        g.ctx.move_to(-270, -124); g.ctx.line_to(270, -124); g.stroke('#1A1A1A', 2)
        g.text(0, -72, 'THE NEW STREET SIGNAL', 38, '#1A1A1A')
        # engraving of the signal in the left column
        with sat(g, -170, 210, .27):
            signal(g, 0, 0, 1, t, arm=0, lamp=None, on=0)
        for col_x in (-40, 140):
            for k in range(9):
                w = 150 if k % 4 != 3 else 100
                g.rrect(col_x - 70, -30 + k * 30, w, 9, 4); g.fill('#9A9488', .8)
        # quote
        if hi > 0:
            g.rrect(-62, 230 - 46, lerp(0, 340, ease(hi)), 64, 10); g.fill(GOLD, .85)
        g.text(110, 232, '"HANDSOME"', 46, '#1A1A1A')


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: the lantern bursting above Westminster at night
    panel(g, night=1)
    with clip(g):
        westminster(g, 780, 1080, .62, a=.85, lit=1)
        street(g, 1080, night=1)
        g.glow(430, 1090, 220, LAMP_GREEN, .18)
        g.glow(430, 1090, 160, LAMP_RED, .14)
        signal(g, 410, 1110, .54, I.t, arm=0, lamp=LAMP_RED, on=1, broken=True,
               burst=.28 + .05 * math.sin(I.t * 4))
        g.glow(360, 640, 120, LAMP_RED, .3)
        g.glow(470, 640, 120, LAMP_GREEN, .3)
        figure(g, 600, 1166, 290, hat='helmet', larm=.15, rarm=-2.3, rim=OR)
    with sat(g, 175, 840, 1):
        g.pill(0, 0, 190, 70, OR, '1868', DARK, 40, glow=OR)
    with sat(g, 690, 600, 1 + .06 * math.sin(I.t * 5)):
        g.pill(0, 0, 200, 70, RED, 'BANG!', '#FFFFFF', 36, glow=RED)
    gizmo(g, 830, 1070, 140, I.t, 'wow', look=(-1, -.5))


def traffic(g, t, y_far=1110, y_near=1175, a=1.0):
    span = 1300
    for k, (base, sp, yy, sc, fl, col) in enumerate(((0, 160, y_far, .48, False, '#6A2E3A'),
                                                     (650, 160, y_far, .48, False, '#2E4A6A'),
                                                     (300, 210, y_near, .6, True, '#4A3A22'),
                                                     (950, 210, y_near, .6, True, '#5A2E5A'))):
        if fl:
            xx = 1100 - ((base + sp * t) % span)
        else:
            xx = -200 + ((base + sp * t) % span)
        carriage(g, xx, yy, sc, t + k, a=a, flip=fl, col=col)


def s1(g, u, I):          # London 1868: horses, carriages, people
    panel(g, night=.25)
    zk = 1 + .22 * ease(I.at('horses', .9))      # mid-line push-in on the traffic
    with clip(g), g.at(450 * (1 - zk), 1110 * (1 - zk), zk):
        westminster(g, 700, 1060, .55, a=.75, lit=.6)
        street(g, 1060, night=.2)
        for k, (x, h, ph) in enumerate(((150, 230, 0), (230, 215, 1.3), (840, 225, 2.1))):
            sw = math.sin(I.t * 4 + ph) * .15
            figure(g, x + 8 * math.sin(I.t * 2 + ph), 1050, h, hat='top', larm=.12 + sw, rarm=-.12 - sw)
        traffic(g, I.t)
    with sat(g, 200, 600, out_back(I.at('1868', .45))):
        g.pill(0, 0, 190, 68, OR, '1868', DARK, 38, glow=OR)
    with sat(g, 200, 680, out_back(I.at('london', .45))):
        g.pill(0, 0, 210, 52, PAPER, 'LONDON', DARK, 26)
    with sat(g, 760, 600, out_back(I.at('horses', .45))):
        g.pill(0, 0, 240, 54, CY, 'NO SIGNALS', DARK, 24)


def s2(g, u, I):          # crossing was a gamble
    panel(g, night=.3)
    with clip(g):
        westminster(g, 520, 1040, .5, a=.55, lit=.5)
        street(g, 1040, night=.2)
        step = math.sin(I.t * 2.2)
        figure(g, 150 + 18 * max(0, step), 1036, 280, hat='top', larm=.12, rarm=-.12 - .5 * max(0, step))
        for k in range(2):
            xx = -300 + ((I.t * 520 + k * 700) % 1500)
            for j in range(5):
                g.ctx.move_to(xx - 330 - j * 40, 1080 + j * 16); g.ctx.line_to(xx - 420 - j * 60, 1080 + j * 16)
                g.stroke('#FFFFFF', 3, .3)
            carriage(g, xx, 1150, .58, I.t * 1.8 + k, col='#6A2E3A' if k else '#2E4A6A', run=1.6)
    pg = I.at('gamble', .5)
    if pg > 0:
        die(g, 640, 680, out_back(pg), I.t * 2.2, 5)
        die(g, 790, 720, out_back(pg) * .9, -I.t * 2.6 + 1, 3)
    with sat(g, 300, 600, out_back(I.at('crossing', .45))):
        g.pill(0, 0, 240, 56, RED, 'NO RULES', '#FFFFFF', 26, glow=RED)
    with sat(g, 715, 830, out_back(I.at('parliament', .45))):
        g.pill(0, 0, 270, 50, PAPER, 'PARLIAMENT', DARK, 24)


def s3(g, u, I):          # a railway manager borrows train signals
    d = dur(I)
    panel(g, night=.15)
    with clip(g):
        g.rrect(PX0, 1120, PW, 70, 0); g.fill('#141C26')
        for k in range(24):
            g.rrect(PX0 + k * 38, 1124, 22, 12, 3); g.fill('#5A3A22', .8)
        g.ctx.move_to(PX0, 1122); g.ctx.line_to(PX0 + PW, 1122); g.stroke('#8E9AA6', 6)
        stop_p = ease(prog(u, d * .15, d * .45))
        rail_signal(g, 470, 1120, 380, stop_p, s=1)
        tx = lerp(1250, 760, ease_out(clamp(u / (d * .5))))
        locomotive(g, tx, 1120, .8, I.t, run=1 - clamp(u / (d * .5)), flip=True)
        figure(g, 170, 1118, 320, hat='top', larm=.12, rarm=-.12)
    pb = I.at('idea', .5)
    if pb > 0:
        bulb(g, 300, 720, .7 * out_back(pb), t=I.t)
    with sat(g, 210, 590, out_back(I.at('knight', .45))):
        g.pill(0, 0, 250, 58, OR, 'J. P. KNIGHT', DARK, 28, glow=OR)
    with sat(g, 640, 590, out_back(I.at('railway', .45))):
        g.pill(0, 0, 300, 52, PAPER, 'RAILWAY MANAGER', DARK, 24)
    with sat(g, 640, 790, out_back(I.at('trains', .45))):
        g.pill(0, 0, 260, 52, CY, 'TRAIN SIGNAL', DARK, 24, glow=CY)


def s4(g, u, I):          # December: the pillar goes up with signal arms
    d = dur(I)
    panel(g, night=.35)
    with clip(g):
        westminster(g, 790, 1100, .6, a=.7, lit=.7)
        street(g, 1100, night=.3)
        gr = ease_out(clamp((I.t - I.word('pillar') + .5) / 1.0))
        ao = ease(clamp((I.t - I.word('arms') + .2) / .6))
        signal(g, 470, 1110, .56, I.t, arm=0, grow=max(.02, gr), arm_out=ao, lamp=None, on=0)
        if gr < 1:
            for k in range(6):
                g.sparkle(470 + 120 * math.cos(k + I.t * 3), 1090 - 500 * gr + 40 * math.sin(k * 2),
                          10, GOLD, 1 - gr)
    with sat(g, 210, 610, out_back(I.at('december', .45))):
        g.pill(0, 0, 230, 66, OR, 'DEC 1868', DARK, 32, glow=OR)
    with sat(g, 210, 1020, out_back(I.at('arms', .45))):
        g.pill(0, 0, 250, 54, PAPER, 'SIGNAL ARMS', DARK, 24)
    with sat(g, 780, 1140, out_back(I.at('tall', .45))):
        g.pill(0, 0, 250, 50, CY, 'PARLIAMENT', DARK, 22)


def s5(g, u, I):          # arms out = stop, tilted = caution
    tt = I.word('tilted')
    pa = ease(clamp((I.t - tt) / .5))
    panel(g, night=.3)
    with clip(g):
        signal(g, 490, 850 + 770 * 1.25, 1.25, I.t, arm=pa, lamp=None, on=0)
    ps = I.at('stop', .45)
    with sat(g, 260, 690, out_back(ps)):
        g.pill(0, 0, 200, 72, RED, 'STOP', '#FFFFFF', 38, glow=RED)
    if ps > 0 and pa < .5:
        g.arrow(260, 735, 260, 810, RED, 6, 22, a=ps * (1 - pa * 2))
    with sat(g, 320, 1110, out_back(I.at('carefully', .45))):
        g.pill(0, 0, 340, 66, GREEN, 'GO CAREFULLY', DARK, 30, glow=GREEN)
    with sat(g, 720, 690, out_back(I.at('tilted', .45))):
        g.pill(0, 0, 200, 54, PAPER, 'TILTED', DARK, 26)


def s6(g, u, I):          # night: red or green gas lamp
    tg = I.word('green')
    pgr = ease(clamp((I.t - tg) / .35))
    col = mix(LAMP_RED, LAMP_GREEN, pgr)
    panel(g, night=1)
    with clip(g):
        g.moon(820, 620, 34)
        westminster(g, 170, 1100, .45, a=.6, lit=1, building=False)
        street(g, 1100, night=1)
        g.glow(430, 1110, 260, col, .3)
        signal(g, 430, 1110, .56, I.t, arm=0, lamp=col, on=1)
    with sat(g, 210, 760, out_back(I.at('gas', .45))):
        g.pill(0, 0, 220, 56, GOLD, 'GAS LAMP', DARK, 26, glow=GOLD)
    with sat(g, 760, 760, out_back(I.at('red', .45))):
        g.pill(0, 0, 180, 62, RED, 'RED', '#FFFFFF', 32, glow=RED)
    with sat(g, 760, 850, out_back(I.at('green', .45))):
        g.pill(0, 0, 200, 62, GREEN, 'GREEN', DARK, 32, glow=GREEN)


def s7(g, u, I):          # a constable works it by hand
    cr = I.t * 3.2
    panel(g, night=.35)
    with clip(g):
        westminster(g, 820, 1100, .5, a=.5, lit=.6)
        street(g, 1150, night=.3)
        signal(g, 400, 1150, .62, I.t, arm=.5 + .5 * math.sin(I.t * 1.6), crank=cr)
        figure(g, 580, 1160, 330, hat='helmet', larm=.75 + .18 * math.sin(cr), rarm=-.12)
    with sat(g, 740, 610, out_back(I.at('police', .45))):
        g.pill(0, 0, 320, 56, CY, 'POLICE CONSTABLE', DARK, 24, glow=CY)
    with sat(g, 740, 690, out_back(I.at('hand', .45))):
        g.pill(0, 0, 200, 56, OR, 'BY HAND', DARK, 28, glow=OR)
    ph = I.at('working', .45)
    if ph > 0:
        hx, hy = 400 + 44 * .62, 1150 - 200 * .62
        g.circle(hx, hy, 46); g.stroke(GOLD, 5, ph * (.6 + .4 * math.sin(I.t * 6)))
        with sat(g, 230, 920, out_back(ph)):
            g.pill(0, 0, 160, 50, GOLD, 'CRANK', DARK, 24)


def s8(g, u, I):          # The Times called it handsome
    pin = ease_out(clamp(u / .5))
    ph = I.at('handsome', .6)
    newspaper(g, 490, 860 + 60 * (1 - pin), .92 * pin + .02, ph, I.t, rot=lerp(-.25, -.04, pin))
    if ph > 0:
        for k in range(6):
            an = k * math.tau / 6 + I.t
            g.sparkle(600 + 220 * math.cos(an), 1070 + 60 * math.sin(an), 12, GOLD, ph)
    gizmo(g, 840, 1100, 110, I.t, 'wow', look=(-1, -.3), a=clamp(u / .4))


def s9(g, u, I):          # a leaking gas pipe under the pavement
    gy = 900
    panel(g, night=.4)
    with clip(g):
        westminster(g, 800, gy - 20, .4, a=.45, lit=.5)
        signal(g, 450, gy, .62, I.t, arm=0)
        g.rrect(PX0, gy - 18, PW, 22, 0); g.fill('#5A6878')
        g.rrect(PX0, gy + 4, PW, PY0 + PH - gy, 0)
        g.paint(g.lgrad(0, gy, 0, PY0 + PH, [(0, '#4A3424'), (1, '#24180F')]))
        rnd = random.Random(9)
        for k in range(40):
            g.circle(rnd.uniform(PX0, PX0 + PW), rnd.uniform(gy + 30, PY0 + PH), rnd.uniform(3, 8))
            g.fill('#6A4A32', .5)
        py = 1060
        g.rrect(PX0 - 10, py - 22, PW + 20, 44, 20)
        g.paint(g.lgrad(0, py - 22, 0, py + 22, [(0, '#9AA6B2'), (1, '#4A5868')]))
        g.rrect(450 - 18, gy, 36, py - gy, 10)
        g.paint(g.lgrad(432, 0, 468, 0, [(0, '#9AA6B2'), (1, '#4A5868')]))
        pl = I.at('leaking', .5)
        cx, cy = 640, py - 20
        g.ctx.move_to(cx - 16, cy + 6); g.ctx.line_to(cx - 4, cy - 4); g.ctx.line_to(cx + 6, cy + 8)
        g.ctx.line_to(cx + 18, cy - 2); g.stroke('#1A222C', 5)
        gas_wisps(g, cx, cy - 10, I.t, a=.5 + .5 * pl, h=150)
        gas_wisps(g, 470, gy + 40, I.t, a=.6 * pl, h=90, n=4, seed=5)
    with sat(g, 230, 850, out_back(I.at('pavement', .45))):
        g.pill(0, 0, 220, 50, PAPER, 'PAVEMENT', DARK, 24)
    with sat(g, 250, 1130, out_back(I.at('pipe', .45))):
        g.pill(0, 0, 210, 54, CY, 'GAS PIPE', DARK, 26)
    with sat(g, 780, 980, out_back(I.at('leaking', .45))):
        g.pill(0, 0, 170, 62, RED, 'LEAK!', '#FFFFFF', 32, glow=RED)


def s10(g, u, I):         # gas fills the hollow pillar
    d = dur(I)
    lvl = ease(prog(u, .2, d * .95))
    panel(g, night=.6)
    with clip(g):
        street(g, 1150, night=.5)
        signal(g, 420, 1150, .62, I.t, arm=0, cut=1, gas=lvl, lamp=OR, on=.5, flame=1)
        gas_wisps(g, 420, 1170, I.t, a=.6, h=60, n=4)
    with sat(g, 720, 700, out_back(I.at('hollow', .45))):
        g.pill(0, 0, 220, 58, CY, 'HOLLOW', DARK, 28, glow=CY)
    if I.at('hollow', .45) > 0:
        g.arrow(600, 720, 455, 760, CY, 6, 22, a=I.at('hollow', .45))
    with sat(g, 720, 980, out_back(I.at('gas', .45))):
        g.pill(0, 0, 260, 58, GAS, 'GAS RISING', DARK, 26, glow=GAS)
    a = .6 + .4 * math.sin(I.t * 5)
    g.arrow(540, 1080, 540, lerp(1060, 760, lvl), GAS, 7, 24, a=a * clamp(u / .4))


def s11(g, u, I):         # January 1869: the lamp explodes
    te = I.word('exploded')
    pb = clamp((I.t - te) / 2.2)
    panel(g, night=.9)
    with clip(g):
        street(g, 1150, night=.8)
        westminster(g, 820, 1150, .45, a=.45, lit=.8, building=False)
        signal(g, 450, 1150, .55, I.t, arm=0, lamp=LAMP_RED, on=1 if pb <= 0 else 0, broken=pb > 0,
               burst=pb if 0 < pb < 1 else (1 if pb >= 1 else 0))
    with sat(g, 210, 610, out_back(I.at('january', .45))):
        g.pill(0, 0, 230, 66, OR, 'JAN 1869', DARK, 32, glow=OR)
    with sat(g, 740, 640, out_back(I.at('exploded', .3))):
        g.pill(0, 0, 200, 70, RED, 'BANG!', '#FFFFFF', 36, glow=RED)


def s12(g, u, I):         # the officer was badly burned
    pr = ease(clamp(u / .6))
    panel(g, night=.85)
    with clip(g):
        street(g, 1150, night=.8)
        signal(g, 330, 1150, .62, I.t, arm=0, broken=True)
        g.smoke(330, 1150 - 875 * .62, I.t, s=.8, col='#9AA6B2', a=.5, n=6, seed=3)
        figure(g, 650 + 30 * pr, 1162, 340, hat='helmet', larm=.3, rarm=lerp(-.12, 2.75, pr), front_r=True, rim=OR)
        g.smoke(640, 900, I.t + 1, s=.5, col='#9AA6B2', a=.3, n=4, seed=8)
    pb = I.at('burned', .45)
    with sat(g, 680, 600, out_back(pb)):
        g.pill(0, 0, 300, 64, AMBER, 'BADLY BURNED', DARK, 30, glow=AMBER)
    with sat(g, 860, 700, out_back(I.at('officer', .45))):
        g.circle(0, 0, 36); g.fill('#FFFFFF')
        g.rrect(-8, -22, 16, 44, 3); g.fill(RED)
        g.rrect(-22, -8, 44, 16, 3); g.fill(RED)


def s13(g, u, I):         # scrapped; back to hand signals
    tb = I.word('back')
    pb = ease(clamp((I.t - tb + .2) / .6))
    panel(g, night=.3)
    with clip(g):
        westminster(g, 790, 1100, .55, a=.55, lit=.5)
        street(g, 1100, night=.3)
        signal(g, 470, 1110, .56, I.t, arm=0, broken=True, a=1 - pb)
        if pb > 0:
            cx = lerp(-150, 310, ease_out(clamp((I.t - tb) / 1.2)))
            carriage(g, cx, 1170, .55, I.t, run=1 - clamp((I.t - tb) / 1.2), a=pb)
            figure(g, 620, 1110, 330, hat='helmet', larm=.12, rarm=lerp(-.12, -2.9, pb), front_r=True, a=pb)
            g.glow(620 + 120, 1110 - 470, 60, CY, .4 * pb)
    stamp(g, 470, 850, 'SCRAPPED', RED, I.at('scrapped', .4) * (1 - pb), w=420, h=120, size=62)
    with sat(g, 250, 620, out_back(I.at('hand', .45))):
        g.pill(0, 0, 280, 58, CY, 'HAND SIGNALS', DARK, 26, glow=CY)


def s14(g, u, I):         # decades later: electric lights
    pd = I.at('decades', .45)
    pe = I.at('electricity', .5)
    panel(g, night=.5)
    with clip(g):
        street(g, 1160, night=.4)
        modern_light(g, 470, 830, .78, I.t, on=None if pe > 0 else 0, bolt=pe)
    with sat(g, 210, 610, out_back(I.at('returned', .45))):
        g.pill(0, 0, 250, 58, PAPER, 'DECADES LATER', DARK, 24)
    with sat(g, 210, 690, out_back(pd)):
        g.pill(0, 0, 170, 62, OR, '1920s', DARK, 32, glow=OR)
    with sat(g, 760, 1060, out_back(pe)):
        g.pill(0, 0, 230, 62, CY, 'ELECTRIC', DARK, 30, glow=CY)
    if pe > 0:
        for k in range(5):
            an = k * math.tau / 5 + I.t
            g.sparkle(470 + 230 * math.cos(an), 830 + 300 * math.sin(an), 12, CY, pe * .8)


def s15(g, u, I):         # would you have trusted it?
    panel(g, night=.6)
    with clip(g):
        street(g, 1160, night=.5)
        signal(g, 230, 1160, .48, I.t, arm=0, lamp=OR, on=.8, flame=1)
        modern_light(g, 520, 900, .55, I.t)
    g.qmark(760, 860, 220, OR, a=.7 + .3 * math.sin(I.t * 4))
    for k in range(5):
        an = k * math.tau / 5 + I.t * .6
        g.sparkle(760 + 130 * math.cos(an), 800 + 100 * math.sin(an), 12, GOLD, .7)
    with sat(g, 670, 600, out_back(I.at('would', .45))):
        g.pill(0, 0, 150, 60, GREEN, 'YES!', DARK, 28)
    with sat(g, 845, 600, out_back(I.at('trusted', .45))):
        g.pill(0, 0, 150, 60, RED, 'NOPE', '#FFFFFF', 28)
    gizmo(g, 830, 1080, 120, I.t, 'think', look=(-1, -.2))


SHOTS = {0: s0, 1: s1, 2: s2, 3: s3, 4: s4, 5: s5, 6: s6, 7: s7, 8: s8, 9: s9,
         10: s10, 11: s11, 12: s12, 13: s13, 14: s14, 15: s15}
