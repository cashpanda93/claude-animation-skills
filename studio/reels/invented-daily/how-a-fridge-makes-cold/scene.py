"""Invented Daily #5: Your fridge doesn't make cold. Visual zone y 520-1180, centre x 490."""
import math
import random

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, shade, mix

CX = 490
OR = '#FF8A1F'
CY = '#3DE8FF'
ICE = '#9EEBFF'
COLD = '#4FA8FF'
HOT = '#FF5A2A'
STEEL = '#C9D3DD'
STEEL_D = '#5D6A77'
RED = '#FF4D5A'
GREEN = '#5CFF9D'
GOLD = '#FFC93C'
WOOD = '#8A5A32'
SIL = '#1E3046'
DARK = '#0B1320'


def sat(g, x=0, y=0, s=1.0, **kw):
    """g.at with the scale kept off zero (a zero scale makes cairo's matrix singular)."""
    return g.at(x, y, s if abs(s) > .002 else .002, **kw)


def gizmo(g, x, y, size, t, pose='idle', look=(0, 0), a=1.0):
    mascots.draw(g, 'gizmo', x, y, size, t, pose, look, alpha=a)


def temp_col(v):
    """0 = icy blue, 1 = hot orange-red."""
    if v < .5:
        return mix(COLD, '#D8E6F2', v * 2)
    return mix('#FFC27A', HOT, (v - .5) * 2)


def heat_wave(g, x, y, ang, L, t, a=1.0, col=OR, w=7, ph=0.0):
    """A wavy heat arrow from (x, y) along ang."""
    ux, uy = math.cos(ang), math.sin(ang)
    g.ctx.new_path()
    n = 24
    for i in range(n + 1):
        d = L * i / n
        o = 10 * math.sin(d / 18 - t * 8 + ph)
        px, py = x + ux * d - uy * o, y + uy * d + ux * o
        (g.ctx.move_to if i == 0 else g.ctx.line_to)(px, py)
    g.stroke(col, w, a)
    ex, ey = x + ux * L, y + uy * L
    g.poly([(ex + ux * 18, ey + uy * 18), (ex - uy * 14, ey + ux * 14), (ex + uy * 14, ey - ux * 14)])
    g.fill(col, a)


def snowflake(g, x, y, r, col=ICE, a=1.0, rot=0.0):
    for k in range(6):
        ang = rot + k * math.pi / 3
        ex, ey = x + math.cos(ang) * r, y + math.sin(ang) * r
        g.ctx.move_to(x, y); g.ctx.line_to(ex, ey)
        for s_ in (-1, 1):
            mx, my = x + math.cos(ang) * r * .6, y + math.sin(ang) * r * .6
            g.ctx.move_to(mx, my); g.ctx.line_to(mx + math.cos(ang + s_ * .8) * r * .3, my + math.sin(ang + s_ * .8) * r * .3)
    g.stroke(col, max(3, r * .12), a)


def thermometer(g, x, y0, y1, level, a=1.0, col=RED):
    g.rrect(x - 24, y1, 48, y0 - y1, 24); g.fill('#EEF3F8', .95 * a)
    g.circle(x, y0, 42); g.fill('#EEF3F8', a)
    g.circle(x, y0, 31); g.fill(col, a)
    top = lerp(y0 - 20, y1 + 22, clamp(level))
    g.rrect(x - 12, top, 24, y0 - top, 12); g.fill(col, a)


# ------------------------------------------------------------------ fridge drawings
def fridge_front(g, x, y, s, t, door=0.0, glow=1.0):
    """Front view of a two-door fridge, bottom centre at (x, y), 600 px tall at s=1. door 0..1 opens the main door."""
    with sat(g, x, y, s):
        g.shadow(0, 0, 200, 20, .4)
        g.rrect(-170, -600, 340, 600, 30)
        g.paint(g.lgrad(-170, 0, 170, 0, [(0, '#9AA7B4'), (.35, '#EEF3F8'), (.7, '#D5DEE7'), (1, '#8E9AA6')]), keep=True)
        g.stroke(STEEL_D, 5)
        # interior (visible as the door opens)
        if door > 0:
            g.rrect(-150, -380, 300, 360, 14); g.fill('#DDF4FF')
            g.glow(0, -200, 260, ICE, .7 * glow)
            for k in range(3):
                g.rrect(-150, -300 + k * 90, 300, 8, 3); g.fill('#B8D8E8')
            g.rrect(-120, -360, 50, 60, 8); g.fill('#FFFFFF')
            g.circle(60, -232, 26); g.fill(RED)
            g.rrect(-20, -270, 40, 38, 6); g.fill(GOLD)
            g.rrect(-110, -120, 70, 90, 10); g.fill(GREEN, .8)
        g.ctx.move_to(-170, -400); g.ctx.line_to(170, -400); g.stroke(STEEL_D, 4)
        g.rrect(110, -560, 16, 120, 8); g.fill(STEEL_D)
        # main door swinging toward the viewer (drawn as a narrowing panel to the left)
        w = 340 * (1 - door * .82)
        g.ctx.new_path()
        g.ctx.move_to(-170, -395); g.ctx.line_to(-170 + w, -395 - 40 * door); g.ctx.line_to(-170 + w, 20 * door); g.ctx.line_to(-170, 0)
        g.ctx.close_path()
        g.paint(g.lgrad(-170, 0, -170 + w, 0, [(0, '#9AA7B4'), (.5, '#F2F6FA'), (1, '#B8C3CE')]), keep=True)
        g.stroke(STEEL_D, 4)
        if door < .5:
            g.rrect(-170 + w - 60, -360, 16, 140, 8); g.fill(STEEL_D)


LOOP = [((700, 1060), 1.0), ((770, 1000), 1.0), ((650, 940), .92), ((770, 880), .84), ((650, 820), .76), ((770, 760), .68),
        ((650, 700), .6), ((770, 640), .55), ((700, 590), .5), ((620, 590), .5), ((600, 600), .02), ((560, 625), 0.0),
        ((450, 660), .03), ((560, 700), .06), ((450, 740), .09), ((560, 780), .12), ((585, 820), .18), ((585, 1060), .24),
        ((640, 1090), .3), ((700, 1060), 1.0)]


def _seg():
    pts = [p for p, _ in LOOP]
    L = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:])]
    return pts, L, sum(L)


PTS, LENS, TOTAL = _seg()


def loop_at(f):
    d = (f % 1) * TOTAL
    for i, L in enumerate(LENS):
        if d <= L or i == len(LENS) - 1:
            k = d / L if L else 0
            (x0, y0), v0 = LOOP[i]
            (x1, y1), v1 = LOOP[i + 1]
            if i == len(LENS) - 1:
                v1 = v0
            return x0 + (x1 - x0) * k, y0 + (y1 - y0) * k, v0 + (v1 - v0) * k
        d -= L
    return PTS[0][0], PTS[0][1], 1.0


def cutaway(g, t, speed=.08, dots=46, hi=None, food_heat=0.0, out_heat=0.0, comp=0.0, valve=0.0, tube_a=1.0, dot_a=1.0):
    """Side cutaway: cabinet (x 160-600), evaporator inside, valve, condenser on the back, compressor at the bottom."""
    g.rrect(150, 570, 460, 600, 26); g.fill('#D5DEE7', .9)
    g.rrect(172, 592, 416, 556, 16); g.paint(g.lgrad(0, 592, 0, 1148, [(0, '#E7F7FF'), (1, '#BFE3F5')]))
    g.glow(380, 760, 240, ICE, .45)
    for k in range(3):
        g.rrect(180, 830 + k * 100, 380, 8, 3); g.fill('#9FC4D8')
    # food
    g.rrect(220, 755, 60, 74, 10); g.fill('#FFFFFF'); g.rrect(220, 755, 60, 18, 8); g.fill(CY)
    g.circle(330, 810, 22); g.fill(RED)
    g.rrect(220, 880, 110, 50, 12); g.fill(GOLD)
    g.circle(400, 1010, 30); g.fill(GREEN, .85)
    if food_heat > 0:
        for k, (fx, fy) in enumerate(((250, 750), (330, 785), (275, 875), (400, 975))):
            heat_wave(g, fx, fy, -.55, 150, t, food_heat * .9, OR, 6, k)
    # tubes
    g.ctx.new_path()
    for i, p in enumerate(PTS):
        (g.ctx.move_to if i == 0 else g.ctx.line_to)(*p)
    g.stroke('#2E3A46', 16, tube_a)
    g.ctx.new_path()
    for i, p in enumerate(PTS):
        (g.ctx.move_to if i == 0 else g.ctx.line_to)(*p)
    g.stroke('#6B7885', 8, tube_a)
    # valve
    g.poly([(620, 574), (636, 590), (620, 606), (604, 590)]); g.fill(GOLD if valve > 0 else STEEL)
    if valve > 0:
        g.glow(620, 590, 70, CY, .6 * valve)
    # moving refrigerant
    for k in range(dots):
        x, y, v = loop_at(k / dots + t * speed)
        g.circle(x, y, 9); g.fill(temp_col(v), dot_a)
    # compressor
    g.circle(700, 1090, 56)
    g.paint(g.rgrad(685, 1070, 80, [(0, '#5D6A77'), (1, '#1C2A3A')]), keep=True)
    g.stroke(STEEL_D, 4)
    if comp > 0:
        g.glow(700, 1090, 110, HOT, .55 * comp)
    if out_heat > 0:
        for k in range(4):
            heat_wave(g, 790, 660 + k * 100, -.25, 120, t, out_heat, OR, 7, k)
    if hi is not None:
        x, y, r = hi
        g.ctx.new_path(); g.ctx.arc(x, y, r + 6 * math.sin(t * 5), 0, math.tau); g.stroke(CY, 5, .8)


def icebox(g, x, y, s, t, door=1.0):
    with sat(g, x, y, s):
        g.shadow(0, 0, 220, 20, .4)
        g.rrect(-200, -560, 400, 540, 24)
        g.paint(g.lgrad(-200, 0, 200, 0, [(0, shade(WOOD, .2)), (.5, WOOD), (1, shade(WOOD, -.25))]), keep=True)
        g.stroke(shade(WOOD, -.4), 5)
        for k in range(4):
            g.rrect(-180, -520 + k * 130, 360, 4, 2); g.fill(shade(WOOD, -.3), .6)
        # open top compartment with the ice block
        g.rrect(-170, -520, 340, 200, 12); g.fill('#B8C3CE')
        g.rrect(-120, -470, 240, 140, 18)
        g.paint(g.lgrad(-120, -470, 120, -330, [(0, '#E8FBFF'), (.5, ICE), (1, '#6FC7E8')]), keep=True)
        g.stroke('#FFFFFF', 4, .7)
        g.glow(0, -400, 200, ICE, .4)
        for k in range(4):
            ph = (t * .5 + k / 4) % 1
            g.circle(-80 + k * 50, -320 + ph * 40, 6); g.fill(ICE, .7 * (1 - ph))
        # lower compartment with food
        g.rrect(-170, -280, 340, 240, 12); g.fill('#2A3E55')
        g.rrect(-130, -220, 70, 120, 10); g.fill('#FFFFFF')
        g.circle(40, -130, 40); g.fill(RED, .9)
        for yy in (-500, -260):
            g.rrect(170, yy, 30, 50, 6); g.fill(GOLD)
        # legs
        for side in (-1, 1):
            g.rrect(side * 160 - 14, -24, 28, 30, 6); g.fill(shade(WOOD, -.4))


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
        g.ellipse(0, -588, 86, 14); g.fill(shade(col, -.2), keep=True); g.stroke(rim, 3, .45)
        g.rrect(-52, -640, 104, 56, 16); g.fill(shade(col, -.2), keep=True); g.stroke(rim, 3, .45)


def ice_block(g, x, y, w, h, a=1.0):
    g.rrect(x - w / 2, y - h / 2, w, h, 10)
    g.paint(g.lgrad(x - w / 2, y - h / 2, x + w / 2, y + h / 2, [(0, '#E8FBFF'), (.5, ICE), (1, '#6FC7E8')]), keep=True)
    g.stroke('#FFFFFF', 3, .7 * a)
    g.ctx.move_to(x - w * .3, y - h * .3); g.ctx.line_to(x - w * .1, y - h * .35); g.stroke('#FFFFFF', 4, .7 * a)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: fridge glowing icy inside, heat pouring off the back, crossed-out snowflake
    g.glow(420, 860, 380, ICE, .18)
    for k in range(5):
        heat_wave(g, 600, 640 + k * 100, -.2 + .1 * k, 180, I.t, .85, OR, 8, k)
    g.glow(700, 850, 240, OR, .25)
    fridge_front(g, 400, 1170, 1.0, I.t, door=.75)
    with sat(g, 230, 640, 1):
        g.circle(0, 0, 70); g.fill(DARK, .6)
        snowflake(g, 0, 0, 50, ICE, 1, I.t * .3)
        g.cross(0, 0, 1.6, RED)
    gizmo(g, 810, 1060, 170, I.t, 'wow', look=(-1, -.3))
    p = I.at('cold', .5)
    if p > 0:
        for k, (sx, sy) in enumerate(((180, 900), (620, 560), (190, 1120))):
            g.sparkle(sx, sy, 18 * out_back(p), '#FFFFFF', p * (.6 + .4 * math.sin(I.t * 5 + k)))


def s1(g, u, I):          # it moves heat out of the box into the kitchen
    g.rrect(160, 620, 330, 460, 30); g.fill('#D5DEE7', .9)
    g.rrect(180, 640, 290, 420, 18); g.paint(g.lgrad(0, 640, 0, 1060, [(0, '#E7F7FF'), (1, '#BFE3F5')]))
    g.glow(325, 850, 200, ICE, .4)
    p = I.at('moves', 2.2)
    for k in range(6):
        ph = (p * 1.2 + k / 6) % 1 if p > 0 else k / 12
        x = lerp(300, 860, ph) if p > 0 else 260 + (k % 3) * 60
        y = 850 + (k - 3) * 40 + 30 * math.sin(ph * 6 + k)
        if p <= 0:
            y = 760 + (k // 3) * 120
        g.blob(x, y, 24, OR)
        g.glow(x, y, 50, OR, .4)
    g.arrow(500, 850, 820, 850, OR, 10, 34, a=.4 + .6 * clamp(p * 3))
    pk = I.at('kitchen', .45)
    with sat(g, 760, 1080, out_back(pk)):
        g.pill(0, 0, 230, 60, OR, 'KITCHEN', DARK, 32)
    with sat(g, 325, 1110, out_back(I.at('box', .45))):
        g.pill(0, 0, 170, 56, ICE, 'BOX', DARK, 30)


def s2(g, u, I):          # blocks of ice in an icebox
    icebox(g, 490, 1170, 1.0, I.t)
    pi = ease(prog(u, .5, 1.0))
    with sat(g, 780, 640, out_back(pi)):
        g.pill(0, 0, 200, 60, ICE, 'ICEBOX', DARK, 32)


def s3(g, u, I):          # cut from frozen lakes, delivered by an iceman
    g.rrect(120, 900, 760, 270, 30); g.paint(g.lgrad(0, 900, 0, 1170, [(0, '#DDF4FF'), (1, '#A8D8EE')]))
    for k in range(6):
        g.ctx.move_to(160 + k * 120, 920); g.ctx.line_to(140 + k * 125, 1160)
    for k in range(3):
        g.ctx.move_to(130, 960 + k * 70); g.ctx.line_to(870, 950 + k * 72)
    g.stroke('#6FA8C8', 4, .7)
    # trees on the far shore
    for k in range(7):
        tx = 160 + k * 115
        g.poly([(tx, 780), (tx - 34, 900), (tx + 34, 900)]); g.fill('#1F4A33')
    g.rrect(120, 890, 760, 18, 8); g.fill('#EEF6FB')
    pc = ease(prog(u, .1, 2.4))
    silhouette(g, lerp(380, 560, pc), 1150, 380, col='#24405E', arm=.25)
    ice_block(g, lerp(380, 560, pc) + 100, 1010, 110, 90)
    g.ctx.move_to(lerp(380, 560, pc) + 70, 950); g.ctx.line_to(lerp(380, 560, pc) + 100, 975); g.stroke(STEEL, 6)
    # the window card asking for ice
    pw = I.at('iceman', .5)
    with sat(g, 230, 640, out_back(pw)):
        g.rrect(-90, -70, 180, 140, 12); g.fill('#3A5878', keep=True); g.stroke('#C9D3DD', 5)
        g.rrect(-60, -44, 120, 88, 6); g.fill('#F5EEDC')
        g.text(0, 16, 'ICE', 46, DARK)
    with sat(g, 680, 650, out_back(I.at('frozen', .45))):
        g.pill(0, 0, 260, 60, ICE, 'FROZEN LAKE', DARK, 30)


def s4(g, u, I):          # evaporating liquids soak up heat
    g.ellipse(490, 1080, 260, 50); g.paint(g.rgrad(490, 1080, 260, [(0, '#7FD6F5'), (1, '#2B8CB0')]))
    pe = I.at('evaporating', 1.0)
    for k in range(10):
        ph = (I.t * .35 + k / 10) % 1
        x = 300 + k * 42 + 20 * math.sin(ph * 5 + k)
        y = 1060 - ph * 420 * (.3 + .7 * pe)
        r = lerp(10, 30, ph)
        g.glow(x, y, r * 3, '#FFFFFF', .7 * (1 - ph) * (.3 + .7 * pe))
        g.circle(x, y, r * .6); g.fill(ICE, (1 - ph) * .9)
    ph_ = ease(prog(u, .6, 1.4))
    for k in range(3):
        heat_wave(g, 230 + k * 260, 1170, -math.pi / 2 + (k - 1) * .25, 170, I.t, ph_ * .9, OR, 7, k)
    with sat(g, 490, 640, out_back(I.at('soak', .45))):
        g.pill(0, 0, 300, 62, OR, 'SOAKS UP HEAT', DARK, 30)


def s5(g, u, I):          # rubbing alcohol feels cold on your skin
    # forearm and hand (faceless silhouette tone)
    g.ctx.new_path(); g.ctx.move_to(90, 1100); g.ctx.curve_to(350, 1060, 560, 1030, 720, 1000)
    g.stroke('#2E4A6B', 150)
    g.ctx.new_path(); g.ctx.move_to(90, 1100); g.ctx.curve_to(350, 1060, 560, 1030, 720, 1000)
    g.stroke('#3A5878', 120)
    g.ellipse(770, 990, 95, 75); g.fill('#3A5878', keep=True); g.stroke(CY, 3, .4)
    for k in range(4):
        g.rrect(820, 935 + k * 32, 90, 26, 13); g.fill('#3A5878')
    # bottle
    with g.at(300, 760, 1, rot=.5 * ease(prog(u, 0, .8))):
        g.rrect(-55, -150, 110, 220, 22); g.paint(g.lgrad(-55, 0, 55, 0, [(0, '#BFE3F5'), (1, '#7FB8D6')]))
        g.rrect(-24, -200, 48, 56, 10); g.fill('#FFFFFF')
        g.rrect(-45, -70, 90, 70, 8); g.fill('#FFFFFF', .85)
        g.rrect(-30, -48, 60, 10, 4); g.fill(CY)
    pc = ease(prog(u, .5, 1.6))
    for k in range(6):
        x = 400 + k * 55
        y = 1045 - k * 7
        g.droplet(x, y - 50, 14, '#BFE3F5', 1 - pc * .7)
        ph = (I.t * .6 + k / 6) % 1
        g.glow(x, y - 70 - ph * 140, 34, '#FFFFFF', .5 * pc * (1 - ph))
    for k in range(4):
        snowflake(g, 420 + k * 75, 1040 - k * 9, 20 * pc, '#FFFFFF', pc, I.t + k)
    thermometer(g, 820, 800, 560, lerp(.7, .25, pc), col=COLD)


def s6(g, u, I):          # refrigerant pumped around a loop
    cutaway(g, I.t, speed=.1, hi=None)
    pr = I.at('refrigerant', .45)
    with sat(g, 380, 1120, out_back(pr)):
        g.pill(0, 0, 300, 60, CY, 'REFRIGERANT', DARK, 30)
    pl = I.at('loop', .6)
    if pl > 0:
        g.ctx.new_path(); g.ctx.arc(820, 620, 46, -2, -2 + 5.5 * pl); g.stroke(GREEN, 8)


def s7(g, u, I):          # the valve: squeezes through, gets very cold (zoom)
    z = ease(prog(u, 0, 1.0))
    with g.clip_rect(120, 540, 760, 640, 40):
        with g.at(lerp(0, -1290, z), lerp(0, -900, z), lerp(1, 2.9, z)):
            cutaway(g, I.t, speed=.06, valve=I.at('valve', .5), dots=60)
    pc = ease(prog(u, 1.2, 1.8))
    if pc > 0:
        for k in range(4):
            snowflake(g, 260 + k * 150, 1120, 30 * out_back(pc), '#FFFFFF', pc, I.t + k)
    with sat(g, 760, 640, out_back(I.at('valve', .45))):
        g.pill(0, 0, 200, 60, GOLD, 'VALVE', DARK, 32)


def s8(g, u, I):          # inside, it boils into a gas
    cutaway(g, I.t, speed=.08, hi=(505, 700, 110))
    pb = I.at('boils', .8)
    for k in range(10):
        ph = (I.t * .8 + k / 10) % 1
        x = 460 + (k % 5) * 25
        y = 780 - ph * 180
        g.ctx.new_path(); g.ctx.arc(x, y, 6 + ph * 8, 0, math.tau); g.stroke('#FFFFFF', 3, pb * (1 - ph))
    with sat(g, 300, 640, out_back(I.at('gas', .45))):
        g.pill(0, 0, 220, 60, COLD, 'BOILING', '#FFFFFF', 30)


def s9(g, u, I):          # pulling heat out of your food
    cutaway(g, I.t, speed=.08, food_heat=I.at('heat', .8))
    pf = I.at('food', .45)
    with sat(g, 300, 1120, out_back(pf)):
        g.pill(0, 0, 260, 60, OR, 'HEAT OUT', DARK, 32)


def s10(g, u, I):         # the compressor squeezes the gas, making it hot (zoom on a piston)
    g.rrect(250, 600, 480, 520, 40); g.fill('#1A2C40', keep=True); g.stroke('#3A5878', 5)
    sq = .5 + .5 * math.sin(I.t * 6)
    top = lerp(640, 820, sq * I.at('squeezes', .6))
    hot = I.at('hot', .6)
    g.rrect(330, 640, 320, 440, 20); g.fill('#0A1622')
    R = random.Random(4)
    n = 26
    for k in range(n):
        x = R.uniform(350, 630)
        y = lerp(top + 70, 1060, R.random())
        y += math.sin(I.t * 9 + k) * 6
        g.circle(x, y, 10); g.fill(temp_col(lerp(.3, 1, hot)))
    g.glow(490, 960, 200, HOT, .45 * hot)
    g.rrect(330, top, 320, 50, 10); g.paint(g.lgrad(330, 0, 650, 0, [(0, '#7E8B98'), (.5, '#EEF3F8'), (1, '#6B7885')]))
    g.rrect(470, 560, 40, top - 560, 8); g.fill(STEEL_D)
    thermometer(g, 800, 1060, 700, lerp(.3, .95, hot), col=HOT)
    with sat(g, 490, 1150, out_back(I.at('compressor', .45))):
        g.pill(0, 0, 300, 60, OR, 'COMPRESSOR', DARK, 30)


def s11(g, u, I):         # coils outside dump heat into the kitchen
    cutaway(g, I.t, speed=.08, out_heat=.4 + .6 * I.at('dump', .6), comp=.6, hi=(710, 820, 120))
    gizmo(g, 840, 1110, 120, I.t, 'wow', look=(-1, -.2))
    with sat(g, 360, 640, out_back(I.at('coils', .45))):
        g.pill(0, 0, 260, 60, OR, 'HOT COILS', DARK, 30)


def s12(g, u, I):         # back into a liquid; repeat
    rep = I.at('repeat', .5)
    cutaway(g, I.t, speed=.1 + .15 * rep, out_heat=.4, comp=.4)
    with sat(g, 380, 1120, out_back(I.at('liquid', .45))):
        g.pill(0, 0, 220, 60, CY, 'LIQUID', DARK, 32)
    if rep > 0:
        with sat(g, 820, 630, out_back(rep), rot=I.t * 2):
            g.ctx.new_path(); g.ctx.arc(0, 0, 50, 0, 5); g.stroke(GREEN, 10)
            g.poly([(50, -18), (72, 10), (30, 14)]); g.fill(GREEN)


def s13(g, u, I):         # leaving the door open warms the room
    g.rrect(120, 560, 760, 620, 40); g.fill('#152536')
    fridge_front(g, 380, 1160, .95, I.t, door=1.0)
    pw = I.at('warms', 1.2)
    for k in range(4):
        heat_wave(g, 560, 660 + k * 110, -.15, 120, I.t, .5 + .5 * pw, OR, 7, k)
    g.glow(700, 850, 260, OR, .15 + .3 * pw)
    thermometer(g, 790, 1080, 640, lerp(.45, .75, pw), col=RED)
    if pw > 0:
        g.arrow(850, 900, 850, 700, RED, 8, 26, a=pw)


def card(g, x, y, kind, t, p):
    with sat(g, x, y, lerp(.5, 1, p), alpha=clamp(p * 2)):
        g.card(-105, -130, 210, 250, '#1A2C40', 34, border='#3A5878')
        if kind == 'cold':
            snowflake(g, 0, -5, 70, ICE, 1, t * .3)
        elif kind == 'heat':
            g.flame(0, 60, .9, t)
        else:
            g.qmark(0, 0, 150, OR, a=.7 + .3 * math.sin(t * 4))


def s14(g, u, I):         # did you think your fridge made cold?
    for k, (x, kind) in enumerate(((215, 'cold'), (490, 'heat'), (765, 'what'))):
        card(g, x, 760, kind, I.t, out_back(prog(u, .1 + k * .2, .55 + k * .2)))
    gizmo(g, 490, 1040, 210, I.t, 'think', look=(0, -.6))


SHOTS = {0: s0, 1: s1, 2: s2, 3: s3, 4: s4, 5: s5, 6: s6, 7: s7, 8: s8, 9: s9, 10: s10, 11: s11, 12: s12,
         13: s13, 14: s14}
