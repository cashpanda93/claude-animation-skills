"""Strange But True #5: the Mary Celeste, 1872. Visual zone y 520-1180, centre x 490.
People are small stylised silhouettes; the open questions are shown as theories, never as fact."""
import math
import random

import mascots
from core.gfx import ease, out_back, prog, lerp, clamp, shade

CX = 490
GREEN = '#39FF88'
HULL = ['#5A3A2A', '#3A2418']
SAIL = '#E8E0D0'
SEA = ['#2A3A7A', '#0E1440']
SKIN = '#E9C8A8'


# ------------------------------------------------------------------ helpers
def sea(g, y, t, h=None, a=1.0):
    h = h or (1180 - y)
    g.rrect(40, y, 900, h, 30); g.paint(g.vgrad(y, y + h, [(0, SEA[0]), (1, SEA[1])]))
    for k in range(7):
        yy = y + 20 + k * (h - 30) / 7
        g.ctx.move_to(60, yy)
        for j in range(12):
            g.ctx.line_to(60 + j * 78, yy + 8 * math.sin(t * 1.5 + j * .8 + k))
        g.stroke('#6A7AC8', 3, a=.25 * a)


def ship(g, x, y, s, t, sails=.6, torn=True, rock=True, a=1.0, boat=False):
    """Two-masted brigantine, (x, y) = waterline centre."""
    ang = .04 * math.sin(t * 1.1) if rock else 0
    with g.at(x, y + 6 * math.sin(t * 1.3), s, rot=ang, alpha=a):
        for mx, mh in ((-90, 330), (80, 380)):
            g.rrect(mx - 6, -mh, 12, mh, 4); g.fill('#3A2418')
            for k in range(3):
                yy = -mh + 40 + k * 100
                w = 120 - k * 10
                g.ctx.move_to(mx - w, yy); g.ctx.line_to(mx + w, yy); g.stroke('#3A2418', 6)
                if k < 2 or sails > .8:
                    drop = 80 * sails
                    pts = [(mx - w + 6, yy + 4), (mx + w - 6, yy + 4), (mx + w - 14, yy + 4 + drop), (mx - w + 14, yy + 4 + drop)]
                    if torn and k == 0:
                        pts[2] = (mx + w * .3, yy + 4 + drop * .6)
                    g.ctx.move_to(*pts[0]); g.ctx.line_to(*pts[1]); g.ctx.line_to(*pts[2])
                    g.ctx.curve_to(pts[2][0] - w * .3, pts[2][1] + 14, pts[3][0] + w * .3, pts[3][1] + 14, *pts[3]); g.ctx.close_path()
                    g.paint(g.vgrad(yy, yy + drop + 14, [(0, SAIL), (1, shade(SAIL, -.18))]))
        g.ctx.move_to(-90, -330); g.ctx.line_to(-260, -20); g.ctx.move_to(80, -380); g.ctx.line_to(260, -30)
        g.stroke('#6A5A4A', 3)
        g.smooth([(-280, -40), (280, -50), (250, 30), (-240, 34)], close=True)
        g.paint(g.vgrad(-50, 34, [(0, HULL[0]), (1, HULL[1])]))
        g.rrect(-260, -52, 530, 14, 6); g.fill('#7A5A3A')
        if boat:
            g.ellipse(-150, -66, 50, 14); g.fill('#9A7A5A')


def figure(g, x, y, h, col, kind='crew', a=1.0, t=0.0):
    """Small rounded silhouette: crew, captain (hat), woman (dress), child."""
    s = h / 200
    with g.at(x, y, s, alpha=a):
        g.shadow(0, 0, 40, 8, .25)
        if kind == 'woman':
            g.poly([(-22, -130), (22, -130), (48, 0), (-48, 0)]); g.fill(col)
        else:
            g.rrect(-15, -70, 12, 70, 6); g.fill(shade(col, -.3)); g.rrect(3, -70, 12, 70, 6); g.fill(shade(col, -.3))
            g.rrect(-28, -140, 56, 80, 22); g.fill(col)
        g.circle(0, -162, 24); g.fill(SKIN)
        if kind == 'captain':
            g.rrect(-30, -196, 60, 16, 6); g.fill('#1A1028'); g.rrect(-18, -216, 36, 24, 6); g.fill('#1A1028')
        elif kind == 'woman':
            g.ctx.arc(0, -168, 26, math.pi, 2 * math.pi); g.ctx.close_path(); g.fill('#5A3A2A')
        else:
            g.ctx.arc(0, -170, 25, math.pi * 1.05, math.pi * 1.95); g.ctx.close_path(); g.fill('#3B2A20')


def barrel(g, x, y, s, col='#9A6A3A'):
    with g.at(x, y, s):
        g.rrect(-40, -55, 80, 110, 30); g.paint(g.lgrad(-40, 0, 40, 0, [(0, shade(col, -.2)), (.4, shade(col, .15)), (1, shade(col, -.3))]))
        for yy in (-35, 35):
            g.ctx.move_to(-40, yy); g.ctx.line_to(40, yy); g.stroke('#3A2A1A', 6)


def lifeboat(g, x, y, s, t, a=1.0, people=0):
    with g.at(x, y + 4 * math.sin(t * 2), s, alpha=a):
        for k in range(people):
            figure(g, -50 + k * 34, -10, 70, ['#4A6A9A', '#8A4A5A', '#5A8A6A', '#9A8A4A'][k % 4])
        g.smooth([(-90, -20), (90, -20), (70, 20), (-70, 20)], close=True); g.fill('#9A7A5A')
        g.ctx.move_to(60, -10); g.ctx.line_to(130, 30 + 10 * math.sin(t * 2)); g.stroke('#C8A87A', 6)


# ------------------------------------------------------------------ shots
def s0(g, u, I):     # poster: moonlit sea, an empty ship drifting, Hoot
    g.moon(780, 590, 44)
    g.glow(780, 590, 260, '#B9A5E8', .15)
    sea(g, 980, I.t)
    ship(g, 400, 1040, 1.35, I.t)
    p = I.at('aboard', .8, line=0)
    g.glow(180, 960, 90, '#FFD27A', .5 * (1 - p) + .1)
    for k in range(4):
        ph = (I.t * .2 + k / 4) % 1
        g.glow(80 + ph * 900, 900 + k * 30, 160, '#B9A5E8', .12 * math.sin(ph * math.pi))
    mascots.draw(g, 'hoot', 830, 820, 170, I.t, 'wow' if p > .5 and I.line == 0 else 'idle', look=(-1, .4))


def s1(g, u, I):     # the nameplate: MARY CELESTE
    sea(g, 1000, I.t)
    with g.at(CX, 820, 1, rot=.02 * math.sin(I.t)):
        g.smooth([(-380, -150), (380, -150), (340, 170), (-340, 170)], close=True)
        g.paint(g.vgrad(-150, 170, [(0, HULL[0]), (1, HULL[1])]))
        for k in range(4):
            g.ctx.move_to(-370, -90 + k * 70); g.ctx.line_to(370, -90 + k * 70); g.stroke('#2A180E', 4)
        p = I.at('mary', .6)
        g.rrect(-300, -60, 600, 130, 20); g.fill('#1A0E06', .7)
        g.text(0, 30, 'MARY CELESTE', 74, '#F2D27A', a=p, outline='#3A2418', ow=6)


def s2(g, u, I):     # map: found east of the Azores
    g.card(100, 560, 780, 600, '#1A2458', 40, border='#4A5AB0')
    g.smooth([(110, 580), (190, 700), (170, 900), (230, 1140), (110, 1140)], close=True); g.fill('#3A2A4A')
    g.text(150, 640, 'N. America', 26, '#B9A5E8', which='body', align='l')
    g.smooth([(880, 600), (790, 720), (810, 900), (760, 1140), (880, 1140)], close=True); g.fill('#3A2A4A')
    g.text(860, 1000, 'Europe', 26, '#B9A5E8', which='body', align='r')
    for k, (x, y) in enumerate(((560, 820), (585, 840), (610, 830), (530, 800))):
        g.circle(x, y, 9); g.fill('#7AB86A')
    g.text(570, 790, 'Azores', 30, '#FFFFFF', which='body')
    p = I.at('found', 1.0)
    g.ctx.move_to(800, 760); g.ctx.line_to(lerp(800, 700, p), lerp(760, 860, p)); g.stroke(GREEN, 6, dash=[14, 12])
    with g.at(700, 880, out_back(I.at('east', .5))):
        g.circle(0, 0, 26); g.fill('#FF3B5C'); g.circle(0, 0, 50); g.stroke('#FF3B5C', 4, a=.5 + .5 * math.sin(I.t * 4))
    with g.at(CX, 1080, out_back(I.at('passing', .5))):
        g.pill(0, 0, 360, 70, '#2A1352', 'FOUND ADRIFT', GREEN, 36)


def s3(g, u, I):     # empty decks: wheel, coiled rope, a sweeping lantern light
    g.rrect(40, 900, 900, 280, 20); g.paint(g.vgrad(900, 1180, [(0, '#7A5A3A'), (1, '#4A3020')]))
    for k in range(9):
        g.ctx.move_to(40, 920 + k * 30); g.ctx.line_to(940, 920 + k * 30); g.stroke('#3A2418', 3)
    with g.at(700, 870, 1, rot=I.t * .2):
        g.circle(0, 0, 90); g.stroke('#5A3A2A', 16)
        for k in range(8):
            a = k * math.tau / 8
            g.ctx.move_to(0, 0); g.ctx.line_to(math.cos(a) * 120, math.sin(a) * 120); g.stroke('#5A3A2A', 12)
    g.rrect(690, 870, 20, 220, 6); g.fill('#3A2418')
    for k in range(4):
        g.ellipse(270, 1060 - k * 16, 80 - k * 8, 22); g.stroke('#C8A87A', 10)
    p = I.at('empty', 1.0)
    sx = lerp(120, 860, (I.t * .25) % 1)
    g.glow(sx, 1000, 200, '#FFF2C0', .25 * p)
    with g.at(CX, 640, out_back(I.at('sails', .5))):
        for k in range(3):
            g.poly([(-260 + k * 180, -60), (-120 + k * 180, -60), (-130 + k * 180, 40), (-250 + k * 180, 40)]); g.fill(SAIL, .85)
        g.text(0, 100, 'partly set', 34, '#FFFFFF', which='body')


def s4(g, u, I):     # ten people aboard
    p = ease(prog(u, .1, 1.4))
    for k in range(10):
        f = clamp(p * 10 - k)
        figure(g, 150 + (k % 5) * 170, 880 + (k // 5) * 260, 200, ['#4A6A9A', '#8A4A5A', '#5A8A6A', '#9A8A4A', '#6A5A9A'][k % 5], a=f)
    with g.at(CX, 1130, out_back(I.at('ten', .5))):
        g.pill(0, 0, 220, 72, GREEN, '10', '#14062A', 46)


def s5(g, u, I):     # captain, wife, little daughter, seven crew
    with g.at(0, 0, 1, alpha=I.at('captain', .4)):
        figure(g, 220, 1000, 300, '#2A3A6A', 'captain')
    with g.at(0, 0, 1, alpha=I.at('wife', .4)):
        figure(g, 380, 1000, 270, '#8A4A6A', 'woman')
    with g.at(0, 0, 1, alpha=I.at('daughter', .4)):
        figure(g, 500, 1000, 150, '#C88AA8', 'child')
    q = I.at('seven', .8)
    for k in range(7):
        figure(g, 620 + (k % 4) * 80, 900 + (k // 4) * 170, 140, '#4A6A5A', a=clamp(q * 7 - k))
    with g.at(300, 1110, out_back(I.at('little', .4))):
        g.pill(0, 0, 300, 64, '#2A1352', 'A FAMILY', GREEN, 32)
    with g.at(740, 1110, out_back(q)):
        g.pill(0, 0, 260, 64, '#2A1352', '7 CREW', GREEN, 32)


def s6(g, u, I):     # belongings and six months of food and water
    g.card(100, 580, 780, 560, '#2A1E1A', 30, border='#5A3A2A')
    with g.at(280, 1000, out_back(I.at('things', .5))):
        g.rrect(-120, -110, 240, 160, 16); g.fill('#7A4A2A')
        g.rrect(-130, -130, 260, 50, 16); g.fill('#5A3418')
        g.rrect(-20, -90, 40, 30, 6); g.fill('#E8C27A')
    q = I.at('food', .8)
    for k in range(4):
        with g.at(0, 0, 1, alpha=clamp(q * 4 - k)):
            barrel(g, 520 + (k % 2) * 110, 1010 - (k // 2) * 120, 1.0, '#4A6A9A' if k % 2 else '#9A6A3A')
    with g.at(CX, 720, out_back(I.at('six', .5))):
        g.pill(0, 0, 380, 90, GREEN, '6 MONTHS', '#14062A', 48)


def s7(g, u, I):     # 1,701 barrels of alcohol
    p = ease(prog(u, .1, 2.6))
    for r in range(4):
        for c in range(7):
            k = r * 7 + c
            if k / 28 <= p:
                barrel(g, 160 + c * 110 + (r % 2) * 50, 1130 - r * 110, .9)
    with g.at(CX, 640):
        g.rrect(-260, -70, 520, 130, 65); g.fill('#1E0B3F', .9)
        g.counter(0, 34, 0, 1701, p, '{:,.0f}', 100, GREEN)


def s8(g, u, I):     # the lifeboat gone, and the papers
    sea(g, 1060, I.t)
    ship(g, 470, 1080, .9, I.t, boat=False)
    p = I.at('gone', .6)
    with g.at(340, 1010, 1, alpha=.4 + .6 * p):
        g.ellipse(0, 0, 70, 20); g.stroke(GREEN, 5, dash=[12, 10])
    with g.at(340, 930, out_back(p)):
        g.pill(0, 0, 270, 64, '#FF3B5C', 'LIFEBOAT GONE', '#FFFFFF', 30)
    q = I.at('papers', .6)
    with g.at(760, 640, out_back(q), rot=.08):
        g.rrect(-90, -110, 180, 220, 10); g.fill('#EDE6D6')
        for k in range(5):
            g.ctx.move_to(-60, -70 + k * 34); g.ctx.line_to(60, -70 + k * 34); g.stroke('#8A8A8A', 6)
        g.cross(0, 0, 2.2, '#FF3B5C')


def s9(g, u, I):     # the last log entry: November 25
    with g.at(CX, 860, 1, rot=-.04):
        g.card(-330, -230, 660, 460, '#2E3A36', 20, border='#7A5A3A')
        g.rrect(-330, -230, 660, 460, 20); g.stroke('#9A7A5A', 20)
        p = prog(I.t, I.word('november'), I.word('november') + 1.4)
        txt = 'Nov 25'
        n = int(len(txt) * p)
        g.text(0, 40, txt[:n], 120, '#F3ECFF', which='body')
        g.text(0, -130, 'LOG', 44, '#B9C8C0', a=I.at('last', .5))
    with g.at(CX, 1150, out_back(I.at('dated', .5))):
        g.pill(0, 0, 300, 64, '#2A1352', 'LAST ENTRY', GREEN, 32)


def s10(g, u, I):    # never seen again: fog over an empty sea
    g.moon(760, 620, 40)
    sea(g, 900, I.t)
    p = prog(u, .2, 2.4)
    ship(g, lerp(560, 720, p), 960, .35, I.t, a=1 - .8 * p)
    for k in range(6):
        ph = (I.t * .15 + k / 6) % 1
        g.glow(ph * 1000, 880 + (k % 3) * 60, 220, '#B9A5E8', .18)


def s11(g, u, I):    # theories: pirates, sea monsters
    sea(g, 1020, I.t)
    p = I.at('pirates', .6)
    with g.at(270, 820, out_back(p)):
        g.rrect(-8, -150, 16, 330, 6); g.fill('#5A3A2A')
        g.ctx.move_to(8, -150)
        for k in range(7):
            g.ctx.line_to(8 + k * 30, -150 + 10 * math.sin(I.t * 4 + k))
        for k in range(7):
            g.ctx.line_to(8 + (6 - k) * 30, -10 + 10 * math.sin(I.t * 4 + 6 - k))
        g.ctx.close_path(); g.fill('#14101C')
        g.ctx.move_to(60, -120); g.ctx.line_to(160, -40); g.ctx.move_to(160, -120); g.ctx.line_to(60, -40); g.stroke('#F3ECFF', 10)
        g.text(100, 220, 'pirates?', 40, '#FFFFFF', which='body')
    q = I.at('monsters', .8)
    for k in range(3):
        x = 600 + k * 110
        hgt = (180 - k * 30) * q
        g.ctx.move_to(x - 30, 1030)
        g.ctx.curve_to(x - 40, 1030 - hgt * .6, x + 40 * math.sin(I.t * 2 + k), 1030 - hgt, x + 20, 1030 - hgt * 1.05)
        g.stroke('#5A8A6A', 34 - k * 6)
    with g.at(700, 1140, out_back(q)):
        g.text(0, 0, 'sea monsters?', 40, '#FFFFFF', which='body')


def s12(g, u, I):    # alcohol fumes theory
    g.card(100, 600, 780, 520, '#2A1E1A', 30, border='#5A3A2A')
    for k in range(3):
        barrel(g, 260 + k * 130, 1020, 1.1)
    p = I.at('fumes', 1.0)
    for k in range(6):
        ph = (I.t * .4 + k / 6) % 1
        g.glow(260 + (k % 3) * 130 + 30 * math.sin(ph * 6), 940 - ph * 260, 60 + ph * 50, '#9BE15D', .35 * p * math.sin(ph * math.pi))
    q = I.at('lifeboat', .6)
    lifeboat(g, 720, 1000, 1.1, I.t, a=q, people=3)
    with g.at(CX, 680, out_back(I.at('idea', .5))):
        g.pill(0, 0, 300, 70, '#2A1352', 'THEORY 1', GREEN, 36)


def s13(g, u, I):    # water in the hold, a pump taken apart
    with g.clip_rect(100, 600, 780, 540, 40):
        g.smooth([(100, 600), (880, 600), (820, 1140), (160, 1140)], close=True)
        g.paint(g.vgrad(600, 1140, [(0, HULL[0]), (1, HULL[1])]))
        p = I.at('water', 1.0)
        lvl = lerp(1140, 1000, p)
        g.rrect(100, lvl + 6 * math.sin(I.t * 2), 780, 200, 0); g.fill('#3A6AB0', .75)
    q = I.at('pump', .6)
    with g.at(620, 820, out_back(q)):
        g.rrect(-30, -120, 60, 200, 12); g.fill('#9A9AB0')
        g.rrect(60, -60, 90, 30, 10); g.fill('#9A9AB0')
        g.circle(110, 40, 26); g.fill('#9A9AB0')
        g.rrect(-120, 20, 60, 24, 8); g.fill('#9A9AB0')
    with g.at(CX, 660, out_back(I.at('another', .5))):
        g.pill(0, 0, 300, 70, '#2A1352', 'THEORY 2', GREEN, 36)


def s14(g, u, I):    # the captain may have ordered everyone into the lifeboat
    sea(g, 920, I.t)
    ship(g, 300, 960, .6, I.t)
    p = ease(prog(I.t, I.word('ordered'), I.word('off') + 1.0))
    lifeboat(g, lerp(470, 720, p), 1060, 1.0, I.t, people=4)
    q = I.at('sinking', .6)
    with g.at(300, 640, out_back(q)):
        g.rrect(-150, -60, 300, 110, 30); g.fill('#F3ECFF')
        g.poly([(-20, 46), (20, 46), (-10, 90)]); g.fill('#F3ECFF')
        g.text(0, 18, 'Sinking?', 44, '#2A1352')
    with g.at(720, 1150, out_back(I.at('may', .5))):
        g.pill(0, 0, 320, 60, '#2A1352', 'ONE SCENARIO', GREEN, 30)


def s15(g, u, I):    # question: back to the poster
    s0(g, u + 4, I)
    with g.at(CX, 700, out_back(prog(u, .3, .8))):
        g.qmark(0, 0, 200, GREEN, a=.85)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15])}
