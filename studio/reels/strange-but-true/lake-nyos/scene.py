"""Strange But True #8: Lake Nyos, the lake that exploded. Visual zone y 520-1180, centre x 490.
Respectful: no bodies, no gore. Lives lost are shown as quiet lights; the numbers are the sourced round figures."""
import math
import random

import mascots
from core.gfx import ease, out_back, prog, lerp, clamp, shade, mix

CX = 490
GREEN = '#39FF88'
LILAC = '#B48CFF'
FOG = '#D8E6F0'
LAKE, LAKE_D = '#2A5A8A', '#14304F'
HILL, HILL_D = '#2E2448', '#1C1630'
RUST = '#B5402A'


def S(v):
    """Keep a scale above zero: cairo cannot draw through a zero-scale matrix."""
    return max(.001, v)


# ------------------------------------------------------------------ helpers
def hills(g, y=900, col=HILL, col2=HILL_D):
    g.ctx.move_to(40, y + 40)
    g.ctx.curve_to(160, y - 120, 300, y - 160, 400, y - 40)
    g.ctx.curve_to(460, y + 20, 540, y + 20, 600, y - 50)
    g.ctx.curve_to(700, y - 170, 840, y - 120, 940, y + 20)
    g.ctx.line_to(940, 1180); g.ctx.line_to(40, 1180); g.ctx.close_path()
    g.paint(g.vgrad(y - 170, 1180, [(0, col), (1, col2)]))


def crater_lake(g, x, y, w, h, t, col=LAKE, col2=LAKE_D):
    g.ellipse(x, y + 10, w + 40, h + 24); g.fill('#3A2E58')
    g.ellipse(x, y, w, h); g.paint(g.vgrad(y - h, y + h, [(0, col), (1, col2)]))
    for k in range(3):
        g.ctx.move_to(x - w * .6 + k * 40, y - 4 + k * 10)
        g.ctx.line_to(x - w * .2 + k * 50 + 10 * math.sin(t + k), y - 4 + k * 10)
        g.stroke('#FFFFFF', 3, .15)


def cloud_puff(g, x, y, r, a, col=FOG):
    for k, (dx, dy, rr) in enumerate(((0, 0, 1), (-.8, .25, .7), (.8, .2, .75), (-.4, -.35, .65), (.45, -.3, .6))):
        g.circle(x + dx * r, y + dy * r, rr * r)
    g.fill(col, a)


def gas_flow(g, path, t, p, a=.5, r=60):
    """Puffs of pale gas along a list of points, revealed up to p (0..1)."""
    n = len(path)
    for k in range(int(p * (n - 1)) + 1):
        x, y = path[k]
        wob = 6 * math.sin(t * 1.5 + k)
        g.glow(x + wob, y, r * 1.6, '#C8F5DC', a * .35)
        cloud_puff(g, x + wob, y, r * (.8 + .2 * math.sin(t + k)), a * .7 * (.6 + .4 * (k / max(1, n - 1))), '#DDEFF5')


def hut(g, x, y, s=1.0, lit=1.0):
    with g.at(x, y, s):
        g.rrect(-50, -60, 100, 60, 4); g.fill('#5A3A2A')
        g.poly([(-66, -56), (0, -110), (66, -56)]); g.fill('#3A2418')
        g.rrect(-14, -40, 28, 40, 3); g.fill('#FFD27A', .75 * lit)


def fountain(g, x, y, h, t, a=1.0):
    """A column of water and foam rising h px from (x, y)."""
    if h <= 1:
        return
    g.ctx.move_to(x - 40, y)
    g.ctx.curve_to(x - 30, y - h * .5, x - 50 + 8 * math.sin(t * 5), y - h * .9, x, y - h)
    g.ctx.curve_to(x + 50 + 8 * math.sin(t * 4), y - h * .9, x + 30, y - h * .5, x + 40, y)
    g.ctx.close_path()
    g.paint(g.vgrad(y - h, y, [(0, '#FFFFFF'), (1, '#9FC8E8')]))
    R = random.Random(3)
    for k in range(10):
        f = (t * .8 + k / 10) % 1
        g.circle(x + R.uniform(-60, 60), y - h * (1 - f * .3) + f * 40, 10 + 8 * R.random()); g.fill('#FFFFFF', a * (1 - f) * .8)


def bubbles(g, x0, y0, x1, y1, t, n=26, seed=2, col='#CFE8FF', a=.8, rise=1.0):
    R = random.Random(seed)
    for k in range(n):
        bx = R.uniform(x0, x1); sp = R.uniform(.2, .5) * rise
        f = (t * sp + R.random()) % 1
        g.circle(bx + 5 * math.sin(t * 2 + k), lerp(y1, y0, f), 5 + 6 * R.random()); g.stroke(col, 3, a * (1 - .6 * f))


def pill(g, x, y, w, text, p, size=34, col='#2A1352', tcol=GREEN, h=70):
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p))):
        g.pill(0, 0, w, h, col, text, tcol, size)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: a crater lake at night, a foam column and a pale cloud spilling over
    g.moon(200, 600, 34)
    hills(g, 930)
    crater_lake(g, 470, 920, 210, 46, I.t)
    fountain(g, 470, 915, 300, I.t)
    path = [(560, 900), (650, 930), (730, 980), (800, 1040), (860, 1100)]
    gas_flow(g, path, I.t, 1.0, a=.35, r=70)
    gas_flow(g, [(380, 900), (300, 940), (220, 1000), (150, 1070)], I.t + 2, 1.0, a=.3, r=60)
    hut(g, 820, 1150, .7, .6)
    hut(g, 160, 1160, .6, .6)
    g.ctx.move_to(940, 760); g.ctx.curve_to(860, 750, 800, 770, 760, 790); g.stroke('#3A2418', 12)
    mascots.draw(g, 'hoot', 820, 720, 150, I.t, 'wow' if I.line == 0 and u > 1.5 else 'idle', look=(-1, .3))


def s1(g, u, I):          # not lava: gas
    p = I.at('lava', .5)
    with g.at(290, 860, S(out_back(p))):
        g.card(-150, -170, 300, 340, '#2A1352', 36, border='#5A3A8A')
        g.poly([(-90, 90), (0, -60), (90, 90)]); g.fill('#5A3A3A')
        g.ctx.move_to(-20, -40); g.ctx.curve_to(-30, 10, 10, 40, -10, 90); g.stroke('#FF7A3A', 14)
        g.text(0, 140, 'LAVA', 34, '#FFFFFF')
        g.cross(0, 10, 2.0, '#FF3B5C')
    q = I.at('invisible', .9)
    with g.at(690, 860, S(out_back(I.at('invisible', .5)))):
        g.card(-150, -170, 300, 340, '#2A1352', 36, border=GREEN)
        cloud_puff(g, 0, 0, 70, .25 + .45 * (1 - q) + .15 * math.sin(I.t * 2))
        g.text(0, 140, 'GAS', 34, GREEN)
    pill(g, 690, 1120, 280, 'INVISIBLE', q, 32)


def s2(g, u, I):          # the night of August 21
    g.moon(760, 620, 40)
    hills(g, 960)
    for x in (180, 300, 420):
        hut(g, x, 1140, .8)
    with g.at(650, 880, S(out_back(I.at('august', .5)))):
        g.card(-130, -120, 260, 250, '#F3ECFF', 26)
        g.rrect(-130, -120, 260, 64, 26); g.fill('#7A3AC8')
        g.text(0, -74, 'AUGUST', 34, '#FFFFFF')
        g.text(0, 40, '21', 96, '#2A1352')
        g.text(0, 100, '1986', 34, '#6A5A8A')


def s3(g, u, I):          # villagers hear a rumble from the hills
    hills(g, 880)
    for x in (200, 330, 460, 590):
        hut(g, x, 1150, .9)
    p = I.at('rumble', 1.0)
    for k in range(4):
        f = (I.t * .6 + k / 4) % 1
        g.ctx.new_sub_path(); g.ctx.arc(780, 760, 40 + 220 * f, math.pi * .7, math.pi * 1.15)
        g.stroke('#FFD27A', 6, .7 * p * (1 - f))
    pill(g, 260, 660, 240, '~9:30 PM', I.at('villagers', .5), 36)


def s4(g, u, I):          # cross-section: deep water full of CO2 bursts upward
    g.rrect(100, 560, 780, 600, 36); g.paint(g.vgrad(560, 1160, [(0, '#2E6A9A'), (.5, LAKE_D), (1, '#0A1A2A')]))
    g.ctx.move_to(100, 600); g.ctx.line_to(880, 600); g.stroke('#BFE6FF', 5, .6)
    p = I.at('burst', 1.0)
    bubbles(g, 150, 640, 830, 1130, I.t, n=40, rise=1 + 3 * p)
    g.ctx.move_to(120, 900); g.ctx.line_to(860, 900); g.stroke(LILAC, 4, .5 * (1 - p), dash=[14, 10])
    with g.at(CX, 1060, S(out_back(I.at('carbon', .5)))):
        g.pill(0, 0, 240, 72, '#2A1352', 'CO2', GREEN, 40)
    if p > 0:
        g.glow(CX, 620, 300 * p, '#FFFFFF', .3 * p)


def s5(g, u, I):          # a column of water and foam, perhaps 300 ft
    hills(g, 1000)
    crater_lake(g, 470, 1010, 230, 46, I.t)
    h = 420 * ease(prog(I.t, I.word('water'), I.word('shot') + .8))
    fountain(g, 470, 1005, h, I.t)
    g.ctx.move_to(760, 1000); g.ctx.line_to(760, 600); g.stroke(GREEN, 5, dash=[14, 10])
    for y in (1000, 600):
        g.ctx.move_to(740, y); g.ctx.line_to(780, y); g.stroke(GREEN, 5)
    with g.at(770, 560, S(out_back(I.at('perhaps', .5)))):
        g.rrect(-130, -44, 260, 88, 30); g.fill('#1E0B3F', .9)
        g.text(0, 14, '~300 ft?', 44, GREEN)


def s6(g, u, I):          # carbon dioxide is heavier than air: a balance tips
    p = I.at('heavier', .8)
    with g.at(CX, 900, 1.3, rot=.22 * ease(p)):
        g.rrect(-330, -8, 660, 16, 8); g.fill('#B8A8D8')
        with g.at(-250, -8):
            g.ellipse(0, -80, 90, 70); g.fill('#7AA8D8', .5)
            g.text(0, -66, 'AIR', 36, '#FFFFFF')
        with g.at(250, -8):
            cloud_puff(g, 0, -80, 64, .9, '#C8D0E0')
            g.text(0, -62, 'CO2', 36, '#14062A')
    g.poly([(CX - 60, 1060), (CX, 910), (CX + 60, 1060)]); g.fill('#5A4A7A')
    pill(g, CX, 1120, 380, 'HEAVIER THAN AIR', p, 32)


def s7(g, u, I):          # the cloud hugs the ground and rolls down the valleys
    g.ctx.move_to(40, 700); g.ctx.curve_to(250, 690, 380, 820, 520, 960)
    g.ctx.curve_to(640, 1070, 780, 1100, 940, 1110); g.ctx.line_to(940, 1180); g.ctx.line_to(40, 1180); g.ctx.close_path()
    g.paint(g.vgrad(690, 1180, [(0, HILL), (1, HILL_D)]))
    crater_lake(g, 150, 700, 110, 22, I.t)
    for x, y in ((700, 1090), (820, 1104)):
        hut(g, x, y, .7, .5)
    p = ease(prog(I.t, I.word('hugged'), I.word('valleys') + .8))
    path = [(lerp(180, 900, k / 11), 0) for k in range(12)]
    path = [(x, 700 + (x - 150) * .5 if x < 520 else 960 + (x - 520) * .35) for x, _ in path]
    path = [(x, y - 30) for x, y in path]
    gas_flow(g, path, I.t, p, a=.45, r=46)
    g.arrow(300, 640, 560, 880, GREEN, 8)


def s8(g, u, I):          # up to 16 miles from the lake
    g.card(100, 560, 780, 600, '#1E1A34', 36, border='#4A3A7A')
    R = random.Random(4)
    for k in range(6):
        a = k * math.tau / 6 + .4
        g.ctx.move_to(CX, 860)
        g.ctx.curve_to(CX + math.cos(a) * 100, 860 + math.sin(a) * 60, CX + math.cos(a + .3) * 200, 860 + math.sin(a + .3) * 160,
                       CX + math.cos(a + .2) * 300, 860 + math.sin(a + .2) * 230)
        g.stroke('#3A3060', 18)
    g.ellipse(CX, 860, 40, 26); g.fill(LAKE)
    p = ease(prog(I.t, I.word('spread'), I.word('away') + .3))
    g.circle(CX, 860, 280 * p); g.fill(FOG, .12)
    g.circle(CX, 860, 280 * p); g.stroke(GREEN, 5, dash=[16, 12])
    g.ctx.move_to(CX, 860); g.ctx.line_to(CX + 280 * p, 860); g.stroke(GREEN, 5)
    pill(g, CX + 140, 820, 200, '16 MI', I.at('sixteen', .5), 34)
    g.text(CX, 940, 'LAKE NYOS', 26, '#FFFFFF', which='body')


def s9(g, u, I):          # about 1,700 lives lost: quiet lights in rows
    R = random.Random(9)
    p = prog(u, .2, 3.2)
    n = 120
    for k in range(n):
        x = 150 + (k % 15) * 49
        y = 610 + (k // 15) * 46
        f = clamp(p * 1.3 - k / n)
        g.glow(x, y, 22, '#FFD27A', .4 * f)
        g.circle(x, y, 7); g.fill('#FFE7A8', f * (.7 + .3 * math.sin(I.t * 2 + k)))
    with g.at(CX, 1120, S(out_back(I.at('seventeen', .5)))):
        g.pill(0, 0, 420, 76, '#2A1352', 'ABOUT 1,700 LIVES', GREEN, 34)
    pill(g, CX, 1030, 400, '+ THOUSANDS OF ANIMALS', I.at('thousands', .5), 24, col='#1E0B3F', tcol='#FFFFFF', h=56)


def s10(g, u, I):         # dawn: the lake has turned deep red
    g.rrect(40, 560, 900, 620, 30); g.paint(g.vgrad(560, 1180, [(0, '#6A4A8A'), (.45, '#C88A9A'), (1, '#2A1E3A')]))
    g.sun(760, 820, 46, I.t)
    hills(g, 960, '#3A2E50', '#221A34')
    p = I.at('red', 1.2)
    crater_lake(g, 470, 990, 250, 52, I.t, mix(LAKE, RUST, p), mix(LAKE_D, '#6A1E14', p))


def s11(g, u, I):         # iron-rich bottom water churns up and rusts
    g.rrect(100, 560, 780, 600, 36); g.paint(g.vgrad(560, 1160, [(0, '#8A3A2A'), (.5, '#3A2A3A'), (1, '#1A1420')]))
    p = prog(I.t, I.word('iron'), I.word('rusted') + .5)
    R = random.Random(6)
    for k in range(30):
        x = R.uniform(140, 840)
        f = clamp(p * 1.4 - R.random() * .4)
        y = lerp(1120, 640, f)
        g.circle(x + 8 * math.sin(I.t + k), y, 7); g.fill(mix('#7A8AA0', '#D9643A', f))
    g.ctx.move_to(100, 600); g.ctx.line_to(880, 600); g.stroke('#FFB08A', 5, .7)
    pill(g, 280, 1100, 200, 'IRON', I.at('iron', .5), 34)
    pill(g, 680, 660, 200, 'RUST', I.at('rusted', .5), 34, col='#5A1E14', tcol='#FFB08A')


def s12(g, u, I):         # a volcanic crater; gas seeps in from below
    g.rrect(100, 560, 780, 600, 36); g.paint(g.vgrad(560, 1160, [(0, '#2A2448'), (1, '#140C24')]))
    g.ctx.move_to(100, 760); g.ctx.curve_to(260, 620, 330, 640, 360, 760)
    g.ctx.curve_to(400, 900, 580, 900, 620, 760); g.ctx.curve_to(650, 640, 720, 620, 880, 760)
    g.ctx.line_to(880, 1160); g.ctx.line_to(100, 1160); g.ctx.close_path(); g.paint(g.vgrad(620, 1160, [(0, '#4A3A5A'), (1, '#2A1E34')]))
    g.ctx.move_to(370, 770); g.ctx.curve_to(410, 880, 570, 880, 610, 770); g.ctx.close_path(); g.fill(LAKE)
    g.ellipse(CX, 1110, 220, 50); g.paint(g.rgrad(CX, 1110, 220, [(0, '#FF7A3A'), (1, '#6A1E14')]))
    p = I.at('seeps', 1.0)
    for k in range(5):
        x = 380 + k * 55
        g.ctx.move_to(x, 1080); g.ctx.curve_to(x + 20, 1000, x - 20, 940, x + 5, 860); g.stroke('#3A2E48', 6)
        f = (I.t * .5 + k / 5) % 1
        g.circle(lerp(x, x + 5, f), lerp(1070, 850, f), 7); g.fill(FOG, .8 * p)
    pill(g, 300, 640, 300, 'VOLCANIC CRATER', I.at('volcanic', .5), 26)


def s13(g, u, I):         # a shaken soda bottle
    p = I.at('shaken', .5)
    shake = math.sin(I.t * 30) * 8 * p
    with g.at(CX + shake, 1150, 1.25, rot=shake * .01):
        g.ctx.move_to(-90, 0); g.ctx.line_to(-90, -300); g.ctx.curve_to(-90, -380, -30, -400, -30, -460)
        g.ctx.line_to(30, -460); g.ctx.curve_to(30, -400, 90, -380, 90, -300); g.ctx.line_to(90, 0); g.ctx.close_path()
        g.fill('#6ACF9A', .55)
        g.rrect(-36, -500, 72, 44, 10); g.fill('#FF3B5C')
        g.rrect(-90, -240, 180, 90, 0); g.fill('#F3ECFF')
        g.text(0, -180, 'CO2', 40, '#2A1352')
    bubbles(g, CX - 70, 680, CX + 70, 1100, I.t, n=30, rise=1 + 3 * p, col='#FFFFFF')


def s14(g, u, I):         # pipes slowly vent the gas
    hills(g, 960)
    crater_lake(g, 470, 1000, 250, 52, I.t)
    g.rrect(420, 985, 100, 22, 6); g.fill('#C8C0D8')
    g.rrect(462, 900, 16, 90, 4); g.fill('#E8E0F0')
    h = 120 + 20 * math.sin(I.t * 3)
    fountain(g, 470, 900, h * I.at('pipes', .8), I.t, .6)
    pill(g, 260, 660, 320, 'DEGASSING PIPES', I.at('vent', .5), 26)
    with g.at(760, 660, S(out_back(I.at('risk', .5)))):
        g.circle(0, 0, 50); g.fill('#2A1352'); g.check(0, 0, 1.2, GREEN)


def s15(g, u, I):         # only two recorded: Monoun 1984, Nyos 1986
    for k, (x, name, yr) in enumerate(((290, 'MONOUN', '1984'), (690, 'NYOS', '1986'))):
        q = I.at('two', .5) if k == 1 else I.at('only', .5)
        with g.at(x, 860, S(out_back(q))):
            g.card(-170, -200, 340, 400, '#1E1A34', 36, border=GREEN if k else LILAC)
            g.ellipse(0, -40, 110, 40); g.fill(LAKE)
            cloud_puff(g, 30, -90, 40, .4)
            g.text(0, 90, name, 40, '#FFFFFF')
            g.text(0, 150, yr, 36, GREEN if k else LILAC)


def s16(g, u, I):         # question: back to the poster
    s0(g, u + 4, I)
    with g.at(CX, 640, S(out_back(prog(u, .3, .8)))):
        g.pill(0, 0, 480, 90, '#2A1352', 'A LAKE DID THIS?', GREEN, 44)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16])}
