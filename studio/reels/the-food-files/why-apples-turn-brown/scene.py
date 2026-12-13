"""The Food Files #6: why apples turn brown. Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, mix

CX = 490
INK = '#3A1608'
RED, RED2 = '#E23B2E', '#9E1B12'
FLESH, BROWN = '#FFF6D8', '#B07434'
ENZ, POLY, OXY = '#FF8A1F', '#8E5BD6', '#3B82F6'
LEMON, GREEN = '#FFD84A', '#5DBB4C'


def hexcol(a, b, x):
    r = mix(a, b, clamp(x))
    return '#%02X%02X%02X' % tuple(int(v * 255) for v in r[:3])


# ------------------------------------------------------------------ props
def board(g, y=1110, x=150, w=680):
    g.shadow(x + w / 2, y + 78, w * .5, 20, .25)
    g.rrect(x, y, w, 70, 30); g.paint(g.lgrad(0, y, 0, y + 70, [(0, '#D9A066'), (1, '#B57B45')]))
    g.circle(x + w - 40, y + 35, 13); g.fill('#8A5A2C')


def apple_outline(g, r):
    cx = g.ctx
    cx.move_to(0, -r * .72)
    cx.curve_to(r * .45, -r * 1.05, r * 1.1, -r * .85, r * 1.05, -r * .1)
    cx.curve_to(r * 1.0, r * .6, r * .55, r * 1.0, r * .2, r * .92)
    cx.curve_to(r * .08, r * .88, -r * .08, r * .88, -r * .2, r * .92)
    cx.curve_to(-r * .55, r * 1.0, -r * 1.0, r * .6, -r * 1.05, -r * .1)
    cx.curve_to(-r * 1.1, -r * .85, -r * .45, -r * 1.05, 0, -r * .72)
    cx.close_path()


def apple(g, x, y, r, t, face=None):
    with g.at(x, y + math.sin(t * 2.2) * r * .03, 1):
        g.shadow(0, r * .95, r * .85, r * .12, .25)
        apple_outline(g, r)
        g.paint(g.rgrad(-r * .35, -r * .35, r * 1.6, [(0, '#FF7A66'), (.55, RED), (1, RED2)]))
        g.ellipse(-r * .5, -r * .35, r * .15, r * .3); g.fill('#FFFFFF', .35)
        g.ctx.move_to(0, -r * .7); g.ctx.curve_to(r * .05, -r * .95, r * .02, -r * 1.05, r * .1, -r * 1.15); g.stroke('#6B3E1C', r * .07)
        with g.at(r * .15, -r * .95, 1, rot=-.5):
            g.ellipse(r * .2, 0, r * .22, r * .1); g.fill(GREEN)
        if face:
            for k in (-1, 1):
                g.circle(k * r * .3, 0, r * .12); g.fill('#FFFFFF'); g.circle(k * r * .3 + 2, r * .02, r * .065); g.fill(INK)
            g.ctx.arc(0, r * .25, r * .2, .15 * math.pi, .85 * math.pi); g.stroke(INK, r * .06)


def half(g, x, y, r, t, brown=0.0, face=None, rot=0.0):
    """A cut apple half seen face-on: skin rim, flesh, core star and seeds. brown 0..1."""
    with g.at(x, y, 1, rot=rot):
        g.shadow(0, r * .95, r * .85, r * .12, .25)
        apple_outline(g, r); g.fill(RED)
        with g.at(0, 0, .9):
            apple_outline(g, r)
            g.paint(g.rgrad(0, 0, r * 1.2, [(0, hexcol(FLESH, '#D9A15A', brown)), (.7, hexcol('#FFF1C4', BROWN, brown)), (1, hexcol('#F4E1A8', '#8E5A22', brown))]))
            for k in range(int(10 * brown)):                  # blotches
                g.ellipse(math.sin(k * 2.1) * r * .6, math.cos(k * 1.4) * r * .5, r * .18, r * .12); g.fill('#9A5E24', .3 * brown)
        for k in range(5):
            ang = -math.pi / 2 + k * math.tau / 5
            g.ellipse(math.cos(ang) * r * .22, math.sin(ang) * r * .22, r * .1, r * .05)
            g.fill(hexcol('#F2E4B8', '#A8733A', brown))
        for k in range(3):
            ang = -math.pi / 2 + k * math.tau / 3 + .3
            with g.at(math.cos(ang) * r * .2, math.sin(ang) * r * .2, 1, rot=ang):
                g.ellipse(0, 0, r * .07, r * .04); g.fill('#5C3214')
        if face:
            for k in (-1, 1):
                g.circle(k * r * .32, -r * .3, r * .1); g.fill('#FFFFFF'); g.circle(k * r * .32 + 2, -r * .28, r * .055); g.fill(INK)
            if face == 'sad':
                g.ctx.arc(0, r * .55, r * .16, 1.15 * math.pi, 1.85 * math.pi)
            else:
                g.ctx.arc(0, r * .38, r * .16, .15 * math.pi, .85 * math.pi)
            g.stroke(INK, r * .05)


def wedge(g, x, y, s, brown=0.0, rot=0.0, shine=0.0):
    """An apple slice (crescent wedge)."""
    with g.at(x, y, s, rot=rot):
        g.shadow(0, 30, 150, 14, .2)
        cx = g.ctx
        cx.move_to(-160, 0); cx.curve_to(-120, -110, 120, -110, 160, 0); cx.close_path(); g.fill(RED)
        cx.move_to(-145, 0); cx.curve_to(-110, -90, 110, -90, 145, 0); cx.curve_to(60, 20, -60, 20, -145, 0); cx.close_path()
        g.paint(g.lgrad(0, -90, 0, 20, [(0, hexcol('#FFF1C4', BROWN, brown)), (1, hexcol(FLESH, '#C98B48', brown))]))
        if shine:
            cx.move_to(-100, -40); cx.curve_to(-60, -70, 40, -72, 90, -45); g.stroke('#FFFFFF', 10, a=shine * .8)
            g.sparkle(70, -60, 20 * shine, '#FFFFFF', shine)


def knife(g, x, y, s=1.0, rot=0.0):
    with g.at(x, y, s, rot=rot):
        g.ctx.move_to(0, 0); g.ctx.line_to(300, 0); g.ctx.curve_to(330, 0, 330, 50, 290, 56); g.ctx.line_to(0, 56); g.ctx.close_path()
        g.paint(g.lgrad(0, 0, 0, 56, [(0, '#F4F6F8'), (1, '#A9B2BC')]))
        g.rrect(-150, 6, 150, 46, 18); g.fill(INK)


def cell(g, x, y, r, t, broken=0.0, ph=0.0):
    """A plant cell: wall, a purple vacuole of polyphenols, little orange enzyme plastids kept apart."""
    pts = []
    for i in range(7):
        ang = i * math.tau / 7 + ph
        pts.append((x + math.cos(ang) * r * (1 + .06 * math.sin(i * 3 + ph)), y + math.sin(ang) * r))
    g.smooth(pts, close=True); g.fill('#F6FFE8')
    g.smooth(pts, close=True); g.stroke('#9CCB6B', 8, dash=[30, 18] if broken > .3 else None)
    vr = r * .48
    g.circle(x - r * .12, y + r * .05, vr); g.fill('#E9DDFB')
    g.circle(x - r * .12, y + r * .05, vr); g.stroke(POLY, 4, a=1 - broken)
    for k in range(5):
        a = k * 1.3 + ph
        sp = broken * r * .5
        g.circle(x - r * .12 + math.cos(a) * (vr * .55 + sp), y + r * .05 + math.sin(a) * (vr * .55 + sp), r * .08); g.fill(POLY)
    for k in range(2):
        ex = x + r * (.5 - broken * .25 * k) + math.sin(t * 2 + k + ph) * 3
        ey = y - r * .4 + k * r * .75 - broken * r * .2 * k
        g.ellipse(ex, ey, r * .16, r * .1); g.fill(ENZ)


def o2(g, x, y, r, a=1.0):
    g.circle(x - r * .55, y, r * .7); g.fill(OXY, a)
    g.circle(x + r * .55, y, r * .7); g.fill(OXY, a)
    g.text(x, y + r * .28, 'O2', r * .8, '#FFFFFF', a=a)


def lemon(g, x, y, s, t, rot=0.0, cut=False):
    with g.at(x, y, s, rot=rot):
        if cut:
            g.circle(0, 0, 110); g.fill('#F2C230')
            g.circle(0, 0, 95); g.fill('#FFF2A8')
            for k in range(8):
                ang = k * math.tau / 8
                g.ctx.move_to(0, 0); g.ctx.arc(0, 0, 85, ang + .06, ang + math.tau / 8 - .06); g.ctx.close_path()
                g.fill('#FFE066')
        else:
            g.ellipse(0, 0, 130, 95); g.paint(g.rgrad(-40, -30, 160, [(0, '#FFF2A8'), (.6, LEMON), (1, '#E0B020')]))
            g.ellipse(132, 0, 18, 14); g.fill('#E0B020'); g.ellipse(-132, 0, 18, 14); g.fill('#E0B020')
            g.ellipse(-40, -40, 34, 16); g.fill('#FFFFFF', .5)


def pineapple(g, x, y, s, t):
    with g.at(x, y + math.sin(t * 2) * 4, s):
        for k in range(5):
            with g.at(0, -150, 1, rot=(k - 2) * .35):
                g.ctx.move_to(-18, 0); g.ctx.curve_to(-14, -90, 14, -90, 18, 0); g.fill(['#3FA34D', '#5DBB4C'][k % 2])
        g.ellipse(0, 0, 110, 160); g.paint(g.rgrad(-30, -40, 190, [(0, '#FFD24A'), (1, '#D9891A')]))
        for k in range(-4, 5):
            g.ctx.move_to(-110, k * 40 - 60); g.ctx.line_to(110, k * 40 + 60)
            g.ctx.move_to(110, k * 40 - 60); g.ctx.line_to(-110, k * 40 + 60)
        g.ctx.save(); g.ellipse(0, 0, 108, 158); g.ctx.clip()
        g.stroke('#B5701A', 4)
        g.ctx.restore()
        for k in (-1, 1):
            g.circle(k * 35, -10, 13); g.fill('#FFFFFF'); g.circle(k * 35 + 2, -8, 7); g.fill(INK)
        g.ctx.arc(0, 20, 20, .15 * math.pi, .85 * math.pi); g.stroke(INK, 6)


def pot(g, x, y, s, t):
    with g.at(x, y, s):
        g.shadow(0, 10, 230, 20, .3)
        for k in range(3):
            g.flame(-120 + k * 120, 120, .55, t + k)
        g.rrect(-220, -180, 440, 220, 40); g.paint(g.lgrad(-220, 0, 220, 0, [(0, '#C9D2DA'), (1, '#7A8794')]))
        g.rrect(-250, -195, 500, 34, 17); g.fill('#5B6573')
        g.ellipse(0, -178, 205, 22); g.fill('#8FD3F0')
        for k in range(6):
            ph = (t * .8 + k / 6) % 1
            g.circle(-160 + k * 64, -178 - ph * 40, 10 + 6 * ph); g.stroke('#FFFFFF', 4, a=1 - ph)
        g.smoke(0, -200, t, .8, '#FFFFFF', a=.6)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: halves, one browning, lemon, chef amazed
    board(g, 1110)
    half(g, 440, 930, 140, I.t, brown=0.0, face='happy', rot=-.1)
    half(g, 730, 940, 140, I.t, brown=.85, face='sad', rot=.1)
    lemon(g, 790, 1140, .5, I.t, rot=.2)
    mascots.draw(g, 'chef', 190, 990, 240, I.t, 'wow')
    with g.at(690, 700, out_back(I.at('chemical', .5))):
        g.pill(0, 0, 260, 66, BROWN, 'REACTION', '#FFFFFF', 32)


def s1(g, u, I):          # inside the apple: cells with enzyme and polyphenols kept apart
    g.card(130, 560, 720, 560, '#FFFFFF', 46)
    with g.clip_rect(130, 560, 720, 560, 46):
        for i in range(3):
            for j in range(2):
                cell(g, 250 + i * 240 + (j % 2) * 0, 690 + j * 250, 105, I.t, ph=i * 1.3 + j)
    with g.at(300, 1170, out_back(I.at('enzyme', .5))):
        g.pill(0, 0, 230, 66, ENZ, 'ENZYME', '#FFFFFF', 34)
    with g.at(680, 1170, out_back(I.at('cells', .5))):
        g.pill(0, 0, 230, 66, '#9CCB6B', 'CELLS', '#FFFFFF', 34)


def s2(g, u, I):          # a knife slices: cells break open
    c = I.since('cut')
    b = ease(clamp(c / .8)) if c > 0 else 0
    g.card(130, 560, 720, 560, '#FFFFFF', 46)
    with g.clip_rect(130, 560, 720, 560, 46):
        for i in range(3):
            for j in range(2):
                cell(g, 250 + i * 240, 690 + j * 250, 105, I.t, broken=b, ph=i * 1.3 + j)
    kx = lerp(-250, 1150, ease(clamp((c + .2) / 1.0))) if c > -.2 else -500
    knife(g, kx, 800, 1.3, rot=.08)


def s3(g, u, I):          # oxygen rushes in
    half(g, CX, 900, 210, I.t, brown=0.0)
    for k in range(7):
        ph = clamp((u - k * .18) / 1.2)
        if ph > 0:
            ang = -2.6 + k * .55
            d = lerp(520, 150, ease(ph))
            o2(g, CX + math.cos(ang) * d, 900 + math.sin(ang) * d * .8, 34, a=min(1, ph * 3))
    with g.at(CX, 620, out_back(I.at('oxygen', .5))):
        g.pill(0, 0, 260, 66, OXY, 'OXYGEN', '#FFFFFF', 34)


def s4(g, u, I):          # enzyme + oxygen change the polyphenols
    g.card(130, 580, 720, 520, '#FFFFFF', 46)
    p = ease(prog(u, .3, 1.8))
    # enzyme "pac" shape munches a polyphenol cluster with oxygen
    with g.at(lerp(250, 360, p), 830, 1):
        mouth = .35 + .25 * math.sin(I.t * 8)
        g.ctx.move_to(0, 0); g.ctx.arc(0, 0, 100, mouth, math.tau - mouth); g.ctx.close_path(); g.fill(ENZ)
        g.circle(15, -50, 13); g.fill(INK)
    o2(g, lerp(560, 470, p), lerp(660, 760, p), 44)
    col = hexcol(POLY, BROWN, prog(u, 1.4, 2.4))
    for k in range(4):
        g.circle(560 + (k % 2) * 80, 820 + (k // 2) * 80, 36); g.fill(col)
    g.arrow(700, 860, 800, 860, INK, 10, 30, a=p)
    g.text(560 + 40, 1000, 'polyphenols', 34, POLY, which='body', a=1 - prog(u, 1.4, 2.4))
    with g.at(CX, 1040, out_back(I.at('polyphenols', .5))):
        g.pill(0, 0, 330, 66, POLY, 'POLYPHENOLS', '#FFFFFF', 32)


def s5(g, u, I):          # slices turn brown: melanins
    br = ease(prog(I.t, I.word('brown') - .3, I.word('brown') + 1.6))
    half(g, CX, 880, 210, I.t, brown=br, face='sad' if br > .5 else 'happy')
    for k in range(2):
        wedge(g, 230 + k * 520, 1120, .7, brown=br * .8, rot=(k - .5) * .3)
    with g.at(CX, 660, out_back(I.at('melanins', .5))):
        g.pill(0, 0, 300, 70, BROWN, 'MELANINS', '#FFFFFF', 36)


def s6(g, u, I):          # plant defense: a shield, a worm and a germ backing off
    apple(g, CX, 880, 170, I.t, face='happy')
    p = out_back(prog(u, .3, .9))
    with g.at(CX, 870, p, alpha=.85):
        g.ctx.move_to(0, -250); g.ctx.curve_to(170, -210, 230, -190, 230, -140)
        g.ctx.curve_to(230, 70, 110, 210, 0, 260); g.ctx.curve_to(-110, 210, -230, 70, -230, -140)
        g.ctx.curve_to(-230, -190, -170, -210, 0, -250)
        g.stroke(BROWN, 14)
    wx = lerp(820, 900, ease(prog(u, 1.0, 2.0)))
    with g.at(wx, 1080, .9):
        for k in range(4):
            g.circle(k * 34, math.sin(I.t * 6 + k) * 8, 26); g.fill('#F29BB0')
        g.circle(-10, -6, 7); g.fill(INK)
    gx = lerp(170, 110, ease(prog(u, 1.2, 2.2)))
    with g.at(gx, 700, 1):
        g.blob(0, 0, 44, '#7BC86C')
        for k in (-1, 1):
            g.circle(k * 14, -6, 6); g.fill(INK)


def s7(g, u, I):          # how to keep slices fresh?
    g.ellipse(CX, 1060, 330, 70); g.fill('#FFFFFF'); g.ellipse(CX, 1060, 330, 70); g.stroke('#E0D0B8', 6)
    for k in range(4):
        wedge(g, 310 + k * 120, 1030 - (k % 2) * 20, .6, brown=.5, rot=(k - 1.5) * .15)
    mascots.draw(g, 'chef', CX, 760, 260, I.t, 'think')
    g.qmark(CX + 190, 620, 110, RED, a=prog(u, .3, .7))


def s8(g, u, I):          # squeeze lemon juice
    wedge(g, CX, 1060, 1.1, brown=0.0, shine=prog(u, 1.0, 1.6))
    sq = .5 + .5 * math.sin(I.t * 6)
    with g.at(CX + 30, 650, 1, sx=1 - .08 * sq, sy=1 + .05 * sq):
        lemon(g, 0, 0, 1.0, I.t, rot=-.3)
    for k in range(5):
        ph = (u * 1.3 + k / 5) % 1
        g.droplet(CX - 40 + k * 25, 760 + ph * 220, 13, '#FFE066', a=1 - ph)


def s9(g, u, I):          # acid lowers pH: the enzyme slows (sleepy pac with zzz)
    g.card(150, 580, 680, 520, '#FFFDF0', 46, border='#FFE066')
    p = ease(prog(u, .4, 1.6))
    with g.at(360, 840, 1):
        mouth = lerp(.35 + .25 * math.sin(I.t * 8), .05, p)
        g.ctx.move_to(0, 0); g.ctx.arc(0, 0, 90, mouth, math.tau - mouth); g.ctx.close_path(); g.fill(hexcol(ENZ, '#C9A27A', p))
        if p < .5:
            g.circle(10, -45, 11); g.fill(INK)
        else:
            g.ctx.move_to(-5, -45); g.ctx.line_to(25, -45); g.stroke(INK, 6)
    for k in range(3):
        g.text(470 + k * 50, 760 - k * 50, 'z', 50 + k * 14, '#8A6A55', a=p * (.5 + .5 * math.sin(I.t * 3 + k)))
    lemon(g, 680, 960, .7, I.t, cut=True)
    with g.at(CX, 1150, out_back(I.at('ph', .5))):
        g.pill(0, 0, 280, 66, '#F2C230', 'LOWER pH', INK, 34)


def s10(g, u, I):         # pineapple juice too
    pineapple(g, 330, 900, 1.15, I.t)
    for k in range(2):
        wedge(g, 690, 820 + k * 200, .7, brown=0.0, rot=.1 - k * .2, shine=prog(u, .3, .8))
    g.check(690, 1140, 1.4, '#2FA84F')


def s11(g, u, I):         # syrup coating blocks oxygen
    wedge(g, CX, 1000, 1.2, shine=1.0)
    p = ease(prog(u, .1, 1.0))
    with g.at(CX - 10, 620, 1, rot=2.2 - 1.0 * p):
        g.rrect(-70, -110, 140, 200, 30); g.fill('#FFFFFF', .6); g.rrect(-70, -40, 140, 130, 26); g.fill('#F5C34A')
    g.rrect(CX - 12, 700, 24, 230 * p, 12); g.fill('#F5C34A', .8)
    for k in range(4):
        ph = (u * .9 + k / 4) % 1
        x = 190 + k * 200
        y = lerp(600, 880, ph) if ph < .6 else lerp(880, 650, (ph - .6) / .4)
        o2(g, x, y, 28, a=.9)
    with g.at(CX, 1150, out_back(I.at('oxygen', .5))):
        g.pill(0, 0, 280, 66, OXY, 'NO ENTRY', '#FFFFFF', 34)


def s12(g, u, I):         # blanch in boiling water, but softer
    pot(g, CX, 1030, 1.15, I.t)
    for k in range(3):
        ph = clamp((u - k * .3) / .9)
        with g.at(CX - 120 + k * 120, lerp(600, 830, ease(ph)), .45, rot=k):
            wedge(g, 0, 0, 1.0)
    with g.at(CX, 620, out_back(I.at('soft', .5))):
        g.pill(0, 0, 300, 66, '#9AA3AD', 'BUT SOFTER', '#FFFFFF', 34)


def s13(g, u, I):         # echo: halves and chef, case closed
    board(g, 1110)
    half(g, 340, 940, 140, I.t, brown=.8, face='happy', rot=-.1)
    mascots.draw(g, 'chef', 700, 920, 280, I.t, 'idle')
    with g.at(CX, 640, out_back(prog(u, .3, .8))):
        g.pill(0, 0, 380, 84, RED, 'CASE CLOSED', '#FFFFFF', 40)


def s14(g, u, I):         # question: lemon, pineapple, syrup?
    g.ellipse(CX, 1100, 300, 60); g.fill('#FFFFFF'); g.ellipse(CX, 1100, 300, 60); g.stroke('#E0D0B8', 6)
    for k in range(3):
        wedge(g, 360 + k * 130, 1075, .55, rot=(k - 1) * .2)
    opts = [(220, 'lemon'), (CX, 'pine'), (760, 'syrup')]
    for i, (x, kind) in enumerate(opts):
        p = out_back(prog(u, .2 + i * .25, .6 + i * .25))
        with g.at(x, 740, p):
            g.card(-110, -130, 220, 240, '#FFFFFF', 34)
            if kind == 'lemon':
                lemon(g, 0, 0, .6, I.t, cut=True)
            elif kind == 'pine':
                pineapple(g, 0, 20, .5, I.t)
            else:
                g.rrect(-45, -70, 90, 130, 20); g.fill('#F5C34A'); g.rrect(-30, -95, 60, 30, 10); g.fill('#8A5A2C')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14])}
