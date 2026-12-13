"""Strange But True #4: Boston's great molasses flood, 1919. Visual zone y 520-1180, centre x 490.
Respectful: the 21 lives lost are marked with candles and a plaque; nobody is shown caught in the wave."""
import math
import random

import mascots
from core.gfx import ease, out_back, prog, lerp, clamp, shade

CX = 490
GREEN = '#39FF88'
MOL = ['#7A3A12', '#3A1606']       # molasses brown, light to dark
BRICK = ['#7A3A4A', '#8A4656', '#6A3040']
TANK = '#8A8AA8'


# ------------------------------------------------------------------ helpers
def building(g, x, y, w, h, col, t=0.0, lit=True):
    """Brick row house, (x, y) = bottom-left."""
    g.rrect(x, y - h, w, h, 4); g.paint(g.lgrad(x, 0, x + w, 0, [(0, shade(col, .1)), (1, shade(col, -.15))]))
    g.rrect(x - 6, y - h - 16, w + 12, 18, 4); g.fill(shade(col, -.35))
    for r in range(int(h // 70)):
        for c in range(int(w // 55)):
            on = .5 + .5 * math.sin(t * .9 + r * 1.7 + c * 2.3 + x)
            g.rrect(x + 14 + c * 55, y - h + 24 + r * 70, 30, 40, 4)
            g.fill('#FFD27A' if lit and on > .4 else '#2A1838', .85)


def tank(g, x, y, w, h, t=0.0, level=1.0, cracks=0.0, a=1.0):
    """Riveted storage tank, (x, y) = bottom centre."""
    with g.at(0, 0, 1, alpha=a):
        g.rrect(x - w / 2, y - h, w, h, 10)
        g.paint(g.lgrad(x - w / 2, 0, x + w / 2, 0, [(0, '#5A5A78'), (.35, '#B8B8D0'), (1, '#4A4A66')]))
        g.ellipse(x, y - h, w / 2, w * .12); g.fill('#9A9AB8')
        for k in range(1, 6):
            yy = y - h + k * h / 6
            g.ctx.move_to(x - w / 2, yy); g.ctx.line_to(x + w / 2, yy); g.stroke('#4A4A66', 3)
            for j in range(9):
                g.circle(x - w / 2 + 10 + j * (w - 20) / 8, yy - 6, 3); g.fill('#3A3A55')
        if level < 1:
            pass
        if cracks > 0:
            R = random.Random(9)
            for k in range(5):
                cx0 = x + R.uniform(-w * .3, w * .3)
                g.ctx.move_to(cx0, y - h * .9)
                for j in range(6):
                    g.ctx.line_to(cx0 + R.uniform(-30, 30), y - h * .9 + j * h * .16 * cracks)
                g.stroke('#1A0A04', 6)


def goo(g, x0, y_top, x1, y_bot, t, col=MOL, a=1.0, wav=18, taper=False):
    """A wave of molasses from y_top down to y_bot between x0 and x1. taper: a rounded mound, low at both ends."""
    n = 18
    pts = []
    for k in range(n + 1):
        f = k / n
        env = math.sin(math.pi * f) ** .5 if taper else 1
        pts.append((lerp(x0, x1, f), lerp(y_bot, y_top, env) + wav * env * math.sin(t * 2.2 + k * .9)))
    g.ctx.move_to(x0, y_bot)
    for p in pts:
        g.ctx.line_to(*p)
    g.ctx.line_to(x1, y_bot); g.ctx.close_path()
    g.paint(g.vgrad(y_top - wav, y_bot, [(0, col[0]), (1, col[1])]))
    for k in range(1, 5):
        xx, yy = pts[int(k * n / 5)]
        g.ellipse(xx, yy + 24, 36, 7); g.fill('#C07A3A', .35 * a)


def candle(g, x, y, t, h=90, a=1.0):
    with g.at(0, 0, 1, alpha=a):
        g.rrect(x - 14, y - h, 28, h, 6); g.fill('#F3ECFF')
        g.flame(x, y - h - 2, .22, t + x)


def snowflake(g, x, y, r, a=1.0):
    for k in range(3):
        ang = k * math.pi / 3
        g.ctx.move_to(x - math.cos(ang) * r, y - math.sin(ang) * r); g.ctx.line_to(x + math.cos(ang) * r, y + math.sin(ang) * r)
    g.stroke('#DFF3FF', 4, a=a)


def street(g, t, y=1100):
    for i, (x, w, h) in enumerate(((60, 170, 300), (240, 150, 240), (690, 140, 260), (840, 110, 320))):
        building(g, x, y, w, h, BRICK[i % 3], t)
    g.rrect(40, y, 900, 90, 16); g.fill('#2A2030')


# ------------------------------------------------------------------ shots
def s0(g, u, I):     # poster: brick street at night, tank bursting, brown wave rolling out, Hoot
    g.moon(780, 580, 40)
    street(g, I.t)
    tank(g, 520, 900, 250, 300, I.t, cracks=1)
    g.glow(520, 760, 220, '#C07A3A', .2)
    p = I.at('swept', 1.4, line=0)
    goo(g, lerp(330, 60, p), lerp(930, 880, p), lerp(720, 940, p), 1190, I.t, taper=True)
    goo(g, 420, 870, 640, 1010, I.t, a=.8, wav=8, taper=True)
    mascots.draw(g, 'hoot', 820, 760, 170, I.t, 'wow' if I.at('molasses', .3, line=0) > .5 and I.line == 0 else 'idle', look=(-1, .4))


def s1(g, u, I):     # a giant tank, fifty feet tall, with a person for scale
    street(g, I.t)
    tank(g, CX, 1100, 320, 470, I.t)
    p = I.at('fifty', .8)
    top = lerp(1100, 630, p)
    g.ctx.move_to(720, 1100); g.ctx.line_to(720, top); g.stroke(GREEN, 8)
    for yy in (1100, top):
        g.ctx.move_to(700, yy); g.ctx.line_to(740, yy); g.stroke(GREEN, 8)
    with g.at(800, 860, out_back(p)):
        g.pill(0, 0, 170, 76, GREEN, '50 FT', '#14062A', 40)
    with g.at(270, 1100, .3):
        g.person(0, 0, 600, '#5A8AC8', t=I.t)


def s2(g, u, I):     # 2.3 million gallons: the tank fills
    p = ease(prog(u, .2, 2.4))
    x, y, w, h = 330, 1100, 300, 460
    with g.clip_rect(x - w / 2, y - h, w, h, 10):
        tank(g, x, y, w, h, I.t)
        lvl = lerp(y, y - h + 20, p)
        goo(g, x - w / 2, lvl, x + w / 2, y, I.t, wav=6)
    g.counter(700, 820, 0, 2.3, p, '{:.1f}M', 120, '#E0A060', outline='#14062A', ow=10)
    g.text(700, 900, 'gallons', 48, '#FFFFFF', which='body', a=clamp(p * 2))


def s3(g, u, I):     # made into industrial alcohol, partly for munitions
    with g.at(270, 880, out_back(I.at('used', .5))):
        g.card(-160, -200, 320, 400, '#1E0B3F', 30, border='#6A3BC2')
        g.ellipse(0, 60, 90, 90); g.fill('#C07A3A', .8)
        g.rrect(-28, -120, 56, 120, 10); g.fill('#DDE6FF', .7)
        g.ellipse(0, 60, 90, 90); g.stroke('#DDE6FF', 8)
        g.text(0, 180, 'ALCOHOL', 34, '#FFFFFF')
    g.arrow(450, 880, 540, 880, GREEN, 10, 32, a=I.at('alcohol', .5))
    with g.at(710, 880, out_back(I.at('weapons', .5))):
        g.card(-160, -200, 320, 400, '#1E0B3F', 30, border='#6A3BC2')
        for k in range(3):
            xx = -70 + k * 70
            g.rrect(xx - 22, -60, 44, 150, 10); g.fill('#C8A04A')
            g.ctx.move_to(xx - 22, -60); g.ctx.curve_to(xx - 22, -120, xx + 22, -120, xx + 22, -60); g.fill('#B88A3A')
        g.text(0, 180, 'MUNITIONS', 34, '#FFFFFF')


def s4(g, u, I):     # it leaked, and a worker warned it wasn't safe
    tank(g, 330, 1100, 300, 480, I.t)
    for k in range(5):
        ph = (I.t * .7 + k / 5) % 1
        x = 230 + k * 50
        g.droplet(x, lerp(780, 1080, ph), 10, '#7A3A12', 1 - ph)
        g.ctx.move_to(x, 700 + k * 60); g.ctx.line_to(x, 760 + k * 60); g.stroke('#5A2A0A', 8)
    p = I.at('warned', .6)
    with g.at(720, 1100, .42, alpha=clamp(I.at('worker', .4) * 2)):
        g.person(0, 0, 600, '#3A6A8A', t=I.t)
    with g.at(740, 720, out_back(p)):
        g.rrect(-150, -80, 300, 160, 40); g.fill('#F3ECFF')
        g.poly([(-30, 70), (10, 70), (-40, 120)]); g.fill('#F3ECFF')
        g.poly([(0, -55), (55, 40), (-55, 40)]); g.fill('#FFB830')
        g.text(0, 30, '!', 70, '#14062A')


def s5(g, u, I):     # January 15, just after noon: the tank bursts
    p = I.at('burst', .8)
    tank(g, 560, 1080, 320, 470, I.t, cracks=clamp(p * 1.5))
    if p > 0:
        for k in range(10):
            ang = -math.pi / 2 + (k - 4.5) * .3
            r = 80 + 260 * p
            g.circle(560 + math.cos(ang) * r, 840 + math.sin(ang) * r * .7, 22 * (1 - p * .4)); g.fill(MOL[0], 1 - p * .6)
        goo(g, lerp(500, 300, p), lerp(1080, 960, p), lerp(620, 940, p), 1180, I.t, taper=True)
    with g.at(220, 680, out_back(I.at('january', .5))):
        g.card(-120, -110, 240, 230, '#F3ECFF', 24)
        g.rrect(-120, -110, 240, 60, 24); g.fill('#FF3B5C')
        g.text(0, -66, 'JAN', 40, '#FFFFFF')
        g.text(0, 70, '15', 96, '#2A1352')
    with g.at(220, 950, out_back(I.at('noon', .5))):
        g.circle(0, 0, 90); g.fill('#F3ECFF'); g.circle(0, 0, 90); g.stroke('#6A3BC2', 8)
        g.ctx.move_to(0, 0); g.ctx.line_to(0, -60); g.ctx.move_to(0, 0); g.ctx.line_to(30, 52); g.stroke('#14062A', 10)


def s6(g, u, I):     # a wave up to 40 feet high (reports vary)
    building(g, 620, 1100, 260, 460, BRICK[1], I.t)
    p = I.at('forty', 1.0)
    top = lerp(1060, 760, ease(clamp(I.at('wave', 1.2) * .5 + p * .5)))
    goo(g, 40, top, 640, 1180, I.t, wav=26)
    g.ctx.move_to(570, 1100); g.ctx.line_to(570, lerp(1100, 700, p)); g.stroke(GREEN, 8)
    with g.at(450, 640, out_back(p)):
        g.pill(0, 0, 340, 80, '#2A1352', '15 to 40 FT?', GREEN, 40)


def s7(g, u, I):     # 35 mph speedometer
    goo(g, 40, 1090, 940, 1180, I.t, wav=10)
    for k in range(6):
        ph = (I.t * 1.5 + k / 6) % 1
        x = 900 - ph * 800
        g.ctx.move_to(x, 1120 + k * 8); g.ctx.line_to(x + 120, 1120 + k * 8); g.stroke('#C07A3A', 6, a=.5)
    cx, cy = CX, 900
    g.ctx.arc(cx, cy, 230, math.pi, 2 * math.pi); g.stroke('#2A1352', 50, cap=0)
    p = ease(prog(I.t, I.word('moved'), I.word('hour') + .4))
    g.ctx.arc(cx, cy, 230, math.pi, math.pi + p * math.pi * 35 / 60); g.stroke('#FF7A3A', 50, cap=0)
    ang = math.pi + p * math.pi * 35 / 60
    g.ctx.move_to(cx, cy); g.ctx.line_to(cx + math.cos(ang) * 200, cy + math.sin(ang) * 200); g.stroke('#FFFFFF', 12)
    g.circle(cx, cy, 24); g.fill('#FFFFFF')
    g.counter(cx, cy + 100, 0, 35, p, '{:.0f} mph', 80, GREEN)


def s8(g, u, I):     # 21 lives lost: candles and a plaque (respectful)
    with g.at(CX, 760, out_back(I.at('twenty', .6))):
        g.card(-280, -150, 560, 300, '#2A1E3A', 30, border='#B9A5E8')
        g.text(0, -30, '21', 130, '#F3ECFF')
        g.text(0, 60, 'lives lost', 44, '#D9C9FF', which='body')
        g.text(0, 115, 'about 150 hurt', 34, '#B9A5E8', which='body', a=I.at('hundred', .5))
    p = ease(prog(I.t, I.word('lost'), I.word('hurt') + .5))
    for k in range(21):
        if k / 21 <= p:
            candle(g, 140 + (k % 11) * 70, 1050 + (k // 11) * 110, I.t, h=60)


def s9(g, u, I):     # why so deadly? a 2016 Harvard team points to the cold
    with g.at(CX, 700, out_back(I.at('why', .5))):
        g.qmark(0, 60, 180, GREEN, a=.9)
    q = I.at('harvard', .6)
    with g.at(CX, 1020, out_back(q)):
        g.card(-330, -140, 660, 270, '#1E0B3F', 30, border='#6A3BC2')
        g.rrect(-260, -60, 180, 160, 16); g.fill('#DDE6FF', .25)
        goo(g, -260, 10, -80, 100, I.t, wav=4)
        g.text(-170, -80, 'TEST TANK', 26, '#FFFFFF')
        g.rrect(40, -100, 30, 170, 15); g.fill('#F3ECFF'); g.circle(55, 80, 30); g.fill('#3AA0FF')
        g.rrect(45, 0, 20, 80, 10); g.fill('#3AA0FF')
        snowflake(g, 200, -30, 50, I.at('cold', .5))
        g.text(180, 90, '2016', 44, GREEN)


def lerp_col(p):
    return '#FF6A4A' if p < .5 else '#6AB8FF'


def s10(g, u, I):    # cooled and grew much thicker
    p = ease(prog(I.t, I.word('cooled'), I.word('thicker') + .4))
    for k in range(10):
        ph = (I.t * .3 + k / 10) % 1
        snowflake(g, 120 + k * 80, 560 + ph * 300, 16, .6 * p)
    with g.at(330, 720, 1, rot=.9):
        g.rrect(-90, -120, 180, 240, 40); g.fill('#B9A5E8')
        g.rrect(-40, -170, 80, 60, 14); g.fill('#B9A5E8')
    w = lerp(14, 70, p)
    g.ctx.move_to(420, 790); g.ctx.curve_to(440, 900, 450 - w * .2, 1000, 450, 1090)
    g.stroke(MOL[0], w)
    g.ellipse(450, 1110, lerp(60, 200, p), lerp(14, 40, p)); g.fill(MOL[1])
    # thermometer falling from warm to cold (no number: the study says 'much thicker', not by how much)
    g.rrect(720, 640, 44, 300, 22); g.fill('#F3ECFF')
    g.circle(742, 960, 40); g.fill(lerp_col(p))
    lvl = lerp(660, 900, p)
    g.rrect(732, lvl, 20, 950 - lvl, 10); g.fill(lerp_col(p))
    g.text(742, 1060, 'WARM' if p < .5 else 'COLD', 40, '#FFFFFF')
    g.text(742, 1110, 'thicker', 40, '#E0A060', which='body', a=clamp(p * 2 - 1))


def s11(g, u, I):    # harder to escape, harder to rescue: a boot stuck, a rope thrown
    goo(g, 40, 980, 940, 1180, I.t, wav=10)
    p = I.at('escape', .6)
    with g.at(330, 1010, 1, rot=-.15 + .05 * math.sin(I.t * 3)):
        g.rrect(-50, -160, 100, 170, 20); g.fill('#3A2A4A')
        g.rrect(-50, -20, 140, 50, 20); g.fill('#3A2A4A')
    for k in range(3):
        g.ctx.arc(330, 860, 60 + k * 26, -2.6, -1.4); g.stroke(GREEN, 5, a=.6 * p)
    q = I.at('rescue', .8)
    g.ctx.move_to(900, 640); g.ctx.curve_to(780, 700, 700, 820, lerp(900, 640, q), lerp(640, 960, q)); g.stroke('#E8D2A0', 10, a=q)
    with g.at(lerp(900, 640, q), lerp(640, 960, q), 1, alpha=q):
        g.circle(0, 0, 50); g.stroke('#FF5A5A', 22)
        g.circle(0, 0, 50); g.stroke('#FFFFFF', 22, dash=[20, 32])


def s12(g, u, I):    # the company blamed a bomb: a newspaper
    with g.at(CX, 860, out_back(I.at('company', .5)), rot=-.04):
        g.card(-330, -260, 660, 520, '#EDE6D6', 12)
        g.text(0, -190, 'THE DAILY', 36, '#2A2A2A')
        g.ctx.move_to(-300, -160); g.ctx.line_to(300, -160); g.stroke('#2A2A2A', 4)
        g.text(0, -60, 'A BOMB?', 110, '#2A2A2A', a=I.at('bomb', .5))
        for k in range(5):
            g.ctx.move_to(-280, 20 + k * 40); g.ctx.line_to(280 - (k % 2) * 120, 20 + k * 40); g.stroke('#8A8A8A', 8)


def s13(g, u, I):    # 1925: the inquiry blamed the weak tank
    with g.at(300, 880, out_back(I.at('but', .5))):
        g.card(-190, -230, 380, 460, '#EDE6D6', 16)
        g.text(0, -150, '1925', 64, '#2A2A2A')
        for k in range(4):
            g.ctx.move_to(-140, -80 + k * 40); g.ctx.line_to(140, -80 + k * 40); g.stroke('#8A8A8A', 8)
        g.text(0, 150, 'NEGLIGENT', 42, '#B01E3A', a=I.at('inquiry', .5))
    p = I.at('tank', .8)
    with g.at(0, 0, 1, alpha=clamp(I.at('weak', .4) * 2)):
        tank(g, 700, 1100, 220, 400, I.t, cracks=p)
    with g.at(700, 620, out_back(p)):
        g.pill(0, 0, 260, 72, GREEN, 'WEAK TANK', '#14062A', 36)


def s14(g, u, I):    # the harbor stayed brown until summer
    p = I.at('summer', 1.0)
    from core.gfx import mix
    c0 = mix('#6A3A1A', '#2A5A9A', p)
    c1 = mix('#3A1A08', '#123A6A', p)
    g.rrect(40, 900, 900, 280, 30); g.paint(g.vgrad(900, 1180, [(0, c0), (1, c1)]))
    building(g, 80, 900, 160, 200, BRICK[0], I.t)
    building(g, 260, 900, 120, 150, BRICK[2], I.t)
    with g.at(650, 960 + 8 * math.sin(I.t * 1.5)):
        g.poly([(-120, 0), (120, 0), (90, 50), (-90, 50)]); g.fill('#E8E0F5')
        g.ctx.move_to(0, 0); g.ctx.line_to(0, -170); g.stroke('#E8E0F5', 8)
        g.poly([(6, -160), (100, -20), (6, -20)]); g.fill('#F3ECFF')
    if p > 0:
        g.sun(780, 640, 60, I.t)
    else:
        g.moon(780, 640, 40)
    with g.at(CX, 620, out_back(I.at('until', .5))):
        g.pill(0, 0, 260, 72, '#2A1352', 'MONTHS', GREEN, 38)


def s15(g, u, I):    # question: back to the poster
    s0(g, u + 4, I)
    with g.at(CX, 660, out_back(prog(u, .3, .8))):
        g.qmark(0, 0, 200, GREEN, a=.85)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15])}
