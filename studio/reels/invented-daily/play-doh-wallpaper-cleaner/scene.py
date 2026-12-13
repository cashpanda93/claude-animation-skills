"""Invented Daily #14: Play-Doh started as a wallpaper cleaner. Visual zone y 520-1180, centre x 490."""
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
PUTTY = '#D9CBA8'
SOOT = '#3A3A40'
DRED = '#F2484E'
DYEL = '#FFD23C'
DBLU = '#3D8BFF'
WP = '#7A5C8E'          # wallpaper base (plum)
WP2 = '#C9A6D8'         # wallpaper pattern


def sat(g, x=0, y=0, s=1.0, **kw):
    return g.at(x, y, s if abs(s) > .002 else .002, **kw)


def gizmo(g, x, y, size, t, pose='idle', look=(0, 0), a=1.0):
    mascots.draw(g, 'gizmo', x, y, size, t, pose, look, alpha=a)


def dur(I):
    st = I.spec['starts']
    return (st[I.k + 1] - st[I.k]) if I.k + 1 < len(st) else 4.0


# ------------------------------------------------------------------ props
def wallpaper(g, x, y, w, h, soot=0.0, clean=None, r=24):
    """Patterned wallpaper panel; soot 0..1 greys it; clean=(x0, x1) wipes a horizontal band... or None.
    clean is a list of (cx0, cy0, cx1, cy1) rects in world coords kept bright."""
    g.rrect(x, y, w, h, r)
    g.paint(g.lgrad(0, y, 0, y + h, [(0, shade(WP, .08)), (1, shade(WP, -.12))]))
    with g.clip_rect(x, y, w, h, r):
        # damask-ish pattern: stripes + small diamonds
        for k, xx in enumerate(range(int(x) + 30, int(x + w), 90)):
            g.rrect(xx - 4, y, 8, h, 4); g.fill(WP2, .35)
            for yy in range(int(y) + 40 + (k % 2) * 45, int(y + h), 90):
                g.poly([(xx + 45, yy - 20), (xx + 62, yy), (xx + 45, yy + 20), (xx + 28, yy)]); g.fill(WP2, .55)
                g.circle(xx + 45, yy, 5); g.fill('#FFFFFF', .5)
        if soot > 0:
            R = random.Random(5)
            g.rrect(x, y, w, h, 0); g.fill(SOOT, .7 * soot)
            for _ in range(14):
                g.glow(R.uniform(x, x + w), R.uniform(y, y + h), R.uniform(60, 150), '#1A1A1E', .55 * soot)
    if clean:
        for (a0, b0, a1, b1) in clean:
            if a1 - a0 < 2:
                continue
            with g.clip_rect(max(a0, x), max(b0, y), min(a1, x + w) - max(a0, x), min(b1, y + h) - max(b0, y), 0):
                wallpaper(g, x, y, w, h, 0.0, None, r)
                g.rrect(x, y, w, h, 0); g.fill('#FFFFFF', .08)


def dough_ball(g, x, y, r, col, grime=0.0, rot=0.0, a=1.0):
    with sat(g, x, y, 1, alpha=a, rot=rot):
        g.shadow(0, r * .95, r * .9, r * .2, .35)
        g.blob(0, 0, r, mix(col, '#55524C', grime * .7))
        g.ellipse(-r * .3, -r * .38, r * .28, r * .16); g.fill('#FFFFFF', .35)
        # finger dents
        for k in range(3):
            an = rot * 2 + k * 2.1
            g.circle(r * .45 * math.cos(an), r * .45 * math.sin(an) + r * .1, r * .12); g.fill(shade(col, -.2), .35)


def can(g, x, y, s, col=DYEL, lid=DRED, label='PLAY-DOH', open_=0.0, dough=PUTTY, a=1.0):
    """Cardboard dough can, bottom centre at (x, y)."""
    with sat(g, x, y, s, alpha=a):
        g.shadow(0, 0, 110, 18, .4)
        g.rrect(-90, -230, 180, 230, 18)
        g.paint(g.lgrad(-90, 0, 90, 0, [(0, shade(col, -.2)), (.4, shade(col, .15)), (1, shade(col, -.25))]))
        g.rrect(-90, -150, 180, 70, 6); g.fill('#FFFFFF', .9)
        g.text(0, -103, label, 30 if len(label) <= 8 else 22, DRED if label == 'PLAY-DOH' else DARK)
        g.rrect(-70, -60, 40, 40, 20); g.fill(DBLU, .8)
        g.star(35, -40, 22, GREEN)
        if open_ > 0:
            # dough dome + lid lifted off to the side
            g.ellipse(0, -232, 88, 20); g.fill(shade(dough, -.15))
            g.ctx.move_to(-84, -232); g.ctx.curve_to(-70, -282, 70, -282, 84, -232)
            g.ctx.close_path()
            g.paint(g.rgrad(-20, -262, 110, [(0, shade(dough, .3)), (1, shade(dough, -.1))]))
            lx, ly = lerp(0, 175, ease(open_)), lerp(-240, -16, ease(open_))
            g.ellipse(lx, ly + 10, 100, lerp(20, 30, open_)); g.fill(shade(lid, -.35))
            g.ellipse(lx, ly, 98, lerp(20, 28, open_)); g.fill(lid)
            g.ellipse(lx - 30, ly - 6, 40, 8); g.fill('#FFFFFF', .35)
        else:
            g.rrect(-98, -254, 196, 34, 14); g.fill(lid)
            g.rrect(-80, -248, 100, 8, 4); g.fill('#FFFFFF', .35)


def snake(g, x, y, s, col, t, n=7):
    pts = []
    for i in range(n):
        pts.append((x + i * 26 * s, y + 14 * s * math.sin(i * .9 + t * 2)))
    g.ctx.move_to(*pts[0])
    for p in pts[1:]:
        g.ctx.line_to(*p)
    g.stroke(shade(col, -.2), 30 * s)
    g.ctx.move_to(*pts[0])
    for p in pts[1:]:
        g.ctx.line_to(*p)
    g.stroke(col, 22 * s)
    hx, hy = pts[-1]
    g.blob(hx + 8 * s, hy, 20 * s, col)
    g.circle(hx + 14 * s, hy - 6 * s, 4 * s); g.fill(DARK)


def dough_star(g, x, y, r, col, rot=0.0):
    g.star(x + 4, y + 6, r, shade(col, -.35), rot=rot)
    g.star(x, y, r, col, rot=rot)
    g.star(x - r * .1, y - r * .15, r * .45, shade(col, .35), a=.5, rot=rot)


def dough_heart(g, x, y, r, col):
    cx = g.ctx
    for dx, dy, c in ((4, 6, shade(col, -.35)), (0, 0, col)):
        cx.move_to(x + dx, y + dy + r * .9)
        cx.curve_to(x + dx - r * 1.5, y + dy - r * .2, x + dx - r * .6, y + dy - r * 1.2, x + dx, y + dy - r * .4)
        cx.curve_to(x + dx + r * .6, y + dy - r * 1.2, x + dx + r * 1.5, y + dy - r * .2, x + dx, y + dy + r * .9)
        g.fill(c)


def silhouette(g, x, y, h, col=SIL, rim=CY, a=1.0, arm=0.0, coat=False, suit=False):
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
        cx.line_to(-110, -215 + (60 if coat else 0)); cx.line_to(110, -215 + (60 if coat else 0)); cx.line_to(118, -380)
        cx.curve_to(118, -420, 110, -450, 70, -455)
        cx.close_path()
        body = '#DDE6EE' if coat else col
        g.paint(g.lgrad(-120, 0, 120, 0, [(0, shade(body, .12)), (1, shade(body, -.1))]), keep=True)
        g.stroke(rim, 4, .55)
        if suit:
            g.poly([(-30, -455), (0, -380), (30, -455)]); g.fill('#E8EEF3')
            g.poly([(-10, -440), (10, -440), (6, -330), (0, -315), (-6, -330)]); g.fill(OR)
        g.rrect(-18, -490, 36, 44, 10); g.fill(col)
        g.circle(0, -540, 64); g.fill(col, keep=True); g.stroke(rim, 4, .55)


def store_shelf(g):
    g.rrect(40, 580, 900, 580, 30)
    g.paint(g.lgrad(0, 580, 0, 1160, [(0, '#1A2C40'), (1, '#10202F')]))
    for yy in (850, 1120):
        g.rrect(60, yy - 14, 860, 22, 6); g.fill('#8E9AA6')


def stove(g, x, y, s, t, fire=1.0, coal=True):
    """Pot-belly stove, bottom centre (x, y)."""
    with sat(g, x, y, s):
        g.shadow(0, 0, 150, 18, .4)
        g.rrect(-24, -520, 48, 260, 10); g.fill('#2A2F38')
        g.rrect(-110, -280, 220, 60, 20); g.fill('#3A404C')
        g.ellipse(0, -140, 130, 130)
        g.paint(g.lgrad(-130, 0, 130, 0, [(0, '#2A2F38'), (.45, '#4E5562'), (1, '#22262E')]))
        g.rrect(-60, -170, 120, 80, 14); g.fill('#16181D')
        if fire > 0:
            with g.clip_rect(-60, -170, 120, 80, 14):
                g.flame(0, -92, .45, t, a=fire)
            g.glow(0, -130, 120, OR, .35 * fire)
        for side in (-1, 1):
            g.rrect(side * 80 - 12, -20, 24, 30, 6); g.fill('#22262E')
        if coal:
            for k in range(5):
                g.blob(160 + (k % 3) * 34, -18 - (k // 3) * 28, 22, '#26262B')


def newspaper(g, x, y, s, t, rot=0.0):
    with sat(g, x, y, s, rot=rot):
        g.card(-210, -150, 420, 300, PAPER, 10)
        g.rrect(-180, -128, 360, 34, 6); g.fill(DARK)
        g.text(0, -101, 'DAILY NEWS', 28, PAPER)
        for j in range(4):
            g.rrect(-180, -80 + j * 30, 170, 12, 6); g.fill('#B9A982')
        # picture of dough crafts
        g.rrect(10, -82, 170, 130, 10); g.fill('#E8E0C8', keep=True); g.stroke('#B9A982', 3)
        dough_star(g, 60, -30, 26, DRED, rot=t * .5)
        dough_heart(g, 130, -10, 22, DBLU)
        g.rrect(-180, 70, 360, 12, 6); g.fill('#B9A982')
        g.rrect(-180, 100, 260, 12, 6); g.fill('#B9A982')


def child(g, x, y, h, col, a=1.0, bob=0.0):
    """Small faceless child silhouette seen from behind/side at a table, feet at (x, y)."""
    silhouette(g, x, y + bob, h, col=col, rim=GOLD, a=a, arm=.5)


def table(g, y0=1000):
    g.rrect(90, y0, 800, 34, 10); g.fill('#B07A4A')
    g.rrect(90, y0 + 30, 800, 16, 6); g.fill('#7A5232')
    for xx in (130, 830):
        g.rrect(xx, y0 + 40, 24, 130, 6); g.fill('#6B4A2E')


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: putty rolls a clean stripe across sooty wallpaper, bursting into colour
    x0, y0, w, h = 60, 560, 860, 400
    roll = 560 + 40 * math.sin(I.t * 1.5)
    wallpaper(g, x0, y0, w, h, soot=1.0, clean=[(x0, 680, roll, 840)])
    g.glow(roll - 160, 760, 200, '#FFFFFF', .12)
    dough_ball(g, roll, 760, 82, PUTTY, grime=.9, rot=I.t * 1.5)
    with sat(g, 250, 625, 1):
        g.pill(0, 0, 220, 52, PAPER, 'CLEAN!', DARK, 26)
    # bright side: colourful dough shapes and an open can
    can(g, 170, 1160, .8, open_=1.0, dough=DRED)
    snake(g, 330, 1110, 1.1, GREEN, I.t)
    dough_star(g, 560, 1060, 58, DYEL, rot=I.t * .4)
    dough_heart(g, 400, 1020, 34, DBLU)
    dough_ball(g, 680, 1110, 46, DRED)
    for k in range(6):
        an = k * 1.05 + I.t
        g.sparkle(roll + 120 * math.cos(an), 770 + 90 * math.sin(an), 12, '#FFFFFF', .7)
    gizmo(g, 830, 1100, 140, I.t, 'wow', look=(-1, -.4))


def s1(g, u, I):          # 1930s: coal heat leaves soot on wallpaper
    sp = ease(prog(u, .3, 2.6))
    wallpaper(g, 40, 560, 900, 600, soot=sp, r=30)
    g.rrect(40, 1120, 900, 40, 10); g.fill('#4A321F')
    stove(g, 330, 1130, 1.0, I.t)
    g.smoke(330, 640, I.t, s=1.3, col='#2A2A30', a=.9 * (.3 + .7 * sp), n=7, seed=4)
    with sat(g, 700, 640, out_back(I.at('1930s', .45))):
        g.pill(0, 0, 210, 62, OR, '1930s', DARK, 34)
    with sat(g, 700, 740, out_back(I.at('coal', .45))):
        g.pill(0, 0, 230, 56, '#E8EEF3', 'COAL HEAT', DARK, 28)
    with sat(g, 700, 1040, out_back(I.at('grime', .45))):
        g.pill(0, 0, 200, 56, '#8E9AA6', 'SOOT', DARK, 30)


def s2(g, u, I):          # a Cincinnati soap company: roll the putty, soot comes off
    x0, y0, w, h = 60, 560, 860, 470
    pr = ease(prog(u, .4, dur(I) - .2))
    rx = lerp(150, 760, pr)
    wallpaper(g, x0, y0, w, h, soot=1.0, clean=[(x0, 720, rx, 880)])
    dough_ball(g, rx, 800, 72, PUTTY, grime=pr, rot=pr * 9)
    # faceless hand pushing the ball
    with sat(g, rx - 60, 830, 1):
        g.rrect(-260, -20, 220, 60, 28); g.fill(SIL, keep=True); g.stroke(CY, 3, .5)
        g.ellipse(-40, 0, 46, 40); g.fill(shade(SIL, .12), keep=True); g.stroke(CY, 3, .5)
    with sat(g, 260, 1100, out_back(I.at('cincinnati', .45))):
        g.pill(0, 0, 260, 56, OR, 'CINCINNATI', DARK, 28)
    with sat(g, 640, 1100, out_back(I.at('soap', .45))):
        g.pill(0, 0, 290, 56, CY, 'SOAP COMPANY', DARK, 26)
    with sat(g, 640, 640, out_back(I.at('soot', .45))):
        g.pill(0, 0, 240, 56, PAPER, 'SOOT OFF', DARK, 28)


def flour_bag(g, x, y, s):
    with sat(g, x, y, s):
        g.shadow(0, 120, 100, 14, .4)
        g.ctx.move_to(-90, -110); g.ctx.line_to(90, -110); g.ctx.line_to(100, 120); g.ctx.line_to(-100, 120); g.ctx.close_path()
        g.paint(g.lgrad(-100, 0, 100, 0, [(0, '#D8CBB0'), (.5, '#F3EBDA'), (1, '#CDBF9F')]))
        for k in range(5):
            g.poly([(-90 + k * 36, -110), (-72 + k * 36, -140), (-54 + k * 36, -110)]); g.fill('#E8DEC8')
        g.circle(0, 10, 52); g.fill('#FFFFFF', .9)
        for k in range(3):
            g.ellipse(-14 + k * 14, 10 - abs(k - 1) * 10, 7, 20); g.fill(GOLD)


def salt_shaker(g, x, y, s):
    with sat(g, x, y, s):
        g.shadow(0, 110, 70, 12, .4)
        g.rrect(-55, -60, 110, 170, 30); g.fill('#E8F4FF', .55, keep=True); g.stroke('#FFFFFF', 4, .9)
        g.rrect(-50, 10, 100, 96, 26); g.fill('#FFFFFF', .9)
        g.rrect(-60, -110, 120, 56, 22); g.fill('#B9C4CF')
        for k in range(3):
            g.circle(-24 + k * 24, -95, 6); g.fill('#5A6E84')


def s3(g, u, I):          # flour, water and salt
    pf = out_back(I.at('flour', .5))
    pw = out_back(I.at('water', .5))
    ps = out_back(I.at('salt', .5))
    pm = ease(clamp((I.since('salt') - .45) / .6))
    pts = ((200, 760), (490, 740), (780, 760))
    # mixing bowl and recipe card are there from the first frame
    pc = out_back(prog(u, 0, .45))
    with sat(g, 490, 1040, pc):
        g.shadow(0, 70, 230, 20, .4)
        g.ctx.move_to(-220, -40); g.ctx.curve_to(-200, 90, 200, 90, 220, -40); g.ctx.close_path()
        g.paint(g.lgrad(-220, 0, 220, 0, [(0, '#5A6E84'), (.45, '#B9C4CF'), (1, '#4A5E74')]))
        g.ellipse(0, -40, 220, 34); g.fill('#2A3B52', keep=True); g.stroke('#D7DEE6', 5)
    with sat(g, 490, 620, pc):
        g.pill(0, 0, 300, 56, OR, 'THE RECIPE', DARK, 28)
    flour_bag(g, lerp(pts[0][0], 490, pm), lerp(pts[0][1], 940, pm), pf * lerp(1, .2, pm))
    with sat(g, lerp(pts[1][0], 490, pm), lerp(pts[1][1], 940, pm), pw * lerp(1, .2, pm)):
        g.glow(0, 0, 110, '#5CC8FF', .3)
        g.droplet(0, 0, 70, '#5CC8FF')
    salt_shaker(g, lerp(pts[2][0], 490, pm), lerp(pts[2][1], 940, pm), ps * lerp(1, .2, pm))
    for (px, py), lab, p, col in zip(pts, ('FLOUR', 'WATER', 'SALT'), (pf, pw, ps), (PAPER, '#5CC8FF', '#E8EEF3')):
        with sat(g, px, 920, p * (1 - pm)):
            g.pill(0, 0, 190, 56, col, lab, DARK, 28)
    if pm > 0:
        dough_ball(g, 490, 930, 110 * out_back(pm), PUTTY, rot=I.t)
        for k in range(6):
            an = k * math.tau / 6 + I.t
            g.sparkle(490 + 170 * math.cos(an), 960 + 120 * math.sin(an), 12, GOLD, .8 * pm)


def s4(g, u, I):          # after WWII, homes switched to oil and gas
    pc = ease(I.at('switched', .4))
    with sat(g, 270, 840, 1.0):
        g.card(-180, -230, 360, 460, '#1A2C40', 34, border='#5A6E84')
        stove(g, 0, 160, .65, I.t, fire=1 - pc * .5)
        g.text(0, 205, 'COAL', 34, '#B9C4CF')
    if pc > 0:
        g.cross(270, 800, 2.4 * pc, RED)
    pg = out_back(I.at('oil', .5))
    with sat(g, 710, 840, pg):
        g.card(-180, -230, 360, 460, '#1A2C40', 34, border=CY)
        g.rrect(-110, -40, 220, 140, 20)
        g.paint(g.lgrad(0, -40, 0, 100, [(0, '#E8EEF3'), (1, '#8E9AA6')]))
        for k in range(5):
            fx = -80 + k * 40
            f = 1 + .15 * math.sin(I.t * 12 + k)
            g.ctx.move_to(fx - 12, -40); g.ctx.curve_to(fx - 12, -70 * f, fx, -90 * f, fx, -96 * f)
            g.ctx.curve_to(fx, -90 * f, fx + 12, -70 * f, fx + 12, -40); g.ctx.close_path()
            g.fill('#4DB8FF', .9)
        g.glow(0, -60, 140, '#4DB8FF', .3)
        g.text(0, 205, 'OIL & GAS', 34, CY)
    with sat(g, 490, 600, out_back(I.at('world', .45))):
        g.pill(0, 0, 300, 58, OR, 'AFTER WWII', DARK, 30)
    if pg > .7:
        g.check(800, 650, 1.3, GREEN)


def s5(g, u, I):          # washable vinyl wallpaper, sales sank
    pv = ease(prog(u, 0, .7))
    wallpaper(g, 60, 570, 500, 420, soot=0, r=24)
    # shiny vinyl sheen + a wipe
    with g.clip_rect(60, 570, 500, 420, 24):
        sx = lerp(-200, 700, (I.t * .5) % 1)
        g.poly([(sx, 570), (sx + 70, 570), (sx - 60, 990), (sx - 130, 990)]); g.fill('#FFFFFF', .18)
    with sat(g, 310, 950, out_back(I.at('washable', .45))):
        g.pill(0, 0, 330, 56, CY, 'WASHABLE VINYL', DARK, 26)
    # sales chart
    ps = ease(I.at('sales', 1.0))
    g.rrect(600, 600, 320, 420, 24); g.fill('#16243A', keep=True); g.stroke('#3A5878', 4)
    hs = [300, 280, 250, 200]
    for k, hh in enumerate(hs):
        hn = lerp(hh, hh * (.75 - .18 * k), ps)
        g.rrect(630 + k * 72, 990 - hn, 50, hn, 8); g.fill(mix(GREEN, RED, ps * k / 3), .9)
    if ps > .3:
        g.arrow(640, 690, 890, 930, RED, 10, 32, a=ps)
    with sat(g, 760, 1090, out_back(I.at('sank', .45))):
        g.pill(0, 0, 250, 60, RED, 'SALES SANK', '#FFFFFF', 28)
    gizmo(g, 190, 1110, 100, I.t, 'think' if ps > .5 else 'idle', look=(1, -.3), a=pv)


def s6(g, u, I):          # a nursery teacher read about crafting with the putty
    silhouette(g, 220, 1160, 470, arm=.9)
    pn = out_back(prog(u, .1, .7))
    newspaper(g, 630, 830, pn * 1.0, I.t, rot=-.05)
    with sat(g, 260, 620, out_back(I.at('nursery', .45))):
        g.pill(0, 0, 340, 58, GOLD, 'NURSERY TEACHER', DARK, 26)
    with sat(g, 630, 1100, out_back(I.at('crafting', .45))):
        g.pill(0, 0, 300, 56, OR, 'CRAFT IDEA!', DARK, 28)
        g.arrow(0, -40, 0, -90, OR, 6, 22)
    with sat(g, 760, 640, out_back(I.at('putty', .45))):
        g.pill(0, 0, 170, 54, PAPER, 'KAY ZUFALL', DARK, 22)


def s7(g, u, I):          # her class loved squishing it into shapes
    table(g, 1000)
    pk = ease(prog(u, 0, .6))
    for k, (cx, col) in enumerate(((210, '#2A4466'), (490, '#3A2E5A'), (770, '#244A4A'))):
        child(g, cx, 1010, 300, col, a=pk, bob=4 * math.sin(I.t * 5 + k))
    pl = ease(I.at('loved', .6))
    shapes = [lambda: snake(g, 240, 960, .9, GREEN, I.t),
              lambda: dough_star(g, 380, 950, 40, DYEL, rot=I.t * .5),
              lambda: dough_heart(g, 600, 960, 30, DRED),
              lambda: dough_ball(g, 700, 965, 30, DBLU)]
    for k, f in enumerate(shapes):
        if pl > k * .2:
            f()
    if pl > 0:
        for k in range(7):
            an = k * math.tau / 7 + I.t
            g.sparkle(490 + 330 * math.cos(an), 820 + 150 * math.sin(an), 14, GOLD, .8 * pl)
    with sat(g, 490, 600, out_back(I.at('shapes', .45))):
        g.pill(0, 0, 300, 60, OR, 'SQUISH!', DARK, 32, glow=OR)


def factory(g, x, y, s, t):
    with sat(g, x, y, s):
        g.shadow(0, 0, 220, 18, .4)
        g.poly([(-200, 0), (-200, -180), (-120, -240), (-120, -180), (-40, -240), (-40, -180), (40, -240), (40, -180), (200, -180), (200, 0)])
        g.paint(g.lgrad(0, -240, 0, 0, [(0, '#4A5E74'), (1, '#2A3B52')]))
        g.rrect(110, -330, 50, 160, 6); g.fill('#3A4D62')
        for k in range(4):
            g.rrect(-170 + k * 90, -130, 60, 50, 8); g.fill(GOLD, .8)
        g.rrect(-40, -70, 80, 70, 8); g.fill('#1A2C40')


def s8(g, u, I):          # her brother-in-law ran the company
    silhouette(g, 190, 1150, 420, arm=.2)
    silhouette(g, 470, 1150, 460, col='#24364E', rim=OR, suit=True)
    pf = out_back(I.at('company', .6))
    with sat(g, 760, 1000, pf * .85):
        factory(g, 0, 0, 1, I.t)
        g.smoke(135, -330, I.t, s=.5, col='#B9C4CF', a=.4, n=5, seed=2)
    pl = ease(I.at('brother', .6))
    if pl > 0:
        g.ctx.move_to(190, 560); g.ctx.curve_to(260, 500, 400, 500, 470, 540)
        g.stroke(GOLD, 6, pl, dash=[14, 10])
        if pl > .5:
            dough_heart(g, 330, 510, 22, DRED)
    with sat(g, 470, 1100, out_back(I.at('brother', .45))):
        g.pill(0, 0, 320, 56, GOLD, 'BROTHER-IN-LAW', DARK, 26)
    with sat(g, 760, 640, out_back(I.at('ran', .45))):
        g.pill(0, 0, 230, 56, CY, 'THE BOSS', DARK, 28)


def s9(g, u, I):          # 1956: in stores as a children's toy
    store_shelf(g)
    cols = ((DYEL, DRED), (DRED, DBLU), (DBLU, DYEL), (DYEL, DRED))
    for k in range(4):
        q = out_back(clamp(prog(u, .2 + k * .2, .6 + k * .2)))
        can(g, 160 + k * 220, 836, .8 * q, col=cols[k][0], lid=cols[k][1])
    with sat(g, 300, 960, out_back(I.at('1956', .45))):
        g.pill(0, 0, 200, 66, OR, '1956', DARK, 36)
    pt = out_back(I.at('toy', .5))
    with sat(g, 640, 980, pt):
        g.pill(0, 0, 250, 66, GREEN, 'TOY!', DARK, 36, glow=GREEN)
    if pt > .5:
        for k in range(6):
            an = k * math.tau / 6 + I.t
            g.sparkle(490 + 400 * math.cos(an), 720 + 150 * math.sin(an), 13, GOLD, .8)


def name_card(g, x, y, w, h, text, col, size, a=1.0, border=None):
    with sat(g, x, y, 1, alpha=a):
        g.card(-w / 2, -h / 2, w, h, col, 28, border=border)
        lines = text.split('\n')
        for i, ln in enumerate(lines):
            g.text(0, size * .35 + (i - (len(lines) - 1) / 2) * size * 1.15, ln, size, DARK)


def s10(g, u, I):         # she and her husband named it Play-Doh
    silhouette(g, 150, 1160, 330, arm=.3)
    silhouette(g, 290, 1160, 360, col='#24364E', rim=OR)
    pr = out_back(prog(u, 0, .5))
    with sat(g, 620, 700, pr):
        name_card(g, 0, 0, 500, 180, 'RAINBOW MODELING\nCOMPOUND', '#B9C4CF', 34)
    px = ease(prog(u, .5, .9))
    if px > 0:
        g.cross(620, 700, 2.0 * px, RED)
    pp = out_back(I.at('play', .55))
    with sat(g, 620, 980, pp * 1.0):
        g.glow(0, 0, 260, DYEL, .35)
        name_card(g, 0, 0, 420, 150, 'PLAY-DOH', DYEL, 64, border=DRED)
    if pp > .6:
        for k in range(6):
            an = k * math.tau / 6 + I.t
            g.sparkle(620 + 260 * math.cos(an), 980 + 110 * math.sin(an), 13, '#FFFFFF', .8)


def s11(g, u, I):         # first only white, then red, yellow and blue
    xs = (160, 383, 606, 829)
    words = (None, 'red', 'yellow', 'blue')
    cols = ('#F3EBDA', DRED, DYEL, DBLU)
    for k in range(4):
        p = out_back(prog(u, 0, .5)) if k == 0 else out_back(I.at(words[k], .5))
        if p <= 0:
            continue
        with sat(g, xs[k], 860, p):
            can(g, 0, 140, .62, col=cols[k] if k else '#E8EEF3', lid=cols[k], open_=1.0, dough=cols[k])
            dough_ball(g, 0, -60, 62, cols[k], rot=I.t + k)
    with sat(g, 160, 1100, out_back(I.at('white', .45))):
        g.pill(0, 0, 170, 54, '#F3EBDA', 'WHITE', DARK, 26)
    pc = out_back(I.at('red', .45))
    with sat(g, 606, 1100, pc):
        g.pill(0, 0, 330, 54, GOLD, '+ 3 COLORS', DARK, 26)


def s12(g, u, I):         # billions of cans sold
    pb = ease(prog(u, .1, dur(I) - .2))
    cols = (DYEL, DRED, DBLU, GREEN)
    n = int(lerp(0, 40, pb))
    for i in range(n):
        r, c = divmod(i, 10)
        x = 120 + c * 82
        y = 1130 - r * 120
        can(g, x, y, .38, col=cols[(r + c) % 4], lid=cols[(r + c + 1) % 4])
    with sat(g, 490, 620, out_back(I.at('billions', .45))):
        g.pill(0, 0, 400, 66, OR, 'BILLIONS OF CANS', DARK, 30, glow=OR)


def s13(g, u, I):         # 2018: its smell became a trademark
    po = ease(prog(u, 0, .8))
    can(g, 360, 1120, 1.05, open_=po, dough=DYEL)
    # scent wisps
    for k in range(3):
        ph = (I.t * .5 + k / 3) % 1
        bx = 330 + k * 40
        g.ctx.move_to(bx, 820)
        for j in range(1, 12):
            yy = 820 - j * 22
            g.ctx.line_to(bx + 26 * math.sin(j * .7 + I.t * 2 + k), yy)
        g.stroke(mix(PAPER, DYEL, .4), 8, .7 * po * (1 - ph * .5))
    g.sparkle(300, 640, 16, '#FFFFFF', .7 * po)
    g.sparkle(440, 610, 12, '#FFFFFF', .6 * po)
    pt = out_back(I.at('trademark', .5))
    with sat(g, 720, 800, pt):
        g.circle(0, 0, 110); g.fill('#16243A', keep=True); g.stroke(GOLD, 8)
        g.text(-6, 34, 'TM', 84, GOLD)
    with sat(g, 720, 620, out_back(I.at('2018', .45))):
        g.pill(0, 0, 190, 64, OR, '2018', DARK, 34)
    with sat(g, 720, 1000, out_back(I.at('smell', .45))):
        g.pill(0, 0, 250, 56, PAPER, 'THE SCENT', DARK, 28)


def s14(g, u, I):         # what did you make first?
    table(g, 1040)
    snake(g, 170, 1010, 1.0, GREEN, I.t)
    dough_star(g, 420, 990, 50, DYEL, rot=I.t * .4)
    dough_heart(g, 560, 1000, 32, DRED)
    dough_ball(g, 330, 1000, 30, DBLU)
    can(g, 760, 1040, .6, open_=1.0, dough=DRED)
    g.qmark(470, 780, 220, OR, a=.7 + .3 * math.sin(I.t * 4))
    for k in range(5):
        an = k * math.tau / 5 + I.t * .6
        g.sparkle(470 + 230 * math.cos(an), 720 + 120 * math.sin(an), 13, GOLD, .7)
    gizmo(g, 820, 780, 120, I.t, 'think', look=(-.8, .4))


SHOTS = {0: s0, 1: s1, 2: s2, 3: s3, 4: s4, 5: s5, 6: s6, 7: s7, 8: s8, 9: s9, 10: s10, 11: s11, 12: s12, 13: s13, 14: s14}
