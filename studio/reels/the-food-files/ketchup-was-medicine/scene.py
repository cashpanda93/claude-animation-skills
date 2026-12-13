"""The Food Files #5: when ketchup was medicine. Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, mix

CX = 490
INK = '#3A1608'
RED, RED2 = '#E6392B', '#A81E14'
PAPER, PAPER2 = '#FBF1DA', '#E8D3A8'
GLASS = '#BFE3D9'
SEPIA = '#7A5230'


def hexcol(a, b, x):
    r = mix(a, b, clamp(x))
    return '#%02X%02X%02X' % tuple(int(v * 255) for v in r[:3])


# ------------------------------------------------------------------ props
def tomato(g, x, y, r, t, face='happy', ph=0.0):
    with g.at(x, y + math.sin(t * 2.2 + ph) * r * .04, 1):
        g.shadow(0, r * 1.0, r * .9, r * .15, .25)
        g.ellipse(0, 0, r * 1.08, r * .95)
        g.paint(g.rgrad(-r * .35, -r * .35, r * 1.6, [(0, '#FF7A66'), (.55, RED), (1, RED2)]))
        g.ellipse(-r * .45, -r * .35, r * .18, r * .3); g.fill('#FFFFFF', .35)
        for i in range(5):
            ang = -math.pi / 2 + (i - 2) * .6
            with g.at(0, -r * .85, 1, rot=ang + math.pi / 2):
                g.ellipse(0, -r * .2, r * .1, r * .26); g.fill('#3FA34D')
        if face:
            for k in (-1, 1):
                g.circle(k * r * .32, -r * .05, r * .13); g.fill('#FFFFFF'); g.circle(k * r * .32 + 2, -r * .03, r * .07); g.fill(INK)
            if face == 'happy':
                g.ctx.arc(0, r * .2, r * .22, .15 * math.pi, .85 * math.pi); g.stroke(INK, r * .06)
            elif face == 'worried':
                g.ctx.arc(0, r * .45, r * .2, 1.15 * math.pi, 1.85 * math.pi); g.stroke(INK, r * .06)
                for k in (-1, 1):
                    g.ctx.move_to(k * r * .45, -r * .3); g.ctx.line_to(k * r * .18, -r * .22)
                g.stroke(INK, r * .05)
            elif face == 'proud':
                g.ctx.arc(0, r * .15, r * .26, .1 * math.pi, .9 * math.pi); g.stroke(INK, r * .07)


def bottle(g, x, y, s, t, label='TOMATO CURE', fill=1.0, col=RED):
    """An old apothecary bottle, base centre (x, y)."""
    with g.at(x, y, s):
        g.shadow(0, 6, 140, 18, .3)
        cx = g.ctx
        def body():
            cx.move_to(-40, -420); cx.line_to(40, -420); cx.line_to(40, -330)
            cx.curve_to(130, -310, 140, -270, 140, -220); cx.line_to(140, -20)
            cx.curve_to(140, 0, 120, 0, 100, 0); cx.line_to(-100, 0); cx.curve_to(-120, 0, -140, 0, -140, -20)
            cx.line_to(-140, -220); cx.curve_to(-140, -270, -130, -310, -40, -330); cx.close_path()
        body(); g.fill(GLASS, .45)
        with g.clip_rect(-150, -300 + 300 * (1 - fill), 300, 310, 0):
            body(); g.paint(g.lgrad(-140, 0, 140, 0, [(0, RED2), (.4, col), (1, RED2)]))
        body(); g.stroke('#FFFFFF', 6, a=.85)
        cx.move_to(-110, -250); cx.line_to(-110, -40); g.stroke('#FFFFFF', 12, a=.5)
        g.rrect(-50, -470, 100, 60, 16); g.paint(g.lgrad(0, -470, 0, -410, [(0, '#C98B50'), (1, '#8A5A2C')]))
        if label:
            g.rrect(-115, -230, 230, 170, 14); g.fill(PAPER)
            g.rrect(-105, -220, 210, 150, 10); g.stroke(SEPIA, 4)
            lines = label.split(' ')
            for i, w in enumerate(lines[:2]):
                g.text(0, -168 + i * 52, w, 40 if len(w) < 8 else 34, SEPIA)


def pill(g, x, y, r, col=RED, rot=0.0, a=1.0):
    with g.at(x, y, 1, rot=rot, alpha=a):
        g.rrect(-r * 1.6, -r, r * 3.2, r * 2, r)
        g.paint(g.lgrad(0, -r, 0, r, [(0, hexcol(col, '#FFFFFF', .35)), (1, col)]))
        g.ellipse(-r * .6, -r * .45, r * .6, r * .2); g.fill('#FFFFFF', .5)


def silhouette(g, x, y, h, t, arm=0.0):
    """A dark, faceless 1830s figure in top hat and frock coat. (x, y) = feet."""
    s = h / 600
    with g.at(x, y, s):
        col = '#3A2A20'
        g.shadow(0, 0, 120, 18, .25)
        g.ctx.move_to(-110, 0); g.ctx.curve_to(-120, -200, -100, -380, -70, -430)
        g.ctx.line_to(70, -430); g.ctx.curve_to(100, -380, 120, -200, 110, 0); g.ctx.close_path(); g.fill(col)
        g.rrect(-24, -470, 48, 50, 12); g.fill(col)
        g.blob(0, -520, 62, col)
        g.rrect(-80, -585, 160, 18, 8); g.fill(col)
        g.rrect(-50, -700, 100, 125, 10); g.fill(col)
        ang = -.5 - arm * 1.6 + math.sin(t * 5) * .1 * arm
        with g.at(70, -400, 1, rot=ang):
            g.rrect(-22, 0, 44, 210, 22); g.fill(col)


def podium(g, x, y, s):
    with g.at(x, y, s):
        g.poly([(-150, -300), (150, -300), (110, 0), (-110, 0)]); g.paint(g.lgrad(-150, 0, 150, 0, [(0, '#A86A35'), (1, '#6B3E1C')]))
        g.rrect(-175, -330, 350, 40, 12); g.fill('#C98B50')
        g.circle(0, -170, 50); g.stroke('#E9C88A', 6)


def paper(g, x, y, w, h, rot=0.0, title=None, a=1.0, tom=True):
    with g.at(x, y, 1, rot=rot, alpha=a):
        g.shadow(0, h / 2 + 10, w * .45, 14, .2)
        g.rrect(-w / 2, -h / 2, w, h, 10); g.paint(g.lgrad(0, -h / 2, 0, h / 2, [(0, PAPER), (1, PAPER2)]))
        if title:
            g.text(0, -h / 2 + 58, title, 40, SEPIA)
            g.ctx.move_to(-w / 2 + 25, -h / 2 + 80); g.ctx.line_to(w / 2 - 25, -h / 2 + 80); g.stroke(SEPIA, 4)
        for k in range(5):
            yy = -h / 2 + 115 + k * 34
            if yy > h / 2 - 20:
                break
            g.ctx.move_to(-w / 2 + 30 + (90 if tom and k < 3 else 0), yy); g.ctx.line_to(w / 2 - 30, yy)
        g.stroke(SEPIA, 6, a=.35)
        if tom:
            tomato(g, -w / 2 + 70, -h / 2 + 150, 36, 0, face=None)


def burger(g, x, y, s, t):
    with g.at(x, y, s):
        g.shadow(0, 20, 210, 20, .3)
        g.rrect(-190, -40, 380, 60, 30); g.fill('#E6A456')
        g.rrect(-200, -95, 400, 60, 30); g.fill('#6B3A1C')
        g.ctx.move_to(-200, -100)
        for k in range(8):
            g.ctx.curve_to(-180 + k * 50, -80, -170 + k * 50, -80, -150 + k * 50, -100)
        g.ctx.line_to(200, -110); g.ctx.line_to(-200, -110); g.ctx.close_path(); g.fill(RED)
        g.rrect(-210, -130, 420, 26, 13); g.fill('#7BC86C')
        g.ctx.move_to(-195, -130); g.ctx.curve_to(-190, -290, 190, -290, 195, -130); g.ctx.close_path()
        g.paint(g.rgrad(-40, -250, 260, [(0, '#F7C27A'), (1, '#D9882E')]))
        for k in range(7):
            g.ellipse(-110 + k * 36, -200 - (k % 2) * 30, 8, 4); g.fill('#FFF3D6')


def squeeze(g, x, y, s, t):
    """A plain red squeeze bottle (no brand)."""
    with g.at(x, y, s):
        g.shadow(0, 6, 90, 14, .3)
        g.rrect(-80, -300, 160, 300, 50); g.paint(g.lgrad(-80, 0, 80, 0, [(0, '#FF6B5A'), (.5, RED), (1, RED2)]))
        g.poly([(-50, -300), (50, -300), (14, -380), (-14, -380)]); g.fill('#FFFFFF')
        g.rrect(-55, -200, 110, 90, 14); g.fill('#FFFFFF', .9)
        tomato(g, 0, -150, 30, t, face=None)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: medicine bottle, spoon, chef amazed
    with g.at(0, 0, 1):
        g.glow(570, 860, 380, '#FFE0B0', .6)
    bottle(g, 580, 1150, 1.25, I.t)
    with g.at(830, 1130, 1, rot=.35):
        g.rrect(-12, -230, 24, 220, 12); g.fill('#C9D2DA')
        g.ellipse(0, -260, 52, 34); g.fill('#C9D2DA'); g.ellipse(0, -262, 40, 24); g.fill(RED)
    mascots.draw(g, 'chef', 240, 900, 280, I.t, 'wow')
    with g.at(250, 640, out_back(I.at('1830s', .5))):
        g.pill(0, 0, 220, 70, SEPIA, '1830s', '#FFFFFF', 40)
    with g.at(580, 1180, out_back(I.at('medicine', .5))):
        g.pill(0, 0, 300, 66, RED, 'Rx: TOMATO', '#FFFFFF', 34)
    for k in range(4):
        g.sparkle(790 + math.cos(I.t + k * 1.6) * 60, 640 + k * 90, 16, '#FFFFFF', .8)


def s1(g, u, I):          # tomatoes under suspicion
    for k in range(3):
        tomato(g, 260 + k * 230, 1000 - (k % 2) * 40, 90, I.t, face='worried', ph=k)
    with g.at(CX, 700, out_back(I.at('poison', .5)), rot=-.08):
        g.rrect(-220, -80, 440, 160, 26); g.fill('#2E3440')
        g.rrect(-205, -65, 410, 130, 20); g.stroke('#F2C94C', 6)
        g.text(-60, 30, 'POISON?', 70, '#F2C94C')
        with g.at(150, 0, .9):
            g.circle(0, -12, 34); g.fill('#FFFFFF')
            for k in (-1, 1):
                g.circle(k * 13, -14, 9); g.fill('#2E3440')
            for k in (-1, 1):
                g.ctx.move_to(-45, 25 * k + 30); g.ctx.line_to(45, -25 * k + 30)
            g.stroke('#FFFFFF', 12)


def s2(g, u, I):          # a faceless doctor at a podium, bold claim
    silhouette(g, 590, 1120, 500, I.t, arm=I.at('bold', .5))
    podium(g, 620, 1150, .8)
    with g.at(300, 690, out_back(I.at('bold', .5))):
        g.ctx.move_to(-150, -90); g.ctx.line_to(150, -90); g.ctx.line_to(150, 70); g.ctx.line_to(80, 70); g.ctx.line_to(130, 140); g.ctx.line_to(20, 70); g.ctx.line_to(-150, 70); g.ctx.close_path()
        g.fill('#FFFFFF')
        tomato(g, -60, -10, 50, I.t)
        g.text(60, 30, '!!', 90, RED)
    with g.at(600, 1160, out_back(prog(u, .4, .9))):
        g.pill(0, 0, 220, 56, SEPIA, 'DR. BENNETT', '#FFFFFF', 28)


def s3(g, u, I):          # tummy trouble soothed
    p = ease(prog(u, .6, 1.8))
    with g.at(360, 850, 1):
        g.ctx.move_to(-60, -200); g.ctx.curve_to(-180, -180, -200, 40, -80, 120); g.ctx.curve_to(0, 180, 160, 140, 170, 40)
        g.ctx.curve_to(180, -40, 100, -40, 60, 0); g.ctx.curve_to(20, 40, -20, -40, 0, -200); g.ctx.close_path()
        g.paint(g.rgrad(-40, -20, 260, [(0, '#FFC2B3'), (1, '#E58A7A')]))
        for k in (-1, 1):
            g.circle(-50 + k * 40, 0, 12); g.fill(INK)
        if p < .5:
            g.ctx.arc(-50, 70, 28, 1.15 * math.pi, 1.85 * math.pi)
        else:
            g.ctx.arc(-50, 40, 28, .15 * math.pi, .85 * math.pi)
        g.stroke(INK, 8)
        for k in range(3):
            g.ctx.move_to(-220 - k * 20, -80 + k * 60); g.ctx.line_to(-260 - k * 20, -100 + k * 60)
        g.stroke(RED, 8, a=1 - p)
    tomato(g, 740, 760, 100, I.t, face='happy')
    g.arrow(650, 820, 540, 860, RED, 10, 32, a=prog(u, .3, .7))
    with g.at(740, 1000, out_back(prog(u, 1.0, 1.5))):
        g.pill(0, 0, 230, 70, '#2FA84F', 'HE CLAIMED', '#FFFFFF', 32)


def s4(g, u, I):          # recipe card: tomato catsup
    with g.at(CX, 830, out_back(prog(u, 0, .6))):
        paper(g, 0, 0, 560, 480, rot=-.04, title='Tomato Catsup')
    with g.at(780, 1060, 1):
        g.rrect(-90, -110, 180, 120, 30); g.fill('#5B6573')
        g.ellipse(0, -110, 90, 20); g.fill(RED)
        g.smoke(0, -130, I.t, .5, '#FFFFFF', a=.6)
    with g.at(200, 1080, out_back(I.at('ketchup', .5))):
        g.pill(0, 0, 230, 64, RED, 'KETCHUP!', '#FFFFFF', 34)


def s5(g, u, I):          # newspapers fly in
    for k in range(4):
        p = ease_out(prog(u, .1 + k * .3, .7 + k * .3))
        x = lerp(-300 if k % 2 == 0 else 1300, 300 + (k % 2) * 380, p)
        y = 700 + (k // 2) * 300
        if p > 0:
            paper(g, x, y, 340, 260, rot=(k % 2 - .5) * .2 * (2 - p), title='NEWS', a=1)


def s6(g, u, I):          # pills rain from a bottle
    bottle(g, CX, 1150, 1.0, I.t, label='TOMATO PILLS', col='#C9784A', fill=.0)
    for k in range(10):
        ph = clamp((u - k * .12) / 1.2)
        if ph > 0:
            px = CX - 60 + math.sin(k * 2.3) * 220 * ph
            py = lerp(620, 1080 - (k % 4) * 30, ease(ph))
            pill(g, px, py, 22, ['#C9784A', RED, '#8A4A22'][k % 3], rot=k)


def s7(g, u, I):          # vintage advert with the jingle
    with g.at(CX, 840, out_back(prog(u, 0, .6)), rot=.03):
        g.rrect(-340, -290, 680, 580, 20); g.fill(PAPER)
        g.rrect(-320, -270, 640, 540, 14); g.stroke(SEPIA, 8)
        g.rrect(-300, -250, 600, 500, 10); g.stroke(SEPIA, 3)
        g.text(0, -170, 'TOMATO PILLS', 64, RED)
        g.text(0, -100, 'will cure all your ills!', 42, SEPIA, which='body')
        for k in range(5):
            pill(g, -200 + k * 100, 20, 26, ['#C9784A', RED][k % 2], rot=.3 * k)
        for k in range(3):
            g.star(-200 + k * 200, 170, 34, '#F2C94C', inner=.45)


def s8(g, u, I):          # one problem: magnifier over a pill
    pill(g, 420, 880, 70, '#C9784A', rot=.2)
    with g.at(lerp(760, 470, ease(prog(u, .1, .9))), lerp(1020, 860, ease(prog(u, .1, .9))), 1):
        g.circle(0, 0, 130); g.fill('#E8F6FF', .4)
        g.circle(0, 0, 130); g.stroke('#6B4A2C', 18)
        with g.at(0, 0, 1, rot=.8):
            g.rrect(130, -22, 170, 44, 20); g.fill('#6B4A2C')
    mascots.draw(g, 'chef', 790, 680, 200, I.t, 'think')


def s9(g, u, I):          # cut-open pill: no tomato inside
    p = ease(prog(u, .2, 1.0))
    for side in (-1, 1):
        with g.at(CX + side * 120 * p, 800, 1, rot=side * .25 * p):
            g.rrect(-150 if side < 0 else 0, -90, 150, 180, 70 if side else 0); g.fill('#C9784A')
            g.ellipse(0, 0, 30, 90); g.fill('#E9D3A8')
            for k in range(6):
                g.circle(side * 10 + math.sin(k * 2) * 12, -60 + k * 24, 5); g.fill('#B89A6A')
    q = I.at('no', .5)
    with g.at(CX, 1040, out_back(q)):
        tomato(g, -120, 0, 60, I.t, face=None)
        g.cross(-120, 0, 2.2, INK)
        g.pill(110, 0, 280, 74, RED, 'NO TOMATO', '#FFFFFF', 36)


def s10(g, u, I):         # a tax on the gullible: coins tumble into a pill bottle
    bottle(g, 640, 1150, .85, I.t, label='TOMATO PILLS', col='#C9784A', fill=.25)
    for k in range(6):
        ph = clamp((u - .2 - k * .25) / 1.0)
        if 0 < ph < 1:
            x = lerp(260, 640, ease(ph)); y = lerp(700, 790, ease(ph)) - math.sin(ph * math.pi) * 120
            g.circle(x, y, 34); g.fill('#F2C94C'); g.circle(x, y, 34); g.stroke('#C9932A', 5)
            g.text(x, y + 13, '$', 38, '#C9932A')
    with g.at(270, 1050, 1):
        g.rrect(-110, -100, 220, 160, 50); g.fill('#8A5A2C')
        g.ctx.move_to(-60, -100); g.ctx.curve_to(-40, -160, 40, -160, 60, -100); g.stroke('#6B3E1C', 14)
    with g.at(CX, 620, out_back(I.at('tax', .5))):
        g.pill(0, 0, 340, 74, SEPIA, 'EASY MONEY', '#FFFFFF', 36)


def s11(g, u, I):         # 1850: the craze fizzles (a balloon of pills deflates)
    p = ease(prog(u, .5, 2.4))
    with g.at(330, 800, 1):
        g.rrect(-140, -170, 280, 300, 20); g.fill('#FFFFFF')
        g.rrect(-140, -170, 280, 70, 20); g.fill(RED)
        g.text(0, 60, '1850', 90, INK)
    r = lerp(150, 50, p)
    with g.at(720, 820 + p * 160, 1, rot=math.sin(I.t * 8) * .2 * p):
        g.ellipse(0, 0, r, r * 1.15); g.paint(g.rgrad(-r * .3, -r * .3, r * 1.6, [(0, '#FFB3A0'), (1, '#C9784A')]))
        if r > 90:
            pill(g, 0, 0, r * .22, '#FFFFFF', a=.9)
        g.ctx.move_to(0, r * 1.15); g.ctx.curve_to(20, r * 1.15 + 80, -20, r * 1.15 + 140, 10, r * 1.15 + 220); g.stroke(INK, 4)
    for k in range(3):
        g.smoke(720 + k * 30, 820, I.t + k, .4, '#E9D3A8', a=.5 * p, seed=k)


def s12(g, u, I):         # the tomato won: crown and confetti
    tomato(g, CX, 900, 180, I.t, face='proud')
    p = out_back(I.at('won', .6))
    with g.at(CX, 700, p):
        g.poly([(-110, 0), (-110, -90), (-55, -40), (0, -110), (55, -40), (110, -90), (110, 0)]); g.fill('#F2C94C')
        for k in range(3):
            g.circle(-70 + k * 70, -25, 12); g.fill(RED)
    for k in range(14):
        ph = (u * .5 + k / 14) % 1
        g.rrect(160 + (k * 53) % 660, 560 + ph * 600, 18, 30, 5); g.fill(['#F2C94C', RED, '#5CC8FF', '#7BC86C'][k % 4], p * math.sin(ph * math.pi))


def s13(g, u, I):         # medicine to burger topping
    bottle(g, 240, 1100, .55, I.t, label='CURE')
    g.arrow(340, 950, 440, 950, INK, 10, 32, a=prog(u, .3, .7))
    burger(g, 660, 1100, 1.0, I.t)
    squeeze(g, 820, 900, .6, I.t)
    p = ease(I.at('burger', .6))
    for k in range(4):
        g.circle(560 + k * 60, 930 + (k % 2) * 8, 22 * p); g.fill(RED)


def s14(g, u, I):         # question: the strangest food fad
    mascots.draw(g, 'chef', CX, 1080, 250, I.t, 'think')
    for k in range(3):
        p = out_back(prog(u, .2 + k * .25, .6 + k * .25))
        x = 220 + k * 270
        with g.at(x, 640 + (k % 2) * 60, p):
            g.cloud(0, 0, 1.4, '#FFFFFF')
            g.qmark(0, 10, 80, [RED, '#FF8A1F', '#3B82F6'][k])


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14])}
