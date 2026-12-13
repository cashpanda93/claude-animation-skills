"""The Food Files #7: carrots weren't always orange. Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, mix

CX = 490
INK = '#3A1608'
RED = '#E6392B'
PURPLE, YELLOW, ORANGE, PALE = '#7B3FA8', '#F2C230', '#F27A1A', '#EFE6CF'
LEAF, LEAF2 = '#3FA34D', '#2E7D3A'
SOIL, SOIL2 = '#8A5A2C', '#5C3A1E'
SKY = '#BFE6FF'


def hexcol(a, b, x):
    r = mix(a, b, clamp(x))
    return '#%02X%02X%02X' % tuple(int(v * 255) for v in r[:3])


# ------------------------------------------------------------------ props
def carrot(g, x, y, s, t, col=ORANGE, rot=0.0, face=None, thin=1.0, ph=0.0):
    """A carrot, top centre at (x, y), pointing down. thin < 1 makes a skinny wild root."""
    with g.at(x, y, s, rot=rot + math.sin(t * 1.8 + ph) * .03):
        for k in range(5):                                  # leafy top
            with g.at(0, 0, 1, rot=(k - 2) * .32 + math.sin(t * 2.5 + k + ph) * .05):
                g.ctx.move_to(-10, 0); g.ctx.curve_to(-26, -80, -8, -150, 0, -170); g.ctx.curve_to(8, -150, 26, -80, 10, 0)
                g.fill(LEAF if k % 2 else LEAF2)
        w = 70 * thin
        cx = g.ctx
        cx.move_to(-w, 10); cx.curve_to(-w, -20, w, -20, w, 10)
        cx.curve_to(w * .9, 160, w * .25, 330, 0, 400 * (.8 + .2 * thin))
        cx.curve_to(-w * .25, 330, -w * .9, 160, -w, 10); cx.close_path()
        g.paint(g.lgrad(-w, 0, w, 0, [(0, hexcol(col, '#FFFFFF', .25)), (.5, col), (1, hexcol(col, '#000000', .25))]))
        for k in range(5):
            yy = 50 + k * 60
            ww = w * (1 - yy / 420) * .8
            cx.move_to(-ww, yy); cx.curve_to(-ww * .4, yy + 8, -ww * .2, yy + 4, -ww * .1, yy + 2)
        g.stroke(hexcol(col, '#000000', .35), 4)
        if face:
            for k in (-1, 1):
                g.circle(k * w * .38, 70, 12); g.fill('#FFFFFF'); g.circle(k * w * .38 + 2, 72, 6.5); g.fill(INK)
            if face == 'happy':
                g.ctx.arc(0, 100, 16, .15 * math.pi, .85 * math.pi)
            elif face == 'sour':
                g.ctx.move_to(-14, 118); g.ctx.curve_to(-5, 108, 5, 126, 14, 114)
            else:
                g.ctx.arc(0, 112, 12, 0, math.tau)
            g.stroke(INK, 5)


def soil(g, y=1060, x=130, w=720):
    g.rrect(x, y, w, 120, 30); g.paint(g.lgrad(0, y, 0, y + 120, [(0, SOIL), (1, SOIL2)]))
    for k in range(9):
        g.circle(x + 40 + k * 80, y + 50 + (k % 3) * 18, 6); g.fill('#A87445')


def umbel(g, x, y, s, t):
    """A lacy white wild-carrot flower head."""
    with g.at(x, y, s):
        g.ctx.move_to(0, 0); g.ctx.curve_to(10, 100, -10, 200, 0, 300); g.stroke(LEAF2, 8)
        for k in range(9):
            ang = math.pi * (1.1 + k * .1)
            g.ctx.move_to(0, 0); g.ctx.line_to(math.cos(ang) * 110, math.sin(ang) * 60 - 20); g.stroke(LEAF, 4)
            for j in range(5):
                g.circle(math.cos(ang) * 110 + (j - 2) * 10, math.sin(ang) * 60 - 26 - abs(j - 2) * 4, 8); g.fill('#FFFFFF')


def windmill(g, x, y, s, t):
    with g.at(x, y, s):
        g.shadow(0, 0, 110, 14, .3)
        g.poly([(-80, 0), (80, 0), (50, -300), (-50, -300)]); g.paint(g.lgrad(-80, 0, 80, 0, [(0, '#C9783A'), (1, '#8A4A22')]))
        g.poly([(-60, -300), (60, -300), (0, -380)]); g.fill('#5C3A1E')
        g.rrect(-22, -90, 44, 90, 20); g.fill('#5C3A1E')
        with g.at(0, -320, 1, rot=t * .9):
            for k in range(4):
                with g.at(0, 0, 1, rot=k * math.pi / 2):
                    g.rrect(-8, -230, 16, 230, 6); g.fill('#5C3A1E')
                    g.rrect(8, -220, 50, 170, 6); g.fill('#FFF6E8'); g.rrect(8, -220, 50, 170, 6); g.stroke('#8A4A22', 4)
            g.circle(0, 0, 16); g.fill(INK)


def ship(g, x, y, s, t):
    with g.at(x, y + math.sin(t * 2) * 6, s, rot=math.sin(t * 1.6) * .04):
        g.ctx.move_to(-160, 0); g.ctx.line_to(160, 0); g.ctx.line_to(120, 70); g.ctx.line_to(-120, 70); g.ctx.close_path(); g.fill('#8A4A22')
        g.rrect(-6, -260, 12, 260, 6); g.fill('#5C3A1E')
        g.ctx.move_to(0, -250); g.ctx.curve_to(110, -200, 110, -80, 0, -40); g.ctx.close_path(); g.fill('#FFF6E8')
        g.poly([(6, -260), (60, -245), (6, -230)]); g.fill(ORANGE)
        for k in range(3):
            g.rrect(-130 + k * 60, -50, 52, 50, 6); g.fill('#C98B50')
            carrot(g, -104 + k * 60, -50, .14, t, ORANGE, rot=math.pi * .9)


def scroll(g, x, y, w, h, a=1.0):
    with g.at(x, y, 1, alpha=a):
        g.rrect(-w / 2, -h / 2, w, h, 12); g.fill('#FBF1DA')
        for k in (-1, 1):
            g.rrect(-w / 2 - 14, k * h / 2 - 16, w + 28, 32, 16); g.fill('#E3CDA0')
        for k in range(6):
            g.ctx.move_to(-w / 2 + 40, -h / 2 + 60 + k * 45); g.ctx.line_to(w / 2 - 40 - (k % 2) * 60, -h / 2 + 60 + k * 45)
        g.stroke('#B89A6A', 6)


def crown(g, x, y, s, col='#F2C94C'):
    with g.at(x, y, s):
        g.poly([(-110, 0), (-110, -90), (-55, -40), (0, -110), (55, -40), (110, -90), (110, 0)]); g.fill(col)
        for k in range(3):
            g.circle(-70 + k * 70, -25, 12); g.fill(RED)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: purple, yellow, orange carrots fanned; chef amazed
    g.shadow(560, 1120, 300, 22, .25)
    carrot(g, 460, 730, .9, I.t, PURPLE, rot=.45, face='happy')
    carrot(g, 610, 700, .9, I.t, YELLOW, rot=0.0, face='happy', ph=1)
    carrot(g, 770, 740, .9, I.t, ORANGE, rot=-.45, face='wow', ph=2)
    g.qmark(850, 650, 110, RED, a=.95)
    mascots.draw(g, 'chef', 190, 1010, 250, I.t, 'wow')


def s1(g, u, I):          # a wild carrot: lacy flower, skinny pale bitter root
    soil(g, 920, 150, 680)
    umbel(g, 340, 620, 1.0, I.t)
    carrot(g, 640, 860, .9, I.t, PALE, thin=.45, face='sour')
    with g.at(380, 1130, out_back(I.at('bitter', .5))):
        g.pill(0, 0, 220, 66, '#8A6A55', 'BITTER', '#FFFFFF', 34)


def s2(g, u, I):          # Central Asia: hills, sun and a farmed field; 1,000+ years
    g.rrect(130, 560, 720, 600, 46); g.paint(g.lgrad(0, 560, 0, 1160, [(0, SKY), (1, '#FFE9C2')]))
    with g.clip_rect(130, 560, 720, 600, 46):
        g.sun(700, 680, 60, I.t)
        g.ctx.move_to(130, 900); g.ctx.curve_to(300, 760, 450, 820, 600, 860); g.ctx.curve_to(700, 800, 800, 780, 850, 820)
        g.ctx.line_to(850, 1160); g.ctx.line_to(130, 1160); g.ctx.close_path(); g.fill('#C9A86A')
        g.ctx.rectangle(130, 960, 720, 200); g.fill('#8FB86A')
        for k in range(5):
            g.rrect(150, 990 + k * 34, 680, 12, 6); g.fill(SOIL)
            for j in range(9):
                g.ctx.move_to(180 + j * 75, 990 + k * 34); g.ctx.line_to(170 + j * 75, 975 + k * 34)
                g.ctx.move_to(180 + j * 75, 990 + k * 34); g.ctx.line_to(190 + j * 75, 975 + k * 34)
            g.stroke(LEAF2, 4)
    with g.at(CX, 640, out_back(I.at('thousand', .5))):
        g.pill(0, 0, 380, 80, INK, '1,000+ YEARS', '#FFFFFF', 42)


def s3(g, u, I):          # purple and yellow carrots pop up from the soil
    soil(g, 1020)
    with g.clip_rect(0, 0, 1080, 1050, 0):
        for k, (col, x) in enumerate(((PURPLE, 330), (YELLOW, 640))):
            word = 'purple' if k == 0 else 'yellow'
            p = ease_out(I.at(word, .6))
            carrot(g, x, lerp(1080, 640, p), .9, I.t, col, face='happy' if p > .5 else None, ph=k)


def s4(g, u, I):          # where did orange come from?
    mascots.draw(g, 'chef', 360, 900, 320, I.t, 'think')
    p = out_back(I.at('orange', .5))
    with g.at(700, 800, p):
        g.blob(0, 0, 130, ORANGE)
        for k in range(8):
            ang = k * math.tau / 8
            g.circle(math.cos(ang) * 150, math.sin(ang) * 150, 22); g.fill(ORANGE)
        g.qmark(0, 0, 150, '#FFFFFF')


def s5(g, u, I):          # yellow mutates to orange
    p = ease(prog(u, .4, 2.0))
    carrot(g, CX, 640, 1.05, I.t, hexcol(YELLOW, ORANGE, p), face='wow' if p < .9 else 'happy')
    for k in range(6):
        ang = k * math.tau / 6 + I.t
        g.sparkle(CX + math.cos(ang) * 190, 820 + math.sin(ang) * 230, 20, '#FFFFFF', math.sin(p * math.pi))
    with g.at(CX, 1140, out_back(I.at('mutated', .5))):
        g.pill(0, 0, 280, 66, ORANGE, 'MUTATION', '#FFFFFF', 34)


def s5b(g, u, I):         # farmers kept them: a basket of orange carrots
    carrot(g, 250, 700, .7, I.t, YELLOW, face='happy')
    with g.at(600, 1100, out_back(prog(u, 0, .5))):
        for k in range(4):
            carrot(g, -90 + k * 60, -150, .38, I.t, ORANGE, rot=math.pi * .95 + (k - 1.5) * .15)
        g.ctx.move_to(-150, -110); g.ctx.line_to(150, -110); g.ctx.line_to(115, 40); g.ctx.line_to(-115, 40); g.ctx.close_path()
        g.fill('#C98B50')
        for k in range(5):
            g.ctx.move_to(-145, -85 + k * 28); g.ctx.line_to(145, -85 + k * 28)
        g.stroke('#8A5A2C', 5)
        g.ctx.arc(0, -110, 130, math.pi, 0); g.stroke('#8A5A2C', 10)
    g.check(600, 660, 1.6, '#2FA84F')


def s6(g, u, I):          # Dutch growers by the 1500s: windmill and orange rows
    g.rrect(130, 560, 720, 600, 46); g.paint(g.lgrad(0, 560, 0, 1160, [(0, SKY), (1, '#E8F6FF')]))
    with g.clip_rect(130, 560, 720, 600, 46):
        g.cloud(300, 650, .8, '#FFFFFF', .9)
        g.ctx.rectangle(130, 950, 720, 210); g.fill('#7BC86C')
        windmill(g, 680, 960, .8, I.t)
        for k in range(4):
            for j in range(5):
                x = 180 + j * 80 + k * 15
                y = 1000 + k * 40
                g.ellipse(x, y, 16, 9); g.fill(ORANGE)
                g.ctx.move_to(x, y - 6); g.ctx.line_to(x - 8, y - 28); g.ctx.move_to(x, y - 6); g.ctx.line_to(x + 8, y - 28); g.stroke(LEAF2, 4)
    with g.at(300, 640, out_back(I.at('fifteen', .5))):
        g.pill(0, 0, 200, 70, INK, '1500s', '#FFFFFF', 40)


def s7(g, u, I):          # they thrived: happy carrots under cool rain clouds
    soil(g, 1040)
    for k in range(3):
        carrot(g, 270 + k * 220, 760, .75, I.t, ORANGE, face='happy', ph=k)
    for k in range(2):
        g.cloud(320 + k * 320, 600, .9, '#E3EEF6')
    for k in range(8):
        ph = (u * 1.4 + k / 8) % 1
        g.droplet(230 + k * 75, 650 + ph * 160, 9, '#5CC8FF', a=1 - ph)
    with g.at(CX, 1110, out_back(I.at('thrived', .5))):
        g.pill(0, 0, 260, 66, '#2FA84F', 'THRIVED', '#FFFFFF', 34)


def s8(g, u, I):          # merchants spread them across Europe: ships and arrows
    g.rrect(130, 560, 720, 600, 46); g.paint(g.lgrad(0, 560, 0, 1160, [(0, '#9ED5F5'), (1, '#5CA8E0')]))
    with g.clip_rect(130, 560, 720, 600, 46):
        for k in range(5):
            g.ctx.move_to(130, 700 + k * 100)
            for j in range(8):
                g.ctx.curve_to(160 + j * 90, 690 + k * 100 + 10 * math.sin(I.t * 2 + j), 190 + j * 90, 710 + k * 100, 220 + j * 90, 700 + k * 100)
            g.stroke('#FFFFFF', 3, a=.4)
        sx = lerp(240, 560, ease(prog(u, 0, 2.6)))
        ship(g, sx, 960, .9, I.t)
    for k, (tx, ty) in enumerate(((760, 620), (800, 900), (720, 1100))):
        p = prog(u, .5 + k * .3, 1.0 + k * .3)
        g.arrow(560, 860, lerp(560, tx, p), lerp(860, ty, p), ORANGE, 10, 30, a=p)


def s9(g, u, I):          # a royal tribute? orange carrot wearing a crown, orange flag
    carrot(g, CX, 700, 1.0, I.t, ORANGE, face='happy')
    crown(g, CX, 715, .7 * out_back(I.at('royal', .5)) + .001)
    with g.at(780, 1060, out_back(I.at('orange', .5))):
        g.rrect(-8, -360, 16, 360, 8); g.fill('#5C3A1E')
        g.ctx.move_to(8, -350)
        g.ctx.curve_to(80, -380 + 10 * math.sin(I.t * 4), 120, -320, 180, -340)
        g.ctx.line_to(180, -230); g.ctx.curve_to(120, -210, 80, -270, 8, -240); g.ctx.close_path(); g.fill(ORANGE)
    with g.at(220, 760, out_back(prog(u, .4, .9))):
        g.qmark(0, 0, 130, RED)


def s10(g, u, I):         # no documentary evidence: magnifier over a scroll
    scroll(g, CX - 40, 850, 480, 420)
    m = ease(prog(u, 0, 1.0))
    with g.at(lerp(820, 560, m), lerp(1060, 820, m), 1):
        g.circle(0, 0, 120); g.fill('#E8F6FF', .4); g.circle(0, 0, 120); g.stroke('#6B4A2C', 16)
        with g.at(0, 0, 1, rot=.8):
            g.rrect(120, -20, 160, 40, 18); g.fill('#6B4A2C')
    q = out_back(I.at('no', .5))
    with g.at(300, 1100, q):
        g.pill(0, 0, 300, 74, RED, 'NO RECORD', '#FFFFFF', 38)


def s11(g, u, I):         # just a nice story: an open storybook
    p = ease_out(prog(u, 0, .7))
    with g.at(CX, 900, max(p, .001)):
        for side in (-1, 1):
            g.ctx.move_to(0, -180); g.ctx.curve_to(side * 120, -220, side * 260, -200, side * 330, -170)
            g.ctx.line_to(side * 330, 170); g.ctx.curve_to(side * 260, 140, side * 120, 140, 0, 180); g.ctx.close_path()
            g.fill('#FFF8E8')
            g.ctx.move_to(0, -180); g.ctx.line_to(0, 180); g.stroke('#C9A86A', 6)
        carrot(g, -170, -120, .45, I.t, ORANGE, face='happy')
        crown(g, -170, -130, .35)
        for k in range(5):
            g.ctx.move_to(60, -120 + k * 50); g.ctx.line_to(290, -110 + k * 50)
        g.stroke('#C9A86A', 6)
        for k in range(3):
            g.star(-260 + k * 90, 140, 16, '#F2C94C')
    with g.at(CX, 1170, out_back(I.at('story', .5))):
        g.pill(0, 0, 340, 70, '#8A6A55', 'PROBABLY MYTH', '#FFFFFF', 34)


def s12(g, u, I):         # beta carotene, turned into vitamin A
    carrot(g, 280, 640, .95, I.t, ORANGE, face='happy')
    with g.at(600, 760, out_back(I.at('beta', .5))):
        for k in range(6):
            g.circle(-120 + k * 50, 20 * math.sin(k * 1.4), 22); g.fill(ORANGE)
            if k < 5:
                g.ctx.move_to(-120 + k * 50, 20 * math.sin(k * 1.4)); g.ctx.line_to(-70 + k * 50, 20 * math.sin((k + 1) * 1.4)); g.stroke('#C2560A', 8)
    v = I.at('vitamin', .5)
    g.arrow(600, 830, 600, 920, INK, 10, 30, a=v)
    with g.at(600, 1030, out_back(v)):
        g.circle(0, 0, 100); g.fill('#FFFFFF'); g.circle(0, 0, 100); g.stroke(ORANGE, 12)
        g.text(0, 45, 'A', 130, ORANGE)
        g.text(0, 155, 'VITAMIN', 34, INK)


def s13(g, u, I):         # echo: purple, yellow, then orange; chef
    soil(g, 1060, 130, 560)
    for k, col in enumerate((PURPLE, YELLOW, ORANGE)):
        p = out_back(prog(u, .1 + k * .25, .5 + k * .25))
        carrot(g, 230 + k * 170, 700, .7 * p + .001, I.t, col, face='happy', ph=k)
    g.arrow(200, 555, 600, 555, INK, 8, 28, a=prog(u, .9, 1.4))
    mascots.draw(g, 'chef', 790, 960, 260, I.t, 'idle')


def s14(g, u, I):         # question: tried a purple carrot?
    carrot(g, 360, 640, 1.05, I.t, PURPLE, face='happy', rot=.15)
    mascots.draw(g, 'chef', 720, 960, 300, I.t, 'think')
    g.qmark(720, 660, 110, RED, a=prog(u, .3, .7))


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s5b, s6, s7, s8, s9, s10, s11, s12, s13, s14])}
