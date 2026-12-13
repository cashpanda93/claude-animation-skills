"""Mindblown Minute pilot: You're taller in the morning. Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, wobble

CX = 490
Y = '#FFD700'
BLUE = '#5CE1FF'
SHIRT = '#FF6B4A'


def ruler(g, x, y0, y1, hi=None, a=1.0):
    g.rrect(x - 34, y1, 68, y0 - y1, 14)
    g.paint(g.lgrad(x - 34, 0, x + 34, 0, [(0, '#FFF6CC'), (1, '#FFD84D')]))
    n = int((y0 - y1) / 24)
    for i in range(n + 1):
        yy = y0 - i * 24
        g.ctx.move_to(x - 34, yy); g.ctx.line_to(x - (4 if i % 5 else -8), yy)
    g.stroke('#7A5A00', 4, a)
    if hi is not None:
        g.ctx.move_to(x - 70, hi); g.ctx.line_to(x + 70, hi); g.stroke('#FFFFFF', 7, a)


def vertebra(g, x, y, w=210, h=70):
    g.rrect(x - w / 2, y - h / 2, w, h, 22)
    g.paint(g.lgrad(0, y - h / 2, 0, y + h / 2, [(0, '#FFF8EA'), (1, '#D8CDB8')]))
    g.ellipse(x + w * .55, y, 34, 20); g.fill('#E9DFCB')


def disc(g, x, y, w=200, h=34, wet=1.0):
    g.ellipse(x, y, w / 2, h / 2)
    g.paint(g.rgrad(x - w * .15, y - h * .2, w * .6, [(0, (.75, .95, 1, 1)), (.6, (.25, .7, 1, 1)), (1, (.1, .4, .85, 1))]))
    if wet > .5:
        g.ellipse(x - w * .2, y - h * .15, w * .12, h * .15); g.fill('#FFFFFF', .6)


def spine(g, x, top, n, squash=0.0, glow=0.0):
    """Stack of n vertebrae; squash 0..1 flattens the discs."""
    y = top
    dh = lerp(40, 20, squash)
    for i in range(n):
        vertebra(g, x, y)
        y += 35 + dh / 2
        if i < n - 1:
            if glow:
                g.glow(x, y, 160, BLUE, .35 * glow)
            disc(g, x, y, 200 + squash * 30, dh)
            y += dh / 2 + 35


def s0(g, u, I):          # poster: person + ruler + sun + Spark
    g.sun(800, 640, 60, I.t)
    ruler(g, 640, 1160, 600, hi=lerp(640, 630, ease(prog(u, .5, 1.5))))
    g.person(420, 1160, 520, SHIRT, t=I.t)
    mascots.draw(g, 'spark', 200, 760, 230, I.t, 'wow' if u > 1.2 else 'idle')
    p = I.at('taller')
    if p > 0:
        g.arrow(740, 700, 740, lerp(700, 610, p), Y, 10, 30, a=p)


def s1(g, u, I):          # morning vs night, gap of up to an inch
    for i, (x, sky) in enumerate(((290, 'sun'), (690, 'moon'))):
        g.card(x - 170, 560, 340, 600, '#0A2A6E', 40, border='#2F6BFF')
        if sky == 'sun':
            g.sun(x + 90, 640, 34, I.t)
        else:
            g.moon(x + 90, 640, 34)
        sh = 1.0 if i == 0 else lerp(1.0, .93, I.at('inch', .8))
        g.person(x - 20, 1130, 460 * sh, SHIRT, t=I.t)
        g.ctx.move_to(x + 95, 1130 - 460 * sh * 1.02); g.ctx.line_to(x + 150, 1130 - 460 * sh * 1.02)
        g.stroke(Y, 6)
    p = I.at('inch', .5)
    if p > 0:
        with g.at(690, 520, out_back(p)):
            g.pill(0, 0, 300, 76, Y, '-2.5 cm', '#0A1A40', 40)


def s2(g, u, I):          # the spine glows inside a silhouette
    g.person(CX, 1170, 620, '#1C3F94', skin='#2E5BC4', hair='#1C3F94', t=I.t, a=.9)
    p = I.at('spine', .6)
    with g.at(CX, 760, lerp(.6, 1, ease_out(p)), alpha=clamp(p * 2)):
        g.glow(0, 120, 280, Y, .4)
        spine(g, 0, -40, 5)


def s3(g, u, I):          # close-up: discs between bones, water droplets
    with g.at(CX, 600, 1.5):
        spine(g, 0, 0, 3, glow=I.at('disc', .5))
    p = I.at('water', .5)
    for k in range(6):
        a = p * clamp(math.sin(u * 2 + k) * .5 + .7)
        g.droplet(CX - 250 + k * 100, 980 + wobble(I.t, .6, 12, k * .3), 18, BLUE, a)


def s4(g, u, I):          # gravity squeezes: arrows press down, discs flatten
    sq = I.at('squeez', 1.2)
    with g.at(CX, 640, 1.4):
        spine(g, 0, 0, 3, squash=sq)
    for k in range(3):
        y = 560 + (u * 120 + k * 60) % 120
        g.arrow(CX - 260 + k * 260, y - 40, CX - 260 + k * 260, y + 40, Y, 12, 34, a=.9)
    g.text(CX, 1150, 'GRAVITY', 70, '#FFFFFF', a=.9)


def s5(g, u, I):          # water seeps out
    with g.at(CX, 640, 1.4):
        spine(g, 0, 0, 3, squash=1)
    p = I.at('seep', .3)
    for k in range(10):
        ph = (u * .6 + k / 10) % 1
        side = -1 if k % 2 else 1
        x = CX + side * (170 + ph * 230)
        y = 730 + (k % 3) * 120 + ph * 80
        g.droplet(x, y, 16, BLUE, p * (1 - ph))


def s6(g, u, I):          # discs add up to about a foot: tall spine with bracket
    with g.at(CX - 40, 560, .62):
        y = 0
        for i in range(8):
            vertebra(g, 0, y); y += 52
            if i < 7:
                g.glow(0, y, 150, BLUE, .3 * I.at('add', .5)); disc(g, 0, y, 200, 34); y += 52
    p = I.at('foot', .6)
    x = CX + 150
    g.ctx.move_to(x, 560); g.ctx.line_to(x + 30, 560); g.ctx.line_to(x + 30, lerp(560, 1120, p)); g.ctx.line_to(x, lerp(560, 1120, p))
    g.stroke(Y, 8)
    if p > .7:
        with g.at(x + 150, 840, out_back(prog(p, .7, 1))):
            g.pill(0, 0, 220, 84, Y, '~30 cm', '#0A1A40', 44)


def bed(g, u, I, wake=0.0):
    g.moon(800, 620, 50)
    for k in range(6):
        g.sparkle(150 + k * 130, 600 + (k % 2) * 60, 9, '#FFFFFF', .5 + .5 * math.sin(I.t * 2 + k))
    g.rrect(140, 940, 720, 120, 30); g.fill('#3A55B8')
    g.rrect(140, 1050, 30, 110, 10); g.fill('#26387A'); g.rrect(830, 1050, 30, 110, 10); g.fill('#26387A')
    g.rrect(170, 880, 150, 80, 36); g.fill('#FFFFFF')
    g.person(800, 930, 520, SHIRT, t=I.t, pose='lie')
    g.rrect(380, 860, 480, 110, 40); g.fill('#6E8BFF')


def s7(g, u, I):
    bed(g, u, I)
    mascots.draw(g, 'spark', 150, 1090, 150, I.t, 'sleep')
    for k in range(3):
        ph = (u * .5 + k / 3) % 1
        g.text(360 + ph * 80, 820 - ph * 160, 'z', 60 + k * 10, '#FFFFFF', a=math.sin(ph * math.pi))


def s8(g, u, I):          # discs soak water back up
    with g.at(CX, 620, 1.35):
        spine(g, 0, 0, 3, squash=1 - I.at('soak', 1.4), glow=I.at('soak', .5))
    p = I.at('water', .3)
    for k in range(10):
        ph = 1 - (u * .6 + k / 10) % 1
        side = -1 if k % 2 else 1
        g.droplet(CX + side * (170 + ph * 230), 700 + (k % 3) * 120 + ph * 60, 16, BLUE, p * (1 - ph))


def s9(g, u, I):          # sunrise, back to full height
    r = ease(prog(u, 0, 1.2))
    g.sun(780, lerp(1000, 650, r), 60, I.t)
    ruler(g, 640, 1160, 600, hi=630)
    g.person(420, 1160, lerp(480, 520, I.at('full', .7)), SHIRT, t=I.t)
    if I.at('full', .4) > 0:
        g.check(760, 900, 1.6 * out_back(I.at('full', .4)), '#5CFF9D')


def s10(g, u, I):         # gravity off: stars, floating astronaut in a space window
    g.card(70, 540, 840, 640, '#030820', 56, border='#2F6BFF')
    g.glow(700, 700, 300, '#8C5CFF', .25)
    for k in range(40):
        x, y = (k * 197) % 780 + 100, 570 + (k * 131) % 580
        g.circle(x, y, 2 + k % 3); g.fill('#FFFFFF', .4 + .4 * math.sin(I.t * 3 + k))
    p = I.at('gravity', .8)
    with g.at(CX, 1000 - p * 60, 1, rot=math.sin(I.t) * .15 * p):
        g.person(0, 0, 420, '#F2F2F2', hair='#F2F2F2', t=I.t, pose='float' if p > .3 else 'stand')


def s11(g, u, I):         # up to 3% taller
    s10(g, u + 3, I)
    p = I.at('three', .9)
    with g.at(CX, 740, out_back(prog(p, 0, .6))):
        g.glow(0, -40, 240, Y, .3)
        g.counter(0, 0, 0, 3, p, '+{:.0f}%', 200, Y, outline='#02061A', ow=12)


def s12(g, u, I):         # about two inches for a six-footer
    ruler(g, 380, 1160, 580, hi=lerp(640, 590, I.at('two', .8)))
    g.person(610, 1160, 520, '#F2F2F2', hair='#F2F2F2', t=I.t)
    with g.at(250, 640, out_back(I.at('two', .5))):
        g.pill(0, 0, 260, 84, Y, '+5 cm', '#0A1A40', 44)
    with g.at(780, 1000, out_back(I.at('six', .5))):
        g.pill(0, 0, 230, 70, '#2F6BFF', '6 ft', '#FFFFFF', 38)


def s13(g, u, I):         # back on Earth
    rise = ease(prog(u, 0, 1.4))
    x, y = CX, lerp(1500, 1150, rise)
    g.glow(x, y, 520, '#3DA0FF', .35)
    g.circle(x, y, 380)
    g.paint(g.rgrad(x - 120, y - 160, 520, [(0, '#7FD3FF'), (.6, '#1E7BD8'), (1, '#0B3A86')]))
    for dx, dy, r in ((-120, -200, 90), (90, -120, 70), (-20, -60, 60)):
        g.ellipse(x + dx, y + dy, r * 1.4, r * .8); g.fill('#3CC47A', .9)
    g.person(CX, lerp(820, 790, rise), 300, '#F2F2F2', hair='#F2F2F2', t=I.t)


def s14(g, u, I):         # the question: clock morning vs night, Spark thinking
    for x, lab, icon in ((290, 'MORNING', 'sun'), (690, 'NIGHT', 'moon')):
        g.card(x - 160, 600, 320, 360, '#0A2A6E', 40, border='#2F6BFF')
        (g.sun(x, 740, 50, I.t) if icon == 'sun' else g.moon(x, 740, 50))
        g.text(x, 900, lab, 48, '#FFFFFF')
    mascots.draw(g, 'spark', CX, 1080, 190, I.t, 'think')
    g.qmark(CX + 130, 1010, 90, Y, a=.5 + .5 * math.sin(I.t * 4))


SHOTS = {0: s0, 1: s1, 2: s2, 3: s3, 4: s4, 5: s5, 6: s6, 7: s7, 8: s8, 9: s9, 10: s10, 11: s11, 12: s12, 13: s13, 14: s14}
