"""Mindblown Minute #13: More trees than stars. Visual zone y 560-1180 (panel x 90-890), centre x 490."""
import math
import random

import cairo

import mascots
from core.gfx import ease, out_back, prog, lerp, clamp, shade, mix

CX = 490
Y = '#FFD700'
BLUE = '#5CE1FF'
GREEN = '#5CFF9D'
RED = '#FF4D6D'
NAVY = '#0A1A40'
PINE, PINE_D, PINE_L = '#2FA35A', '#1B6E3C', '#5CCB7E'
LEAF, LEAF_D, LEAF_L = '#4CBF5A', '#2E8A3E', '#86E08E'
TRUNK, TRUNK_D = '#8A5A34', '#5E3A1E'
HILL, HILL_D = '#1E5A3A', '#0E3424'
SKY0, SKY1 = '#050B26', '#1A2C6E'
OCEAN0, OCEAN1 = '#7CC0FF', '#1A4AA8'
LAND = '#4DB86A'


def sat(g, x=0, y=0, s=1.0, **kw):
    """g.at with the scale kept off zero (a zero scale makes cairo's matrix singular)."""
    return g.at(x, y, s if abs(s) > .002 else .002, **kw)


def label(g, x, y, text, p, w=320, col=Y, tcol=NAVY, size=36):
    if p <= 0:
        return
    with sat(g, x, y, out_back(p)):
        g.pill(0, 0, w, 72, col, text, tcol, size)


def panel_clip(g):
    g.ctx.save(); g.rrect(90, 560, 800, 620, 36); g.ctx.clip()


def card(g, col='#0F2560'):
    g.card(90, 580, 800, 580, col, 36, border='#4A6AD0')


def stamp(g, x, y, text, p, col=RED, w=300, rot=-.18, size=60):
    if p <= 0:
        return
    sc = lerp(1.8, 1.0, ease(p))
    with sat(g, x, y, sc, rot=rot, alpha=clamp(p * 2)):
        g.rrect(-w / 2, -50, w, 100, 18); g.fill('#FFFFFF', .94)
        g.rrect(-w / 2, -50, w, 100, 18); g.stroke(col, 10)
        g.text(0, size * .36, text, size, col)


# ------------------------------------------------------------------ props
def pine(g, x, y, s=1.0, a=1.0, sway=0.0, tone=0.0):
    """A friendly pine tree; (x, y) is the foot of the trunk, about 200 px tall at s=1."""
    if s <= 0:
        return
    c, cd, cl = shade(PINE, tone), shade(PINE_D, tone), shade(PINE_L, tone)
    with sat(g, x, y, s, alpha=a, rot=sway):
        g.rrect(-12, -40, 24, 42, 6); g.fill(TRUNK_D)
        g.ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        for k, (w, y0, h) in enumerate(((84, -36, 80), (68, -90, 72), (50, -140, 64))):
            pts = [(-w, y0), (w, y0), (0, y0 - h - 18)]
            g.poly(pts); g.paint(g.lgrad(-w, 0, w, 0, [(0, cl), (.45, c), (1, cd)]), keep=True)
            g.stroke(c, 12)
        g.ctx.move_to(-20, -150); g.ctx.line_to(-6, -172); g.stroke('#FFFFFF', 5, .25)


def round_tree(g, x, y, s=1.0, a=1.0, sway=0.0, tone=0.0):
    """A round leafy tree; (x, y) is the foot of the trunk, about 190 px tall at s=1."""
    if s <= 0:
        return
    c, cd, cl = shade(LEAF, tone), shade(LEAF_D, tone), shade(LEAF_L, tone)
    with sat(g, x, y, s, alpha=a, rot=sway):
        g.rrect(-13, -70, 26, 72, 8); g.paint(g.lgrad(-13, 0, 13, 0, [(0, TRUNK), (1, TRUNK_D)]))
        for (bx, by, r) in ((-42, -100, 46), (42, -100, 46), (0, -140, 58), (-26, -170, 36), (30, -165, 38)):
            g.circle(bx, by, r); g.fill(cd)
        for (bx, by, r) in ((-38, -106, 40), (38, -106, 40), (0, -146, 52), (-24, -174, 30), (28, -170, 32)):
            g.circle(bx, by, r); g.paint(g.rgrad(bx - r * .4, by - r * .4, r * 1.4, [(0, cl), (1, c)]))
        g.ellipse(-20, -170, 18, 8); g.fill('#FFFFFF', .2)


def any_tree(g, k, x, y, s, t=0.0, a=1.0, tone=0.0):
    sw = .03 * math.sin(t * 1.6 + k)
    (pine if k % 3 else round_tree)(g, x, y, s, a, sw, tone)


def night_sky(g, t, x=90, y=560, w=800, h=620, band=True, n=90, seed=3):
    g.rrect(x, y, w, h, 0); g.paint(g.vgrad(y, y + h, [(0, SKY0), (1, SKY1)]))
    if band:
        with sat(g, x + w * .55, y + h * .3, 1, rot=-.5):
            for k, (rx, ry, al) in enumerate(((520, 90, .10), (420, 60, .12), (300, 34, .16))):
                g.ellipse(0, 0, rx, ry); g.fill('#B8C8FF', al)
    R = random.Random(seed)
    for k in range(n):
        sx, sy = R.uniform(x + 10, x + w - 10), R.uniform(y + 10, y + h - 10)
        r = R.choice((1.6, 2.2, 2.8, 3.6))
        tw = .55 + .45 * math.sin(t * R.uniform(1.5, 3.5) + k)
        g.circle(sx, sy, r); g.fill('#FFFFFF', tw)
        if r > 3:
            g.sparkle(sx, sy, 10 * tw, '#FFFFFF', .6)


def forest_hill(g, t, top=900, bottom=1180, n=46, seed=4, p=1.0):
    g.ctx.move_to(90, top + 90); g.ctx.curve_to(300, top - 30, 620, top - 20, 890, top + 70)
    g.ctx.line_to(890, bottom); g.ctx.line_to(90, bottom); g.ctx.close_path()
    g.paint(g.vgrad(top - 20, bottom, [(0, HILL), (1, HILL_D)]))
    R = random.Random(seed)
    trees = []
    for k in range(n):
        tx = R.uniform(100, 880)
        f = (tx - 90) / 800
        crest = top + 90 * (1 - f) ** 3 + 70 * f ** 3 - 60 * 3 * f * (1 - f)  # rough curve height
        ty = R.uniform(crest + 40, bottom + 40)
        trees.append((ty, tx, k))
    trees.sort()
    for j, (ty, tx, k) in enumerate(trees):
        q = clamp(p * n - j) if p < 1 else 1
        if q > 0:
            depth = (ty - top) / (bottom - top)
            any_tree(g, k, tx, ty, (.38 + .5 * depth) * out_back(q), t, 1, -.25 + .25 * depth)


def globe(g, x, y, r, spin=0.0, trees=0.0, t=0.0, scan=None):
    g.glow(x, y, r * 1.45, '#5CA8FF', .3)
    g.circle(x, y, r); g.paint(g.rgrad(x - r * .3, y - r * .3, r * 1.3, [(0, OCEAN0), (1, OCEAN1)]))
    g.ctx.save(); g.circle(x, y, r); g.ctx.clip()
    lands = ((-.35, -.25, .42, .3), (.38, .2, .36, .28), (-.15, .5, .26, .18), (.2, -.55, .3, .16))
    for k, (dx, dy, rx, ry) in enumerate(lands):
        ox = ((dx + spin * 2 + 1.3) % 2.6 - 1.3) * r
        g.ellipse(x + ox, y + dy * r, rx * r, ry * r); g.fill(LAND)
        if trees > 0:
            R = random.Random(k + 20)
            for j in range(26):
                a = R.uniform(0, math.tau); d = math.sqrt(R.random()) * .82
                px = x + ox + math.cos(a) * rx * r * d
                py = y + dy * r + math.sin(a) * ry * r * d
                q = clamp(trees * 26 - j)
                if q > 0:
                    with sat(g, px, py, .09 * r / 200 * out_back(q)):
                        g.poly([(-60, 0), (60, 0), (0, -130)]); g.fill(PINE_D if j % 2 else '#2A8A4C')
    if scan is not None:
        sx = x - r + 2 * r * scan
        g.rrect(x - r, y - r, sx - (x - r), 2 * r, 0); g.fill(Y, .12)
        for gx in range(int(x - r), int(sx), 34):
            g.ctx.move_to(gx, y - r); g.ctx.line_to(gx, y + r); g.stroke('#FFFFFF', 2, .25)
        for gy in range(int(y - r), int(y + r), 34):
            g.ctx.move_to(x - r, gy); g.ctx.line_to(sx, gy); g.stroke('#FFFFFF', 2, .25)
        g.ctx.move_to(sx, y - r); g.ctx.line_to(sx, y + r); g.stroke(Y, 6, .9)
    g.ctx.restore()
    g.circle(x, y, r); g.stroke('#BFE0FF', 4, .5)


def galaxy(g, x, y, r, t, a=1.0, seed=7, n=420, tilt=.55, rot=0.0):
    """A two-armed spiral of star dots, squashed by tilt."""
    if r <= 1:
        return
    g.glow(x, y, r * .9, '#FFE9B0', .35 * a)
    R = random.Random(seed)
    spin = t * .08 + rot
    for k in range(n):
        arm = k % 2
        f = R.random() ** .7
        th = arm * math.pi + f * 4.2 + spin + R.gauss(0, .22)
        rr = r * (.08 + .92 * f) + R.gauss(0, r * .03)
        px = x + rr * math.cos(th)
        py = y + rr * math.sin(th) * tilt
        sz = (1.2 + 2.2 * R.random()) * max(.5, r / 260)
        col = mix('#FFF4C8', '#9CC8FF', f)
        g.circle(px, py, sz); g.fill(col, a * (.5 + .5 * R.random()))
    g.ellipse(x, y, r * .16, r * .16 * tilt * 1.4); g.fill('#FFF6D8', .9 * a)


def silhouette(g, x, y, h, col='#DDE6FF', a=1.0):
    """A faceless rounded person silhouette; (x, y) = feet centre."""
    s = h / 600
    with sat(g, x, y, s, alpha=a):
        g.shadow(0, 0, 110, 18, .25)
        for side in (-1, 1):
            g.rrect(side * 38 - 26, -270, 52, 272, 26); g.fill(shade(col, -.2))
        g.rrect(-95, -470, 190, 240, 70); g.paint(g.lgrad(-95, 0, 95, 0, [(0, col), (1, shade(col, -.15))]))
        for side in (-1, 1):
            with sat(g, side * 92, -440, 1, rot=side * .18):
                g.rrect(-22, 0, 44, 210, 22); g.fill(shade(col, -.08))
        g.rrect(-22, -500, 44, 50, 10); g.fill(shade(col, -.1))
        g.circle(0, -560, 72); g.fill(col)


def stump(g, x, y, s=1.0, a=1.0):
    with sat(g, x, y, s, alpha=a):
        g.shadow(0, 0, 40, 8, .3)
        g.rrect(-26, -36, 52, 38, 8); g.paint(g.lgrad(-26, 0, 26, 0, [(0, TRUNK), (1, TRUNK_D)]))
        g.ellipse(0, -36, 26, 9); g.fill('#D8B080')
        g.ellipse(0, -36, 14, 5); g.stroke('#A87A4A', 3)


def magnifier(g, x, y, r, a=1.0):
    g.circle(x, y, r); g.fill('#BFEFFF', .15 * a)
    g.circle(x, y, r); g.stroke('#E0E6F5', 14, a)
    ang = .8
    g.ctx.move_to(x + math.cos(ang) * r, y + math.sin(ang) * r)
    g.ctx.line_to(x + math.cos(ang) * (r + 110), y + math.sin(ang) * (r + 110))
    g.stroke('#B07040', 26, a)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: a starry night over a hill packed with trees
    panel_clip(g)
    night_sky(g, I.t)
    forest_hill(g, I.t, 880)
    g.ctx.restore()
    with sat(g, 680, 660, 1, rot=-.05):
        g.pill(0, 0, 290, 82, Y, 'TREES WIN!', NAVY, 42, glow=Y)
    mascots.draw(g, 'spark', 210, 680, 120, I.t, 'wow')


def s1(g, u, I):          # about three trillion trees on Earth
    card(g)
    p = ease(prog(I.t, I.start + .1, I.word('trees') + .2))
    globe(g, CX, 895, 190, I.t * .02, trees=p, t=I.t)
    g.counter(CX, 668, 0, 3.04e12, p, '{:,.0f}', 50, Y)
    label(g, CX, 1120, '~3 TRILLION TREES', I.at('trillion', .5), 420, Y, NAVY, 36)


def s2(g, u, I):          # tree counts from over 400,000 forest plots
    card(g)
    cols, rows = 4, 3
    p = prog(I.t, I.start, I.word('plots') + .3)
    R = random.Random(5)
    for r in range(rows):
        for c in range(cols):
            k = r * cols + c
            x, y = 190 + c * 200, 700 + r * 150
            q = clamp(p * (cols * rows) * 1.2 - k)
            with sat(g, x, y, out_back(clamp(I.u * 6 - k * .15))):
                g.rrect(-84, -60, 168, 120, 18); g.fill('#16306E')
                g.rrect(-84, -60, 168, 120, 18); g.stroke('#FFFFFF' if q >= 1 else '#4A6AD0', 4, .8)
                for j in range(3):
                    any_tree(g, j + k, -48 + j * 48 + R.uniform(-6, 6), 46, .3, I.t, 1, -.1)
                if q > 0:
                    with sat(g, 60, -38, out_back(q)):
                        g.circle(0, 0, 22); g.fill(GREEN)
                        g.check(0, 0, .45, NAVY)
    label(g, CX, 1120, '400,000+ PLOTS', I.at('thousand', .5), 380, Y, NAVY, 36)


def s3(g, u, I):          # then mapped the whole planet with satellites
    card(g, '#0A1A48')
    night_sky(g, I.t, 92, 582, 796, 576, band=False, n=40, seed=9)
    sc = ease(prog(I.t, I.word('mapped'), I.word('images') + .3))
    globe(g, CX, 940, 190, I.t * .02, trees=1, scan=sc)
    ang = I.t * .5
    sx, sy = CX + 270 * math.cos(ang), 700 + 30 * math.sin(ang)
    g.ctx.move_to(sx, sy + 20); g.ctx.line_to(CX - 120, 860); g.ctx.line_to(CX + 120, 860); g.ctx.close_path()
    g.fill(Y, .12 * clamp(I.u * 4))
    with sat(g, sx, sy, 1, rot=.3):
        g.rrect(-80, -14, 50, 28, 4); g.fill('#5C8CFF')
        g.rrect(30, -14, 50, 28, 4); g.fill('#5C8CFF')
        for xx in (-68, -55, -42, 42, 55, 68):
            g.ctx.move_to(xx, -14); g.ctx.line_to(xx, 14); g.stroke('#FFFFFF', 2, .4)
        g.rrect(-28, -24, 56, 48, 10); g.fill('#E6EDF7')
        g.circle(0, 30, 10); g.fill(Y)
    label(g, 270, 1110, 'SATELLITE MAP', I.at('satellite', .5), 300, Y, NAVY, 32)


def s4(g, u, I):          # Milky Way: 100 to 400 billion stars
    card(g, '#060E30')
    g.ctx.save(); g.rrect(92, 582, 796, 576, 34); g.ctx.clip()
    night_sky(g, I.t, 92, 582, 796, 576, band=False, n=50, seed=12)
    gp = out_back(clamp(I.u * 3 + .2))
    galaxy(g, CX, 860, 330 * gp, I.t, 1, n=520)
    g.ctx.restore()
    label(g, CX, 660, 'MILKY WAY', clamp(I.u * 4), 260, '#FFFFFF', NAVY, 32)
    label(g, CX, 1100, '100 TO 400 BILLION', I.at('hundred', .5), 440, Y, NAVY, 36)


def s5(g, u, I):          # nobody can count them all: a rough estimate
    card(g, '#060E30')
    g.ctx.save(); g.rrect(92, 582, 796, 576, 34); g.ctx.clip()
    night_sky(g, I.t, 92, 582, 796, 576, band=True, n=160, seed=15)
    mx, my = 380 + 70 * math.sin(I.t * .9), 840 + 40 * math.cos(I.t * .7)
    magnifier(g, mx, my, 120)
    g.ctx.restore()
    for k, (qx, qy) in enumerate(((680, 700), (760, 900), (220, 680))):
        q = clamp(I.u * 3 - k * .3)
        if q > 0:
            with sat(g, qx, qy + 6 * math.sin(I.t * 2 + k), out_back(q)):
                g.qmark(0, 0, 70, Y)
    stamp(g, 640, 1080, 'ESTIMATE', I.at('estimate', .5), Y, 340, -.12, 56)


def s6(g, u, I):          # even at the high end, trees win more than 7 to 1
    card(g)
    base = 1090
    tall = 400
    pt = ease(prog(I.t, I.start, I.start + 1.2))
    ps = ease(prog(I.t, I.word('high'), I.word('high') + .8))
    hs = tall * .4 / 3.04
    g.ctx.move_to(150, base); g.ctx.line_to(830, base); g.stroke('#FFFFFF', 4, .5)
    # trees bar
    h = tall * pt
    g.rrect(240, base - h, 180, h, 18); g.paint(g.vgrad(base - tall, base, [(0, PINE_L), (1, PINE_D)]))
    g.text(330, base + 50, 'TREES', 34, '#FFFFFF')
    # stars bar (same scale)
    h2 = hs * ps
    g.rrect(560, base - h2, 180, h2, 12); g.paint(g.vgrad(base - hs, base, [(0, '#FFF2A0'), (1, '#E0A800')]))
    if ps > 0:
        g.star(650, base - h2 - 40, 34 * out_back(ps), Y)
        label(g, 650, base - h2 - 120, '400 BILLION', ps, 250, '#FFFFFF', NAVY, 30)
    g.text(650, base + 50, 'STARS', 34, '#FFFFFF')
    label(g, 330, base - h - 48, '3,040 BILLION', clamp(I.u * 4), 280, PINE_L, NAVY, 30)
    sp = I.at('seven', .5)
    if sp > 0:
        with sat(g, 720, 700, out_back(sp), rot=.08):
            g.circle(0, 0, 80); g.fill(Y)
            g.circle(0, 0, 80); g.stroke('#FFFFFF', 6)
            g.text(0, 20, '>7×', 56, NAVY)


def s7(g, u, I):          # in 2015: over 400 trees per person
    card(g)
    n = 20
    for k in range(n):
        th = math.pi * (1.05 + .9 * k / (n - 1))
        rx, ry = 330, 280
        x, y = CX + rx * math.cos(th) * 1.0, 1040 + ry * math.sin(th) * 1.2
        q = clamp(I.u * 3.2 * n / 8 - k * .4)
        if q > 0:
            any_tree(g, k, x, y + 60, .42 * out_back(q), I.t)
    silhouette(g, CX, 1090, 250)
    label(g, CX, 640, '400+ EACH', I.at('four', .5), 280, Y, NAVY, 38)
    with sat(g, 790, 1120, out_back(I.at('2015', .5))):
        g.pill(0, 0, 140, 56, '#FFFFFF', '2015', NAVY, 30)


def s8(g, u, I):          # old guess: 400 billion. new: about 3 trillion
    g.card(90, 580, 395, 580, '#0F2560', 30, border='#4A6AD0')
    g.card(495, 580, 395, 580, '#0F2560', 30, border='#4A6AD0')
    g.text(287, 650, 'OLD GUESS', 34, '#FFFFFF')
    g.text(692, 650, 'NEW COUNT', 34, Y)
    for k, x in enumerate((217, 287, 357)):
        any_tree(g, k, x, 960, .55 * out_back(clamp(I.u * 4 - k * .2)), I.t)
    label(g, 287, 1040, '400 BILLION', I.at('guessed', .5), 260, '#FFFFFF', NAVY, 30)
    R = random.Random(21)
    pts = sorted((R.uniform(800, 980), R.uniform(545, 840), k) for k in range(22))
    for j, (ty, tx, k) in enumerate(pts):
        q = clamp(I.u * 3 - j * .06)
        if q > 0:
            any_tree(g, k, tx, ty, (.3 + .25 * (ty - 800) / 180) * out_back(q), I.t)
    label(g, 692, 1040, '~3 TRILLION', clamp(I.u * 3 - .3), 260, Y, NAVY, 30)
    xp = I.at('billion', .5)
    if xp > 0:
        g.cross(287, 1110, .9 * out_back(xp), RED)
        g.check(692, 1110, .9 * out_back(xp), GREEN)


def s9(g, u, I):          # over 15 billion trees cut down every year
    panel_clip(g)
    g.rrect(90, 560, 800, 620, 0); g.paint(g.vgrad(560, 1000, [(0, '#8ADCF0'), (1, '#E0F6FA')]))
    g.ctx.move_to(90, 960); g.ctx.curve_to(320, 920, 640, 940, 890, 930)
    g.ctx.line_to(890, 1180); g.ctx.line_to(90, 1180); g.ctx.close_path()
    g.paint(g.vgrad(920, 1180, [(0, '#7FB85A'), (1, '#4A8A36')]))
    R = random.Random(30)
    trees = sorted((R.uniform(980, 1110), R.uniform(130, 850), k) for k in range(18))
    cut = prog(I.t, I.word('cut'), I.word('year') + .3)
    order = list(range(len(trees)))
    random.Random(2).shuffle(order)
    for j, (ty, tx, k) in enumerate(trees):
        rank = order.index(j)
        gone = clamp(cut * len(trees) * .7 - rank)
        if gone < 1:
            any_tree(g, k, tx, ty, .5 * (1 - gone) + .001, I.t, 1 - gone)
        if gone > 0:
            stump(g, tx, ty, .8 * out_back(gone))
    g.ctx.restore()
    label(g, CX, 650, '15 BILLION A YEAR', I.at('fifteen', .5), 420, Y, NAVY, 36)


def s10(g, u, I):         # since civilization began: almost half
    card(g)
    p = ease(prog(I.t, I.word('dropped') - .3, I.word('half') + .2))
    g.text(290, 660, 'THEN', 38, '#FFFFFF')
    g.text(690, 660, 'NOW', 38, Y)
    g.ctx.move_to(490, 640); g.ctx.line_to(490, 1080); g.stroke('#4A6AD0', 4, .8, dash=[12, 10])
    spots = [(c, r) for r in range(4) for c in range(4)]
    for k, (c, r) in enumerate(spots):
        x, y = 180 + c * 74, 780 + r * 80
        any_tree(g, k, x, y, .36 * out_back(clamp(I.u * 4 - k * .05)), I.t)
        keep = k < 9 or p < (k - 8) / 8
        x2 = x + 400
        if keep:
            any_tree(g, k, x2, y, .36 * out_back(clamp(I.u * 4 - k * .05)), I.t)
        else:
            q = clamp(p * 8 - (k - 8))
            any_tree(g, k, x2, y, .36 * (1 - q) + .001, I.t, 1 - q)
            stump(g, x2, y, .75 * q, a=.8 * q)
    label(g, 690, 1115, 'ALMOST HALF', I.at('half', .5), 280, Y, NAVY, 34)


def s11(g, u, I):         # the whole universe: the stars win by far
    card(g, '#03081E')
    g.ctx.save(); g.rrect(92, 582, 796, 576, 34); g.ctx.clip()
    night_sky(g, I.t, 92, 582, 796, 576, band=False, n=80, seed=31)
    z = ease(prog(I.t, I.start, I.word('universe') + .3))
    R = random.Random(40)
    for k in range(16):
        gx, gy = R.uniform(150, 830), R.uniform(640, 1100)
        gr = R.uniform(30, 60)
        a = clamp(z * 2 - .4)
        if a > 0:
            galaxy(g, gx, gy, gr, I.t, a, seed=k, n=90, tilt=R.uniform(.3, .8), rot=R.uniform(0, 6))
    galaxy(g, lerp(CX, 470, z), lerp(870, 880, z), lerp(300, 40, z), I.t, 1, n=int(lerp(420, 120, z)))
    g.ctx.restore()
    label(g, CX, 1100, '10²²+ STARS', I.at('universe', .5), 300, Y, NAVY, 38)
    with sat(g, 690, 660, out_back(I.at('far', .5)), rot=.06):
        g.pill(0, 0, 260, 72, '#FFFFFF', 'STARS WIN!', NAVY, 34)


def s12(g, u, I):         # question: trees or stars?
    card(g)
    round_tree(g, 230, 1080, 1.4 * out_back(clamp(I.u * 4)), sway=.03 * math.sin(I.t * 1.5))
    with sat(g, 750, 860 + 8 * math.sin(I.t * 2), out_back(clamp(I.u * 4 - .3)), rot=.1 * math.sin(I.t)):
        g.glow(0, 0, 130, Y, .45)
        g.star(0, 0, 110, Y)
    mascots.draw(g, 'spark', CX, 930, 140, I.t, 'think')
    with sat(g, CX, 650, out_back(prog(u, .3, .8))):
        g.pill(0, 0, 300, 76, Y, 'YOUR PICK?', NAVY, 36)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12])}
