"""The Food Files #11: peanuts aren't nuts. Warm kitchen, plus a garden cutaway. Visual zone y 520-1180, centre x 490."""
import math
import random

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, mix

CX = 490
INK = '#3A1608'
RED = '#E6392B'
SHELL = '#D9A86A'
SHELL_D = '#B07C3F'
SKIN = '#B8563A'
PEA = '#6CC24A'
PEA_D = '#3E8E2E'
SOIL = '#8A5A34'
SOIL_D = '#6A4226'
SIL = '#2B2230'
CREAM = '#FFF6E8'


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


# ------------------------------------------------------------------ peanuts and friends
def peanut(g, x, y, s, rot=0.0, open_=0.0, a=1.0):
    """A peanut in its shell, lying sideways; open_ 0..1 splits the shell to show two seeds."""
    with g.at(x, y, s, rot=rot, alpha=a):
        g.shadow(0, 70, 150, 16, .2)
        if open_ > 0:
            # the lower half of the shell stays, the top half lifts away
            for k, sx in enumerate((-62, 62)):
                g.ellipse(sx, 6, 58, 46); g.paint(g.rgrad(sx - 18, -8, 70, [(0, '#E07B5A'), (1, SKIN)]))
                g.ctx.move_to(sx, -38); g.ctx.line_to(sx, 50); g.stroke('#8E3E28', 3, .5)
            with g.at(0, 30, 1):
                _shell(g, half='bottom')
            with g.at(0, -40 - 120 * open_, 1, rot=-.35 * open_, alpha=1 - .3 * open_):
                _shell(g, half='top')
        else:
            _shell(g)


def _shell(g, half=None):
    cx = g.ctx
    def outline():
        cx.new_path()
        cx.move_to(-150, 0)
        cx.curve_to(-150, -70, -40, -82, 0, -46)
        cx.curve_to(40, -86, 150, -70, 150, 0)
        cx.curve_to(150, 70, 40, 86, 0, 46)
        cx.curve_to(-40, 82, -150, 70, -150, 0)
        cx.close_path()
    cx.save()
    if half == 'top':
        cx.rectangle(-200, -120, 400, 120); cx.clip()
    elif half == 'bottom':
        cx.rectangle(-200, 0, 400, 120); cx.clip()
    outline(); g.paint(g.lgrad(0, -80, 0, 80, [(0, '#EBC28A'), (1, SHELL_D)]))
    outline(); g.ctx.clip()
    for i in range(-7, 8):                       # criss-cross netting
        cx.move_to(i * 24 - 60, -90); cx.line_to(i * 24 + 60, 90)
        cx.move_to(i * 24 + 60, -90); cx.line_to(i * 24 - 60, 90)
    g.stroke(SHELL_D, 3, .45)
    cx.restore()
    cx.save()
    if half == 'top':
        cx.rectangle(-200, -120, 400, 120); cx.clip()
    elif half == 'bottom':
        cx.rectangle(-200, 0, 400, 120); cx.clip()
    outline(); g.stroke('#8F6430', 5)
    cx.restore()


def pod(g, x, y, s, rot=0.0, peas=3, open_=1.0):
    """A green pea pod with peas showing."""
    with g.at(x, y, s, rot=rot):
        g.ctx.move_to(-150, 0); g.ctx.curve_to(-90, -60, 90, -60, 160, -10); g.ctx.curve_to(90, 50, -90, 50, -150, 0)
        g.paint(g.lgrad(0, -50, 0, 50, [(0, PEA), (1, PEA_D)]))
        for k in range(peas):
            g.blob(-90 + k * 85, -2, 32 * open_, '#9BE070')
        g.ctx.move_to(-150, 0); g.ctx.curve_to(-170, -10, -180, -30, -175, -40); g.stroke(PEA_D, 6)


def bean(g, x, y, s, col='#C0392B', rot=0.0):
    with g.at(x, y, s, rot=rot):
        g.ctx.move_to(-50, -10); g.ctx.curve_to(-50, -50, 40, -50, 50, -10); g.ctx.curve_to(60, 40, 10, 30, 0, 10)
        g.ctx.curve_to(-10, 30, -60, 40, -50, -10)
        g.fill(col)
        g.ellipse(-20, -22, 14, 6); g.fill('#FFFFFF', .5)


def lentil(g, x, y, s, col='#E8963A'):
    with g.at(x, y, s):
        g.ellipse(0, 0, 26, 18); g.fill(col)
        g.ellipse(-6, -6, 8, 4); g.fill('#FFFFFF', .5)


def hazelnut(g, x, y, s):
    with g.at(x, y, s):
        g.shadow(0, 60, 70, 10, .2)
        g.ctx.move_to(0, -80); g.ctx.curve_to(60, -70, 80, 20, 60, 50); g.ctx.curve_to(30, 80, -30, 80, -60, 50)
        g.ctx.curve_to(-80, 20, -60, -70, 0, -80)
        g.paint(g.rgrad(-20, -20, 110, [(0, '#C98A4A'), (1, '#7A4A22')]))
        g.ellipse(0, 50, 52, 26); g.fill('#E8D2A8')
        g.ctx.move_to(0, -80); g.ctx.line_to(4, -96); g.stroke('#5A3418', 6)


def acorn(g, x, y, s):
    with g.at(x, y, s):
        g.shadow(0, 70, 60, 10, .2)
        g.ctx.move_to(-50, -10); g.ctx.curve_to(-50, 60, -10, 80, 0, 82); g.ctx.curve_to(10, 80, 50, 60, 50, -10)
        g.ctx.close_path(); g.paint(g.lgrad(-50, 0, 50, 0, [(0, '#D99A4E'), (1, '#9A5E28')]))
        g.ctx.move_to(-64, -6); g.ctx.curve_to(-64, -60, 64, -60, 64, -6); g.ctx.close_path(); g.fill('#7A5230')
        for i in range(-2, 3):
            g.ctx.move_to(i * 22 - 10, -40); g.ctx.line_to(i * 22 + 10, -8)
        g.stroke('#5A3A20', 3, .6)
        g.ctx.move_to(0, -48); g.ctx.line_to(6, -70); g.stroke('#5A3A20', 7)


def jar(g, x, y, s, lid=RED, lab='PEANUT BUTTER', fill='#C98A4A', crunchy=False):
    with g.at(x, y, s):
        g.shadow(0, 0, 120, 16, .25)
        g.rrect(-110, -260, 220, 260, 40); g.paint(g.lgrad(-110, 0, 110, 0, [(0, mix(fill, '#FFFFFF', .2)), (1, mix(fill, '#000000', .15))]))
        if crunchy:
            R = random.Random(9)
            for k in range(22):
                g.circle(R.uniform(-90, 90), R.uniform(-240, -20), R.uniform(5, 10)); g.fill('#E0B07A')
        g.rrect(-120, -300, 240, 56, 18); g.fill(lid)
        g.rrect(-100, -190, 200, 100, 16); g.fill(CREAM)
        g.text(0, -150, lab.split()[0], 30, INK)
        if len(lab.split()) > 1:
            g.text(0, -112, lab.split()[1], 30, INK)
        g.rrect(-90, -240, 18, 220, 9); g.fill('#FFFFFF', .25)


def carver(g, x, y, h, t, arm=0.0):
    """A dark, faceless early-1900s figure in a suit, with a flower in the lapel. (x, y) = feet."""
    s = h / 600
    with g.at(x, y, s):
        col = SIL
        g.shadow(0, 0, 120, 18, .25)
        g.rrect(-70, -230, 60, 230, 20); g.fill(col)
        g.rrect(10, -230, 60, 230, 20); g.fill(col)
        g.ctx.move_to(-110, -200); g.ctx.curve_to(-115, -320, -100, -400, -78, -440)
        g.ctx.line_to(78, -440); g.ctx.curve_to(100, -400, 115, -320, 110, -200); g.ctx.close_path(); g.fill(col)
        g.poly([(-36, -440), (36, -440), (0, -360)]); g.fill('#F4ECDC')
        g.poly([(-14, -432), (14, -432), (0, -400)]); g.fill('#5A4A6A')
        for k in range(5):                                                      # lapel flower
            a = k * math.tau / 5
            g.circle(-52 + math.cos(a) * 10, -390 + math.sin(a) * 10, 9); g.fill('#F28AA8')
        g.circle(-52, -390, 6); g.fill('#FFD34D')
        g.rrect(-24, -480, 48, 50, 12); g.fill(col)
        g.blob(0, -535, 62, col)
        ang = -.35 - arm * 1.5 + math.sin(t * 4) * .08 * arm
        with g.at(88, -420, 1, rot=ang):
            g.rrect(-22, 0, 44, 210, 22); g.fill(col)
            g.circle(0, 218, 22); g.fill(col)
        with g.at(-88, -420, 1, rot=.2):
            g.rrect(-22, 0, 44, 210, 22); g.fill(col)


# ------------------------------------------------------------------ the peanut plant cutaway
def cutaway(g, x0=90, y0=560, w=800, h=620, ground=860):
    """A rounded window onto a garden: pale sky above, soil below. Returns the ground line."""
    g.rrect(x0, y0, w, h, 40); g.paint(g.vgrad(y0, ground, [(0, '#BFE6FF'), (1, '#E8F7FF')]))
    g.ctx.save(); g.rrect(x0, y0, w, h, 40); g.ctx.clip()
    g.ctx.rectangle(x0, ground, w, y0 + h - ground); g.paint(g.vgrad(ground, y0 + h, [(0, SOIL), (1, SOIL_D)]))
    R = random.Random(2)
    for k in range(40):
        g.circle(R.uniform(x0, x0 + w), R.uniform(ground + 20, y0 + h), R.uniform(3, 7)); g.fill('#5A361C', .5)
    g.ctx.rectangle(x0, ground - 14, w, 22); g.fill('#7CC35A')
    g.ctx.restore()
    g.rrect(x0, y0, w, h, 40); g.stroke('#FFFFFF', 8)
    return ground


def leafpair(g, x, y, s, rot):
    with g.at(x, y, s, rot=rot):
        for side in (-1, 1):
            g.ellipse(side * 34, 0, 32, 18); g.fill('#4FAE45')
            g.ellipse(side * 34, 0, 32, 18); g.stroke('#3A8A34', 3)


def plant(g, x, ground, s, t, bloom=1.0, bend=0.0, dig=0.0, pods=0.0, roots=0.0, nodules=0.0):
    """A peanut plant: stems and leaves above, flower stalks (pegs) that bend down and push pods into the soil."""
    with g.at(x, ground, s):
        if roots > 0:
            for k, (dx, dy) in enumerate(((-70, 150), (0, 200), (70, 150), (-30, 110), (40, 120))):
                g.ctx.move_to(0, 0); g.ctx.curve_to(dx * .3, dy * .4, dx * .8, dy * .6, dx * roots, dy * roots)
            g.stroke('#E8D2A8', 7)
            if nodules > 0:
                for k, (dx, dy) in enumerate(((-50, 110), (20, 150), (55, 120), (-20, 80), (0, 180))):
                    g.circle(dx, dy, 12 * S(out_back(clamp(nodules * 1.5 - k * .1)))); g.fill('#F2C9A0')
        sway = .04 * math.sin(t * 1.3)
        for k, (ang, L) in enumerate(((-.5, 220), (0, 260), (.5, 220))):
            ex, ey = math.sin(ang + sway) * L, -math.cos(ang + sway) * L
            g.ctx.move_to(0, 0); g.ctx.curve_to(ex * .2, ey * .6, ex * .7, ey * .9, ex, ey); g.stroke('#3E9A45', 12)
            for f in (.45, .75, 1.0):
                leafpair(g, ex * f, ey * f, .9, ang + sway)
        # flowers on pegs, at three points along the stems
        for k, (bx, by) in enumerate(((-80, -90), (0, -120), (80, -90))):
            b = clamp(bend * 1.2 - k * .1)
            d = clamp(dig * 1.2 - k * .1)
            tipx = bx + (bx * .2) * b
            tipy = lerp(by - 40, 40 + 80 * d + k * 20, ease(b))
            g.ctx.move_to(bx * .6, by * .6); g.ctx.curve_to(bx, by - 10, tipx, (by + tipy) / 2, tipx, tipy)
            g.stroke('#9BD08A', 6)
            if b < .5:
                with g.at(tipx, tipy, S(bloom * (1 - b * 2))):
                    for j in range(3):
                        g.ellipse((j - 1) * 14, -6, 14, 18); g.fill('#FFD13A')
                    g.circle(0, 0, 8); g.fill('#FF9A1F')
            pk = clamp(pods * 1.2 - k * .1)
            if pk > 0:
                with g.at(tipx, tipy + 10, .32 * S(out_back(pk)), rot=1.3):
                    _shell(g)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: a big peanut stamped NOT A NUT, opened to two seeds, a pea pod beside it
    counter_top(g, 1100)
    pod(g, 700, 1040, .8, rot=-.1)
    peanut(g, 440, 900, 1.3, rot=-.12, open_=.0)
    stamp(g, 470, 690, 'NOT A NUT!', 1, rot=-.12, w=440)
    mascots.draw(g, 'chef', 160, 1010, 220, I.t, 'wow')
    g.qmark(800, 760, 120, RED)


def s1(g, u, I):          # a legume, like beans, peas and lentils
    counter_top(g, 1100)
    peanut(g, CX, 740, .95, rot=-.1)
    label(g, CX, 610, 'LEGUME', I.at('legume', .5), 260, RED)
    p_b, p_p, p_l = I.at('beans', .5), I.at('peas', .5), I.at('lentils', .5)
    if p_b > 0:
        with g.at(230, 1010, S(out_back(p_b))):
            bean(g, -40, 0, .9, '#C0392B', -.3); bean(g, 40, 10, .9, '#8E2A1F', .4); bean(g, 0, -40, .9, '#A8321F', .1)
    if p_p > 0:
        pod(g, 500, 1020, .62 * S(out_back(p_p)), rot=-.1)
    if p_l > 0:
        with g.at(770, 1030, S(out_back(p_l))):
            R = random.Random(4)
            for k in range(12):
                lentil(g, R.uniform(-70, 70), R.uniform(-30, 30), 1.0, ('#E8963A', '#D4752A', '#F0B050')[k % 3])
    for k, (x, txt, p) in enumerate(((230, 'BEANS', p_b), (500, 'PEAS', p_p), (770, 'LENTILS', p_l))):
        label(g, x, 1150, txt, p, 220, INK, '#FFFFFF', 32)


def s2(g, u, I):          # that shell is really a pod, and inside are seeds
    counter_top(g, 1100)
    o = I.at('inside', .8)
    peanut(g, 360, 900, 1.15, open_=o)
    pod(g, 760, 980, .7 * S(out_back(I.at('pod', .5))), rot=-.4)
    label(g, 760, 840, 'A POD', I.at('pod', .5), 200, '#3E8E2E')
    label(g, 360, 1170, 'TWO SEEDS', I.at('seeds', .5), 280, RED)


def s3(g, u, I):          # the plant grows in a strange way
    gr = cutaway(g)
    plant(g, CX, gr, 1.1 * S(ease_out(prog(u, 0, .7))), I.t, bloom=1)
    g.qmark(780, 680, 100 * S(out_back(I.at('strange', .5))), RED)


def s4(g, u, I):          # flowers bloom in the air, then bend down toward the soil
    gr = cutaway(g)
    b = I.at('bend', 1.2)
    plant(g, CX, gr, 1.1, I.t, bloom=1, bend=b)
    label(g, 250, 650, 'FLOWERS', I.at('bloom', .5), 240, '#E0A400', INK)
    if b > 0:
        g.arrow(780, 660, 780, 860, RED, 12, 40, b)


def s5(g, u, I):          # they push into the dirt, and the pods grow underground
    gr = cutaway(g)
    d = I.at('push', 1.0)
    plant(g, CX, gr, 1.1, I.t, bend=1, dig=d, pods=I.at('pods', 1.0), roots=1)
    label(g, CX, 1120, 'UNDERGROUND!', I.at('underground', .5), 360, RED)


def s6(g, u, I):          # that's why they're also called groundnuts
    gr = cutaway(g)
    plant(g, CX, gr, 1.1, I.t, bend=1, dig=1, pods=1, roots=1)
    with g.at(CX, 650, S(out_back(I.at('groundnuts', .6)))):
        g.pill(0, 0, 420, 96, RED, 'GROUNDNUTS', '#FFFFFF', 50)
    for k in range(3):
        g.sparkle(330 + k * 160, 1060 + (k % 2) * 40, 16 * I.at('groundnuts', .5), '#FFE08A')


def s7(g, u, I):          # botanists save the word nut for hard fruits like hazelnuts and acorns
    counter_top(g, 1100)
    p_h, p_a = I.at('word', .5), I.at('fruits', .5)
    if p_h > 0:
        hazelnut(g, 300, 950, 1.3 * S(out_back(p_h)))
    if p_a > 0:
        acorn(g, 560, 960, 1.25 * S(out_back(p_a)))
    label(g, 430, 640, 'TRUE NUTS', I.at('botanists', .5), 300, '#3E8E2E')
    peanut(g, 800, 1010, .45, rot=.2, a=.9)
    if p_a > 0:
        g.cross(800, 1010, 70 * S(out_back(I.at('hazelnuts', .6))), RED)
    label(g, 300, 1170, 'HARD SHELL', p_h, 280, INK, '#FFFFFF', 32)


def s8(g, u, I):          # peanuts help the soil: bacteria on their roots add nitrogen
    gr = cutaway(g, ground=780)
    n = I.at('bacteria', 1.0)
    plant(g, CX, gr, .9, I.t, bend=1, dig=1, pods=1, roots=1, nodules=n)
    q = I.at('nitrogen', .8)
    R = random.Random(6)
    for k in range(8):
        d = (I.t * .5 + k / 8) % 1
        x = CX + R.uniform(-260, 260)
        y = 1130 - d * 260
        with g.at(x, y, S(q * (1 - d * .4))):
            g.circle(0, 0, 26); g.fill('#7FE0C2', .9)
            g.text(0, 11, 'N', 32, INK)
    label(g, 280, 640, 'SOIL HELPER', I.at('soil', .5), 300, '#3E8E2E')


def s9(g, u, I):          # George Washington Carver urged farmers to grow them
    counter_top(g, 1120)
    carver(g, 300, 1120, 560, I.t, arm=I.at('urged', .8))
    label(g, 300, 600, 'G. W. CARVER', I.at('george', .5), 330, INK, '#FFFFFF', 34)
    p = I.at('grow', .8)
    for k in range(3):
        with g.at(640 + k * 110, 1100, S(out_back(clamp(p * 1.5 - k * .2)))):
            g.ctx.move_to(0, 0); g.ctx.line_to(0, -90); g.stroke('#3E9A45', 8)
            leafpair(g, 0, -60, .8, 0); leafpair(g, 0, -95, .7, 0)
    label(g, 750, 880, '1900s', I.at('nineteen', .5), 200, '#E0A400', INK)


def s10(g, u, I):         # about three hundred uses for peanuts
    counter_top(g, 1120)
    carver(g, 200, 1120, 440, I.t, arm=.5)
    g.counter(620, 760, 0, 300, I.at('three', 1.4), size=150, col=RED)
    icons = ['paper', 'ink', 'dye', 'soap', 'milk', 'cream']
    for k, name in enumerate(icons):
        x, y = 470 + (k % 3) * 150, 930 + (k // 3) * 130
        with g.at(x, y, S(out_back(clamp(I.at('uses', 1.4) * 1.6 - k * .12)))):
            g.rrect(-60, -50, 120, 100, 20); g.fill('#FFFFFF')
            g.text(0, 12, name.upper(), 26, INK)
    label(g, 620, 620, 'ABOUT', I.at('about', .4), 180, '#E0A400', INK, 32)


def s11(g, u, I):         # he didn't invent peanut butter: that's a myth
    counter_top(g, 1110)
    jar(g, CX, 1110, 1.3)
    carver(g, 170, 1110, 380, I.t, arm=0)
    stamp(g, CX, 800, 'MYTH', I.at('myth', .5), rot=-.18, w=320, size=70)
    g.qmark(760, 720, 100 * S(out_back(I.at('invent', .5))) * (1 - I.at('myth', .3)), RED)


def s12(g, u, I):         # peanut and tree nut allergies are different, though some people have both
    counter_top(g, 1120)
    sep = lerp(250, 135, I.at('though', 1.0))
    for side, col, txt in ((-1, '#F7C77F', 'PEANUT'), (1, '#C9E7A6', 'TREE NUTS')):
        with g.at(CX + side * sep, 860, S(out_back(I.at('peanut', .6, )))):
            g.circle(0, 0, 200); g.fill(col, .75)
            g.circle(0, 0, 200); g.stroke('#FFFFFF', 8)
    pa = I.at('peanut', .6)
    if pa > 0:
        peanut(g, CX - sep - 40, 840, .55 * S(out_back(pa)))
        g.text(CX - sep - 40, 960, 'PEANUT', 34, INK)
        hazelnut(g, CX + sep + 30, 830, .75 * S(out_back(pa)))
        g.text(CX + sep + 40, 960, 'TREE NUTS', 34, INK)
    label(g, CX, 1160, 'SOME HAVE BOTH', I.at('some', .5), 380, RED, '#FFFFFF', 34)


def s13(g, u, I):         # smooth or crunchy: which side are you on?
    counter_top(g, 1110)
    jar(g, 300, 1110, 1.05, lid='#E6392B', lab='SMOOTH')
    jar(g, 690, 1110, 1.05, lid='#3E8E2E', lab='CRUNCHY', crunchy=True)
    mascots.draw(g, 'chef', CX, 700, 200, I.t, 'think')
    g.text(CX, 960, 'or', 60, INK)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13])}
