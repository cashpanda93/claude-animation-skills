"""Mindblown Minute #7: Old windows are not melting. Visual zone y 520-1180, centre x 490."""
import math
import random

import mascots
from core.gfx import ease, out_back, prog, lerp, clamp, shade

CX = 490
Y = '#FFD700'
BLUE = '#5CE1FF'
GREEN = '#5CFF9D'
RED = '#FF4D6D'
PINK = '#FF6B86'
PURPLE = '#B57BFF'
STONE = '#C9C2B4'
STONE_D = '#8E8676'
LEAD = '#2B2B3A'
GLASS = '#BFEFFF'
HOT = '#FF9A3C'
PANES = (BLUE, Y, PINK, GREEN, PURPLE, '#FFB15C')


def sat(g, x=0, y=0, s=1.0, **kw):
    """g.at with the scale kept off zero (a zero scale makes cairo's matrix singular)."""
    return g.at(x, y, s if abs(s) > .002 else .002, **kw)


# ------------------------------------------------------------------ helpers
def arch_path(g, a, top, bot):
    """Arched window outline: half width a, spring line at top + a, bottom at bot."""
    ys = top + a
    g.ctx.new_path()
    g.ctx.move_to(-a, bot)
    g.ctx.line_to(-a, ys)
    g.ctx.arc(0, ys, a, math.pi, 2 * math.pi)
    g.ctx.line_to(a, bot)
    g.ctx.close_path()


def window(g, x, y, s, t=0.0, drip=0.0, thick=0.0, glow=0.0):
    """Stained-glass arched window. drip: myth drips at the bottom; thick: bottom band shading."""
    with sat(g, x, y, s):
        a, top, bot = 150, -230, 220
        if glow:
            g.glow(0, 0, 300, Y, .45 * glow)
        arch_path(g, a + 26, top - 26, bot + 26)
        g.fill(STONE)
        arch_path(g, a + 26, top - 26, bot + 26)
        g.stroke(STONE_D, 8)
        g.ctx.save()
        arch_path(g, a, top, bot)
        g.ctx.clip()
        k = 0
        for row in range(5):
            for col in range(3):
                x0 = -a + col * 100
                y0 = top + row * 92
                g.rrect(x0, y0, 100, 92, 0)
                g.fill(PANES[(k * 7 + row) % len(PANES)], .85)
                k += 1
        # soft light streak
        g.ctx.move_to(-120, top); g.ctx.line_to(-40, top); g.ctx.line_to(-140, bot); g.ctx.line_to(-200, bot)
        g.ctx.close_path(); g.fill('#FFFFFF', .18)
        if thick:
            g.rrect(-a, bot - 70, 2 * a, 70, 0)
            g.fill('#0A1A40', .35 * thick)
        for col in (1, 2):
            g.ctx.move_to(-a + col * 100, top); g.ctx.line_to(-a + col * 100, bot); g.stroke(LEAD, 7)
        for row in range(1, 5):
            g.ctx.move_to(-a, top + row * 92); g.ctx.line_to(a, top + row * 92); g.stroke(LEAD, 7)
        g.ctx.restore()
        arch_path(g, a, top, bot)
        g.stroke(LEAD, 10)
        g.rrect(-a - 46, bot + 20, 2 * a + 92, 34, 10); g.fill(STONE_D)
        if drip:
            for k, dx in enumerate((-90, 10, 100)):
                ln = 30 + 70 * clamp(drip * 1.4 - k * .2)
                if ln > 32:
                    g.ctx.move_to(dx - 12, bot + 50)
                    g.ctx.curve_to(dx - 12, bot + 50 + ln, dx + 12, bot + 50 + ln, dx + 12, bot + 50)
                    g.ctx.close_path(); g.fill(GLASS, .9)
                    g.droplet(dx, bot + 60 + ln, 16, GLASS)


def pane_side(g, x, y, s, w_top=16, w_bot=60, h=460, label=True, a=1.0):
    """Side cross-section of a pane: thin at the top, thick at the bottom."""
    with sat(g, x, y, s, alpha=a):
        pts = [(-w_top / 2, -h / 2), (w_top / 2, -h / 2), (w_bot / 2, h / 2), (-w_bot / 2, h / 2)]
        g.poly(pts); g.paint(g.lgrad(-40, 0, 40, 0, [(0, '#9FE3FF'), (.5, '#E9FBFF'), (1, '#7FD3F5')]))
        g.poly(pts); g.stroke('#FFFFFF', 5)
        if label:
            g.arrow(-w_top / 2 - 70, -h / 2 + 10, -w_top / 2 - 10, -h / 2 + 10, Y, 6, 18)
            g.arrow(w_top / 2 + 70, -h / 2 + 10, w_top / 2 + 10, -h / 2 + 10, Y, 6, 18)
            g.arrow(-w_bot / 2 - 70, h / 2 - 10, -w_bot / 2 - 10, h / 2 - 10, Y, 6, 18)
            g.arrow(w_bot / 2 + 70, h / 2 - 10, w_bot / 2 + 10, h / 2 - 10, Y, 6, 18)


def atoms(g, x, y, w, h, mode, t, freeze=1.0, n=7, col=BLUE, seed=3):
    """Atom box. mode: crystal (neat rows), glass (jumbled, still) or liquid (jumbled, wandering)."""
    rnd = random.Random(seed)
    r = min(w, h) / (n * 2.6)
    for i in range(n):
        for j in range(n):
            gx = x - w / 2 + (i + .5) * w / n
            gy = y - h / 2 + (j + .5) * h / n
            if mode == 'crystal':
                px, py = gx, gy
                px += 2 * math.sin(t * 9 + i + j)
            else:
                jx, jy = rnd.uniform(-.38, .38) * w / n, rnd.uniform(-.38, .38) * h / n
                ph = rnd.uniform(0, 6.28)
                wob = (1 - freeze) if mode == 'glass' else 1.0
                px = gx + jx + wob * 14 * math.sin(t * 3 + ph)
                py = gy + jy + wob * 14 * math.cos(t * 2.4 + ph)
                px += 2 * math.sin(t * 9 + ph)
            g.circle(px, py, r); g.paint(g.rgrad(px - r * .3, py - r * .3, r, [(0, '#FFFFFF'), (.5, col), (1, shade(col, -.3))]))


def lock(g, x, y, s, closed=1.0):
    with sat(g, x, y, s):
        lift = 26 * (1 - closed)
        g.ctx.new_sub_path(); g.ctx.arc(0, -30 - lift, 40, math.pi, 2 * math.pi)
        g.ctx.line_to(40, -10 - lift); g.ctx.move_to(-40, -30 - lift); g.ctx.line_to(-40, -10 - lift)
        g.stroke('#D9DEE8', 16)
        g.rrect(-62, -14, 124, 100, 20); g.fill(Y)
        g.rrect(-62, -14, 124, 100, 20); g.stroke(shade(Y, -.35), 5)
        g.circle(0, 26, 12); g.fill('#7A5A00')
        g.rrect(-5, 28, 10, 30, 4); g.fill('#7A5A00')


def thermometer(g, x, y, s, level=.4):
    with sat(g, x, y, s):
        g.rrect(-26, -200, 52, 240, 26); g.fill('#FFFFFF')
        g.circle(0, 70, 48); g.fill('#FFFFFF')
        g.rrect(-12, -170 + 200 * (1 - level), 24, 200 * level + 40, 12); g.fill(RED)
        g.circle(0, 70, 34); g.fill(RED)
        for k in range(5):
            g.ctx.move_to(30, -160 + k * 40); g.ctx.line_to(50, -160 + k * 40); g.stroke('#FFFFFF', 5, .7)


def hourglass(g, x, y, s, p, t=0.0, rot=0.0):
    """Hourglass; p = share of sand fallen (0..1)."""
    with sat(g, x, y, s, rot=rot):
        g.rrect(-110, -170, 220, 26, 12); g.fill('#B07A3A')
        g.rrect(-110, 144, 220, 26, 12); g.fill('#B07A3A')
        g.ctx.move_to(-90, -144); g.ctx.line_to(90, -144); g.ctx.line_to(14, 0); g.ctx.line_to(90, 144)
        g.ctx.line_to(-90, 144); g.ctx.line_to(-14, 0); g.ctx.close_path()
        g.fill(GLASS, .35)
        top = 1 - p
        if top > .02:
            yy = -10 - 120 * top
            hw = 14 + 76 * (-yy / 144)
            g.ctx.move_to(-hw, yy); g.ctx.line_to(hw, yy); g.ctx.line_to(10, -6); g.ctx.line_to(-10, -6); g.ctx.close_path()
            g.fill(Y)
        if p > .02:
            hh = 120 * p
            g.ctx.move_to(-88, 142); g.ctx.line_to(88, 142); g.ctx.line_to(0, 142 - hh); g.ctx.close_path(); g.fill(Y)
        if 0 < p < 1:
            g.ctx.move_to(0, -4); g.ctx.line_to(0, 140); g.stroke(Y, 4, .8, dash=[10, 10])
        g.ctx.move_to(-90, -144); g.ctx.line_to(90, -144); g.ctx.line_to(14, 0); g.ctx.line_to(90, 144)
        g.ctx.line_to(-90, 144); g.ctx.line_to(-14, 0); g.ctx.close_path()
        g.stroke('#FFFFFF', 6)


def vessel(g, x, y, s, t=0.0):
    """Generic ancient core-formed glass flask: deep blue with yellow and white zigzag bands."""
    with sat(g, x, y, s):
        body = [(-40, -190), (40, -190), (34, -120), (110, 10), (100, 120), (50, 170), (-50, 170), (-100, 120),
                (-110, 10), (-34, -120)]
        g.smooth(body, close=True)
        g.paint(g.lgrad(-110, 0, 110, 0, [(0, '#0E2C8A'), (.45, '#2F5CE0'), (1, '#0A1E66')]))
        g.ctx.save(); g.smooth(body, close=True); g.ctx.clip()
        for k, yy in enumerate((-10, 50, 110)):
            pts = []
            for i in range(13):
                xx = -120 + i * 20
                pts.append((xx, yy + (14 if i % 2 else -14)))
            g.poly(pts, close=False); g.stroke(Y if k != 1 else '#FFFFFF', 9)
        g.ctx.restore()
        g.rrect(-56, -206, 112, 26, 12); g.fill('#2F5CE0')
        for side in (-1, 1):
            g.ctx.move_to(side * 40, -150); g.ctx.curve_to(side * 100, -150, side * 110, -60, side * 86, -30)
            g.stroke('#2F5CE0', 14)
        g.ctx.move_to(-60, -100); g.ctx.curve_to(-80, -40, -80, 40, -60, 100); g.stroke('#FFFFFF', 8, .35)


def pyramid(g, x, y, s, a=1.0):
    with sat(g, x, y, s, alpha=a):
        g.ctx.move_to(-200, 0); g.ctx.line_to(0, -190); g.ctx.line_to(200, 0); g.ctx.close_path(); g.fill('#E8B85C')
        g.ctx.move_to(0, -190); g.ctx.line_to(200, 0); g.ctx.line_to(40, 0); g.ctx.close_path(); g.fill('#C08A34')


def blowpipe(g, x, y, s, grow, t=0.0, open_=0.0):
    """Blowpipe with a glowing glass cylinder on its end. grow 0..1 sets its size."""
    with sat(g, x, y, s):
        g.rrect(-380, -10, 300, 20, 10); g.fill('#7F8A99')
        g.rrect(-420, -18, 70, 36, 14); g.fill('#5A4634')
        L = 120 + 240 * grow
        R = 60 + 60 * grow
        g.glow(-80 + L / 2, 0, R * 2.2, HOT, .45)
        g.rrect(-80, -R, L, 2 * R, R)
        g.paint(g.lgrad(0, -R, 0, R, [(0, '#FFE29A'), (.5, HOT), (1, '#E0602A')]))
        g.rrect(-80, -R, L, 2 * R, R); g.stroke('#FFF3C4', 4, .7)
        if grow > .3:
            for k in range(3):
                pp = (t * .8 + k / 3) % 1
                g.circle(-140 - 60 * pp, -40 - 50 * pp, 10 * (1 - pp)); g.fill('#FFFFFF', .5 * (1 - pp))


def sheet(g, x, y, w, h, thick_side=None, tilt=0.0, a=1.0, bumps=0.0, t=0.0):
    """Flat glass sheet (front view) with optional darker band on its thick side."""
    with sat(g, x, y, 1, rot=tilt, alpha=a):
        g.rrect(-w / 2, -h / 2, w, h, 10)
        g.paint(g.lgrad(-w / 2, -h / 2, w / 2, h / 2, [(0, '#D8F6FF'), (.5, '#9FE3FF'), (1, '#C8F1FF')]))
        if thick_side == 'bottom':
            g.rrect(-w / 2, h / 2 - h * .25, w, h * .25, 10)
            g.paint(g.vgrad(h / 2 - h * .25, h / 2, [(0, '#5FB8E0'), (1, '#2F7FB0')]))
        elif thick_side == 'top':
            g.rrect(-w / 2, -h / 2, w, h * .25, 10)
            g.paint(g.vgrad(-h / 2, -h / 2 + h * .25, [(0, '#2F7FB0'), (1, '#5FB8E0')]))
        if bumps:
            for k in range(5):
                yy = -h / 2 + (k + .5) * h / 5
                g.ctx.move_to(-w / 2 + 20, yy)
                g.ctx.curve_to(-w / 6, yy - 14 * bumps, w / 6, yy + 14 * bumps, w / 2 - 20, yy)
                g.stroke('#FFFFFF', 4, .5)
        g.ctx.move_to(-w / 2 + 30, -h / 2 + 30); g.ctx.line_to(-w / 2 + 90, -h / 2 + 30 + 120); g.stroke('#FFFFFF', 8, .5)
        g.rrect(-w / 2, -h / 2, w, h, 10); g.stroke('#FFFFFF', 5)


def stamp(g, x, y, text, p, col=RED, w=300, rot=-.18, size=64):
    if p <= 0:
        return
    sc = lerp(1.8, 1.0, ease(p))
    with sat(g, x, y, sc, rot=rot, alpha=clamp(p * 2)):
        g.rrect(-w / 2, -55, w, 110, 18); g.fill('#FFFFFF', .92)
        g.rrect(-w / 2, -55, w, 110, 18); g.stroke(col, 10)
        g.text(0, size * .36, text, size, col)


def bubble(g, x, y, w, h, a=1.0):
    with sat(g, x, y, 1, alpha=a):
        g.rrect(-w / 2, -h / 2, w, h, 40); g.fill('#FFFFFF')
        g.ctx.move_to(-w / 4, h / 2 - 2); g.ctx.line_to(-w / 4 - 40, h / 2 + 50); g.ctx.line_to(-w / 4 + 30, h / 2 - 2)
        g.ctx.close_path(); g.fill('#FFFFFF')


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: the window, a crossed-out drip, MYTH stamp
    window(g, 590, 820, 1.08, I.t, drip=1.0)
    with sat(g, 840, 1150, 1):
        g.circle(0, 0, 46); g.fill(RED); g.cross(0, 0, .9, '#FFFFFF')
    stamp(g, 590, 800, 'MYTH', 1.0, w=300, size=80)
    mascots.draw(g, 'spark', 220, 700, 240, I.t, 'wow')


def s1(g, u, I):          # you've probably heard the myth
    bubble(g, 560, 720, 480, 270, a=clamp(u * 3))
    with sat(g, 560, 720, out_back(prog(u, .1, .6))):
        window(g, -130, 10, .36, I.t, drip=.8)
        g.text(90, -20, 'GLASS', 54, '#0A1A40')
        g.text(90, 40, 'FLOWS?', 54, RED)
    mascots.draw(g, 'spark', 300, 1060, 190, I.t, 'think')


def s2(g, u, I):          # old panes are often thicker at the bottom
    p = ease(prog(u, 0, 1.2))
    window(g, 300, 850, .8, I.t, thick=p)
    pane_side(g, 720, 840, 1.0, w_top=lerp(30, 16, p), w_bot=lerp(30, 64, p), label=p > .6)
    g.pill(720, 580, 160, 54, '#0A2A6E', 'THIN', '#FFFFFF', 30)
    with sat(g, 720, 1110, out_back(I.at('thicker', .4))):
        g.pill(0, 0, 200, 60, Y, 'THICK', '#0A1A40', 34)


def s3(g, u, I):          # so glass must be flowing down
    with sat(g, CX, 850, 1):
        sheet(g, 0, -40, 380, 460)
        for k, dx in enumerate((-120, 0, 120)):
            pp = (u * .45 + k * .3) % 1
            g.droplet(dx, -200 + 380 * pp, 22, BLUE, a=1 - pp * .6)
            g.ctx.move_to(dx, -230); g.ctx.line_to(dx, -200 + 380 * pp - 20); g.stroke('#FFFFFF', 6, .35, dash=[12, 12])
    with sat(g, 800, 640, out_back(I.at('flowing', .4))):
        g.qmark(0, 0, 150, Y)


def s4(g, u, I):          # great story, also wrong
    window(g, CX, 850, .9, I.t, drip=1.0 - ease(I.at('wrong', .5)))
    with sat(g, 230, 640, out_back(prog(u, 0, .5))):
        g.star(0, 0, 54, Y)
    stamp(g, CX, 870, 'WRONG', I.at('wrong', .35), w=360, size=76)


def s5(g, u, I):          # glass is a strange kind of solid
    items = ((200, 'SOLID', 'crystal'), (490, 'GLASS', 'glass'), (780, 'LIQUID', 'liquid'))
    for k, (x, lab, mode) in enumerate(items):
        p = out_back(prog(u, .1 + k * .2, .5 + k * .2))
        hl = mode == 'glass'
        with sat(g, x, 840, p * (1.08 if hl else .92)):
            g.card(-125, -170, 250, 340, '#0A2A6E', 34, border=Y if hl else '#2F6BFF')
            atoms(g, 0, -30, 190, 190, mode, I.t, freeze=1.0, n=5, col=Y if hl else BLUE)
            g.text(0, 120, lab, 40, Y if hl else '#FFFFFF')
    with sat(g, 490, 1100, out_back(I.at('strange', .4))):
        g.pill(0, 0, 420, 62, Y, 'IN BETWEEN', '#0A1A40', 32)


def s6(g, u, I):          # atoms jumbled like a liquid's, but locked in place
    f = ease(I.at('locked', .6))
    g.card(CX - 260, 600, 520, 460, '#0A2A6E', 40, border='#2F6BFF')
    atoms(g, CX, 830, 420, 380, 'glass', I.t, freeze=f, n=7, col=BLUE)
    with sat(g, 820, 640, out_back(I.at('locked', .4))):
        lock(g, 0, 0, 1.0, closed=f)
    g.pill(CX, 1120, 240, 58, '#0A2A6E' if f < .5 else Y, 'JUMBLED' if f < .5 else 'LOCKED',
           '#FFFFFF' if f < .5 else '#0A1A40', 32)


def s7(g, u, I):          # room temperature... billions of years (mid-line beat on "billions")
    b = I.at('billions', .5)
    a1 = 1 - ease(clamp(b * 1.6))
    if a1 > .02:
        with sat(g, 330, 860, 1, alpha=a1):
            thermometer(g, 0, 0, 1.2, level=lerp(.1, .45, ease(prog(u, 0, 1))))
            g.text(0, 200, 'ROOM TEMP', 40, '#FFFFFF')
        with sat(g, 690, 860, 1, alpha=a1):
            pane_side(g, 0, 0, .8, w_top=40, w_bot=40, label=False)
            g.pill(0, 260, 220, 56, '#0A2A6E', 'NO SAG', '#FFFFFF', 30)
    if b > 0:
        with sat(g, 300, 860, out_back(b)):
            hourglass(g, 0, 0, 1.0, (u * .15) % 1, I.t, rot=.05 * math.sin(I.t * 2))
        with sat(g, 680, 800, out_back(prog(b, .2, 1))):
            g.text(0, 0, 'BILLIONS', 82, Y)
            g.text(0, 90, 'OF YEARS', 60, '#FFFFFF')
            g.text(0, 170, 'FOR A TINY SAG', 36, BLUE)


def s8(g, u, I):          # ancient Egyptian glass shows no sagging
    g.sun(800, 620, 60, I.t)
    pyramid(g, 690, 1110, 1.2, a=.9)
    pyramid(g, 860, 1110, .7, a=.75)
    with sat(g, 360, 880, out_back(prog(u, 0, .6))):
        vessel(g, 0, 0, 1.0, I.t)
    with sat(g, 650, 760, out_back(I.at('no', .4))):
        g.circle(0, 0, 58); g.fill(GREEN); g.check(0, 0, 1.0, '#0A1A40')
    g.pill(360, 1120, 300, 58, Y, 'STILL IN SHAPE', '#0A1A40', 30)


def s9(g, u, I):          # so why are old panes so uneven?
    with sat(g, 380, 860, 1):
        sheet(g, 0, 0, 300, 420, thick_side='bottom', bumps=1.0)
    mascots.draw(g, 'spark', 760, 900, 210, I.t, 'think')
    with sat(g, 740, 640, out_back(I.at('uneven', .4))):
        g.qmark(0, 0, 130, Y)


def s10(g, u, I):         # glassmakers blew big cylinders
    with sat(g, CX - 80, 1120, 1):
        g.rrect(-200, -40, 400, 120, 30); g.fill('#3A2A22')
        g.rrect(-120, -20, 240, 60, 26); g.fill(HOT)
        g.glow(0, 10, 200, HOT, .5)
        g.flame(0, -10, .9, I.t)
    blowpipe(g, CX + 80, 820, 1.0, ease(I.at('cylinders', 1.2) * .7 + prog(u, 0, 2.5) * .3), I.t)
    with sat(g, 300, 620, out_back(I.at('blew', .4))):
        g.pill(0, 0, 260, 60, Y, 'BLOW', '#0A1A40', 34)


def s11(g, u, I):         # sliced open and flattened
    cut = ease(I.at('sliced', .5))
    flat = ease(I.at('flattened', .9))
    if flat < 1:
        with sat(g, CX, 760, 1, alpha=1 - flat):
            g.rrect(-220, -90, 440, 180, 90)
            g.paint(g.lgrad(0, -90, 0, 90, [(0, '#D8F6FF'), (.5, '#7FD3F5'), (1, '#BFEFFF')]))
            g.rrect(-220, -90, 440, 180, 90); g.stroke('#FFFFFF', 5)
            if cut:
                g.ctx.move_to(-220 + 440 * 0, -4); g.ctx.line_to(-220 + 440 * cut, -4); g.stroke(RED, 8, dash=[18, 12])
                with sat(g, -220 + 440 * cut, -60, .9):
                    g.ctx.move_to(0, 0); g.ctx.line_to(-30, -60); g.ctx.line_to(30, -60); g.ctx.close_path(); g.fill('#D9DEE8')
    if flat > 0:
        sheet(g, CX, lerp(760, 880, flat), lerp(440, 640, flat), lerp(180, 380, flat), a=flat, bumps=.6)
        with sat(g, CX, 1140, out_back(flat)):
            g.pill(0, 0, 220, 56, Y, 'FLAT!', '#0A1A40', 32)


def s12(g, u, I):         # sheets came out thicker in some spots
    sheet(g, 330, 850, 340, 440, bumps=1.0)
    p = ease(prog(u, .2, 1.2))
    with sat(g, 740, 850, 1):
        pts = []
        for i in range(21):
            yy = -220 + i * 22
            w = 14 + 20 * (.5 + .5 * math.sin(i * .9 + 1)) * p + 10 * (i / 20) * p
            pts.append((w, yy))
        left = [(-w, yy) for (w, yy) in reversed(pts)]
        g.poly(pts + left); g.paint(g.lgrad(-40, 0, 40, 0, [(0, '#9FE3FF'), (.5, '#E9FBFF'), (1, '#7FD3F5')]))
        g.poly(pts + left); g.stroke('#FFFFFF', 4)
        g.text(0, 270, 'SIDE VIEW', 32, BLUE)
    for k, (yy, lab) in enumerate(((700, 'THIN'), (980, 'THICK'))):
        with sat(g, 330, yy, out_back(prog(u, .5 + k * .3, .9 + k * .3))):
            g.pill(0, 0, 150, 48, Y if k else '#0A2A6E', lab, '#0A1A40' if k else '#FFFFFF', 26)


def s13(g, u, I):         # builders set the thick edge at the bottom
    r = ease(I.at('bottom', .7))
    with sat(g, 360, 840, 1):
        g.rrect(-190, -270, 380, 540, 12); g.fill(STONE)
        g.rrect(-170, -250, 340, 500, 8); g.fill('#0A1A40', .6)
    sheet(g, 360, lerp(780, 840, r), 300, 440, thick_side='top', tilt=math.pi * (1 - r))
    with sat(g, 760, 840, 1):
        g.ctx.new_sub_path(); g.ctx.arc(0, 0, 110, -2.4, 1.6); g.stroke(Y, 12)
        g.arrow(110 * math.cos(1.6) + 10, 110 * math.sin(1.6) - 30, 110 * math.cos(1.6) - 4, 110 * math.sin(1.6) + 2, Y, 12, 34)
    with sat(g, 360, 1140, out_back(I.at('bottom', .4))):
        g.pill(0, 0, 300, 58, Y, 'THICK EDGE DOWN', '#0A1A40', 28)


def s14(g, u, I):         # not melting; builders just picked a side
    window(g, 360, 880, .9, I.t, thick=1.0, glow=.6)
    stamp(g, 360, 590, 'NOT MELTING', prog(u, 0, .4), col=GREEN, w=400, rot=-.1, size=54)
    with sat(g, 360, 1150, out_back(I.at('picked', .4))):
        g.circle(0, 0, 44); g.fill(GREEN); g.check(0, 0, .8, '#0A1A40')
    mascots.draw(g, 'spark', 770, 880, 220, I.t, 'wave')


def s15(g, u, I):         # question: which myth fooled you the longest?
    labels = ('GOLDFISH', '10% BRAIN', 'LIGHTNING')
    for k, (x, lab) in enumerate(zip((210, 490, 770), labels)):
        p = out_back(prog(u, .1 + k * .15, .5 + k * .15))
        with sat(g, x, 770, p):
            g.card(-125, -150, 250, 300, '#0A2A6E', 36, border='#2F6BFF')
            if k == 0:
                g.ellipse(-10, -30, 70, 46); g.fill('#FF9A3C')
                g.ctx.move_to(50, -30); g.ctx.line_to(100, -70); g.ctx.line_to(100, 10); g.ctx.close_path(); g.fill('#FF9A3C')
                g.circle(-46, -40, 9); g.fill('#0A1A40')
            elif k == 1:
                for side in (-1, 1):
                    g.ellipse(side * 40, -30, 56, 66); g.fill('#FF9EBB')
                g.rrect(-90, -30, 180 * .1, 60, 6); g.fill(Y)
            else:
                g.poly([(10, -110), (-50, -10), (0, -10), (-20, 70), (60, -40), (10, -40), (30, -110)]); g.fill(Y)
            g.text(0, 100, lab, 34, '#FFFFFF')
            g.text(80, -120, 'MYTH', 22, RED)
    mascots.draw(g, 'spark', CX, 1090, 170, I.t, 'think')


SHOTS = {i: f for i, f in enumerate((s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15))}
