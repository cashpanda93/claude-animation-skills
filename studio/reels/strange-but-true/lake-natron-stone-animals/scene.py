"""Strange But True #2: Lake Natron, the lake that 'turns animals to stone'. Visual zone y 520-1180, centre x 490.
Respectful: carcasses are shown as pale stone-like statues, never decayed or gory."""
import math
import random

import mascots
from core.gfx import ease, out_back, prog, lerp, clamp, shade, mix

CX = 490
GREEN = '#39FF88'
STONE = '#E6DFD2'
STONE_D = '#B9AFA0'
LAKE = ['#C2185B', '#7A0F3A']        # blood-red water
ROCK = '#2A1838'


def hexc(c):
    return '#%02X%02X%02X' % tuple(int(v * 255) for v in c[:3])


# ------------------------------------------------------------------ helpers
def lake(g, y, t, h=260, red=1.0, x0=40, w=900):
    """Shallow lake band with soft ripples; red=0 pale salty blue, red=1 blood red."""
    g.rrect(x0, y, w, h, 40)
    g.paint(g.vgrad(y, y + h, [(0, mix('#8FC3D3', LAKE[0], red)), (1, mix('#3E6E86', LAKE[1], red))]))
    for k in range(6):
        yy = y + 30 + k * (h - 50) / 6
        xx = x0 + 80 + (k * 137 + t * 30) % (w - 200)
        g.ctx.move_to(xx, yy); g.ctx.line_to(xx + 90, yy)
        g.stroke('#FFFFFF', 4, a=.18)


def rock(g, x, y, w, h, col=ROCK):
    g.smooth([(x - w / 2, y), (x - w * .42, y - h * .7), (x - w * .1, y - h), (x + w * .3, y - h * .85),
              (x + w / 2, y - h * .2), (x + w / 2, y)], close=True)
    g.paint(g.vgrad(y - h, y, [(0, shade(col, .15)), (1, shade(col, -.3))]))


def bird(g, x, y, s, col=STONE, flip=1, head_up=True, stone=True):
    """A perched bird statue (or a live bird if stone=False). (x, y) = feet."""
    with g.at(x, y, s, sx=s * flip, sy=s):
        g.ctx.move_to(-6, 0); g.ctx.line_to(-10, -40); g.ctx.move_to(10, 0); g.ctx.line_to(8, -40)
        g.stroke(shade(col, -.3), 6)
        g.poly([(-50, -70), (-110, -50), (-104, -38), (-46, -48)]); g.fill(shade(col, -.15))
        g.ellipse(0, -75, 62, 42)
        g.paint(g.rgrad(-15, -95, 90, [(0, shade(col, .25)), (1, shade(col, -.2))]))
        g.smooth([(-40, -90), (10, -104), (40, -80), (-10, -58)], close=True); g.fill(shade(col, -.12))
        hy = -128 if head_up else -112
        g.circle(46, hy, 26)
        g.paint(g.rgrad(40, hy - 8, 34, [(0, shade(col, .25)), (1, shade(col, -.15))]))
        g.poly([(66, hy - 6), (98, hy + 2), (66, hy + 8)]); g.fill(shade(col, -.35))
        g.circle(52, hy - 6, 4); g.fill('#3A3040' if stone else '#111111')
        if stone:
            R = random.Random(int(x))
            for _ in range(10):
                g.circle(R.uniform(-45, 45), R.uniform(-105, -50), R.uniform(2, 5)); g.fill(STONE_D, .7)


def bat(g, x, y, s, col=STONE):
    """A bat statue lying with wings spread, (x, y) centre."""
    with g.at(x, y, s):
        for side in (-1, 1):
            g.smooth([(0, -10), (side * 40, -40), (side * 90, -46), (side * 120, -20), (side * 100, -6),
                      (side * 80, 6), (side * 56, -2), (side * 34, 12), (0, 8)], close=True)
            g.fill(shade(col, -.1))
        g.ellipse(0, 0, 24, 30); g.fill(col)
        g.circle(0, -30, 18); g.fill(col)
        for side in (-1, 1):
            g.poly([(side * 6, -42), (side * 16, -64), (side * 18, -38)]); g.fill(col)


def flamingo(g, x, y, s, t, flip=1, a=1.0):
    """(x, y) = foot in the water."""
    bob = math.sin(t * 1.6 + x) * 4
    with g.at(x, y, s, sx=s * flip, sy=s, alpha=a):
        g.ctx.move_to(0, 0); g.ctx.line_to(0, -150); g.stroke('#E86A8E', 6)
        g.ctx.move_to(0, -95); g.ctx.line_to(-28, -120); g.ctx.line_to(4, -140); g.stroke('#E86A8E', 6)
        g.ellipse(4, -175 + bob, 58, 36)
        g.paint(g.rgrad(-10, -190, 70, [(0, '#FFC2D4'), (1, '#F0628E')]))
        g.smooth([(-30, -185 + bob), (10, -200 + bob), (40, -176 + bob), (0, -165 + bob)], close=True); g.fill('#E2507E')
        g.ctx.move_to(40, -190 + bob)
        g.ctx.curve_to(80, -230, 20, -260, 46, -300 + bob)
        g.stroke('#F7799F', 14)
        g.circle(52, -304 + bob, 16); g.fill('#FFA9C2')
        g.poly([(62, -312 + bob), (84, -300 + bob), (76, -284 + bob), (64, -296 + bob)]); g.fill('#2A1A1A')
        g.circle(52, -308 + bob, 3); g.fill('#111111')


def flyer(g, x, y, s, t, col='#F3ECFF'):
    with g.at(x, y, s):
        for side in (-1, 1):
            g.smooth([(0, 0), (side * 60, -40 + 20 * math.sin(t * 8)), (side * 120, -20 + 30 * math.sin(t * 8))])
            g.stroke(col, 14)
        g.ellipse(0, 4, 30, 14); g.fill(col)


def night_shore(g, t, y=1010):
    g.moon(790, 600, 44)
    lake(g, y - 140, t, h=320)
    g.rrect(40, y, 900, 170, 30); g.paint(g.vgrad(y, y + 170, [(0, '#3A2448'), (1, '#1A0D2E')]))


# ------------------------------------------------------------------ shots
def s0(g, u, I):     # poster: chalky bird statues on rocks by a red lake, volcano behind, Hoot
    g.moon(800, 580, 44)
    g.poly([(60, 870), (250, 640), (300, 620), (350, 645), (560, 870)])
    g.paint(g.vgrad(620, 870, [(0, '#4A2A6A'), (1, '#2A1440')]))
    g.poly([(250, 640), (300, 620), (350, 645), (330, 680), (300, 665), (270, 690)]); g.fill('#D8CCE8', .5)
    lake(g, 860, I.t, h=330)
    for k, x in enumerate((620, 680, 730)):
        flamingo(g, x, 930, .32, I.t + k, flip=1 if k % 2 else -1, a=.7)
    g.rrect(40, 1060, 900, 130, 30); g.paint(g.vgrad(1060, 1190, [(0, '#3A2448'), (1, '#1A0D2E')]))
    rock(g, 320, 1090, 480, 150)
    bird(g, 180, 1030, 1.25, flip=1, head_up=True)
    bird(g, 350, 1010, 1.45, flip=-1, head_up=False)
    bird(g, 500, 1045, 1.05, flip=1)
    p = I.at('stone', .6, line=0)
    for k, (x, y) in enumerate(((200, 880), (350, 850), (510, 910))):
        g.sparkle(x, y, 16 * p + 1, '#FFFFFF', p * (.6 + .4 * math.sin(I.t * 4 + k)))
    q = I.at('lake', .6, line=0)
    g.glow(CX, 980, 320 * q + 1, '#FF3B6B', .25 * q)
    mascots.draw(g, 'hoot', 790, 960, 230, I.t, 'wow' if p > .5 and I.line == 0 else 'idle', look=(-1, .4))


def s1(g, u, I):     # birds and bats along the shore, stiff and chalky
    lake(g, 620, I.t, h=220)
    g.rrect(40, 820, 900, 360, 40); g.paint(g.vgrad(820, 1180, [(0, '#E9E2D4'), (1, '#BFB3A0')]))
    R = random.Random(1)
    for k in range(14):
        g.circle(R.uniform(80, 900), R.uniform(850, 1160), R.uniform(3, 9)); g.fill('#A99C88', .6)
    r = I.at('statues', .5)
    for x in (210, 760):
        with g.at(x, 960, 1, alpha=r):
            g.rrect(-90, 0, 180, 40, 8); g.fill('#8A7C68')
            g.rrect(-110, 36, 220, 26, 8); g.fill('#6E6252')
    bird(g, 210, 960, .9, flip=1)
    bird(g, 760, 960, .95, flip=-1, head_up=False)
    p = I.at('bats', .6)
    with g.at(470, 1060, lerp(.6, 1, out_back(p)), alpha=p):
        bat(g, 0, 0, 1.0)
    q = I.at('chalky', .8)
    for k in range(12):
        ph = (I.t * .4 + k / 12) % 1
        g.circle(150 + k * 60, 1000 - ph * 220, 4 + 3 * (k % 3)); g.fill('#FFFFFF', .5 * q * math.sin(ph * math.pi))


def s2(g, u, I):     # map: Lake Natron, Tanzania
    g.card(110, 560, 760, 600, '#1E0B3F', 40, border='#6A3BC2')
    pts = [(260, 640), (420, 610), (600, 640), (700, 720), (730, 880), (650, 1050), (480, 1090), (330, 1040), (250, 900), (230, 760)]
    g.smooth(pts, close=True); g.paint(g.vgrad(600, 1100, [(0, '#5A3A2A'), (1, '#3A2418')]))
    g.text(480, 1000, 'TANZANIA', 46, '#F2E9FF', a=.8)
    p = I.at('natron', .6)
    g.ellipse(470, 720, 46 * p + 1, 22 * p + 1); g.fill(LAKE[0])
    g.glow(470, 720, 120 * p + 1, '#FF3B6B', .4)
    with g.at(470, 700 - 30 * (1 - p), out_back(I.at('this', .5))):
        g.circle(0, -50, 26); g.fill(GREEN)
        g.poly([(-22, -38), (22, -38), (0, 0)]); g.fill(GREEN)
        g.circle(0, -50, 10); g.fill('#14062A')
    with g.at(470, 840, out_back(p)):
        g.pill(0, 0, 380, 80, '#2A1352', 'LAKE NATRON', GREEN, 44)


def s3(g, u, I):     # caustic: pH meter swings to 10.5, ammonia bottle
    g.card(130, 560, 720, 600, '#1E0B3F', 40, border='#6A3BC2')
    cx, cy, r = 490, 930, 250
    cols = ['#FF4D4D', '#FF9A3D', '#FFD84D', '#9BE15D', '#39C97A', '#3AA0FF', '#6A5BFF', '#9A4DFF']
    for k in range(14):
        a0 = math.pi + k * math.pi / 14
        g.ctx.arc(cx, cy, r, a0, a0 + math.pi / 14 - .02); g.stroke(cols[min(7, k * 8 // 14)], 46, cap=0)
    g.text(cx - 250, cy + 60, '0', 36, '#FFFFFF'); g.text(cx + 250, cy + 60, '14', 36, '#FFFFFF')
    p = ease(prog(u, .3, 2.2))
    ang = math.pi + lerp(7, 10.5, p) / 14 * math.pi
    g.ctx.move_to(cx, cy); g.ctx.line_to(cx + math.cos(ang) * 210, cy + math.sin(ang) * 210); g.stroke('#FFFFFF', 12)
    g.circle(cx, cy, 22); g.fill('#FFFFFF')
    g.counter(cx, cy + 110, 7, 10.5, p, 'pH {:.1f}', 74, GREEN)
    q = I.at('ammonia', .5)
    with g.at(740, 700, out_back(q)):
        g.rrect(-50, -40, 100, 150, 20); g.fill('#CFE8FF', .9)
        g.rrect(-24, -80, 48, 44, 8); g.fill('#8FB6D9')
        g.rrect(-44, 10, 88, 60, 8); g.fill('#FFFFFF')
        g.text(0, 52, 'NH3', 30, '#2A1352')


def s4(g, u, I):     # heat: thermometer to 140 F
    g.sun(760, 640, 70, I.t)
    lake(g, 990, I.t, h=180)
    for k in range(5):
        x = 200 + k * 160
        g.ctx.move_to(x, 970)
        for j in range(6):
            g.ctx.line_to(x + 14 * math.sin(I.t * 4 + j + k), 970 - j * 40)
        g.stroke('#FFB38A', 5, a=.35)
    p = ease(prog(I.t, I.word('hundred'), I.word('fahrenheit') + .6))
    tx, ty = 280, 590
    g.rrect(tx - 34, ty, 68, 360, 34); g.fill('#F3ECFF')
    g.circle(tx, ty + 380, 60); g.fill('#F3ECFF')
    g.circle(tx, ty + 380, 44); g.fill('#FF3B5C')
    lvl = lerp(ty + 330, ty + 30, p)
    g.rrect(tx - 18, lvl, 36, ty + 360 - lvl, 18); g.fill('#FF3B5C')
    for k in range(6):
        g.ctx.move_to(tx + 34, ty + 40 + k * 55); g.ctx.line_to(tx + 56, ty + 40 + k * 55); g.stroke('#B9A5E8', 5)
    g.counter(580, 880, 70, 140, p, '{:.0f}°F', 150, '#FF7A5C', outline='#14062A', ow=10)
    g.text(580, 950, 'about 60°C', 44, '#FFFFFF', which='body', a=clamp(p * 2))


def s5(g, u, I):     # natron: soda ash + baking soda = natron
    def jar(x, y, lab, col, p):
        with g.at(x, y, out_back(p), alpha=clamp(p * 3)):
            g.rrect(-120, -150, 240, 230, 40); g.fill('#E8F3FF', .85)
            g.rrect(-110, -40, 220, 110, 30); g.fill(col)
            g.rrect(-80, -190, 160, 48, 14); g.fill('#9A86C8')
            g.text(0, 30, lab, 32, '#14062A')
    with g.at(CX, 660, out_back(I.at('natron', .5))):
        for k in range(9):
            a = k / 9 * math.tau + I.t * .3
            g.poly([(math.cos(a) * 170 - 18, math.sin(a) * 26 - 6), (math.cos(a) * 170, math.sin(a) * 26 - 46),
                    (math.cos(a) * 170 + 18, math.sin(a) * 26 - 6)]); g.fill('#F6F2FF', .8)
        g.pill(0, 0, 300, 84, GREEN, 'NATRON', '#14062A', 46)
    jar(260, 980, 'SODA ASH', '#FFFFFF', I.at('soda', .5))
    jar(720, 980, 'BAKING SODA', '#F4F0E6', I.at('baking', .5))
    g.text(CX, 1010, '+', 110, GREEN, a=I.at('baking', .4))


def s6(g, u, I):     # Egypt: pyramids, a wrapped mummy, salt
    g.moon(820, 600, 36)
    g.rrect(40, 1060, 900, 120, 30); g.fill('#5A3A2A')
    for x, h in ((180, 260), (400, 190)):
        g.poly([(x - h, 1060), (x, 1060 - h), (x + h, 1060)])
        g.paint(g.lgrad(x - h, 0, x + h, 0, [(0, '#D9A65A'), (.5, '#C08A44'), (.51, '#8A5E2A'), (1, '#7A5226')]))
    p = I.at('egyptians', .6)
    with g.at(700, 840, lerp(.7, 1, out_back(p)), alpha=p):
        g.rrect(-90, -230, 180, 460, 90); g.fill('#D9B36A')
        g.rrect(-70, -200, 140, 400, 70); g.fill('#3B6BB0')
        g.ellipse(0, -140, 50, 56); g.fill('#E8C27A')
        g.rrect(-50, -100, 100, 20, 8); g.fill('#D9B36A')
        for k in range(5):
            g.rrect(-60, -40 + k * 48, 120, 16, 8); g.fill('#E8C27A', .8)
    q = I.at('dry', .6)
    for k in range(16):
        ph = (I.t * .6 + k / 16) % 1
        g.rrect(580 + (k * 37) % 240, 560 + ph * 300, 8, 8, 2); g.fill('#FFFFFF', q * math.sin(ph * math.pi))
    with g.at(300, 640, out_back(I.at('natron', .5))):
        g.pill(0, 0, 300, 76, '#2A1352', 'NATRON', GREEN, 40)


def s7(g, u, I):     # how do they die? a bird over the water, big question mark
    lake(g, 920, I.t, h=250)
    flyer(g, lerp(150, 760, (u * .18) % 1), 700 + 20 * math.sin(I.t * 2), 1, I.t)
    with g.at(CX, 1090, out_back(I.at('knows', .5))):
        g.qmark(0, 0, 220, GREEN, a=.9)


def s8(g, u, I):     # glassy water mirrors the sky; a bird dives toward the reflection
    g.rrect(60, 540, 860, 300, 40); g.paint(g.vgrad(540, 840, [(0, '#2B1B5A'), (1, '#6A4BB0')]))
    g.moon(700, 640, 40)
    g.cloud(300, 690, .8, '#B9A5E8', .6)
    p = I.at('glassy', .6)
    with g.clip_rect(60, 860, 860, 300, 40):
        g.rrect(60, 860, 860, 300, 40); g.paint(g.vgrad(860, 1160, [(0, '#6A4BB0'), (1, '#2B1B5A')]))
        g.moon(700, 1060, 40)
        g.cloud(300, 1010, .8, '#B9A5E8', .3 + .2 * p)
        for k in range(5):
            g.ctx.move_to(100 + k * 170, 900 + k * 45); g.ctx.line_to(180 + k * 170, 900 + k * 45); g.stroke('#FFFFFF', 3, a=.25)
    g.text(820, 1140, 'water', 30, '#FFFFFF', which='body', a=.6)
    g.text(820, 600, 'sky', 30, '#FFFFFF', which='body', a=.6)
    q = I.at('sky', 1.0)
    g.ctx.move_to(240, 600); g.ctx.line_to(470, 930); g.stroke(GREEN, 6, a=.6 * q, dash=[18, 16])
    with g.at(lerp(240, 470, q), lerp(600, 930, q), 1, rot=.9 * q):
        flyer(g, 0, 0, .85, I.t)


def s9(g, u, I):     # salt crust forms over a resting bird: preserved
    lake(g, 560, I.t, h=180)
    g.rrect(40, 760, 900, 420, 40); g.paint(g.vgrad(760, 1180, [(0, '#E3DCCB'), (1, '#B8AC98')]))
    p = ease(prog(I.t, I.word('dries'), I.word('bodies') + .8))
    bird(g, 470, 1030, 1.3, hexc(mix('#8C7A9A', STONE, p)), flip=1, head_up=False, stone=p > .5)
    R = random.Random(4)
    for k in range(int(40 * p)):
        x, y = R.uniform(340, 600), R.uniform(840, 1020)
        g.star(x, y, R.uniform(6, 12), '#FFFFFF', .8, n=4, inner=.35)
    with g.at(CX, 1120, out_back(I.at('preserves', .5))):
        g.pill(0, 0, 300, 72, GREEN, 'PRESERVED', '#14062A', 38)


def s10(g, u, I):    # not stone: natural mummies
    p = I.at('stone', .5)
    with g.at(290, 840, out_back(I.at('really', .5))):
        g.card(-170, -170, 340, 340, '#1E0B3F', 36, border='#6A3BC2')
        g.smooth([(-90, 60), (-100, -20), (-40, -80), (50, -70), (100, 0), (80, 70)], close=True); g.fill('#7A7088')
        g.text(0, 140, 'STONE', 40, '#FFFFFF')
        if p > 0:
            g.cross(0, -10, 2.4 * p, '#FF3B5C')
    q = I.at('mummies', .5)
    with g.at(690, 840, out_back(q)):
        g.card(-170, -170, 340, 340, '#1E0B3F', 36, border=GREEN)
        bird(g, -10, 80, .8, flip=1)
        g.text(0, 140, 'MUMMY', 40, GREEN)
        g.circle(120, -130, 40); g.fill(GREEN); g.check(120, -128, 1.0, '#14062A')


def s11(g, u, I):    # the photos were posed: camera, frame, a bird propped on a branch
    g.ctx.move_to(560, 1000); g.ctx.curve_to(640, 930, 760, 900, 880, 860); g.stroke('#4A3A5A', 22)
    bird(g, 740, 905, .9, flip=-1)
    for (x0, y0, dx, dy) in ((600, 700, 1, 1), (900, 700, -1, 1), (600, 1050, 1, -1), (900, 1050, -1, -1)):
        g.ctx.move_to(x0, y0 + dy * 50); g.ctx.line_to(x0, y0); g.ctx.line_to(x0 + dx * 50, y0); g.stroke('#FFFFFF', 8)
    with g.at(290, 850, 1, rot=-.05):
        g.rrect(-150, -90, 300, 180, 26); g.fill('#2A2238')
        g.rrect(-60, -120, 90, 40, 10); g.fill('#2A2238')
        g.circle(0, 0, 70); g.fill('#14101C'); g.circle(0, 0, 50); g.fill('#3A4A7A'); g.circle(-14, -14, 14); g.fill('#9FB6FF', .7)
        g.ctx.move_to(-60, 90); g.ctx.line_to(-110, 300); g.ctx.move_to(60, 90); g.ctx.line_to(110, 300); g.ctx.move_to(0, 90); g.ctx.line_to(0, 310)
        g.stroke('#5A4A6A', 10)
    fl = prog(I.t, I.word('photographer'), I.word('photographer') + .35)
    if 0 < fl < 1:
        g.glow(290, 850, 420, '#FFFFFF', .7 * (1 - fl))
    with g.at(CX, 620, out_back(I.at('posed', .5)), rot=-.06):
        g.pill(0, 0, 300, 90, '#FF3B5C', 'POSED', '#FFFFFF', 50)


def s12(g, u, I):    # microbes tint the lake red
    p = ease(prog(I.t, I.word('tint'), I.word('red') + .6))
    lake(g, 880, I.t, h=290, red=p)
    flamingo(g, 820, 1060, .6, I.t, flip=-1)
    q = I.at('salt', .6)
    with g.at(CX, 700, lerp(.5, 1, out_back(q)), alpha=q):
        g.circle(0, 0, 150); g.fill('#1E0B3F')
        g.circle(0, 0, 150); g.stroke(GREEN, 8)
        R = random.Random(2)
        for k in range(14):
            x, y = R.uniform(-100, 100), R.uniform(-100, 100)
            g.ellipse(x + 6 * math.sin(I.t * 3 + k), y, 22, 12); g.fill(['#FF4D6D', '#FF7A9A', '#E0305A'][k % 3])
        g.ctx.move_to(110, 100); g.ctx.line_to(170, 170); g.stroke(GREEN, 14)
    r = I.at('lifeless', .5) * (1 - q)
    with g.at(CX, 700, out_back(r), alpha=r):
        g.pill(0, 0, 340, 84, '#2A1352', 'NOT LIFELESS', GREEN, 40)


def s13(g, u, I):    # flamingos, 75%
    lake(g, 930, I.t, h=230)
    p = I.at('flamingos', 1.2)
    for k, (x, s, f) in enumerate(((150, .9, 1), (290, 1.0, -1), (430, .85, 1), (600, 1.05, -1), (760, .9, 1))):
        a = clamp(p * 5 - (k - 2) * .8) if k > 1 else 1
        flamingo(g, x, 1070, s, I.t + k, flip=f, a=a)
    q = ease(prog(u, .2, 2.4))
    with g.at(CX, 620):
        g.rrect(-300, -70, 600, 140, 70); g.fill('#1E0B3F', .85)
        g.counter(0, 38, 0, 75, q, '{:.0f}%', 110, GREEN)
    g.text(CX, 740, 'of lesser flamingos', 42, '#FFFFFF', which='body', a=clamp(q * 2))


def s14(g, u, I):    # question: back to the poster scene
    s0(g, u + 4, I)
    with g.at(CX, 700, out_back(prog(u, .3, .8))):
        g.qmark(0, 0, 200, GREEN, a=.85)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14])}
