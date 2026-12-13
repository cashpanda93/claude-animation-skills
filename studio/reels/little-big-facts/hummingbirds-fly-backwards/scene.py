"""Little Big Facts #10: hummingbirds can fly backwards. Sunny flower garden. Visual zone y 520-1180, centre x 490."""
import math
import random

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, mix

CX = 490
NAVY = '#0B2A55'
YELLOW = '#FFD93D'
MINT = '#7FE0C2'
GREEN = '#2FB37A'
TEAL = '#1E8C8C'
RUBY = '#E8405A'
PINK = '#FF7FB0'
PETAL = '#F0475E'


def S(v):
    """Keep a scale above zero: cairo cannot draw through a zero-scale matrix."""
    return max(.001, v)


def label(g, x, y, text, p, w=340, col=YELLOW, size=40):
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p))):
        g.pill(0, 0, w, 80, col, text, NAVY, size)


# ------------------------------------------------------------------ setting
def garden(g, t, top='#8FD3FF', bot='#E6F7FF', ground=1100, flowers=True):
    g.ctx.rectangle(-200, -200, 1480, 2320)
    g.paint(g.vgrad(0, ground, [(0, top), (1, bot)]))
    for k in range(3):
        g.cloud((140 + k * 330 + t * 12) % 1220 - 110, 610 + (k % 2) * 60, .75, '#FFFFFF', .85)
    g.ctx.move_to(-200, ground - 30)
    for x in range(-200, 1301, 40):
        g.ctx.line_to(x, ground - 80 - 40 * math.sin(x * .005 + .4))
    g.ctx.line_to(1300, 2200); g.ctx.line_to(-200, 2200); g.ctx.close_path(); g.fill('#A8DC8A')
    g.ctx.rectangle(-200, ground, 1480, 1200)
    g.paint(g.vgrad(ground, 1600, [(0, '#8FD47A'), (1, '#5DAE52')]))
    if flowers:
        R = random.Random(4)
        for k in range(9):
            x = 40 + k * 110 + R.uniform(-20, 20)
            daisy(g, x, ground + 30 + R.uniform(0, 50), .5, (PINK, YELLOW, '#FFFFFF', '#B58CFF')[k % 4], t + k)


def daisy(g, x, y, s, col, t=0.0):
    with g.at(x, y, s):
        g.ctx.move_to(0, 0); g.ctx.line_to(0, -60); g.stroke('#3E9A45', 8)
        for k in range(6):
            a = k * math.tau / 6 + .2 * math.sin(t)
            g.ellipse(math.cos(a) * 22, -60 + math.sin(a) * 22, 16, 16)
        g.fill(col)
        g.circle(0, -60, 12); g.fill('#FFB43A')


def trumpet(g, x, y, s, t, col=PETAL, rot=0.0, drip=0.0):
    """A red trumpet flower on a stem; (x, y) = stem base. The flower mouth points left."""
    with g.at(x, y, s):
        g.ctx.move_to(0, 0); g.ctx.curve_to(10, -120, -10, -240, 0, -330); g.stroke('#3E9A45', 14)
        for side in (-1, 1):
            with g.at(0, -120 - (side + 1) * 40, 1, rot=side * .9):
                g.ellipse(side * 50, 0, 55, 20); g.fill('#4FB050')
        with g.at(0, -330, 1, rot=rot + .05 * math.sin(t * 1.5)):
            g.ctx.move_to(10, -18); g.ctx.line_to(-110, -50); g.ctx.curve_to(-130, -40, -130, 40, -110, 50)
            g.ctx.line_to(10, 18); g.ctx.close_path()
            g.paint(g.lgrad(-120, 0, 10, 0, [(0, mix(col, '#FFFFFF', .2)), (1, mix(col, '#000000', .2))]))
            g.ellipse(-112, 0, 22, 52); g.fill(mix(col, '#000000', .25))
            g.ellipse(-112, 0, 12, 34); g.fill('#FFE07A', .8)
            g.ctx.move_to(10, -18); g.ctx.curve_to(30, -30, 40, -10, 34, 0); g.ctx.curve_to(40, 10, 30, 30, 10, 18); g.fill('#3E9A45')
            if drip > 0:
                g.droplet(-118, 70 + 30 * drip, 9, '#FFE58A', a=1 - drip)


# ------------------------------------------------------------------ the hummingbird
def wing(g, ang, a=1.0, col='#BFEFE0'):
    with g.at(0, 0, 1, rot=ang, alpha=a):
        g.ctx.move_to(0, 0); g.ctx.curve_to(30, -40, 70, -150, 40, -190); g.ctx.curve_to(10, -160, -20, -70, 0, 0)
        g.fill(col)
        g.ctx.move_to(4, -10); g.ctx.curve_to(30, -60, 50, -140, 40, -185); g.stroke('#FFFFFF', 3, .7)


def bird(g, x, y, s, t, tilt=-.5, flap=1.0, blur=True, face=1, open_beak=0.0, look='open'):
    """A hummingbird; (x, y) = body centre; faces right (face=1) or left (face=-1)."""
    with g.at(x, y, 1):
        with g.at(0, 0, s, sx=s * face, rot=0):
            with g.at(0, 0, 1, rot=tilt):
                # tail
                g.poly([(-80, 10), (-170, -10), (-150, 20), (-178, 34), (-80, 34)]); g.fill(TEAL)
                g.poly([(-90, 14), (-150, 6), (-140, 22)]); g.fill('#0F5E5E')
                # wings behind
                if blur:
                    for k in range(5):
                        wing(g, -1.6 + k * .55, .18, '#DFF8F0')
                ph = math.sin(t * 28) * flap
                with g.at(-6, -16, 1):
                    wing(g, -.9 + ph * .9, .95)
                # body
                g.ctx.move_to(-95, 20); g.ctx.curve_to(-70, -50, 40, -60, 70, -10); g.ctx.curve_to(80, 30, -10, 60, -95, 20)
                g.paint(g.lgrad(0, -50, 0, 40, [(0, GREEN), (1, TEAL)]))
                g.ctx.move_to(-60, 26); g.ctx.curve_to(-20, 10, 40, 20, 66, 6); g.ctx.curve_to(40, 40, -20, 44, -60, 26); g.fill('#EAF7EF')
                # head
                g.circle(82, -22, 44); g.paint(g.rgrad(70, -40, 60, [(0, '#5FD39A'), (1, GREEN)]))
                with g.at(76, 12, 1, rot=-.35):
                    g.ellipse(0, 0, 24, 11); g.fill(RUBY)
                    g.ellipse(-4, -3, 10, 4); g.fill('#FF8FA0', .8)
                # beak
                g.ctx.move_to(118, -26); g.ctx.line_to(250, -14 - 10 * open_beak); g.ctx.line_to(120, -14); g.ctx.close_path(); g.fill('#2A2A2A')
                if open_beak > 0:
                    g.ctx.move_to(118, -12); g.ctx.line_to(246, -6 + 8 * open_beak); g.stroke('#2A2A2A', 4)
                # eye
                if look == 'happy':
                    g.ctx.new_sub_path(); g.ctx.arc(90, -32, 11, math.pi * 1.1, math.pi * 1.9); g.stroke('#1A1A1A', 5)
                else:
                    g.circle(90, -32, 12); g.fill('#1A1A1A')
                    g.circle(94, -36, 4); g.fill('#FFFFFF')


def trail(g, x0, y0, x1, y1, p, col='#FFFFFF', n=7):
    for k in range(n):
        f = k / n * p
        g.circle(lerp(x0, x1, f), lerp(y0, y1, f) + 6 * math.sin(k * 1.7), 6 + k * 1.2); g.fill(col, .25 + .5 * k / n)


def curved_arrow(g, x, y, r, a0, a1, col, w=14, p=1.0):
    if p <= 0:
        return
    a1 = lerp(a0, a1, p)
    g.ctx.new_sub_path(); g.ctx.arc_negative(x, y, r, a0, a1) if a1 < a0 else g.ctx.arc(x, y, r, a0, a1)
    g.stroke(col, w)
    ex, ey = x + math.cos(a1) * r, y + math.sin(a1) * r
    d = -1 if a1 < a0 else 1
    tx, ty = -math.sin(a1) * d, math.cos(a1) * d
    nx, ny = math.cos(a1), math.sin(a1)
    g.poly([(ex + tx * 30, ey + ty * 30), (ex + nx * 22, ey + ny * 22), (ex - nx * 22, ey - ny * 22)]); g.fill(col)


def hum_waves(g, x, y, t, p, col=NAVY):
    for k in range(3):
        r = 60 + k * 40 + (t * 60) % 40
        g.ctx.new_sub_path(); g.ctx.arc(x, y, r, -.6, .6); g.stroke(col, 8, p * (1 - k / 3) * .8)


def stopwatch(g, x, y, r, t, p):
    with g.at(x, y, 1):
        g.rrect(-18, -r - 34, 36, 26, 8); g.fill(NAVY)
        g.circle(0, 0, r); g.fill('#FFFFFF')
        g.circle(0, 0, r); g.stroke(NAVY, 12)
        for k in range(12):
            a = k * math.tau / 12
            g.ctx.move_to(math.cos(a) * r * .78, math.sin(a) * r * .78); g.ctx.line_to(math.cos(a) * r * .9, math.sin(a) * r * .9)
        g.stroke(NAVY, 5)
        a = -math.pi / 2 + p * math.tau
        g.ctx.move_to(0, 0); g.ctx.line_to(math.cos(a) * r * .75, math.sin(a) * r * .75); g.stroke(RUBY, 8)
        g.circle(0, 0, 10); g.fill(NAVY)


def dime(g, x, y, r):
    g.circle(x, y, r); g.paint(g.rgrad(x - r * .3, y - r * .3, r * 1.4, [(0, '#F4F6F8'), (1, '#A9B2BC')]))
    g.circle(x, y, r * .85); g.stroke('#8F99A4', 3)
    g.text(x, y + r * .22, 'DIME', r * .5, '#5E6873')


def scale(g, x, y, s, tilt, t, left=None, right=None):
    """A balance; positive tilt drops the right pan."""
    with g.at(x, y, s):
        g.poly([(-60, 0), (60, 0), (20, -200), (-20, -200)]); g.fill('#C98A52')
        g.rrect(-90, -10, 180, 24, 10); g.fill('#9A6436')
        with g.at(0, -210, 1, rot=tilt):
            g.rrect(-260, -10, 520, 20, 10); g.fill('#9A6436')
            for side, fn in ((-1, left), (1, right)):
                with g.at(side * 240, 0, 1, rot=-tilt):
                    g.ctx.move_to(0, 0); g.ctx.line_to(-70, 110); g.ctx.move_to(0, 0); g.ctx.line_to(70, 110); g.stroke(NAVY, 4)
                    g.ellipse(0, 112, 100, 22); g.fill('#E8EEF5'); g.ellipse(0, 112, 100, 22); g.stroke(NAVY, 4)
                    if fn:
                        fn()
        g.circle(0, -210, 16); g.fill(YELLOW)


def flap_pip(g, x, y, size, t, speed=1.0):
    """Pip flapping both arms."""
    s = size / 300
    a = math.sin(t * 9 * speed) * .7
    mascots.draw(g, 'pip', x, y, size, t, 'wow')
    for side in (-1, 1):
        with g.at(x + side * 72 * s, y + 90 * s, 1, rot=side * (-.5 + a)):
            g.ellipse(side * 62 * s, 0, 66 * s, 22 * s); g.fill('#E5661A')
            g.circle(side * 122 * s, 0, 20 * s); g.fill('#FFF1DC')
    for side in (-1, 1):
        for k in range(2):
            g.ctx.new_sub_path(); g.ctx.arc(x + side * 150 * s, y + 90 * s, (60 + k * 30) * s, -.5 if side > 0 else math.pi - .5, .5 if side > 0 else math.pi + .5)
            g.stroke('#FFFFFF', 6, .7)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: a hummingbird hovers at a trumpet flower, a big backwards arrow
    garden(g, I.t)
    trumpet(g, 800, 1130, 1.1, I.t)
    p = I.at('backwards', .9, line=0) if I.line == 0 else 1
    bx = 470 - 50 * p
    trail(g, bx + 260, 860, bx + 60, 840, .4 + .6 * p)
    bird(g, bx, 840 + 8 * math.sin(I.t * 3), 1.25, I.t, tilt=-.45)
    curved_arrow(g, 560, 830, 230, -.25, -2.75, YELLOW, 18, 1)
    mascots.draw(g, 'pip', 160, 1060, 200, I.t, 'wow')


def s1(g, u, I):          # Pip says hi; a hummingbird zips in
    garden(g, I.t)
    trumpet(g, 830, 1130, .9, I.t)
    mascots.draw(g, 'pip', 300, 960, 420 * S(out_back(prog(u, 0, .6))), I.t, 'wave')
    p = ease(prog(I.t, I.word('meet') - .3, I.word('hummingbird') + .3))
    bird(g, lerp(1150, 660, p), 700 + 10 * math.sin(I.t * 3), .75, I.t, tilt=-.35)
    label(g, 640, 1180, 'HUMMINGBIRD', I.at('hummingbird', .5), 360, MINT, 36)


def s2(g, u, I):          # the only bird that truly flies backwards
    garden(g, I.t, top='#B5E3FF')
    trumpet(g, 830, 1130, 1.0, I.t)
    p = ease(prog(I.t, I.word('truly') - .2, I.word('backwards') + .6))
    bx = lerp(560, 300, p)
    trail(g, 560, 820, bx + 40, 820, p, '#FFFFFF')
    bird(g, bx, 820 + 8 * math.sin(I.t * 3), 1.0, I.t, tilt=-.3)
    with g.at(lerp(560, 300, p) - 60, 1000):
        g.arrow(220, 0, 0, 0, YELLOW, 16, 44)
    label(g, 340, 620, 'ONLY BIRD!', I.at('only', .5), 300, YELLOW, 38)
    label(g, 420, 1150, 'BACKWARDS', I.at('backwards', .5), 320, MINT, 36)


def s3(g, u, I):          # up, down, sideways, and even still
    garden(g, I.t, top='#9FD8FF')
    cx, cy = CX, 830
    st = I.at('still', .6)
    wob = (1 - st)
    dx = wob * 60 * math.sin(I.t * 2.2)
    dy = wob * 60 * math.cos(I.t * 1.7)
    for k, (word, ang) in enumerate((('up', -math.pi / 2), ('down', math.pi / 2), ('sideways', 0), ('sideways', math.pi))):
        q = I.at(word, .5)
        if q > 0:
            x0, y0 = cx + math.cos(ang) * 170, cy + math.sin(ang) * 170
            x1, y1 = cx + math.cos(ang) * (170 + 110 * q), cy + math.sin(ang) * (170 + 110 * q)
            g.arrow(x0, y0, x1, y1, (YELLOW, PINK, MINT, MINT)[k], 16, 44, a=1 - st * .6)
    bird(g, cx + dx, cy + dy, .85, I.t, tilt=-.35)
    if st > 0:
        with g.at(cx, cy, S(out_back(st))):
            g.circle(0, 0, 200); g.stroke('#FFFFFF', 8, .8, dash=[18, 14])
    label(g, 760, 1150, 'HOVER!', st, 240, YELLOW, 40)


def s4(g, u, I):          # wings flap so fast they hum
    garden(g, I.t, top='#B5E3FF')
    bird(g, 420, 820, 1.35, I.t, tilt=-.3, flap=1.4)
    h = I.at('humming', .6)
    hum_waves(g, 700, 760, I.t, clamp(I.at('fast', .6) + h))
    with g.at(780, 640, S(out_back(h))):
        g.pill(0, 0, 260, 90, '#FFFFFF', None)
        g.text(0, 22, 'hmmmm!', 46, NAVY)
    label(g, 420, 1160, 'SUPER FAST', I.at('fast', .5), 320, MINT, 36)


def s5(g, u, I):          # that's how they got their name
    garden(g, I.t, top='#9FD8FF')
    bird(g, 260, 760, .8, I.t, tilt=-.35)
    p = I.at('name', .6)
    with g.at(CX + 40, 960, S(out_back(prog(u, 0, .5))), rot=-.06):
        g.rrect(-330, -70, 660, 140, 30); g.fill('#FFFFFF')
        g.rrect(-330, -70, 660, 140, 30); g.stroke(NAVY, 6)
        g.text(0, 26, '*HUM*MINGBIRD', 66, NAVY, accent=mix('#E8405A', '#E8405A', 0))
        if p > 0:
            g.rrect(-300, -52, lerp(0, 200, p), 104, 22); g.stroke(YELLOW, 10)
    for k in range(4):
        a = k * math.tau / 4 + I.t
        g.sparkle(CX - 160 + math.cos(a) * 140, 960 + math.sin(a) * 90, 14, YELLOW, p)


def s6(g, u, I):          # more than fifty flaps every second: a stopwatch and a counter
    garden(g, I.t, top='#B5E3FF')
    q = prog(I.t, I.word('flap') - .2, I.word('second') + .3)
    bird(g, 300, 830, 1.0, I.t, tilt=-.3, flap=1.4)
    stopwatch(g, 740, 770, 130, I.t, q)
    with g.at(740, 1010, S(out_back(I.at('fifty', .5)))):
        g.pill(0, 0, 240, 100, YELLOW, None)
        g.text(0, 30, '%d+' % int(lerp(0, 50, ease_out(clamp(q * 1.2)))), 70, NAVY)
    label(g, 740, 1150, '1 SECOND', I.at('second', .5), 250, MINT, 36)


def s7(g, u, I):          # can you flap that fast? Pip tries
    garden(g, I.t, top='#CFEFFF')
    sp = 1 + 1.5 * I.at('fast', 1.0)
    flap_pip(g, 360, 900, 380, I.t, sp)
    bird(g, 760, 700, .6, I.t, tilt=-.3, look='happy')
    label(g, 360, 1170, 'TRY IT!', I.at('try', .5), 240, YELLOW, 42)


def s8(g, u, I):          # all that flying makes them hungry: an energy meter runs low
    garden(g, I.t, top='#B5E3FF')
    bird(g, 360, 820, 1.05, I.t, tilt=-.25)
    p = ease(prog(I.t, I.word('flying'), I.word('hungry') + .4))
    with g.at(780, 850):
        g.rrect(-60, -200, 120, 380, 30); g.fill('#FFFFFF')
        g.rrect(-60, -200, 120, 380, 30); g.stroke(NAVY, 8)
        h = lerp(340, 60, p)
        g.rrect(-42, 160 - h, 84, h, 20); g.fill(mix('#4CD07D', '#F0475E', p))
        g.rrect(-20, -222, 40, 22, 6); g.fill(NAVY)
    label(g, 360, 1150, 'HUNGRY!', I.at('hungry', .5), 260, PINK, 40)


def s9(g, u, I):          # sip sweet nectar from flowers all day long
    garden(g, I.t, top='#9FD8FF')
    flowers = ((300, 1140, .85, PETAL), (560, 1150, .7, '#FF8A3D'), (820, 1140, .8, '#B58CFF'))
    for k, (x, y, s, c) in enumerate(flowers):
        trumpet(g, x, y, s, I.t + k, c, drip=((I.t * .8 + k * .3) % 1))
    # the bird visits each flower in turn
    k = int((I.u * .6) % 3)
    f = (I.u * .6) % 1
    x, y, s, c = flowers[k]
    mx = x - 130 * s - 220 * .7
    my = y - 330 * s - 10
    nx, ny = flowers[(k + 1) % 3][0] - 130 * flowers[(k + 1) % 3][2] - 154, flowers[(k + 1) % 3][1] - 330 * flowers[(k + 1) % 3][2] - 10
    mv = ease(clamp((f - .6) / .4))
    bird(g, lerp(mx, nx, mv), lerp(my, ny, mv) - 60 * math.sin(mv * math.pi), .7, I.t, tilt=-.2)
    label(g, CX, 640, 'SWEET NECTAR', I.at('nectar', .5), 380, YELLOW, 38)


def s10(g, u, I):         # the bee hummingbird can weigh less than a dime
    garden(g, I.t, top='#CFEFFF')
    p = I.at('dime', .8)
    tilt = lerp(0, .22, ease(p))
    scale(g, CX, 1120, 1.3, tilt, I.t,
          left=lambda: bird(g, 0, 70, .36, I.t, tilt=-.1, blur=False, flap=0, look='happy'),
          right=lambda: dime(g, 0, 88, 34))
    label(g, CX, 640, 'BEE HUMMINGBIRD', I.at('bee', .5), 420, MINT, 34)
    with g.at(760, 1180, S(out_back(p))):
        g.pill(0, 0, 300, 80, YELLOW, 'SO LIGHT!', NAVY, 40)


def s11(g, u, I):         # question: if you could fly backwards, where would you zoom?
    garden(g, I.t, top='#B5E3FF')
    mascots.draw(g, 'pip', 220, 1010, 300, I.t, 'think')
    bird(g, 520, 680, .55, I.t, tilt=-.3, face=-1)
    spots = ((620, 850), (830, 700), (820, 990))
    for k, (x, y) in enumerate(spots):
        with g.at(x, y + 10 * math.sin(I.t * 2 + k), S(out_back(prog(u, .3 + k * .35, .8 + k * .35)))):
            g.circle(0, 0, 90); g.fill('#FFFFFF')
            if k == 0:
                g.moon(0, 0, 50, '#F4E7A8', '#FFFFFF')
            elif k == 1:
                g.cloud(0, 6, .6, '#9FD8FF')
            else:
                daisy(g, 0, 50, 1.1, PINK, I.t)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11])}
