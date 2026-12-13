"""Little Big Facts #5: why the Moon changes shape. Starry night, sunlit Moon, orbit diagram. Visual zone y 520-1180, centre x 490."""
import math
import random

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
NAVY = '#0B2A55'
MOON_LIT = '#FFF6D8'


# ------------------------------------------------------------------ settings
def night(g, t, hills=True, top='#0E1A4A', bot='#3B4FA8'):
    g.ctx.rectangle(-200, -200, 1480, 2320)
    g.paint(g.vgrad(0, 1400, [(0, top), (1, bot)]))
    R = random.Random(21)
    for i in range(70):
        x, y, z = R.uniform(0, 1000), R.uniform(80, 1250), R.uniform(.3, 1)
        a = .4 + .6 * (.5 + .5 * math.sin(t * 2 + i))
        if z > .8:
            g.sparkle(x, y, 7 * z, '#FFFFFF', a)
        else:
            g.circle(x, y, 2.5 * z + 1); g.fill('#FFFFFF', a * .8)
    if hills:
        for k, (y0, col) in enumerate(((1090, '#2F7A6B'), (1140, '#25665A'))):
            g.ctx.move_to(-200, 2200); g.ctx.line_to(-200, y0)
            for x in range(-200, 1301, 40):
                g.ctx.line_to(x, y0 - 50 * math.sin(x * .004 + k * 2) - 20 * math.sin(x * .011 + k))
            g.ctx.line_to(1300, 2200); g.ctx.close_path(); g.fill(col)


def moon(g, x, y, r, phase, t=0.0, face=False, glow=True, dark_a=.9):
    """Moon disc with the sunlit part for phase 0..1 (0 new, .25 first quarter, .5 full, .75 last quarter)."""
    if glow:
        g.glow(x, y, r * 2.2, '#FFF2B0', .18 + .3 * (1 - abs(math.cos(phase * math.pi))))
    g.circle(x, y, r); g.paint(g.rgrad(x - r * .3, y - r * .3, r * 1.3, [(0, '#56608F'), (1, '#2C3566')]))
    g.circle(x, y, r); g.fill('#000000', 0)
    e = math.cos(phase * math.tau)
    mirror = phase > .5
    cx = g.ctx
    cx.save()
    cx.translate(x, y)
    if mirror:
        cx.scale(-1, 1)
    cx.new_path()
    cx.arc(0, 0, r, -math.pi / 2, math.pi / 2)
    n = 40
    for i in range(n + 1):
        ph = math.pi / 2 - i * math.pi / n
        cx.line_to(e * r * math.cos(ph), r * math.sin(ph))
    cx.close_path()
    cx.clip()
    if mirror:
        cx.scale(-1, 1)
    g.circle(0, 0, r); g.paint(g.rgrad(-r * .3, -r * .35, r * 1.4, [(0, '#FFFFFF'), (.5, MOON_LIT), (1, '#E8D9A8')]))
    for (cxr, cyr, rr) in ((-.35, -.2, .18), (.3, .25, .14), (.1, -.45, .1), (-.15, .45, .12), (.45, -.15, .09)):
        g.circle(cxr * r, cyr * r, rr * r); g.fill('#D9C88E', .6)
    cx.restore()
    if face:
        for side in (-1, 1):
            g.ctx.new_sub_path(); g.ctx.arc(x + side * r * .3, y - r * .05, r * .1, math.pi * 1.1, math.pi * 1.9); g.stroke(NAVY, r * .04)
        g.ctx.new_sub_path(); g.ctx.arc(x, y + r * .2, r * .14, .15 * math.pi, .85 * math.pi); g.stroke(NAVY, r * .04)
        for side in (-1, 1):
            g.ellipse(x + side * r * .45, y + r * .18, r * .1, r * .06); g.fill('#FF9AB2', .6)


def earth(g, x, y, r, t=0.0):
    g.glow(x, y, r * 1.6, '#7FC8FF', .3)
    g.circle(x, y, r); g.paint(g.rgrad(x - r * .3, y - r * .3, r * 1.3, [(0, '#8FD3FF'), (.6, '#2E86DE'), (1, '#1B4F9C')]))
    cx = g.ctx
    cx.save(); g.circle(x, y, r); cx.clip()
    for (dx, dy, rx, ry) in ((-.3, -.2, .35, .25), (.35, .15, .3, .35), (-.1, .45, .25, .15), (.2, -.5, .2, .12)):
        g.ellipse(x + (dx + .1 * math.sin(t * .2)) * r, y + dy * r, rx * r, ry * r); g.fill('#5CC56E')
    g.ellipse(x, y - r * .92, r * .5, r * .15); g.fill('#FFFFFF', .9)
    cx.restore()


def telescope(g, x, y, s, ang=-.7):
    with g.at(x, y, s):
        g.ctx.move_to(0, 0); g.ctx.line_to(-50, 120); g.ctx.move_to(0, 0); g.ctx.line_to(50, 120); g.ctx.move_to(0, 0); g.ctx.line_to(0, 125)
        g.stroke('#7D8CA3', 9)
        with g.at(0, 0, 1, rot=ang):
            g.rrect(-60, -22, 200, 44, 18); g.paint(g.vgrad(-22, 22, [(0, '#FFD93D'), (1, '#E5A91A')]))
            g.rrect(130, -30, 40, 60, 12); g.fill('#5E95D0')
            g.rrect(-90, -14, 40, 28, 10); g.fill('#5E95D0')


def label(g, x, y, text, p, w=340, col='#FFD93D', size=40):
    if p <= 0:
        return
    with g.at(x, y, out_back(p)):
        g.pill(0, 0, w, 80, col, text, NAVY, size)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: big moon, a row of phases, Pip with a telescope
    night(g, I.t)
    ph = .36 + .06 * ease(prog(I.t, 0, 3.5))
    moon(g, 620, 740, 160, ph, I.t, face=True)
    pl = I.at('looks', .6)
    for k, p in enumerate((.12, .25, .5)):
        bump = math.sin(clamp(pl * 3 - k * .6) * math.pi) * .25
        with g.at(450 + k * 165, 1000, 1 + bump):
            moon(g, 0, 0, 58, p, glow=False)
    mascots.draw(g, 'pip', 190, 960, 260, I.t, 'idle', look=(1, -1))
    telescope(g, 300, 900, .9)


def s1(g, u, I):          # Pip on the hill, waving under the stars
    night(g, I.t, top='#16245E', bot='#4A5FC0')
    moon(g, 760, 640, 70, .3, I.t)
    mascots.draw(g, 'pip', CX, 900, 480 * out_back(prog(u, 0, .6)), I.t, 'wave', look=(.4, -1))
    for k in range(4):
        ph = (I.t * .4 + k / 4) % 1
        x0 = 120 + k * 200
        g.ctx.move_to(x0 + ph * 200, 600 + ph * 90); g.ctx.line_to(x0 + ph * 200 - 70, 600 + ph * 90 - 30)
        g.stroke('#FFFFFF', 4, math.sin(ph * math.pi) * .7)


def s2(g, u, I):          # the Moon makes no light of its own
    night(g, I.t, hills=False, top='#0B1436', bot='#26336E')
    p = I.at('light', .6)
    moon(g, CX, 850, 210, .0, I.t, glow=False)
    g.circle(CX, 850, 210); g.stroke('#8D97C8', 6, .7)
    with g.at(780, 620, out_back(p)):
        g.circle(0, 0, 90); g.fill('#FFFFFF')
        g.circle(0, -12, 36); g.fill('#FFE680')
        g.rrect(-18, 22, 36, 28, 6); g.fill('#9AA6B8')
        g.ctx.move_to(-60, -60); g.ctx.line_to(60, 60); g.stroke('#F0475E', 12)


def s3(g, u, I):          # like a flashlight on a ball
    g.ctx.rectangle(-200, -200, 1480, 2320)
    g.paint(g.vgrad(0, 1400, [(0, '#1C2457'), (1, '#3A4790')]))
    on = I.at('flashlight', .3)
    g.poly([(250, 860), (720, 650), (720, 1070)]); g.paint(g.lgrad(250, 0, 720, 0, [(0, (1, .96, .7, .55 * on)), (1, (1, .96, .7, 0))]))
    with g.at(200, 860, 1, rot=0):
        g.rrect(-130, -38, 170, 76, 20); g.paint(g.vgrad(-38, 38, [(0, '#FF8A3D'), (1, '#E5661A')]))
        g.ctx.move_to(40, -38); g.ctx.line_to(90, -64); g.ctx.line_to(90, 64); g.ctx.line_to(40, 38); g.ctx.close_path(); g.fill('#7D8CA3')
        g.ellipse(90, 0, 12, 62); g.fill('#FFF6D8' if on > .5 else '#AEB8C6')
    g.circle(720, 860, 150); g.paint(g.rgrad(700, 860, 160, [(0, '#56608F'), (1, '#2C3566')]))
    with g.clip_rect(560, 600, 160, 520):
        g.circle(720, 860, 150); g.paint(g.rgrad(640, 820, 200, [(0, (1, 1, 1, on)), (1, (.9, .85, .65, on))]))
    label(g, CX, 640, 'SUNLIGHT', I.at('sunlight', .5), 300)


def s4(g, u, I):          # half of the Moon is always lit, facing the Sun
    night(g, I.t, hills=False)
    g.sun(60, 860, 120, I.t)
    p = I.at('half', .5)
    with g.at(610, 860, 1, sx=-1, sy=1):
        moon(g, 0, 0, 220, .25, glow=False)
    g.ctx.move_to(610, 620); g.ctx.line_to(610, 1100); g.stroke('#FFFFFF', 5, p, dash=[14, 10])
    label(g, 480, 1140, 'LIT', p, 170)
    label(g, 740, 1140, 'DARK', p, 190, '#8D97C8')
    for k in range(4):
        y = 700 + k * 110
        g.arrow(200, y, 360, y + (860 - y) * .15, '#FFE680', 8, 26, a=.7)


def s5(g, u, I):          # orbit: the Moon goes around Earth, sunlit side toward the Sun
    night(g, I.t, hills=False)
    g.sun(-40, 860, 140, I.t)
    ex, ey = 560, 860
    g.ellipse(ex, ey, 300, 230); g.stroke('#FFFFFF', 4, .6, dash=[12, 12])
    earth(g, ex, ey, 110, I.t)
    ang = I.t * .9
    mx, my = ex + math.cos(ang) * 300, ey + math.sin(ang) * 230
    with g.at(mx, my, 1, sx=-1, sy=1):
        moon(g, 0, 0, 58, .25, glow=False)
    label(g, ex, 620, 'AROUND', I.at('around', .5), 260)


def s6(g, u, I):          # different parts: phases appear one by one
    night(g, I.t)
    phs = (.08, .2, .3, .42)
    for k, p in enumerate(phs):
        pk = prog(I.t, I.word('different') - .3 + k * .35, I.word('different') + .1 + k * .35)
        with g.at(170 + k * 210, 820 + (k % 2) * 60, out_back(pk)):
            moon(g, 0, 0, 85, p, I.t, glow=False)
    g.ctx.move_to(130, 1010); g.ctx.curve_to(400, 1080, 600, 1080, 830, 980)
    g.stroke('#FFFFFF', 4, .5, dash=[10, 12])


def s7(g, u, I):          # crescent
    night(g, I.t, top='#16245E', bot='#4A5FC0')
    p = I.at('crescent', .6)
    moon(g, CX, 820, 230, .14, I.t)
    for k in range(5):
        ang = k * math.tau / 5 + I.t * .6
        g.sparkle(CX + math.cos(ang) * 320, 820 + math.sin(ang) * 260, 14, '#FFE680', .4 + .6 * p)
    label(g, CX, 1130, 'CRESCENT', p, 320)


def s8(g, u, I):          # full moon rises over the hills
    night(g, I.t, top='#16245E', bot='#5A6FD0')
    rise = ease(prog(u, 0, 1.6))
    y = lerp(1100, 800, rise)
    g.glow(CX, y, 520, '#FFF2B0', .35 * I.at('full', .8) + .15)
    moon(g, CX, y, 220, .5, I.t, face=True)
    for k, (y0, col) in enumerate(((1090, '#2F7A6B'), (1140, '#25665A'))):
        g.ctx.move_to(-200, 2200); g.ctx.line_to(-200, y0)
        for x in range(-200, 1301, 40):
            g.ctx.line_to(x, y0 - 50 * math.sin(x * .004 + k * 2) - 20 * math.sin(x * .011 + k))
        g.ctx.line_to(1300, 2200); g.ctx.close_path(); g.fill(col)
    mascots.draw(g, 'pip', 160, 1060, 180, I.t, 'wow')


def s9(g, u, I):          # the whole trip takes about 29.5 days: calendar
    night(g, I.t, hills=False, top='#1C2457', bot='#3A4790')
    g.card(110, 580, 770, 560, '#FFFFFF', 36)
    g.rrect(110, 580, 770, 90, 36); g.fill('#5E95D0')
    g.text(495, 642, 'MOON TRIP', 46, '#FFFFFF')
    p = prog(I.t, I.word('trip') - .2, I.word('days') + .3)
    n = int(p * 30)
    for d in range(30):
        cx_, cy_ = 165 + (d % 6) * 132, 720 + (d // 6) * 84
        if d < n:
            moon(g, cx_, cy_, 28, ((d + .5) / 29.5) % 1, glow=False)
        else:
            g.circle(cx_, cy_, 28); g.fill('#E6ECF5')
    with g.at(CX, 1180, out_back(I.at('twenty', .5))):
        g.pill(0, -20, 460, 96, '#FFD93D', None)
        g.counter(0, 0, 0, 29.5, prog(I.t, I.word('twenty'), I.word('days')), '{:.1f} DAYS', 56, NAVY)


def s10(g, u, I):         # our view changes: telescope eyepiece view cycles through phases
    night(g, I.t)
    mascots.draw(g, 'pip', 200, 990, 240, I.t, 'idle', look=(1, -1))
    telescope(g, 330, 930, .9)
    ph = (I.t * .18) % 1
    with g.at(650, 790, 1):
        g.circle(0, 0, 220); g.fill('#0B1436')
        moon(g, 0, 0, 150, ph, I.t, glow=False)
        g.circle(0, 0, 220); g.stroke('#FFD93D', 16)
    label(g, 650, 1080, 'OUR VIEW', I.at('view', .5), 300)


def s11(g, u, I):         # question: which shape did you see?
    night(g, I.t, top='#16245E', bot='#4A5FC0')
    mascots.draw(g, 'pip', 290, 960, 380, I.t, 'think')
    for k, (x, y, p) in enumerate(((600, 650, .12), (790, 830, .25), (600, 1010, .5))):
        with g.at(x + 40, y + 10 * math.sin(I.t * 2 + k), out_back(prog(u, .3 + k * .35, .8 + k * .35))):
            g.circle(0, 0, 100); g.fill('#FFFFFF', .15)
            moon(g, 0, 0, 72, p, glow=False)
            g.circle(0, 0, 100); g.stroke('#FFFFFF', 4, .6)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11])}
