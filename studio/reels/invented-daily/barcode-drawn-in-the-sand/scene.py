"""Invented Daily #4: The barcode was first drawn in sand. Visual zone y 520-1180, centre x 490."""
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
LASER = '#FF3B3B'
GREEN = '#5CFF9D'
GOLD = '#FFC93C'
SAND = '#E8C98E'
SAND_D = '#B8935A'
SEA = '#1D6C86'
SIL = '#1E3046'
DARK = '#0B1320'
PAPER = '#F4F1E8'


def sat(g, x=0, y=0, s=1.0, **kw):
    """g.at with the scale kept off zero (a zero scale makes cairo's matrix singular)."""
    return g.at(x, y, s if abs(s) > .002 else .002, **kw)


def gizmo(g, x, y, size, t, pose='idle', look=(0, 0), a=1.0):
    mascots.draw(g, 'gizmo', x, y, size, t, pose, look, alpha=a)


def modules(n=67, seed=7):
    """A UPC-like run of module widths: alternating bar/space widths 1-4 inside guard patterns."""
    R = random.Random(seed)
    out = [1, 1, 1]                      # left guard: bar space bar
    for _ in range(24):
        out.append(R.choice((1, 1, 2, 2, 3, 4)))
    out += [1, 1, 1, 1, 1]               # centre guard
    for _ in range(24):
        out.append(R.choice((1, 1, 2, 2, 3, 4)))
    out += [1, 1, 1]
    return out


MODS = modules()


def barcode(g, x, y, w, h, col=DARK, bg=PAPER, reveal=1.0, guard=True, digits=None, a=1.0, glow_x=None):
    """Draw a UPC-style barcode with its top-left at (x, y)."""
    tot = sum(MODS)
    u = w / tot
    g.rrect(x - 26, y - 22, w + 52, h + (70 if digits else 44), 14); g.fill(bg, a)
    xx = x
    for i, m in enumerate(MODS):
        if i % 2 == 0:
            guard_bar = i < 3 or 27 <= i <= 31 or i >= len(MODS) - 3
            hh = h + (16 if guard and guard_bar else 0)
            if (xx - x) / w <= reveal:
                g.rrect(xx, y, m * u, hh, 0); g.fill(col, a)
        xx += m * u
    if digits:
        g.text(x + w / 2, y + h + 50, digits, 34, col, which='body', a=a)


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


def sitter(g, x, y, s, col='#1E3046', rim=CY, arm=0.0):
    """Faceless figure sitting on the sand, facing right, hips at (x, y)."""
    with sat(g, x, y, s):
        cx = g.ctx
        g.shadow(40, 10, 150, 16, .3)
        cx.new_path(); cx.move_to(0, 0); cx.line_to(150, -10); cx.line_to(160, 70); g.stroke(shade(col, -.2), 44)
        cx.new_path(); cx.move_to(-20, -10); cx.curve_to(-40, -120, -20, -200, 10, -230); g.stroke(col, 96)
        cx.new_path(); cx.move_to(-20, -10); cx.curve_to(-40, -120, -20, -200, 10, -230); g.stroke(rim, 3, .4)
        g.circle(30, -300, 56); g.fill(col, keep=True); g.stroke(rim, 4, .55)
        with g.at(30, -190, 1, rot=-.9 + arm):
            g.rrect(-20, 0, 40, 190, 20); g.fill(shade(col, .1))
            g.circle(0, 196, 20); g.fill(shade(col, .2))


def sand(g, x, y, w, h):
    g.rrect(x, y, w, h, 30)
    g.paint(g.lgrad(0, y, 0, y + h, [(0, shade(SAND, .1)), (1, SAND_D)]))
    R = random.Random(3)
    for _ in range(140):
        g.circle(R.uniform(x + 10, x + w - 10), R.uniform(y + 10, y + h - 10), R.uniform(1, 3))
    g.fill('#FFFFFF', .2)


def groove(g, x0, y0, x1, y1, w):
    """A finger groove in the sand: a dark trough with a lit lip."""
    g.ctx.move_to(x0, y0); g.ctx.line_to(x1, y1); g.stroke(shade(SAND_D, -.35), w)
    g.ctx.move_to(x0, y0); g.ctx.line_to(x1, y1); g.stroke(shade(SAND_D, -.55), w * .55)
    g.ctx.move_to(x0 + w * .5, y0); g.ctx.line_to(x1 + w * .5, y1); g.stroke('#FFF1CC', 3, .5)


def bullseye(g, x, y, r, rot=0.0, col=DARK, bg=PAPER, a=1.0):
    g.circle(x, y, r + 18); g.fill(bg, a)
    R = random.Random(11)
    rr = r
    k = 0
    while rr > 10:
        w = R.choice((6, 10, 16))
        if k % 2 == 0:
            g.ctx.new_path(); g.ctx.arc(x, y, rr - w / 2, 0, math.tau); g.stroke(col, w, a)
        rr -= w + R.choice((5, 8, 12)); k += 1
    g.circle(x, y, 10); g.fill(col, a)


def laser_line(g, x0, x1, y, a=1.0):
    g.glow((x0 + x1) / 2, y, (x1 - x0) * .55, LASER, .18 * a)
    g.ctx.move_to(x0, y); g.ctx.line_to(x1, y); g.stroke(LASER, 10, .35 * a)
    g.ctx.move_to(x0, y); g.ctx.line_to(x1, y); g.stroke('#FFD0D0', 3, a)


def scanner_gun(g, x, y, s, t, beam=0.0):
    with sat(g, x, y, s):
        g.shadow(0, 260, 90, 14, .3)
        with g.at(0, 0, 1, rot=.35):
            g.rrect(-30, 40, 60, 200, 26); g.fill('#3A4652')
        g.rrect(-110, -60, 220, 120, 40)
        g.paint(g.lgrad(0, -60, 0, 60, [(0, '#6B7885'), (1, '#2E3A46')]))
        g.rrect(-120, -40, 30, 80, 10); g.fill(LASER, .5 + .5 * beam)
        g.glow(-125, 0, 60, LASER, .6 * beam)
        g.rrect(-10, 60, 30, 40, 8); g.fill(OR)


def gum_pack(g, x, y, s, rot=0.0):
    with sat(g, x, y, s, rot=rot):
        g.shadow(0, 70, 150, 14, .3)
        g.rrect(-150, -60, 300, 120, 18)
        g.paint(g.lgrad(0, -60, 0, 60, [(0, '#FFE37A'), (1, '#F2B705')]))
        g.rrect(-150, -16, 300, 32, 0); g.fill(GREEN, .7)
        g.text(-70, 14, 'GUM', 38, DARK)
        g.rrect(20, -46, 110, 92, 8); g.fill(PAPER)
        for k, m in enumerate(MODS[:30]):
            pass
        xx = 30
        for i, m in enumerate(MODS[:35]):
            if i % 2 == 0:
                g.rrect(xx, -38, m * 1.6, 72, 0); g.fill(DARK)
            xx += m * 1.6
            if xx > 120:
                break


def checkout(g, t, belt=0.0):
    g.rrect(120, 980, 760, 60, 14); g.fill('#3A4652')
    g.rrect(120, 1040, 760, 130, 14); g.fill('#22354B')
    for k in range(12):
        xx = 140 + ((k * 64 + belt * 60) % 740)
        g.ctx.move_to(xx, 988); g.ctx.line_to(xx, 1032)
    g.stroke('#5D6A77', 3, .6)
    g.rrect(600, 940, 200, 44, 10); g.fill('#141E2A', keep=True); g.stroke(STEEL_D, 3)
    g.rrect(620, 950, 160, 24, 6); g.fill(LASER, .25)


def shelves(g, t):
    for row, yy in enumerate((680, 820)):
        g.rrect(130, yy, 740, 16, 6); g.fill('#3A4E66')
        R = random.Random(row + 4)
        x = 150
        while x < 840:
            w = R.uniform(40, 70); h = R.uniform(50, 100)
            col = R.choice((OR, CY, GREEN, '#B57BFF', GOLD, RED))
            g.rrect(x, yy - h, w, h, 8); g.fill(col, .7)
            g.rrect(x + 6, yy - h + 10, w - 12, 14, 4); g.fill('#FFFFFF', .4)
            x += w + R.uniform(10, 26)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: dots and dashes in the sand become glowing bars, laser sweeps
    with g.clip_rect(110, 540, 640, 640, 40):
        g.rrect(110, 540, 640, 640, 40); g.paint(g.lgrad(0, 540, 0, 760, [(0, '#FF9E5A'), (1, '#6B3A5E')]))
        g.sun(600, 700, 60, I.t, '#FFD27A')
        g.rrect(110, 740, 770, 90, 0); g.paint(g.lgrad(0, 740, 0, 830, [(0, SEA), (1, '#0E3A4C')]))
        for k in range(3):
            g.ctx.new_path()
            for i in range(30):
                xx = 110 + i * 28
                yy = 800 + k * 14 + 5 * math.sin(i * .8 + I.t * 2 + k)
                (g.ctx.move_to if i == 0 else g.ctx.line_to)(xx, yy)
            g.stroke('#FFFFFF', 3, .3)
        sand(g, 110, 820, 640, 360)
        pts = [(0, 'dot'), (1, 'dash'), (2, 'dot'), (3, 'dash'), (4, 'dash'), (5, 'dot'), (6, 'dot'), (7, 'dash')]
        for k, kind in pts:
            x = 180 + k * 70
            w = 14 if kind == 'dot' else 34
            if k < 3:
                if kind == 'dot':
                    g.circle(x, 900, 14); g.fill(shade(SAND_D, -.4))
                else:
                    g.ctx.move_to(x - 22, 900); g.ctx.line_to(x + 22, 900); g.stroke(shade(SAND_D, -.4), 24)
                g.arrow(x, 930, x, 1000, '#FFFFFF', 5, 18, a=.6)
            else:
                groove(g, x, 880, x, 1130, w)
                g.glow(x, 1010, 60, OR, .3)
        ly = 1010 + 90 * math.sin(I.t * 1.3)
        laser_line(g, 140, 730, ly)
    gizmo(g, 840, 1010, 190, I.t, 'wow', look=(-1, -.2))
    p = I.at('sand', .5)
    if p > 0:
        for k, (sx, sy) in enumerate(((180, 600), (520, 600), (180, 1130), (600, 1140))):
            g.sparkle(sx, sy, 18 * out_back(p), '#FFFFFF', p * (.6 + .4 * math.sin(I.t * 5 + k)))


def s1(g, u, I):          # 1948: a slow checkout line
    shelves(g, I.t)
    checkout(g, I.t, belt=u * .3)
    for k in range(4):
        silhouette(g, 260 + k * 120, 1160, 300 - k * 10, col='#2A4160')
    # a big clock ticking
    g.circle(760, 620, 66); g.fill(PAPER, keep=True); g.stroke(STEEL_D, 6)
    ang = I.t * 2
    g.ctx.move_to(760, 620); g.ctx.line_to(760 + math.cos(ang) * 50, 620 + math.sin(ang) * 50); g.stroke(DARK, 6)
    g.ctx.move_to(760, 620); g.ctx.line_to(760 + math.cos(ang / 12) * 32, 620 + math.sin(ang / 12) * 32); g.stroke(DARK, 8)
    py = I.at('1948', .45)
    with sat(g, 300, 600, out_back(py)):
        g.pill(0, 0, 200, 76, OR, '1948', DARK, 44, glow=OR)
    pf = I.at('faster', .45)
    if pf > 0:
        g.arrow(480, 940, 300, 940, GREEN, 10, 30, a=pf)
        g.text(390, 920, 'FASTER?', 34, GREEN, a=pf)


def s2(g, u, I):          # a student overhears; tells Joe Woodland
    g.rrect(140, 580, 300, 380, 20); g.fill('#1A2C40')
    g.rrect(160, 600, 260, 200, 12); g.fill('#24405C')
    g.text(290, 720, 'DEAN', 40, '#DDE6EE')
    silhouette(g, 260, 1160, 340, col='#2A4160')
    silhouette(g, 560, 1160, 420, col='#2E4A6E')
    pt = I.at('told', .5)
    silhouette(g, 780, 1160, 420, col='#33557E', a=clamp(.25 + pt), arm=.2)
    pb = I.at('overheard', .5)
    if pb > 0:
        with sat(g, 400, 780, out_back(pb)):
            g.card(-90, -60, 180, 110, '#EEF3F8', 30)
            g.poly([(-30, 46), (0, 46), (-40, 90)]); g.fill('#EEF3F8')
            for k in range(3):
                g.rrect(-60, -30 + k * 28, 120 - k * 30, 12, 6); g.fill('#8E9AA6')
    with sat(g, 560, 1120, out_back(I.at('bernard', .45))):
        g.pill(0, 0, 280, 56, CY, 'BERNARD SILVER', DARK, 26)
    with sat(g, 760, 640, out_back(I.at('joe', .45))):
        g.pill(0, 0, 260, 56, OR, 'JOE WOODLAND', DARK, 26)


def beach(g, t, sun_y=650):
    g.rrect(110, 540, 770, 640, 40); g.paint(g.lgrad(0, 540, 0, 800, [(0, '#5EC8F2'), (1, '#BDE9FA')]))
    g.sun(720, sun_y, 50, t, '#FFE07A')
    g.cloud(300, 640, .7, '#FFFFFF', .8)
    g.rrect(110, 790, 770, 110, 0); g.paint(g.lgrad(0, 790, 0, 900, [(0, '#1F8FB0'), (1, '#2BB5C9')]))
    for k in range(2):
        g.ctx.new_path()
        for i in range(30):
            xx = 110 + i * 28
            yy = 860 + k * 20 + 6 * math.sin(i * .7 + t * 2 + k)
            (g.ctx.move_to if i == 0 else g.ctx.line_to)(xx, yy)
        g.stroke('#FFFFFF', 4, .5)
    sand(g, 110, 890, 770, 290)
    # palm
    g.ctx.new_path(); g.ctx.move_to(200, 1060); g.ctx.curve_to(180, 900, 210, 780, 250, 700); g.stroke('#7A5A2E', 22)
    for k in range(5):
        a_ = -math.pi * .9 + k * .45 + .05 * math.sin(t * 1.5 + k)
        g.ctx.new_path(); g.ctx.move_to(250, 700)
        g.ctx.curve_to(250 + math.cos(a_) * 60, 700 + math.sin(a_) * 60 - 30, 250 + math.cos(a_) * 120, 700 + math.sin(a_) * 120,
                       250 + math.cos(a_) * 150, 700 + math.sin(a_) * 150 + 40)
        g.stroke('#2F8F55', 18)


def s3(g, u, I):          # the story goes: Woodland on a Florida beach
    with g.clip_rect(110, 540, 770, 640, 40):
        beach(g, I.t)
        sitter(g, 430, 1100, .7, arm=.2 * math.sin(I.t * 2))
    pf = I.at('florida', .45)
    with sat(g, 660, 1120, out_back(pf)):
        g.pill(0, 0, 220, 60, GOLD, 'FLORIDA', DARK, 32)


MORSE = ['dot', 'dash', 'dot', 'dot', 'dash', 'dash', 'dot', 'dash', 'dot']


def s4(g, u, I):          # dots and dashes drawn in the sand
    sand(g, 130, 580, 740, 580)
    p = ease(prog(I.t, I.word('morse') - .2, I.word('sand') + .2))
    n = len(MORSE)
    for k, kind in enumerate(MORSE):
        q = clamp(p * n - k)
        if q <= 0:
            continue
        x = 200 + k * 75
        if kind == 'dot':
            g.circle(x, 870, 16 * q); g.fill(shade(SAND_D, -.3))
        else:
            g.ctx.move_to(x - 28, 870); g.ctx.line_to(x - 28 + 56 * q, 870); g.stroke(shade(SAND_D, -.3), 26)
    k = min(n - 1, int(p * n))
    fx = 200 + k * 75 + 20
    with g.at(fx + 10, 860, 1, rot=-.45):
        g.rrect(-22, -200, 44, 210, 22); g.fill('#2A4160', keep=True); g.stroke(CY, 3, .5)
        g.rrect(-70, -330, 130, 150, 50); g.fill('#24395A', keep=True); g.stroke(CY, 3, .5)
        g.rrect(-62, -250, 40, 110, 20); g.fill('#2A4160', keep=True); g.stroke(CY, 3, .4)
    pm = I.at('morse', .45)
    with sat(g, 490, 1080, out_back(pm)):
        g.pill(0, 0, 300, 60, OR, 'DOTS + DASHES', DARK, 30)


def s5(g, u, I):          # HIGHLIGHT: dragged down, dots become thin lines, dashes thick
    sand(g, 130, 560, 740, 620)
    t0 = I.word('dragged') - .1
    d = ease(prog(I.t, t0, t0 + 1.8))
    for k, kind in enumerate(MORSE):
        x = 200 + k * 75
        w = 16 if kind == 'dot' else 40
        y1 = 660 + 420 * d
        if kind == 'dot' and d < .05:
            g.circle(x, 660, 16); g.fill(shade(SAND_D, -.3))
        else:
            groove(g, x, 660, x, y1, w)
        if d > .95:
            g.glow(x, 870, 80, OR if kind == 'dash' else CY, .3 + .2 * math.sin(I.t * 4 + k))
    pt = I.at('thin', .45)
    with sat(g, 270, 1130, out_back(pt)):
        g.pill(0, 0, 220, 56, CY, 'DOT = THIN', DARK, 26)
    pk = I.at('thick', .45)
    with sat(g, 710, 1130, out_back(pk)):
        g.pill(0, 0, 240, 56, OR, 'DASH = THICK', DARK, 26)


def s6(g, u, I):          # 1952 patent: a round bullseye version
    with g.at(490, 850, 1, rot=-.04):
        g.card(-250, -300, 500, 580, '#F5EEDC', 18, border='#C9B48A')
        g.text(0, -230, 'UNITED STATES PATENT', 28, '#5A4A2A')
        for k in range(3):
            g.rrect(-190, -190 + k * 30, 380 - k * 60, 10, 5); g.fill('#B9A982', .7)
        pb = out_back(I.at('round', .7))
        bullseye(g, 0, 90, 170 * max(.01, pb), rot=I.t * .3, col='#2A2210', bg='#F5EEDC')
    py = I.at('1952', .4)
    if py > 0:
        with sat(g, 700, 1090, lerp(1.6, 1, out_back(py)), rot=-.2):
            g.rrect(-130, -55, 260, 110, 20); g.fill(DARK, .5, keep=True); g.stroke(OR, 8)
            g.text(0, 24, '1952', 70, OR)


def s7(g, u, I):          # readable from any angle
    bullseye(g, 490, 850, 230)
    for k in range(3):
        a_ = I.t * .8 + k * math.tau / 3
        x0, y0 = 490 + math.cos(a_) * 330, 850 + math.sin(a_) * 330
        x1, y1 = 490 - math.cos(a_) * 330, 850 - math.sin(a_) * 330
        g.ctx.move_to(x0, y0); g.ctx.line_to(x1, y1); g.stroke(LASER, 8, .35)
        g.ctx.move_to(x0, y0); g.ctx.line_to(x1, y1); g.stroke('#FFD0D0', 3, .9)
    pa = I.at('angle', .45)
    with sat(g, 490, 1150, out_back(pa)):
        g.pill(0, 0, 260, 60, GREEN, 'ANY ANGLE', DARK, 32)


def s8(g, u, I):          # 1974: an Ohio checkout gets its first scanner
    checkout(g, I.t, belt=u * .4)
    pg = ease(prog(u, .2, 3.2))
    gum_pack(g, lerp(200, 520, pg), 920, .8, rot=-.05)
    beam = .5 + .5 * math.sin(I.t * 6)
    g.glow(700, 950, 120, LASER, .35 * beam)
    py = I.at('1974', .45)
    with sat(g, 300, 640, out_back(py)):
        g.pill(0, 0, 200, 76, OR, '1974', DARK, 44, glow=OR)
    po = I.at('ohio', .45)
    with sat(g, 640, 640, out_back(po)):
        g.pill(0, 0, 180, 60, CY, 'OHIO', DARK, 32)


def s8b(g, u, I):         # reportedly: a pack of gum, scanned with a beep
    g.glow(490, 860, 340, LASER, .12)
    gum_pack(g, 490, 860, lerp(1.3, 1.6, ease(prog(u, 0, 1.6))), rot=-.05)
    beam = I.at('gum', .3)
    ly = 860 + 70 * math.sin(I.t * 3)
    laser_line(g, 160, 820, ly, .5 + .5 * beam)
    if beam > 0:
        with sat(g, 490, 640, out_back(beam)):
            g.text(0, 0, 'BEEP!', 90, '#FFFFFF', outline=DARK, ow=10)
        for k in range(4):
            g.sparkle(230 + k * 180, 1080 + (k % 2) * 40, 18 * beam, '#FFFFFF', beam)


def s9(g, u, I):          # so how does it work? Gizmo with a scanner gun
    barcode(g, 480, 760, 320, 200, digits='0 12345 67890 5')
    scanner_gun(g, 330, 880, .9, I.t, beam=.6 + .4 * math.sin(I.t * 4))
    laser_line(g, 460, 820, 860 + 70 * math.sin(I.t * 2), .8)
    gizmo(g, 210, 690, 150, I.t, 'think', look=(1, .4))


def s10(g, u, I):         # a laser sweeps across the stripes
    barcode(g, 190, 690, 600, 330)
    sweep = (I.t - I.word('laser')) * .9
    lx = 170 + ((sweep % 1) if sweep > 0 else 0) * 640
    g.ctx.move_to(lx, 650); g.ctx.line_to(lx, 1060); g.stroke(LASER, 14, .35)
    g.ctx.move_to(lx, 650); g.ctx.line_to(lx, 1060); g.stroke('#FFD0D0', 4, .95)
    g.glow(lx, 850, 120, LASER, .3)
    pl = I.at('laser', .45)
    with sat(g, 490, 1150, out_back(pl)):
        g.pill(0, 0, 220, 60, LASER, 'LASER', '#FFFFFF', 32)


def s11(g, u, I):         # white spaces reflect, black bars absorb
    g.rrect(170, 980, 640, 120, 12); g.fill(PAPER)
    cells = [(170, 90, 'w'), (260, 70, 'b'), (330, 110, 'w'), (440, 50, 'b'), (490, 90, 'w'), (580, 110, 'b'), (690, 120, 'w')]
    for x, w, c in cells:
        if c == 'b':
            g.rrect(x, 980, w, 120, 0); g.fill(DARK)
    ph = I.at('white', .6)
    pb = I.at('black', .6)
    for k, (x, w, c) in enumerate(cells):
        cxk = x + w / 2
        if c == 'w':
            g.arrow(cxk - 40, 620, cxk - 6, 970, LASER, 8, 24, a=.9)
            if ph > 0:
                g.arrow(cxk + 6, 970, cxk + 40, lerp(970, 640, ph), '#FFE0E0', 8, 24, a=ph)
                g.glow(cxk, 975, 60, '#FFFFFF', .4 * ph)
        else:
            g.arrow(cxk - 30, 620, cxk - 4, 970, LASER, 8, 24, a=.9 * (1 - .5 * pb))
            if pb > 0:
                g.cross(cxk, 920, .6 * out_back(pb), '#8E9AA6')
    with sat(g, 330, 1150, out_back(ph)):
        g.pill(0, 0, 230, 56, '#FFFFFF', 'BOUNCES', DARK, 28)
    with sat(g, 660, 1150, out_back(pb)):
        g.pill(0, 0, 230, 56, '#5D6A77', 'SOAKED UP', '#FFFFFF', 28)


def s12(g, u, I):         # a sensor turns the pattern into digits
    barcode(g, 190, 600, 600, 200, guard=False)
    pp = ease(prog(I.t, I.word('sensor') - .2, I.word('pattern') + .4))
    tot = sum(MODS); uu = 600 / tot
    g.ctx.new_path()
    xx = 190
    yb, yt = 980, 890
    g.ctx.move_to(190, yb)
    for i, m in enumerate(MODS):
        if (xx - 190) / 600 > pp:
            break
        level = yt if i % 2 == 1 else yb
        g.ctx.line_to(xx, level); g.ctx.line_to(xx + m * uu, level)
        xx += m * uu
    g.stroke(GREEN, 5)
    pd = I.at('digits', .8)
    digs = '0 12345 67890 5'
    for k, ch in enumerate(digs):
        q = clamp(pd * len(digs) - k)
        if q > 0 and ch != ' ':
            with sat(g, 230 + k * 37, 1100, out_back(q)):
                g.text(0, 0, ch, 60, OR, outline=DARK, ow=6)


def s13(g, u, I):         # a product number, not the price
    barcode(g, 240, 640, 500, 220, digits='0 12345 67890 5')
    pn = I.at('product', .45)
    with sat(g, 490, 1000, out_back(pn)):
        g.pill(0, 0, 340, 64, CY, 'PRODUCT NUMBER', DARK, 30)
    pp = I.at('price', .45)
    if pp > 0:
        with sat(g, 490, 1120, out_back(pp)):
            g.pill(0, 0, 220, 64, '#5D6A77', 'PRICE $', '#FFFFFF', 30)
            g.cross(0, 0, 1.1, RED)


def s14(g, u, I):         # the store's computer looks up the price
    g.rrect(170, 600, 640, 440, 30); g.fill('#141E2A', keep=True); g.stroke(STEEL_D, 6)
    g.rrect(200, 630, 580, 380, 16); g.fill('#0A1622')
    rows = ['MILK', 'BREAD', 'GUM', 'APPLES', 'SOAP']
    hl = ease(prog(I.t, I.word('looks') - .2, I.word('price') + .1))
    for k, name in enumerate(rows):
        yy = 680 + k * 68
        if k == 2:
            g.rrect(210, yy - 40, 560, 58, 10); g.fill(OR, .25 + .5 * hl)
        g.text(240, yy, name, 36, '#DDE6EE', which='body', align='l')
        g.text(560, yy, '0 1234...', 30, '#6B7885', which='body', align='l')
        g.text(740, yy, '$', 36, GREEN if k == 2 and hl > .5 else '#6B7885', align='c')
    g.rrect(420, 1040, 140, 40, 8); g.fill('#3A4652')
    g.rrect(340, 1080, 300, 30, 10); g.fill('#2E3A46')
    pc = I.at('computer', .45)
    if pc > 0:
        g.sparkle(780, 620, 22 * pc, CY, pc)


def card_icon(g, x, y, kind, t, p):
    with sat(g, x, y, lerp(.5, 1, p), alpha=clamp(p * 2)):
        g.card(-105, -130, 210, 250, '#1A2C40', 34, border='#3A5878')
        if kind == 'banana':
            g.ctx.new_path(); g.ctx.arc(0, -40, 80, math.pi * .2, math.pi * .85)
            g.stroke(GOLD, 34)
            with g.at(-30, 50, .5):
                barcode(g, -40, -20, 80, 40, guard=False)
        elif kind == 'sock':
            g.ctx.new_path(); g.ctx.move_to(-20, -90); g.ctx.line_to(-20, 20); g.ctx.curve_to(-20, 70, 60, 80, 70, 40)
            g.ctx.line_to(70, 10); g.ctx.line_to(30, 10); g.ctx.line_to(30, -90); g.ctx.close_path()
            g.fill(RED, keep=True); g.stroke('#FFFFFF', 3, .4)
            g.rrect(-20, -90, 50, 20, 6); g.fill('#FFFFFF', .7)
        else:
            g.qmark(0, 0, 150, OR, a=.7 + .3 * math.sin(t * 4))


def s15(g, u, I):         # what would you put a barcode on?
    for k, (x, kind) in enumerate(((215, 'banana'), (490, 'sock'), (765, 'what'))):
        card_icon(g, x, 760, kind, I.t, out_back(prog(u, .1 + k * .2, .55 + k * .2)))
    gizmo(g, 490, 1040, 210, I.t, 'think', look=(0, -.6))


SHOTS = {0: s0, 1: s1, 2: s2, 3: s3, 4: s4, 5: s5, 6: s6, 7: s7, 8: s8, 9: s8b, 10: s9, 11: s10, 12: s11, 13: s12,
         14: s13, 15: s14, 16: s15}
