"""The Food Files #15: the Caesar salad was invented in Mexico. Warm kitchen. Visual zone y 520-1180, centre x 490."""
import math
import random

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, mix

CX = 490
INK = '#3A1608'
RED = '#E6392B'
ORANGE = '#FF8A1F'
GOLD = '#F2B84B'
GREEN = '#5DAF3E'
GREEN_D = '#2F7A2A'
LEAF_PALE = '#E4F5B8'
WOOD = '#C08A52'
WOOD_D = '#7A4A22'
SIL = '#2B2230'
CREAM = '#FFF6E8'
MARBLE = '#EDEAE4'
SILVER = '#B9C6D2'
BLUE = '#3A8CD9'


def S(v):
    """Keep a scale above zero: cairo cannot draw through a zero-scale matrix."""
    return max(.001, v)


def label(g, x, y, text, p, w=320, col=INK, tcol='#FFFFFF', size=38):
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p))):
        g.pill(0, 0, w, 76, col, text, tcol, size)


def stamp(g, x, y, text, p, rot=-.2, w=420, size=60):
    if p <= 0:
        return
    with g.at(x, y, S(lerp(1.8, 1, ease_out(p))), rot=rot, alpha=clamp(p * 2)):
        g.rrect(-w / 2, -60, w, 120, 16); g.fill('#FFFFFF', .7)
        g.rrect(-w / 2, -60, w, 120, 16); g.stroke(RED, 12)
        g.text(0, 22, text, size, RED)


def counter_top(g, y=1100):
    g.rrect(90, y, 800, 70, 24); g.paint(g.vgrad(y, y + 70, [(0, '#C98A52'), (1, '#9A6436')]))


def tag(g, x, y, text, p, col='#E0A400', tcol=INK, w=200, size=44):
    label(g, x, y, text, p, w, col, tcol, size)


# ------------------------------------------------------------------ the salad
def leaf(g, x, y, L, rot=0.0, col=GREEN):
    """A whole romaine leaf, stem base at (x, y), pointing up (rot turns it)."""
    W = L * .3
    with g.at(x, y, 1, rot=rot):
        cx = g.ctx
        cx.move_to(-W * .18, 0)
        cx.curve_to(-W, -L * .25, -W * 1.15, -L * .75, 0, -L)
        cx.curve_to(W * 1.15, -L * .75, W, -L * .25, W * .18, 0)
        cx.close_path()
        g.paint(g.lgrad(0, 0, 0, -L, [(0, LEAF_PALE), (.45, mix(LEAF_PALE, col, .6)), (1, col)]))
        cx.move_to(-W * .18, 0)
        cx.curve_to(-W, -L * .25, -W * 1.15, -L * .75, 0, -L)
        cx.curve_to(W * 1.15, -L * .75, W, -L * .25, W * .18, 0)
        cx.close_path(); g.stroke(GREEN_D, max(2, L * .012), .5)
        cx.move_to(0, 0); cx.line_to(0, -L * .92); g.stroke('#F4FBDD', max(3, L * .045))
        for k in range(4):
            yy = -L * (.25 + k * .17)
            for sd in (-1, 1):
                cx.move_to(0, yy); cx.curve_to(sd * W * .3, yy - L * .04, sd * W * .55, yy - L * .1, sd * W * .7, yy - L * .16)
        g.stroke('#F4FBDD', max(2, L * .014), .7)


def crouton(g, x, y, s, rot=0.0):
    with g.at(x, y, s, rot=rot):
        g.rrect(-18, -16, 36, 32, 8); g.paint(g.rgrad(-6, -6, 30, [(0, '#FFE2A0'), (1, '#C98526')]))
        g.circle(-6, -4, 3); g.fill('#A0631C', .6)
        g.circle(7, 5, 2.5); g.fill('#A0631C', .6)


def shaving(g, x, y, s, rot=0.0):
    with g.at(x, y, s, rot=rot):
        g.poly([(-20, -6), (18, -10), (22, 4), (-16, 8)]); g.fill('#FFF4C8')
        g.poly([(-20, -6), (18, -10), (22, 4), (-16, 8)]); g.stroke('#E6CF86', 2)


def anchovy(g, x, y, s, rot=0.0, a=1.0):
    """A small silvery fish."""
    with g.at(x, y, s, rot=rot, alpha=a):
        g.poly([(54, 0), (86, -20), (80, 0), (86, 20)]); g.fill('#8FA2B4')
        g.ellipse(0, 0, 62, 17); g.paint(g.lgrad(0, -17, 0, 17, [(0, '#5F7A93'), (.45, SILVER), (1, '#EEF3F7')]))
        g.ctx.move_to(-50, 1); g.ctx.line_to(52, 1); g.stroke('#4F6880', 3, .5)
        g.circle(-44, -4, 4.5); g.fill(INK)


def bowl(g, x, y, s, t, toss=0.0, fill=1.0, anch=0.0, seed=3):
    """A wooden salad bowl of whole romaine leaves; (x, y) is the centre of the rim."""
    R = random.Random(seed)
    with g.at(x, y, s):
        g.shadow(0, 150, 230, 26, .25)
        g.ellipse(0, 0, 220, 40); g.fill('#7A4A22')                       # inside of the bowl
        n = int(round(7 * fill))
        for k in range(n):
            f = k / 6
            rot = lerp(-.75, .75, f) + math.sin(t * 7 + k) * .12 * toss
            L = 260 - abs(f - .5) * 120 + R.uniform(-15, 15)
            bob = -abs(math.sin(t * 7 + k * 1.3)) * 70 * toss
            leaf(g, lerp(-120, 120, f), 10 + bob, L, rot, col=GREEN if k % 2 else '#4E9E36')
        if fill > .5:
            for k in range(7):
                crouton(g, R.uniform(-150, 150), R.uniform(-40, -5) - abs(math.sin(t * 6 + k)) * 60 * toss, .9, R.uniform(0, 1.5))
            for k in range(8):
                shaving(g, R.uniform(-160, 160), R.uniform(-60, -10) - abs(math.sin(t * 6 + k * 2)) * 50 * toss, 1, R.uniform(-.6, .6))
        if anch > 0:
            for k in range(3):
                q = clamp(anch * 2 - k * .35)
                if q > 0:
                    anchovy(g, -90 + k * 90, lerp(-300, -40 - (k % 2) * 30, ease_out(q)), .8, rot=-.3 + k * .3)
        cx = g.ctx                                                         # the front of the bowl
        cx.save(); cx.scale(1, 40 / 220); cx.arc(0, 0, 220, 0, math.pi); cx.restore()
        cx.curve_to(-210, 175, 210, 175, 220, 0); cx.close_path()
        g.paint(g.lgrad(-220, 0, 220, 0, [(0, WOOD_D), (.35, WOOD), (.6, '#D9A56C'), (1, WOOD_D)]))
        for k in range(3):
            cx.save(); cx.scale(1, (60 + k * 30) / 220); cx.arc(0, 0, 200 - k * 18, .35, math.pi - .35); cx.restore()
            g.stroke('#8F5C2E', 3, .45)
        g.rrect(-80, 150, 160, 26, 12); g.fill(WOOD_D)


def salad_spoons(g, x, y, s, t, toss=0.0):
    for sd in (-1, 1):
        ang = sd * (.5 - .25 * math.sin(t * 7) * toss)
        with g.at(x + sd * 120 * s, y - 40 * s - abs(math.sin(t * 7)) * 30 * toss * s, s, rot=ang):
            g.rrect(-10, -260, 20, 230, 10); g.fill('#D9A56C')
            g.ellipse(0, -10, 40, 56); g.fill('#C08A52')
            g.ellipse(0, -10, 28, 42); g.fill('#A9733E')


def wreath(g, x, y, s, a=1.0):
    """A Roman laurel wreath."""
    with g.at(x, y, s, alpha=a):
        for sd in (-1, 1):
            for k in range(8):
                ang = math.pi / 2 + sd * (.35 + k * .32)
                px, py = math.cos(ang) * 110, math.sin(ang) * 110
                with g.at(px, py, 1, rot=ang + sd * 1.9):
                    g.ellipse(0, 0, 30, 12); g.fill('#7FA83A' if k % 2 else '#5E8A2A')
        for sd in (-1, 1):
            g.ctx.move_to(sd * 10, 112); g.ctx.line_to(sd * 50, 160); g.stroke(RED, 10)


def bust(g, x, y, s, t):
    """A faceless marble bust with a laurel wreath, base at (x, y)."""
    with g.at(x, y, s):
        g.shadow(0, 0, 160, 18, .22)
        g.rrect(-120, -60, 240, 60, 10); g.fill('#D6D1C8')
        g.rrect(-90, -100, 180, 44, 10); g.fill('#E2DDD4')
        g.ctx.move_to(-170, -100); g.ctx.curve_to(-170, -230, -90, -260, 0, -260)
        g.ctx.curve_to(90, -260, 170, -230, 170, -100); g.ctx.close_path()
        g.paint(g.lgrad(-170, 0, 170, 0, [(0, '#D9D4CB'), (.5, MARBLE), (1, '#C9C3B8')]))
        g.ctx.move_to(-120, -170); g.ctx.curve_to(-60, -120, 20, -210, 130, -150); g.stroke('#C9C3B8', 6)
        g.rrect(-44, -330, 88, 90, 30); g.fill('#E2DDD4')
        g.ellipse(0, -400, 86, 104); g.paint(g.rgrad(-20, -430, 120, [(0, '#FFFFFF'), (1, '#CFC9BF')]))
        for sd in (-1, 1):
            for k in range(6):
                ang = -math.pi / 2 + sd * (.9 + k * .28)
                with g.at(math.cos(ang) * 90, -410 + math.sin(ang) * 100, 1, rot=ang + sd * 1.9):
                    g.ellipse(0, 0, 26, 10); g.fill('#7FA83A' if k % 2 else '#5E8A2A')


def man(g, x, y, h, t, tie=RED, arm=0.0, towel=False):
    """A dark, faceless 1920s man in a suit with a bow tie. (x, y) = feet."""
    s = h / 600
    with g.at(x, y, s):
        col = SIL
        g.shadow(0, 0, 120, 18, .25)
        g.rrect(-70, -230, 60, 230, 20); g.fill(col)
        g.rrect(10, -230, 60, 230, 20); g.fill(col)
        g.ctx.move_to(-110, -200); g.ctx.curve_to(-115, -320, -100, -400, -78, -440)
        g.ctx.line_to(78, -440); g.ctx.curve_to(100, -400, 115, -320, 110, -200); g.ctx.close_path(); g.fill(col)
        g.poly([(-36, -440), (36, -440), (0, -360)]); g.fill('#F4ECDC')
        g.poly([(-30, -438), (0, -424), (-30, -410)]); g.fill(tie)
        g.poly([(30, -438), (0, -424), (30, -410)]); g.fill(tie)
        g.circle(0, -424, 7); g.fill(tie)
        g.rrect(-24, -480, 48, 50, 12); g.fill(col)
        g.blob(0, -535, 62, col)
        g.ctx.move_to(-62, -560); g.ctx.curve_to(-50, -610, 50, -610, 62, -560); g.ctx.close_path(); g.fill('#1A1420')
        ang = -.35 - arm * 1.5 + math.sin(t * 4) * .08 * arm
        with g.at(88, -420, 1, rot=ang):
            g.rrect(-22, 0, 44, 210, 22); g.fill(col)
            g.circle(0, 218, 22); g.fill(col)
        with g.at(-88, -420, 1, rot=.2):
            g.rrect(-22, 0, 44, 210, 22); g.fill(col)
            if towel:
                g.rrect(-30, 120, 60, 110, 8); g.fill('#FFFFFF')


def kid(g, x, y, h, t, leaf_up=0.0):
    """A dark, faceless 1920s girl with a bob and a dress, raising a whole leaf. (x, y) = feet."""
    s = h / 600
    with g.at(x, y, s):
        col = SIL
        g.shadow(0, 0, 110, 18, .25)
        g.rrect(-50, -200, 38, 200, 18); g.fill(col)
        g.rrect(12, -200, 38, 200, 18); g.fill(col)
        g.poly([(-60, -420), (60, -420), (120, -180), (-120, -180)]); g.fill(col)
        g.rrect(-22, -460, 44, 50, 12); g.fill(col)
        g.blob(0, -520, 72, col)
        g.ctx.move_to(-82, -470); g.ctx.curve_to(-96, -580, 96, -580, 82, -470); g.ctx.line_to(60, -470)
        g.ctx.curve_to(60, -540, -60, -540, -60, -470); g.ctx.close_path(); g.fill('#1A1420')
        g.rrect(-90, -470, 180, 18, 6); g.fill('#5A4A6A')                    # a hair band
        ang = lerp(-.3, -2.5, ease(leaf_up))
        with g.at(56, -400, 1, rot=ang):
            g.rrect(-20, 0, 40, 180, 20); g.fill(col)
            g.circle(0, 186, 24); g.fill(col)
            leaf(g, 0, 190, 260, math.pi + .1)
        with g.at(-56, -400, 1, rot=.25):
            g.rrect(-20, 0, 40, 180, 20); g.fill(col)


# ------------------------------------------------------------------ props
def restaurant(g, x, y, s, t, sign="CAESAR'S"):
    """A 1920s restaurant front with a striped awning, base centre (x, y)."""
    with g.at(x, y, s):
        g.shadow(0, 0, 300, 16, .2)
        g.rrect(-280, -470, 560, 470, 14); g.paint(g.lgrad(0, -470, 0, 0, [(0, '#F7E3C4'), (1, '#E8C99A')]))
        g.rrect(-300, -500, 600, 40, 8); g.fill(WOOD_D)
        g.rrect(-220, -560, 440, 76, 14); g.fill(CREAM)
        g.rrect(-220, -560, 440, 76, 14); g.stroke(RED, 6)
        g.text(0, -506, sign, 46, RED)
        for k in range(7):                                          # the awning
            g.poly([(-280 + k * 80, -440), (-200 + k * 80, -440), (-190 + k * 80, -360), (-290 + k * 80, -360)])
            g.fill(RED if k % 2 == 0 else '#FFFFFF')
        for k in range(7):
            g.circle(-240 + k * 80, -360, 40); g.fill(RED if k % 2 == 0 else '#FFFFFF')
        for sd in (-1, 1):                                          # warm windows
            g.rrect(sd * 160 - 90, -300, 180, 170, 10); g.fill('#5A3A22')
            g.rrect(sd * 160 - 82, -292, 164, 154, 8); g.paint(g.lgrad(0, -292, 0, -138, [(0, '#FFE2A8'), (1, '#F2B84B')]))
            g.ctx.move_to(sd * 160, -292); g.ctx.line_to(sd * 160, -138); g.stroke('#5A3A22', 6)
            g.glow(sd * 160, -220, 120, '#FFD27A', .2 + .05 * math.sin(t * 3 + sd))
        g.rrect(-60, -280, 120, 280, 10); g.fill('#7A4A22')
        g.circle(36, -140, 8); g.fill(GOLD)


def cocktail(g, x, y, s):
    with g.at(x, y, s):
        g.shadow(0, 10, 90, 12, .2)
        g.ellipse(0, 4, 80, 14); g.fill('#DDEFF7')
        g.rrect(-6, -170, 12, 172, 6); g.fill('#DDEFF7')
        g.poly([(-110, -330), (110, -330), (0, -170)]); g.fill('#E8F6FF', .8)
        g.poly([(-90, -305), (90, -305), (0, -190)]); g.fill('#F2A0B8')
        g.poly([(-110, -330), (110, -330), (0, -170)]); g.stroke('#9FC6DA', 5)
        g.circle(60, -330, 26); g.fill('#FFC94A')
        g.circle(60, -330, 16); g.fill('#FFE08A')


def road_sign(g, x, y, s, text, col='#3FA35A', flip=False):
    with g.at(x, y, s):
        g.rrect(-10, -260, 20, 260, 6); g.fill('#8E99A6')
        pts = [(-130, -330), (100, -330), (140, -290), (100, -250), (-130, -250)]
        if flip:
            pts = [(-px, py) for px, py in pts]
        g.poly(pts); g.fill(col)
        g.poly(pts); g.stroke('#FFFFFF', 5)
        g.text(-12 if not flip else 12, -276, text, 36, '#FFFFFF')


def car(g, x, y, s, t):
    """A boxy 1920s motor car, base centre (x, y), facing right."""
    with g.at(x, y, s):
        g.shadow(0, 0, 200, 14, .22)
        g.rrect(-200, -120, 400, 80, 24); g.fill('#2F5E8C')
        g.rrect(-150, -220, 200, 110, 18); g.fill('#2F5E8C')
        g.rrect(-130, -200, 70, 70, 8); g.fill('#CFEAF7')
        g.rrect(-50, -200, 80, 70, 8); g.fill('#CFEAF7')
        g.rrect(120, -110, 80, 40, 10); g.fill('#244A70')
        g.circle(196, -94, 14); g.fill('#FFE08A')
        for wx in (-120, 120):
            with g.at(wx, -36, 1, rot=t * 8):
                g.circle(0, 0, 44); g.fill('#2B2230')
                g.circle(0, 0, 22); g.fill('#C5CCD6')
                g.ctx.move_to(-20, 0); g.ctx.line_to(20, 0); g.stroke('#2B2230', 5)


def calendar(g, x, y, s, top, big):
    with g.at(x, y, s):
        g.shadow(0, 120, 120, 14, .2)
        g.rrect(-130, -110, 260, 240, 18); g.fill('#FFFFFF')
        g.rrect(-130, -110, 260, 70, 18); g.fill(RED)
        g.rrect(-130, -62, 260, 22, 0); g.fill(RED)
        g.text(0, -60, top, 36, '#FFFFFF')
        for k in (-1, 1):
            g.rrect(k * 60 - 8, -130, 16, 46, 8); g.fill('#5B6573')
        g.text(0, 90, big, 110, INK)


def firework(g, x, y, r, p, col):
    if p <= 0:
        return
    rr = r * ease_out(p)
    a = clamp(1.6 - p * 1.2)
    for k in range(12):
        ang = k * math.tau / 12
        g.ctx.move_to(x + math.cos(ang) * rr * .35, y + math.sin(ang) * rr * .35)
        g.ctx.line_to(x + math.cos(ang) * rr, y + math.sin(ang) * rr)
    g.stroke(col, 7, a)
    g.sparkle(x, y, rr * .25, '#FFFFFF', a)


def ticket(g, x, y, s, rot=0.0):
    with g.at(x, y, s, rot=rot):
        g.shadow(0, 70, 60, 8, .15)
        g.rrect(-60, -80, 120, 160, 8); g.fill('#FFFFFF')
        g.rrect(-60, -80, 120, 30, 8); g.fill('#FFE7B8')
        for k in range(4):
            g.ctx.move_to(-40, -30 + k * 26); g.ctx.line_to(40 - (k % 2) * 20, -30 + k * 26)
        g.stroke('#8E99A6', 5)


def egg(g, x, y, s):
    with g.at(x, y, s):
        g.shadow(0, 70, 50, 8, .18)
        g.ctx.move_to(0, -80); g.ctx.curve_to(50, -80, 62, 20, 56, 36)
        g.ctx.curve_to(48, 76, -48, 76, -56, 36); g.ctx.curve_to(-62, 20, -50, -80, 0, -80); g.ctx.close_path()
        g.paint(g.rgrad(-18, -30, 90, [(0, '#FFFFFF'), (1, '#E9DCC4')]))


def parmesan(g, x, y, s):
    with g.at(x, y, s):
        g.shadow(0, 40, 110, 10, .18)
        g.poly([(-110, 40), (110, 40), (90, -60)]); g.fill('#FFE9A6')
        g.poly([(-110, 40), (110, 40), (110, 64), (-110, 64)]); g.fill('#E3B866')
        g.poly([(110, 40), (90, -60), (90, -36), (110, 64)]); g.fill('#D6A44E')
        for px, py in ((20, 10), (55, -10), (-30, 25)):
            g.circle(px, py, 4); g.fill('#E8CF86')


def bottle(g, x, y, s, body, neck, label_col, text, tsize=26, liquid=None):
    """A glass bottle, base centre (x, y)."""
    with g.at(x, y, s):
        g.shadow(0, 0, 70, 10, .2)
        g.rrect(-58, -250, 116, 250, 26); g.paint(g.lgrad(-58, 0, 58, 0, [(0, mix(body, '#000000', .2)), (.4, body), (1, mix(body, '#000000', .3))]))
        g.ctx.move_to(-58, -230); g.ctx.curve_to(-58, -290, -20, -300, -20, -340); g.ctx.line_to(20, -340)
        g.ctx.curve_to(20, -300, 58, -290, 58, -230); g.ctx.close_path(); g.fill(mix(body, '#000000', .1))
        g.rrect(-24, -380, 48, 46, 8); g.fill(neck)
        g.rrect(-50, -190, 100, 120, 10); g.fill(label_col)
        if text == 'W':
            g.text(0, -120, 'W', 60, INK)
            g.text(0, -86, 'SAUCE', 18, INK)
        else:
            g.text(0, -122, text, tsize, INK)
        g.rrect(-40, -235, 14, 200, 7); g.fill('#FFFFFF', .25)


def oil_bottle(g, x, y, s):
    bottle(g, x, y, s, '#B8B23A', '#7A4A22', CREAM, 'OIL', 32)


def wsauce(g, x, y, s):
    bottle(g, x, y, s, '#5A2A14', '#E6392B', '#FFB347', 'W', 22)


def tin(g, x, y, s, open_=1.0):
    """An anchovy tin with the lid peeled back."""
    with g.at(x, y, s):
        g.shadow(0, 60, 180, 14, .2)
        g.rrect(-170, -50, 340, 110, 40); g.paint(g.lgrad(0, -50, 0, 60, [(0, '#D7DEE5'), (1, '#8E99A6')]))
        g.rrect(-150, -36, 300, 70, 30); g.fill('#E9A46A')
        for k in range(4):
            anchovy(g, -90 + k * 60, -6 + (k % 2) * 10, .62, rot=1.45)
        e = ease(open_)
        with g.at(lerp(0, 200, e), lerp(-6, -115, e), 1, rot=lerp(0, .12, e)):
            g.shadow(0, 50, 160, 10, .12 * e)
            g.rrect(-170, -40, 340, 80, 36); g.paint(g.lgrad(0, -40, 0, 40, [(0, '#F4F6F8'), (1, '#AEB8C2')]))
            g.rrect(-150, -26, 300, 52, 24); g.fill('#E6392B')
            g.text(0, 12, 'ANCHOVIES', 30, '#FFFFFF')


def table(g, y=1090):
    """A round restaurant table with a white cloth, top edge at y."""
    g.ellipse(CX, y, 380, 50); g.fill('#FFFFFF')
    g.ctx.move_to(CX - 380, y); g.ctx.line_to(CX - 360, y + 90); g.ctx.line_to(CX + 360, y + 90); g.ctx.line_to(CX + 380, y)
    g.ctx.close_path(); g.paint(g.lgrad(0, y, 0, y + 90, [(0, '#FFFFFF'), (1, '#E4E8EE')]))
    for k in range(9):
        g.ctx.move_to(CX - 320 + k * 80, y + 30); g.ctx.line_to(CX - 316 + k * 80, y + 88)
    g.stroke('#DCE1E8', 4)


def magnifier(g, x, y, s, rot=.6):
    with g.at(x, y, s, rot=rot):
        g.rrect(-16, 90, 32, 160, 14); g.fill(WOOD_D)
        g.circle(0, 0, 100); g.stroke('#3A3F48', 16)
        g.ctx.arc(0, 0, 74, 3.6, 4.4); g.stroke('#FFFFFF', 9, .7)


def meter(g, x, y, s, p):
    """A strength meter: a dial whose needle swings into red."""
    with g.at(x, y, s):
        g.shadow(0, 30, 170, 14, .18)
        for k in range(3):
            g.ctx.arc(0, 0, 150, math.pi + k * math.pi / 3, math.pi + (k + 1) * math.pi / 3)
            g.stroke(('#4FB06A', '#FFC94A', RED)[k], 36, cap=0)
        ang = math.pi + math.pi * lerp(.1, .93, ease_out(p))
        g.ctx.move_to(0, 0); g.ctx.line_to(math.cos(ang) * 130, math.sin(ang) * 130); g.stroke(INK, 10)
        g.circle(0, 0, 18); g.fill(INK)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: a Caesar salad, Rome crossed out, MADE IN MEXICO?
    counter_top(g, 1120)
    bowl(g, 520, 960, 1.05, I.t)
    wreath(g, 200, 820, .75)
    g.cross(200, 820, 1.0, RED)
    stamp(g, CX, 640, 'MADE IN MEXICO?', clamp(.6 + u * 2), rot=-.1, w=560, size=54)
    mascots.draw(g, 'chef', 860, 1100, 95, I.t, 'wow')


def s1(g, u, I):          # not named after Julius Caesar
    counter_top(g, 1140)
    bust(g, 330, 1140, 1.05, I.t)
    label(g, 330, 620, 'JULIUS CAESAR', I.at('julius', .5), 340, '#8E99A6', '#FFFFFF', 34)
    n = I.at('not', .5)
    if n > 0:
        with g.at(330, 860, S(out_back(n))):
            g.cross(0, 0, 1.8, RED)
    bowl(g, 720, 930, .55, I.t)
    g.qmark(720, 720, 90, RED, a=I.at('named', .5))


def s2(g, u, I):          # named after Caesar Cardini, an Italian immigrant
    counter_top(g, 1140)
    p = I.at('caesar', .8)
    man(g, 330, 1140, 520 * S(lerp(.85, 1, ease_out(p))), I.t, arm=.5 * I.at('cardini', .8), towel=True)
    bowl(g, 690, 960, .6, I.t)
    label(g, 330, 610, 'CAESAR CARDINI', I.at('cardini', .5), 360, RED, '#FFFFFF', 34)
    it = I.at('italian', .5)
    if it > 0:
        with g.at(690, 700, S(out_back(it))):
            g.card(-150, -50, 300, 100, '#FFFFFF', 26)
            for k, c in enumerate(('#3FA35A', '#FFFFFF', RED)):
                g.rrect(-120 + k * 34, -26, 34, 52, 4); g.fill(c)
            g.rrect(-120, -26, 102, 52, 4); g.stroke('#DCE1E8', 2)
            g.text(50, 12, 'ITALIAN', 30, INK)


def s3(g, u, I):          # 1920s, a restaurant in Tijuana
    counter_top(g, 1150)
    p = I.at('restaurant', .8)
    with g.at(0, (1 - ease_out(p)) * 60, 1, alpha=S(clamp(p * 2 + .2))):
        restaurant(g, CX, 1150, .8, I.t)
    tag(g, 250, 640, '1920s', I.at('twenties', .5), w=200)
    label(g, 680, 640, 'TIJUANA, MEXICO', I.at('tijuana', .5), 380, ORANGE, '#FFFFFF', 34)


def s4(g, u, I):          # alcohol was banned in the United States
    counter_top(g, 1140)
    cocktail(g, CX, 1140, 1.2)
    stamp(g, CX, 880, 'BANNED', I.at('banned', .5), rot=-.18, w=380, size=64)
    label(g, CX, 620, 'IN THE USA', I.at('united', .5), 280, BLUE)
    tag(g, 230, 760, '1920s', I.at('back', .5), w=180, size=40)


def s5(g, u, I):          # Americans crossed the border for food and drinks
    g.rrect(90, 1060, 800, 110, 24); g.fill('#B9A389')
    for k in range(8):
        g.rrect(110 + k * 100, 1108, 50, 10, 5); g.fill('#FFFFFF', .8)
    road_sign(g, 180, 1060, .8, 'USA', '#3A5A8C', flip=True)
    road_sign(g, 790, 1060, .8, 'MEXICO', '#3FA35A')
    p = I.at('crossed', 2.0)
    car(g, lerp(200, 640, ease(p)), 1110, .85, I.t * (1 if 0 < p < 1 else 0))
    f = I.at('food', .5)
    if f > 0:
        with g.at(390, 880, S(out_back(f))):
            bowl(g, 0, 0, .4, I.t)
    d = I.at('drinks', .5)
    if d > 0:
        with g.at(580, 890, S(out_back(d))):
            cocktail(g, 0, 0, .55)
    label(g, CX, 620, 'ACROSS THE BORDER', I.at('border', .5), 440, ORANGE, '#FFFFFF', 34)


def s6(g, u, I):          # the story goes: Fourth of July, the kitchen was swamped
    counter_top(g, 1150)
    calendar(g, 300, 860, 1.15, 'JULY', '4')
    for k, (fx, fy, col) in enumerate(((180, 640, RED), (420, 610, '#3A8CD9'), (300, 700, '#FFC94A'))):
        firework(g, fx, fy, 90, clamp((I.t * .7 + k * .33) % 1.0) * I.at('fourth', .3), col)
    p = I.at('kitchen', 1.6)
    R = random.Random(5)
    for k in range(9):
        q = clamp(p * 3 - k * .25)
        if q > 0:
            ticket(g, 600 + (k % 3) * 100 + R.uniform(-10, 10), lerp(560, 1060 - (k // 3) * 120, ease_out(q)), .9, rot=R.uniform(-.3, .3))
    label(g, 300, 1090, 'THE STORY GOES', I.at('story', .5), 330, '#8E99A6', '#FFFFFF', 30)
    stamp(g, 700, 760, 'SWAMPED!', I.at('swamped', .5), rot=-.15, w=330, size=54)


def s7(g, u, I):          # supplies ran low, he grabbed what was left
    with g.at(CX, 0, 1):
        g.rrect(-380, 560, 760, 560, 20); g.fill('#E8C99A')
        g.rrect(-360, 580, 720, 520, 14); g.fill('#F7E3C4')
        for k in range(3):
            g.rrect(-370, 740 + k * 170, 740, 22, 6); g.fill(WOOD_D)
    low = I.at('low', .8)
    jars = [(-250, 740), (-100, 740), (60, 740), (220, 740), (-200, 910), (150, 910), (-60, 1080), (250, 1080)]
    for k, (jx, jy) in enumerate(jars):
        q = clamp(1 - low * 2 + k * .12) if k > 2 else 1
        if q > 0:
            with g.at(CX + jx, jy, 1, alpha=S(q)):
                g.rrect(-40, -100, 80, 100, 14); g.fill('#FFFFFF', .7)
                g.rrect(-40, -100, 80, 100, 14); g.stroke('#C5CCD6', 4)
                g.rrect(-44, -116, 88, 22, 8); g.fill(RED)
                g.rrect(-34, -60, 68, 56, 8); g.fill(('#F2B84B', '#E0A400', '#B0702E')[k % 3], .8)
    gp = I.at('grabbed', .8)
    if gp > 0:
        with g.at(CX + 80, 870, S(out_back(gp))):
            g.glow(0, 0, 180, '#FFE08A', .5)
            leaf(g, -60, 60, 150, -.3)
            egg(g, 40, 10, .6)
            parmesan(g, 50, 70, .5)
    label(g, CX, 620, 'RUNNING LOW', I.at('supplies', .5), 320, RED)


def s8(g, u, I):          # romaine, egg, parmesan, olive oil, Worcestershire
    counter_top(g, 1140)
    items = [('romaine', 190), ('egg', 340), ('parmesan', 490), ('olive', 650), ('worcestershire', 800)]
    for k, (w, x) in enumerate(items):
        p = I.at(w, .5)
        if p <= 0:
            continue
        with g.at(x, 1140, S(out_back(p))):
            if k == 0:
                leaf(g, 0, 0, 330, -.05)
            elif k == 1:
                egg(g, 0, -80, 1.25)
            elif k == 2:
                parmesan(g, 0, -64, .95)
            elif k == 3:
                oil_bottle(g, 0, 0, 1.05)
            else:
                wsauce(g, 0, 0, 1.05)
    label(g, CX, 620, 'WHAT WAS LEFT', I.at('romaine', .5), 320, INK)


def s9(g, u, I):          # tossed right at the table, it was a hit
    table(g, 1080)
    toss = I.at('tossed', .5)
    bowl(g, CX, 930, .95, I.t, toss=toss)
    salad_spoons(g, CX, 930, .95, I.t, toss=toss)
    h = I.at('hit', .5)
    for k in range(7):
        g.sparkle(150 + k * 115, 680 + (k % 2) * 60, 24 * h, '#FFC94A')
    label(g, 260, 620, 'TABLESIDE', I.at('table', .5), 270, ORANGE)
    label(g, 720, 620, 'A HIT!', h, 200, RED)


def s10(g, u, I):         # Julia Child ate it there as a kid, whole leaves, by hand
    table(g, 1090)
    kid(g, 300, 1150, 470, I.t, leaf_up=I.at('whole', .8))
    bowl(g, 680, 990, .6, I.t)
    label(g, 680, 620, 'JULIA CHILD', I.at('julia', .5), 300, RED)
    tag(g, 680, 720, '1920s', I.at('kid', .5), w=180, size=40)
    label(g, 680, 830, 'BY HAND', I.at('hand', .4), 240, '#3FA35A')


def s11(g, u, I):         # plot twist: no anchovies!
    counter_top(g, 1140)
    p = I.at('original', .8)
    tin(g, 380, 1030, 1.3, open_=p)
    stamp(g, CX, 740, 'NO ANCHOVIES!', I.at('anchovies', .5), rot=-.12, w=520, size=56)
    label(g, CX, 610, 'PLOT TWIST', I.at('twist', .5), 280, ORANGE)


def s12(g, u, I):         # Cardini thought they were too strong
    counter_top(g, 1140)
    meter(g, 640, 1000, 1.05, I.at('strong', .8))
    g.text(640, 1090, 'STRENGTH', 36, INK)
    s = I.at('thought', .6)
    anchovy(g, 250, 900 + math.sin(I.t * 6) * 6, 2.2, rot=-.2)
    for k in range(3):
        a = -2.0 + k * .5
        g.ctx.move_to(260 + math.cos(a) * 140, 870 + math.sin(a) * 90)
        g.ctx.line_to(260 + math.cos(a) * 190, 870 + math.sin(a) * 130)
    g.stroke(RED, 9, s)
    label(g, 640, 640, 'TOO STRONG', I.at('strong', .5), 280, RED)
    label(g, 260, 640, 'CARDINI', I.at('cardini', .5), 220, INK)


def s13(g, u, I):         # the savoury hint came from Worcestershire, which contains anchovies
    counter_top(g, 1140)
    wsauce(g, 360, 1140, 1.45)
    c = I.at('contains', .7)
    if c > 0:
        mx, my = 380, 880
        with g.at(mx, my, S(out_back(c))):
            g.ctx.save(); g.circle(0, 0, 100); g.ctx.clip()
            g.circle(0, 0, 100); g.fill('#7A3A1A')
            anchovy(g, 0, 0, 1.15, rot=-.15)
            g.ctx.restore()
            magnifier(g, 0, 0, 1.0, rot=.6)
    label(g, 680, 640, 'SAVOURY HINT', I.at('savoury', .5), 320, ORANGE)
    label(g, 690, 760, 'ANCHOVIES INSIDE', I.at('anchovies', .5), 380, RED, '#FFFFFF', 32)
    bowl(g, 720, 990, .45, I.t)


def s14(g, u, I):         # some historians say his brother Alex added them later
    counter_top(g, 1140)
    man(g, 260, 1140, 480, I.t, tie='#3A8CD9', arm=I.at('added', .8))
    bowl(g, 660, 980, .7, I.t, anch=I.at('added', 1.2))
    label(g, 260, 610, 'BROTHER ALEX', I.at('alex', .5), 320, BLUE)
    label(g, 660, 640, 'SOME SAY', I.at('historians', .5), 240, '#8E99A6')
    tag(g, 830, 760, 'LATER', I.at('added', .5), w=170, size=36)


def s15(g, u, I):         # team anchovy or team no anchovy?
    counter_top(g, 1140)
    bowl(g, 260, 1000, .7, I.t, anch=1.0)
    bowl(g, 720, 1000, .7, I.t, seed=8)
    mascots.draw(g, 'chef', CX, 850, 125, I.t, 'think')
    label(g, 260, 640, 'TEAM ANCHOVY', I.at('team', .5), 330, BLUE, '#FFFFFF', 32)
    label(g, 700, 640, 'TEAM NO ANCHOVY', I.at('no', .5), 380, RED, '#FFFFFF', 30)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15])}
