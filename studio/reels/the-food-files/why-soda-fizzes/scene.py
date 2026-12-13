"""The Food Files #10: why soda fizzes. Warm kitchen. Visual zone y 520-1180, centre x 490."""
import math
import random

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, mix

CX = 490
INK = '#3A1608'
RED = '#E6392B'
ORANGE = '#FF8A1F'
COLA = '#8A3A1E'
COLA_L = '#C2672E'
LIME = '#9BD84A'
COOL = '#3FA9F5'
CREAM = '#FFF6E8'
GLASS = '#DFF3FF'


def S(v):
    """Keep a scale above zero: cairo cannot draw through a zero-scale matrix."""
    return max(.001, v)


def label(g, x, y, text, p, w=320, col=INK, tcol='#FFFFFF', size=38):
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p))):
        g.pill(0, 0, w, 76, col, text, tcol, size)


def counter_top(g, y=1100):
    g.rrect(90, y, 800, 70, 24); g.paint(g.vgrad(y, y + 70, [(0, '#C98A52'), (1, '#9A6436')]))


def bubble(g, x, y, r, a=1.0):
    g.circle(x, y, r); g.fill('#FFFFFF', .25 * a)
    g.circle(x, y, r); g.stroke('#FFFFFF', max(1.5, r * .18), .85 * a)
    g.circle(x - r * .35, y - r * .35, r * .25); g.fill('#FFFFFF', .9 * a)


def co2(g, x, y, s, rot=0.0, a=1.0):
    """A carbon dioxide molecule: dark carbon between two red oxygens."""
    with g.at(x, y, s, rot=rot, alpha=a):
        g.ctx.move_to(-46, 0); g.ctx.line_to(46, 0); g.stroke('#FFFFFF', 10)
        for dx in (-46, 46):
            g.blob(dx, 0, 24, '#E8453A')
        g.blob(0, 0, 28, '#3A3A3A')


def bottle_path(g, h=520, w=200):
    g.ctx.move_to(-w * .18, -h)
    g.ctx.line_to(-w * .18, -h * .86)
    g.ctx.curve_to(-w * .2, -h * .72, -w / 2, -h * .68, -w / 2, -h * .5)
    g.ctx.line_to(-w / 2, -24); g.ctx.curve_to(-w / 2, 0, -w / 2 + 24, 0, -w / 2 + 30, 0)
    g.ctx.line_to(w / 2 - 30, 0); g.ctx.curve_to(w / 2 - 24, 0, w / 2, 0, w / 2, -24)
    g.ctx.line_to(w / 2, -h * .5); g.ctx.curve_to(w / 2, -h * .68, w * .2, -h * .72, w * .18, -h * .86)
    g.ctx.line_to(w * .18, -h); g.ctx.close_path()


def bottle(g, x, y, s, t, cap=0.0, fizz=0.0, level=.8, dissolved=0.0, seed=3, label_text='FIZZ'):
    """A clear soda bottle; (x, y) = bottom centre. cap 0..1 lifts the cap off, fizz 0..1 bubbles."""
    h, w = 520, 200
    with g.at(x, y, s):
        g.shadow(0, 4, w * .6, 16, .3)
        g.ctx.save(); bottle_path(g, h, w); g.ctx.clip()
        g.ctx.rectangle(-w, -h * level, w * 2, h * level + 10)
        g.paint(g.lgrad(-w / 2, 0, w / 2, 0, [(0, COLA_L), (.5, COLA), (1, '#5E220F')]))
        R = random.Random(seed)
        for k in range(int(26 * fizz)):
            ph = (t * R.uniform(.4, .8) + R.random()) % 1
            bubble(g, R.uniform(-w * .38, w * .38), lerp(-10, -h * level, ph), R.uniform(4, 10), fizz)
        for k in range(int(8 * dissolved)):
            co2(g, R.uniform(-w * .32, w * .32), R.uniform(-h * level * .9, -30), .35, R.uniform(0, 3) + t * .5, dissolved * .8)
        g.ctx.restore()
        bottle_path(g, h, w); g.fill(GLASS, .25)
        bottle_path(g, h, w); g.stroke('#FFFFFF', 6, .9)
        g.ctx.move_to(-w * .34, -h * .48); g.ctx.line_to(-w * .34, -60); g.stroke('#FFFFFF', 10, .5)
        g.rrect(-w / 2, -h * .42, w, h * .2, 4); g.fill(RED)
        g.text(0, -h * .32 + 18, label_text, 46, '#FFFFFF')
        if cap < 0:
            return
        cx_ = lerp(0, 190, cap)
        cy_ = -h - 150 * math.sin(math.pi * min(cap, 1)) + (h - 4) * cap * cap
        with g.at(cx_, cy_, 1, rot=lerp(0, math.pi * 1.5, cap)):
            g.rrect(-w * .22, -40, w * .44, 44, 8); g.fill(RED)
            for k in range(6):
                g.ctx.move_to(-w * .2 + k * w * .08, -36); g.ctx.line_to(-w * .2 + k * w * .08, 0); g.stroke('#B32A1E', 3)


def glass(g, x, y, s, t, level=.75, fizz=1.0, streams=False, foam=0.0, seed=5, tilt=0.0):
    """A tumbler of cola; (x, y) = bottom centre."""
    w0, w1, h = 150, 200, 300
    with g.at(x, y, s, rot=tilt):
        g.shadow(0, 4, w1 * .55, 14, .3)
        def path():
            g.ctx.move_to(-w1 / 2, -h); g.ctx.line_to(w1 / 2, -h); g.ctx.line_to(w0 / 2, 0); g.ctx.line_to(-w0 / 2, 0); g.ctx.close_path()
        g.ctx.save(); path(); g.ctx.clip()
        top = -h * level
        g.ctx.rectangle(-w1, top, w1 * 2, h); g.paint(g.vgrad(top, 0, [(0, COLA_L), (1, COLA)]))
        R = random.Random(seed)
        if streams:
            for k, sx in enumerate((-40, 10, 45)):
                for i in range(7):
                    ph = (t * .9 + i / 7 + k * .3) % 1
                    bubble(g, sx + 3 * math.sin(i + t * 3), lerp(-14, top + 8, ph), 5 + 4 * ph, fizz)
        else:
            for k in range(int(18 * fizz)):
                ph = (t * R.uniform(.4, .8) + R.random()) % 1
                bubble(g, R.uniform(-w0 * .42, w0 * .42), lerp(-10, top, ph), R.uniform(3, 8), fizz)
        if foam > 0:
            for k in range(9):
                g.circle(-w1 * .45 + k * w1 * .11, top - 4 + 4 * math.sin(k * 2 + t * 3), 14 * foam); g.fill('#FFF3DF')
        g.ctx.restore()
        path(); g.fill(GLASS, .22)
        path(); g.stroke('#FFFFFF', 6, .9)
        g.ctx.move_to(-w1 * .36, -h * .9); g.ctx.line_to(-w0 * .34, -20); g.stroke('#FFFFFF', 8, .45)


def spray(g, x, y, t, p, seed=2):
    """Foam erupting upward from (x, y)."""
    R = random.Random(seed)
    for k in range(36):
        ph = (t * R.uniform(.9, 1.4) + R.random()) % 1
        hgt = 420 * p * ph
        sp = 60 + 120 * ph
        g.circle(x + R.uniform(-1, 1) * sp * p, y - hgt, (10 + 14 * (1 - ph)) * p); g.fill('#FFF3DF', .95 * (1 - ph * .6))
    g.ctx.move_to(x - 20, y); g.ctx.curve_to(x - 30, y - 200 * p, x - 10, y - 330 * p, x, y - 400 * p)
    g.ctx.curve_to(x + 10, y - 330 * p, x + 30, y - 200 * p, x + 20, y); g.fill(COLA_L, .9 * p)


def thermometer(g, x, y, s, level, col):
    with g.at(x, y, s):
        g.rrect(-26, -220, 52, 250, 26); g.fill('#FFFFFF')
        g.rrect(-26, -220, 52, 250, 26); g.stroke(INK, 6)
        g.circle(0, 50, 44); g.fill(col)
        g.circle(0, 50, 44); g.stroke(INK, 6)
        h = 40 + 170 * clamp(level)
        g.rrect(-12, 30 - h, 24, h + 10, 12); g.fill(col)


def pump(g, x, y, s, t, p):
    """A factory gas tank with a pressure gauge, hose to the left."""
    with g.at(x, y, s):
        g.rrect(-80, -330, 160, 330, 60); g.paint(g.lgrad(-80, 0, 80, 0, [(0, '#C9D2DA'), (1, '#8E9AA6')]))
        g.text(0, -150, 'CO2', 44, INK)
        g.circle(0, -380, 60); g.fill('#FFFFFF'); g.circle(0, -380, 60); g.stroke(INK, 8)
        a = math.pi * (.8 + 1.4 * p) + .05 * math.sin(t * 20) * p
        g.ctx.move_to(0, -380); g.ctx.line_to(math.cos(a) * 46, -380 + math.sin(a) * 46); g.stroke(RED, 7)
        g.circle(0, -380, 8); g.fill(INK)


def lock(g, x, y, s):
    with g.at(x, y, s):
        g.ctx.new_sub_path(); g.ctx.arc(0, -30, 34, math.pi, 0); g.stroke(INK, 14)
        g.rrect(-50, -30, 100, 80, 16); g.fill(ORANGE)
        g.circle(0, 0, 10); g.fill(INK)


def hiss_lines(g, x, y, p, t):
    for k in range(5):
        a = -math.pi / 2 + (k - 2) * .35
        r0 = 20 + 24 * ((t * 3 + k * .2) % 1)
        g.ctx.move_to(x + math.cos(a) * r0, y + math.sin(a) * r0)
        g.ctx.line_to(x + math.cos(a) * (r0 + 34), y + math.sin(a) * (r0 + 34))
        g.stroke('#FFFFFF', 8, p)


def magnifier(g, x, y, r, rot=-.6):
    with g.at(x, y, 1, rot=rot):
        g.rrect(-14, r, 28, r * 1.1, 12); g.fill('#7A5230')
    g.circle(x, y, r); g.stroke(INK, 14)
    g.circle(x, y, r - 7); g.stroke('#FFFFFF', 4, .6)


def candy(g, x, y, r, t):
    g.circle(x, y, r); g.paint(g.rgrad(x - r * .3, y - r * .3, r * 1.4, [(0, '#FFFFFF'), (1, '#E2E6EA')]))
    R = random.Random(9)
    for k in range(10):
        a = R.uniform(0, math.tau); d = R.uniform(0, r * .8)
        g.circle(x + math.cos(a) * d, y + math.sin(a) * d, r * .09); g.fill('#B8C0C8')


def tongue(g, x, y, s):
    with g.at(x, y, s):
        g.ctx.move_to(-180, -60); g.ctx.curve_to(-200, 120, -100, 240, 0, 240); g.ctx.curve_to(100, 240, 200, 120, 180, -60)
        g.ctx.close_path(); g.paint(g.lgrad(0, -60, 0, 240, [(0, '#FF9AA8'), (1, '#E86A80')]))
        g.ctx.move_to(0, -40); g.ctx.line_to(0, 170); g.stroke('#D35A70', 6)
        R = random.Random(3)
        for k in range(22):
            g.circle(R.uniform(-150, 150), R.uniform(-40, 190), R.uniform(5, 9)); g.fill('#FFB8C4', .8)


def mouse(g, x, y, s, t):
    with g.at(x, y, s):
        g.ellipse(0, 0, 70, 46); g.fill('#D9D2CC')
        g.ctx.move_to(-66, 10); g.ctx.curve_to(-120, 20, -130, -30, -100, -50); g.stroke('#E8A0A8', 6)
        g.circle(62, -14, 34); g.fill('#D9D2CC')
        for dx in (40, 76):
            g.circle(dx, -46, 18); g.fill('#D9D2CC'); g.circle(dx, -46, 10); g.fill('#F4B8C0')
        g.circle(74, -18, 5); g.fill(INK)
        g.circle(94, -6, 6); g.fill('#F08090')


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: a closed bottle, a magnifier shows CO2 hiding inside
    counter_top(g, 1110)
    g.glow(470, 860, 360, '#FFE0B0', .6)
    bottle(g, 470, 1110, 1.05, I.t, fizz=.15)
    glass(g, 770, 1110, .9, I.t, streams=True)
    mx, my = 500, 820
    g.ctx.save(); g.circle(mx, my, 125); g.ctx.clip()
    g.circle(mx, my, 125); g.fill(COLA)
    R = random.Random(2)
    for k in range(4):
        a = k * math.tau / 4 + I.t * .4
        co2(g, mx + math.cos(a) * 62, my + math.sin(a) * 58, .72, a + I.t, 1)
    g.ctx.restore()
    magnifier(g, mx, my, 125)
    with g.at(780, 640 + 8 * math.sin(I.t * 2), S(.85 + .15 * (I.at('fizz', .5, line=0) if I.line == 0 else 1))):
        g.circle(0, 0, 80); g.fill('#FFFFFF')
        g.qmark(0, 0, 120, RED)
    mascots.draw(g, 'chef', 170, 990, 220, I.t, 'wow')


def s1(g, u, I):          # carbon dioxide, dissolved right into the drink
    counter_top(g, 1110)
    bottle(g, 680, 1110, 1.0, I.t, dissolved=I.at('dissolved', .8), fizz=.1)
    p = I.at('carbon', .6)
    with g.at(270, 760, S(out_back(p))):
        co2(g, 0, 0, 2.0, .15 * math.sin(I.t * 1.5))
    label(g, 270, 900, 'CARBON DIOXIDE', p, 380, INK, '#FFFFFF', 32)
    label(g, 270, 1010, 'CO2', p, 140, RED, '#FFFFFF', 36)


def s2(g, u, I):          # pushed in under high pressure at the factory
    counter_top(g, 1110)
    p = ease(prog(I.t, I.word('pushed'), I.word('pressure') + .3))
    pump(g, 230, 1110, 1.0, I.t, p)
    g.ctx.move_to(310, 980); g.ctx.curve_to(420, 980, 520, 520, 650, 560); g.stroke('#6E7A86', 22)
    for k in range(6):
        f = (I.t * .9 + k / 6) % 1
        x = lerp(310, 650, f); y = lerp(980, 560, f) - 120 * math.sin(f * math.pi) * .6
        co2(g, x, y, .4, f * 6, p)
    bottle(g, 680, 1110, .95, I.t, dissolved=p, fizz=0)
    label(g, 230, 620, 'HIGH PRESSURE', I.at('pressure', .5), 340, RED, '#FFFFFF', 32)


def s3(g, u, I):          # the sealed lid keeps the pressure trapped
    counter_top(g, 1110)
    bottle(g, CX, 1110, 1.1, I.t, dissolved=1, fizz=0)
    with g.at(CX, 500 + 50, S(out_back(I.at('sealed', .5)))):
        lock(g, 0, 0, 1.0)
    for k in range(4):
        a = k * math.tau / 4 + .4
        g.arrow(CX + math.cos(a) * 200, 860 + math.sin(a) * 200, CX + math.cos(a) * 140, 860 + math.sin(a) * 140, ORANGE, 10, 30, a=I.at('trapped', .5))
    label(g, CX, 1180, 'GAS STAYS DISSOLVED', I.at('stays', .5), 480, INK, '#FFFFFF', 32)


def s4(g, u, I):          # crack it open: the pressure drops, hiss!
    counter_top(g, 1110)
    c = I.at('crack', .7)
    bottle(g, CX, 1110, .95, I.t, cap=c, fizz=I.at('drops', .8), dissolved=1 - I.at('drops', 1.2))
    hiss_lines(g, CX, 1110 - 494, clamp(c * 1.5), I.t)
    with g.at(780, 640, S(out_back(I.at('hiss', .4)))):
        g.rrect(-130, -60, 260, 120, 60); g.fill('#FFFFFF')
        g.text(0, 22, 'HISS!', 60, RED)
    label(g, 200, 760, 'PRESSURE', I.at('pressure', .5), 260, INK, '#FFFFFF', 32)
    with g.at(200, 860, S(out_back(I.at('drops', .5)))):
        g.arrow(0, -30, 0, 70, RED, 18, 50)


def s5(g, u, I):          # the gas escapes as bubbles
    counter_top(g, 1110)
    bottle(g, CX, 1110, 1.1, I.t, cap=1, fizz=1)
    p = I.at('bubbles', .8)
    R = random.Random(4)
    for k in range(18):
        ph = (I.t * R.uniform(.3, .6) + R.random()) % 1
        bubble(g, CX + R.uniform(-160, 160) + 20 * math.sin(I.t * 2 + k), lerp(560, 300 + 200, ph) + 60, R.uniform(10, 26) * (.4 + .6 * p), p * (1 - ph))
    label(g, 230, 900, 'ESCAPING!', I.at('escapes', .5), 260, ORANGE, '#FFFFFF', 34)


def s6(g, u, I):          # bubbles need a place to start: scratches, dust, rough spots
    counter_top(g, 1110)
    glass(g, 330, 1110, 1.1, I.t, streams=True, fizz=.8)
    mx, my = 700, 820
    g.ctx.save(); g.circle(mx, my, 170); g.ctx.clip()
    g.circle(mx, my, 170); g.fill(COLA)
    g.ctx.rectangle(mx - 170, my + 70, 340, 120); g.fill('#E9F6FF', .55)
    R = random.Random(6)
    for k, (word, dx) in enumerate((('scratches', -90), ('dust', 0), ('rough', 90))):
        q = I.at(word, .5)
        x0 = mx + dx
        if k == 0:
            g.ctx.move_to(x0 - 36, my + 80); g.ctx.line_to(x0 + 30, my + 70); g.stroke('#FFFFFF', 7)
            g.ctx.move_to(x0 - 20, my + 90); g.ctx.line_to(x0 + 20, my + 84); g.stroke('#FFFFFF', 5)
        elif k == 1:
            g.circle(x0, my + 64, 10); g.fill('#7A5230'); g.circle(x0 + 14, my + 70, 6); g.fill('#7A5230')
        else:
            for i in range(5):
                g.circle(x0 - 24 + i * 12, my + 70 - (i % 2) * 9, 9); g.fill('#E9F6FF')
        for i in range(4):
            ph = (I.t * .8 + i / 4) % 1
            bubble(g, x0 + 3 * math.sin(i + I.t * 3), lerp(my + 60, my - 150, ph), (4 + 12 * ph) * q, q)
    g.ctx.restore()
    magnifier(g, mx, my, 170, -.4)
    for k, (word, txt) in enumerate((('scratches', 'SCRATCHES'), ('dust', 'DUST'), ('rough', 'ROUGH SPOTS'))):
        label(g, 700, 1040 + k * 0, txt, I.at(word, .4) * (1 - (I.at(('dust', 'rough', 'zzz')[k], .3) if k < 2 else 0)), 300, INK, '#FFFFFF', 32)


def s7(g, u, I):          # bubbles often rise in lines from the same spots
    counter_top(g, 1110)
    glass(g, CX, 1110, 1.75, I.t, level=.8, streams=True)
    for k, sx in enumerate((-40, 10, 45)):
        with g.at(CX + sx * 1.75 * .9, 1110 - 14, S(out_back(I.at('same', .5)))):
            g.circle(0, 0, 12); g.stroke(ORANGE, 5)
    label(g, CX, 600, 'BUBBLE LINES', I.at('lines', .5), 320, INK, '#FFFFFF', 34)


def s8(g, u, I):          # a bumpy candy makes a soda erupt
    counter_top(g, 1110)
    d = ease(prog(I.t, I.word('candy') - .2, I.word('candy') + .5))
    e = I.at('erupt', 1.0)
    bottle(g, CX, 1110, 1.0, I.t, cap=1, fizz=.4 + .6 * e)
    if d < 1:
        candy(g, CX, lerp(520, 640, d), 34, I.t)
    if e > 0:
        spray(g, CX, 1110 - 520, I.t, e)
    with g.at(780, 800, S(out_back(I.at('bumpy', .5)))):
        g.circle(0, 0, 100); g.fill('#FFFFFF')
        candy(g, 0, 0, 70, I.t)
    label(g, 780, 940, 'BUMPY CANDY', I.at('bumpy', .5), 310, INK, '#FFFFFF', 32)
    mascots.draw(g, 'chef', 170, 1000, 180, I.t, 'wow' if e > .2 else 'idle')


def s9(g, u, I):          # cold soda holds its gas; warm soda goes flat faster
    counter_top(g, 1110)
    w = I.at('warm', .6)
    bottle(g, 300, 1110, .9, I.t, cap=1, fizz=1, seed=4)
    for k in range(3):
        with g.at(220 + k * 70, 1080, 1, rot=.3 * k):
            g.rrect(-24, -24, 48, 48, 8); g.fill('#E6F6FF', .9); g.rrect(-24, -24, 48, 48, 8); g.stroke('#FFFFFF', 3)
    thermometer(g, 470, 900, .6, .15, COOL)
    with g.at(0, 0, 1, alpha=clamp(w * 2)):
        bottle(g, 720, 1110, .9, I.t, cap=1, fizz=lerp(1, .15, w), level=.6, seed=7, label_text='FLAT')
        g.sun(860, 640, 44, I.t)
    label(g, 300, 600, 'COLD: FIZZY', I.at('cold', .5), 300, COOL, '#FFFFFF', 32)
    label(g, 720, 600, 'WARM: FLAT', w, 300, RED, '#FFFFFF', 32)


def s10(g, u, I):         # that tingle? it's partly taste: Chef Tomato sips and sparkles
    counter_top(g, 1110)
    glass(g, 720, 1110, 1.0, I.t, fizz=1, foam=.6)
    p = I.at('tingle', .6)
    mascots.draw(g, 'chef', 360, 860, 340, I.t, 'wow' if p > .3 else 'idle')
    R = random.Random(5)
    for k in range(9):
        a = R.uniform(0, math.tau)
        r = R.uniform(150, 230)
        g.sparkle(360 + math.cos(a) * r, 880 + math.sin(a) * r * .8, 14 + 6 * math.sin(I.t * 6 + k), '#FFD34D', p)
    label(g, 360, 1170, 'PARTLY TASTE', I.at('taste', .5), 340, RED, '#FFFFFF', 34)


def s11(g, u, I):         # in mice, sour-sensing taste cells detect carbon dioxide
    counter_top(g, 1110)
    mouse(g, 200, 1060, 1.0, I.t)
    label(g, 200, 960, 'IN MICE', I.at('mice', .5), 200, INK, '#FFFFFF', 32)
    with g.at(640, 800):
        g.circle(0, 0, 220); g.fill('#FFD6DC')
        g.circle(0, 0, 220); g.stroke('#E86A80', 8)
        q = I.at('detect', .8)
        for k in range(5):
            a = k * math.tau / 5
            x, y = math.cos(a) * 110, math.sin(a) * 110
            g.ellipse(x, y, 50, 40); g.fill(mix('#FFB8C4', LIME, q))
            g.ellipse(x, y, 50, 40); g.stroke('#D35A70', 4)
            g.glow(x, y, 60, LIME, .5 * q)
        for k in range(4):
            f = (I.t * .5 + k / 4) % 1
            a = k * math.tau / 4 + .6
            co2(g, math.cos(a) * lerp(260, 60, f), math.sin(a) * lerp(260, 60, f), .45, f * 4, clamp(I.at('carbon', .5) * (1 - f) * 2))
    label(g, 640, 1080, 'SOUR CELLS', I.at('sour', .5), 280, LIME, INK, 34)


def s12(g, u, I):         # pour slowly down the side of the glass
    counter_top(g, 1110)
    p = ease(prog(u, 0, .8))
    r = lerp(-1.2, -2.0, p)
    with g.at(850, 560, .68, rot=r):
        bottle(g, 0, 0, 1.0, I.t, cap=-1, fizz=.2, level=1.0)
    mx, my = 850 + math.sin(r) * 520 * .68, 560 - math.cos(r) * 520 * .68
    if p > .6:
        q = clamp((p - .6) / .4)
        g.ctx.move_to(mx, my); g.ctx.curve_to(mx + 4, my + 60 * q, 552, lerp(my, 820, q), 548, lerp(my, 900, q)); g.stroke(COLA_L, 14)
    glass(g, 420, 1110, 1.2, I.t, level=lerp(.15, .6, ease(prog(u, .6, 4))), tilt=.3, fizz=.5)
    label(g, 200, 760, 'SLOWLY', I.at('slowly', .5), 230, INK, '#FFFFFF', 34)
    label(g, 200, 860, 'DOWN THE SIDE', I.at('side', .5), 330, ORANGE, '#FFFFFF', 30)


def s13(g, u, I):         # question: team super fizzy or team a little flat?
    counter_top(g, 1110)
    mascots.draw(g, 'chef', 490, 720, 200, I.t, 'think')
    glass(g, 260, 1110, 1.05, I.t, fizz=1.2, foam=1, seed=3)
    glass(g, 720, 1110, 1.05, I.t, fizz=.08, level=.6, seed=9)
    label(g, 260, 1180, 'SUPER FIZZY', I.at('fizzy', .5), 300, ORANGE, '#FFFFFF', 32)
    label(g, 720, 1180, 'A LITTLE FLAT', I.at('flat', .5), 320, INK, '#FFFFFF', 32)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13])}
