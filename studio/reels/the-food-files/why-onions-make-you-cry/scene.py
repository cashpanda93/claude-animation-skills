"""The Food Files pilot: why onions make you cry. Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, wobble

CX = 490
SKIN, SKIN2, FLESH = '#C9853E', '#A86A2C', '#FFF4E0'
INK = '#3A1608'
RED, BLUE, ACID, GAS = '#E6392B', '#3B82F6', '#F5C518', '#B8E986'


def board(g, y=1080):
    g.rrect(140, y, 700, 70, 30); g.paint(g.lgrad(0, y, 0, y + 70, [(0, '#D9A066'), (1, '#B57B45')]))
    g.circle(800, y + 35, 14); g.fill('#8A5A2C')


def onion(g, x, y, s, t, face='grumpy', a=1.0):
    with g.at(x, y + math.sin(t * 2.2) * 4 * s, s, alpha=a):
        g.ctx.move_to(0, -150)
        g.ctx.curve_to(40, -100, 130, -60, 120, 20)
        g.ctx.curve_to(110, 100, 50, 120, 0, 120)
        g.ctx.curve_to(-50, 120, -110, 100, -120, 20)
        g.ctx.curve_to(-130, -60, -40, -100, 0, -150)
        g.paint(g.rgrad(-30, -20, 160, [(0, '#E7A75E'), (1, SKIN)]))
        for k in (-1, 1):
            g.ctx.move_to(0, -140); g.ctx.curve_to(k * 70, -80, k * 80, 40, k * 30, 115)
        g.stroke(SKIN2, 4)
        g.ctx.move_to(-6, -150); g.ctx.line_to(-14, -200); g.ctx.move_to(6, -150); g.ctx.line_to(12, -196)
        g.stroke('#7A9A3A', 8)
        for k in (-1, 1):
            g.circle(k * 40, -10, 15); g.fill('#FFFFFF'); g.circle(k * 40 + 3, -7, 8); g.fill(INK)
        if face == 'grumpy':
            for k in (-1, 1):
                g.ctx.move_to(k * 62, -42); g.ctx.line_to(k * 20, -30)
            g.stroke(INK, 8)
            g.ctx.arc(0, 52, 22, 1.15 * math.pi, 1.85 * math.pi); g.stroke(INK, 6)
        else:
            g.ctx.arc(0, 30, 20, .15 * math.pi, .85 * math.pi); g.stroke(INK, 6)


def knife(g, x, y, s=1.0, rot=0.0, shine=0.0):
    with g.at(x, y, s, rot=rot):
        g.ctx.move_to(0, 0); g.ctx.line_to(300, 0); g.ctx.curve_to(330, 0, 330, 50, 290, 56); g.ctx.line_to(0, 56); g.ctx.close_path()
        g.paint(g.lgrad(0, 0, 0, 56, [(0, '#F4F6F8'), (1, '#A9B2BC')]))
        g.rrect(-150, 6, 150, 46, 18); g.fill('#3A1608')
        if shine:
            g.sparkle(250, 10, 30 * shine)


def cells(g, x, y, w, h, n, m, mix, t, react=0.0, gas=0.0):
    """Grid of onion cells. mix 0 = red and blue kept apart, 1 = mixed. react: blue -> acid. gas: acid rises."""
    cw, ch = w / n, h / m
    for i in range(n):
        for j in range(m):
            cx, cy = x + (i + .5) * cw, y + (j + .5) * ch
            g.rrect(cx - cw / 2 + 4, cy - ch / 2 + 4, cw - 8, ch - 8, 14); g.fill(FLESH)
            g.rrect(cx - cw / 2 + 4, cy - ch / 2 + 4, cw - 8, ch - 8, 14); g.stroke('#E8C9A0', 3)
            wall = 1 - mix
            if wall > .05:
                g.ctx.move_to(cx, cy - ch / 2 + 10); g.ctx.line_to(cx, cy + ch / 2 - 10); g.stroke('#E8C9A0', 4, a=wall)
            for k in range(3):
                ph = i * 1.7 + j * 2.3 + k * 2.1
                rx = lerp(cx - cw * .25, cx + math.sin(ph + t * 2) * cw * .3, mix)
                bx = lerp(cx + cw * .25, cx + math.cos(ph * 1.3 + t * 2) * cw * .3, mix)
                ry = cy + (k - 1) * ch * .25 + math.sin(t * 3 + ph) * 3
                by = cy + (k - 1) * ch * .25 + math.cos(t * 3 + ph) * 3 - gas * 160 * ((k + i + j) % 3 + 1) / 3
                g.circle(rx, ry, 9); g.fill(RED)
                col = BLUE if react < .5 else (ACID if gas < .3 else GAS)
                r = 9 + 5 * gas
                if react >= .5 and gas < .3:
                    bx += math.sin(t * 20 + ph) * 4
                g.circle(bx, by, r); g.fill(col, 1 - gas * .4)


def eye(g, x, y, s, t, water=0.0, red=0.0):
    with g.at(x, y, s):
        g.ctx.move_to(-160, 0); g.ctx.curve_to(-80, -110, 80, -110, 160, 0); g.ctx.curve_to(80, 110, -80, 110, -160, 0)
        g.fill('#FFFFFF')
        for k in range(4):
            g.ctx.move_to(-140 + k * 15, 10 - k * 8); g.ctx.line_to(-90 + k * 20, k * 5)
        g.stroke('#E6392B', 3, a=red)
        g.circle(0, 0, 62); g.fill('#7A4A2C'); g.circle(0, 0, 30); g.fill(INK); g.circle(18, -18, 12); g.fill('#FFFFFF')
        g.ctx.move_to(-160, 0); g.ctx.curve_to(-80, -110, 80, -110, 160, 0); g.ctx.curve_to(80, 110, -80, 110, -160, 0)
        g.stroke(INK, 8)
        for k in range(5):
            ang = math.pi * (1.15 + k * .17)
            g.ctx.move_to(math.cos(ang) * 150, math.sin(ang) * 95 - 10); g.ctx.line_to(math.cos(ang) * 185, math.sin(ang) * 125 - 10)
        g.stroke(INK, 8)
        if water:
            for k in range(3):
                ph = (t * .9 + k / 3) % 1
                g.droplet(120 + k * 10, 70 + ph * 260, 22, '#5CC8FF', a=water * math.sin(ph * math.pi))


def s0(g, u, I):          # poster
    board(g)
    onion(g, 560, 900, 1.25, I.t)
    knife(g, 610, 1000, .9, rot=-.25)
    mascots.draw(g, 'chef', 210, 760, 270, I.t, 'goggles')


def s1(g, u, I):          # cells with two ingredients kept apart
    p = ease_out(prog(u, 0, .7))
    g.card(110, 560, 760, 560, '#FFFFFF', 46, a=p)
    cells(g, 140, 590, 700, 500, 4, 3, 0.0, I.t)
    with g.at(300, 1170, out_back(prog(u, .8, 1.3))):
        g.pill(0, 0, 220, 70, RED, 'ENZYME', '#FFFFFF', 34)
    with g.at(680, 1170, out_back(prog(u, 1.1, 1.6))):
        g.pill(0, 0, 220, 70, BLUE, 'SULFUR', '#FFFFFF', 34)


def s2(g, u, I):          # knife slices, contents mix
    c = I.since('cuts')
    m = ease(clamp(c / 1.0)) if c > 0 else 0
    g.card(110, 560, 760, 560, '#FFFFFF', 46)
    cells(g, 140, 590, 700, 500, 4, 3, m, I.t)
    kx = lerp(-200, 1100, ease(clamp((c + .3) / 1.1))) if c > -.3 else -400
    knife(g, kx, 820, 1.2, rot=.05)


def s3(g, u, I):          # enzyme turns one into an unstable acid
    g.card(110, 560, 760, 560, '#FFFFFF', 46)
    r = prog(u, .8, 1.4)
    cells(g, 140, 590, 700, 500, 4, 3, 1.0, I.t, react=r)
    with g.at(CX, 1170, out_back(r)):
        g.pill(0, 0, 360, 70, ACID, 'UNSTABLE ACID', INK, 34)


def s4(g, u, I):          # second enzyme makes a gas
    g.card(110, 560, 760, 560, '#FFFFFF', 46)
    gp = ease(prog(u, .6, 2.6))
    with g.clip_rect(110, 560, 760, 560, 46):
        cells(g, 140, 590, 700, 500, 4, 3, 1.0, I.t, react=1, gas=gp)
    for k in range(4):
        g.smoke(250 + k * 160, 700, I.t + k, 1.2, GAS, a=.5 * gp, seed=k + 3)
    with g.at(CX, 1170, out_back(I.at('gas', .5))):
        g.pill(0, 0, 200, 70, '#6FBF3A', 'GAS!', '#FFFFFF', 38)


def s5(g, u, I):          # lachrymatory factor = tear maker
    p = out_back(prog(u, 0, .6))
    with g.at(CX, 720, p):
        g.card(-360, -120, 720, 240, '#FFFFFF', 40)
        g.text(0, -30, 'Lachrymatory factor', 56, INK)
        g.text(0, 40, 'syn-propanethial-S-oxide', 34, '#8A6A55', which='body')
    q = out_back(I.at('tear', .6))
    g.droplet(CX - 260, 1000, 60 * q, '#5CC8FF')
    with g.at(CX + 60, 1010, q):
        g.pill(0, 0, 440, 100, RED, 'TEAR MAKER', '#FFFFFF', 50)


def s6(g, u, I):          # gas floats up to your eyes
    board(g, 1100)
    with g.at(CX, 1010, .8):
        onion(g, 0, 0, 1, I.t)
    gp = prog(u, 0, 2.5)
    for k in range(3):
        g.smoke(CX - 60 + k * 60, 940 - gp * 250, I.t + k * .7, 1.3, GAS, a=.6, seed=k + 9)
    eye(g, CX, 620, .9, I.t, red=prog(u, 1.6, 2.6))


def s7(g, u, I):          # nerves irritated, tears wash it away
    eye(g, CX, 760, 1.5, I.t, water=prog(u, .6, 1.4), red=1)
    for k, sx in enumerate((-1, 1)):
        x0 = CX + sx * 280
        g.ctx.move_to(x0, 560)
        for j in range(6):
            g.ctx.line_to(x0 + sx * (20 if j % 2 else -20), 560 + j * 30)
        g.stroke('#FF8A1F', 8, a=.5 + .5 * math.sin(I.t * 10 + k))


def s8(g, u, I):          # self-defense: shield + a hungry critter backing off
    onion(g, CX, 880, 1.2, I.t)
    p = out_back(prog(u, .4, 1.0))
    with g.at(CX, 880, p, alpha=.85):
        g.ctx.move_to(0, -260); g.ctx.curve_to(170, -220, 220, -200, 220, -150)
        g.ctx.curve_to(220, 60, 100, 200, 0, 260); g.ctx.curve_to(-100, 200, -220, 60, -220, -150)
        g.ctx.curve_to(-220, -200, -170, -220, 0, -260)
        g.stroke('#6FBF3A', 14)
    mx = lerp(860, 940, ease(prog(u, 1.2, 2.2)))
    with g.at(mx, 1060, .8):
        g.ellipse(0, 0, 70, 46); g.fill('#9AA3AD')
        g.circle(-60, -30, 40); g.fill('#9AA3AD')
        g.circle(-80, -64, 18); g.fill('#C7CED6')
        g.circle(-74, -36, 7); g.fill(INK)
        g.ctx.move_to(70, 10); g.ctx.curve_to(130, 0, 130, 60, 170, 40); g.stroke('#9AA3AD', 8)
        g.droplet(-30, -80, 14, '#5CC8FF', a=prog(u, 1.4, 1.8))


def s9(g, u, I):          # how to cry less
    mascots.draw(g, 'chef', CX, 880, 400, I.t, 'think')
    g.qmark(CX + 250, 640, 160, RED, a=prog(u, .2, .6))


def s10(g, u, I):         # sharp knife crushes fewer cells
    g.card(110, 560, 360, 520, '#FFFFFF', 40)
    g.card(510, 560, 360, 520, '#FFFFFF', 40)
    knife(g, 210, 640, .55, shine=1.0)
    knife(g, 620, 640, .55)
    with g.clip_rect(130, 720, 320, 300, 20):
        cells(g, 130, 720, 320, 300, 3, 3, 0, I.t)
    with g.clip_rect(530, 720, 320, 300, 20):
        cells(g, 530, 720, 320, 300, 3, 3, 1, I.t, react=1)
    g.check(290, 1050, 1.0, '#2FA84F')
    g.cross(690, 1050, 1.0, RED)


def s11(g, u, I):         # chill it first
    g.card(250, 600, 480, 560, '#E8F6FF', 50, border='#9ED5F5')
    g.rrect(250, 840, 480, 10, 4); g.fill('#9ED5F5')
    with g.at(CX, 760, .55):
        onion(g, 0, 0, 1, I.t, face='happy')
    for k in range(6):
        ph = (u * .4 + k / 6) % 1
        g.sparkle(300 + k * 75, 640 + ph * 480, 18, '#FFFFFF', a=math.sin(ph * math.pi))
    with g.at(CX, 1020, out_back(prog(u, .6, 1.1))):
        g.pill(0, 0, 300, 70, '#5CC8FF', 'MIGHT HELP', INK, 34)


def s12(g, u, I):         # goggles
    mascots.draw(g, 'chef', CX, 860, 470 * out_back(prog(u, 0, .5)), I.t, 'goggles')
    for k in range(5):
        ang = k * math.tau / 5 + I.t * .8
        g.star(CX + math.cos(ang) * 320, 860 + math.sin(ang) * 300, 20, '#FF8A1F', .85)


def s13(g, u, I):         # now you know: onion vs chef, chef wins a wink
    board(g, 1100)
    onion(g, 360, 950, 1.0, I.t)
    mascots.draw(g, 'chef', 700, 900, 330, I.t, 'goggles')
    with g.at(CX, 650, out_back(prog(u, .3, .8))):
        g.pill(0, 0, 360, 84, RED, 'CASE CLOSED', '#FFFFFF', 40)


def s14(g, u, I):         # question
    board(g, 1100)
    onion(g, 330, 960, .9, I.t, face='happy')
    mascots.draw(g, 'chef', 690, 880, 330, I.t, 'think')
    g.qmark(CX, 640, 130, RED, a=prog(u, .3, .8))


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14])}
