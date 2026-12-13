"""Little Big Facts pilot: sea otters have secret pockets. Visual zone y 520-1180, centre x 490. Gentle, kid-safe."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, wobble

CX = 490
FUR, BELLY, FACE = '#8A5A3C', '#C99A6E', '#F1DCC0'
NAVY = '#0B2A55'


def sea(g, t, y=980):
    for k in range(3):
        g.ctx.move_to(0, y + k * 40)
        for x in range(0, 1100, 40):
            g.ctx.line_to(x, y + k * 40 + math.sin(x * .02 + t * 2 + k) * 14)
        g.ctx.line_to(1080, 1200); g.ctx.line_to(0, 1200); g.ctx.close_path()
        g.fill(['#4FB3E8', '#3A9FDB', '#2A86C6'][k], .9)


def rock(g, x, y, s=1.0):
    g.ctx.move_to(x - 30 * s, y)
    g.smooth([(x - 30 * s, y), (x - 20 * s, y - 22 * s), (x + 10 * s, y - 26 * s), (x + 32 * s, y - 6 * s), (x + 24 * s, y + 16 * s), (x - 14 * s, y + 18 * s)], close=True)
    g.paint(g.rgrad(x - 10 * s, y - 12 * s, 40 * s, [(0, '#C9CED6'), (1, '#7D8592')]))


def clam(g, x, y, s=1.0, open_=0.0):
    for k, ang in enumerate((-open_ * .6, 0)):
        with g.at(x, y, s, rot=ang):
            g.ctx.move_to(-40, 0); g.ctx.curve_to(-40, -50, 40, -50, 40, 0); g.ctx.close_path()
            g.paint(g.lgrad(0, -40, 0, 0, [(0, '#FFE0C2'), (1, '#E8A87C')]))
            for j in range(-2, 3):
                g.ctx.move_to(0, 0); g.ctx.line_to(j * 14, -34)
            g.stroke('#C9875C', 3)


def otter(g, x, y, s, t, pose='float', hold=None, wrap=0.0, look=(0, 0)):
    """Sea otter floating on its back. (x, y) = centre of belly."""
    bob = math.sin(t * 2) * 8 * s
    with g.at(x, y + bob, s, rot=math.sin(t * 1.4) * .04):
        # tail and feet
        g.ellipse(200, -10, 70, 22); g.fill(FUR)
        for k in (-1, 1):
            g.ellipse(150, -40 + k * 30, 34, 18); g.fill('#5E3B26')
        # body
        g.ellipse(0, 0, 190, 78); g.paint(g.rgrad(-20, -30, 200, [(0, '#A87250'), (1, FUR)]))
        g.ellipse(-10, -20, 140, 48); g.fill(BELLY)
        # head
        g.circle(-205, -30, 72); g.paint(g.rgrad(-215, -55, 90, [(0, '#FFF1DD'), (1, FACE)]))
        for k in (-1, 1):
            g.circle(-205 + k * 52, -88, 16); g.fill(FUR)
        bl = 1.0 if (t % 3.3) > .12 else .1
        for k in (-1, 1):
            g.ellipse(-205 + k * 24, -44 + look[1] * 3, 9, 9 * bl); g.fill('#2A1A12')
        g.ellipse(-205, -18, 14, 9); g.fill('#2A1A12')
        g.ctx.arc(-213, -6, 9, .1 * math.pi, .9 * math.pi); g.ctx.arc(-197, -6, 9, .1 * math.pi, .9 * math.pi); g.stroke('#2A1A12', 3)
        for k in (-1, 1):
            g.ellipse(-205 + k * 44, -16, 12, 8); g.fill('#FF9AB2', .6)
        # paws on chest
        for k, px in enumerate((-110, -60)):
            g.circle(px, -60, 20); g.fill('#5E3B26')
        if hold == 'rock':
            rock(g, -85, -92, 1.1)
        if hold == 'clam':
            clam(g, -85, -80, 1.0)
        if wrap:
            for k in range(4):
                g.ctx.move_to(-150 + k * 90, -90)
                g.ctx.curve_to(-120 + k * 90, -40, -170 + k * 90, 40, -140 + k * 90, 90)
                g.stroke('#2E9E5B', 26 * wrap)


def s0(g, u, I):          # poster
    sea(g, I.t)
    otter(g, 560, 950, 1.35, I.t, hold='rock')
    p = I.at('pocket', .5)
    if p > 0:
        with g.at(445, 790, out_back(p)):
            g.circle(0, 0, 54); g.stroke('#FFD93D', 10)
    mascots.draw(g, 'pip', 180, 640, 250, I.t, 'wave')


def s1(g, u, I):          # Pip says hi
    mascots.draw(g, 'pip', CX, 850, 520 * out_back(prog(u, 0, .6)), I.t, 'wave')
    for k in range(6):
        ang = k * math.tau / 6 + I.t
        g.star(CX + math.cos(ang) * 330, 850 + math.sin(ang) * 300, 22, '#FFD93D', .9)


def s2(g, u, I):          # floating otter
    sea(g, I.t, 1000)
    otter(g, lerp(700, 500, ease(prog(u, 0, 2))), 990, 1.05, I.t)
    mascots.draw(g, 'pip', 160, 700, 190, I.t, 'idle', look=(1, .3))


def s3(g, u, I):          # zoom on the arm fold
    with g.at(CX + 150, 900, 2.0):
        otter(g, 0, 0, 1, I.t * .4)
    p = I.at('stretchy', .6)
    with g.at(CX - 20, 780, lerp(1, 1.0 + .08 * math.sin(I.t * 6), p)):
        g.circle(0, 0, 120); g.stroke('#FFD93D', 12, a=p)
    with g.at(CX - 20, 600, out_back(p)):
        g.pill(0, 0, 360, 80, '#FFD93D', 'POCKET!', NAVY, 44)


def s4(g, u, I):          # snacks and a rock go in
    sea(g, I.t, 1010)
    otter(g, 540, 990, 1.05, I.t)
    p1, p2 = I.at('snack', .7), I.at('rock', .7)
    clam(g, lerp(160, 420, p1), lerp(640, 900, ease(p1)), 1.0 - .4 * p1)
    rock(g, lerp(820, 440, p2), lerp(640, 900, ease(p2)), 1.3 - .4 * p2)


def s5(g, u, I):          # crack the clam
    sea(g, I.t, 1030)
    otter(g, 560, 1010, 1.05, I.t, hold='clam')
    hit = I.since('crack')
    tap = abs(math.sin(max(0, hit) * 9)) if hit < 1.4 else 0
    rock(g, 470, 820 - tap * 60, 1.3)
    if hit > .3:
        for k in range(5):
            ang = -math.pi / 2 + (k - 2) * .5
            g.ctx.move_to(470 + math.cos(ang) * 60, 900 + math.sin(ang) * 60)
            g.ctx.line_to(470 + math.cos(ang) * 100, 900 + math.sin(ang) * 100)
        g.stroke('#FFFFFF', 7, a=clamp(1.5 - hit))


def s6(g, u, I):          # tool users: otter + human hand with hammer icon
    g.card(110, 600, 340, 420, '#FFFFFF', 40)
    g.card(530, 600, 340, 420, '#FFFFFF', 40)
    rock(g, 280, 800, 2.2)
    g.rrect(670, 700, 60, 220, 20); g.fill('#B07A4A')
    g.rrect(610, 680, 180, 70, 20); g.fill('#7D8592')
    g.text(280, 980, 'OTTER', 46, NAVY)
    g.text(700, 980, 'PEOPLE', 46, NAVY)
    with g.at(CX, 1110, out_back(I.at('users', .5))):
        g.pill(0, 0, 380, 84, '#FFD93D', 'TOOL USERS', NAVY, 44)


def kelp(g, x, t, h=520, a=1.0):
    g.ctx.move_to(x, 1180)
    for k in range(12):
        g.ctx.line_to(x + math.sin(t * 1.5 + k * .7) * 26, 1180 - k * h / 11)
    g.stroke('#2E9E5B', 22, a=a)
    for k in range(1, 11, 2):
        yy = 1180 - k * h / 11
        g.ellipse(x + 30 + math.sin(t + k) * 20, yy, 34, 14); g.fill('#3DBB6E', a)


def s7(g, u, I):          # nap wrapped in seaweed
    for x in (150, 300, 680, 830):
        kelp(g, x, I.t)
    sea(g, I.t, 1000)
    otter(g, 520, 980, 1.0, I.t * .6, wrap=I.at('wrap', 1.0))
    for k in range(3):
        ph = (u * .5 + k / 3) % 1
        g.text(260 + ph * 60, 820 - ph * 140, 'z', 56 + k * 8, NAVY, a=math.sin(ph * math.pi))


def s8(g, u, I):          # holding paws
    sea(g, I.t, 1000)
    otter(g, 330, 930, 1.0, I.t)
    with g.at(680, 1010, 1, sx=-1, sy=1):
        otter(g, 0, 0, 1.0, I.t + .5)
    p = I.at('paws', .6)
    g.circle(500, 880, 22); g.fill('#5E3B26', p)
    for k in range(4):
        ph = (u * .6 + k / 4) % 1
        g.star(500 + math.sin(k * 2) * 60, 820 - ph * 200, 18 * p, '#FF7FA0', math.sin(ph * math.pi) * p, n=5)


def fur(g, x, y, w, h, t, dense=1.0):
    n = int(30 * dense)
    for i in range(n):
        for j in range(int(n * h / w)):
            px, py = x + (i + .5) * w / n, y + (j + .5) * h / (n * h / w)
            g.ctx.move_to(px, py + 10); g.ctx.line_to(px + math.sin(t * 2 + i * .3 + j) * 4, py - 10)
    g.stroke('#8A5A3C', 3)


def s9(g, u, I):          # thick fur close-up
    g.card(140, 560, 700, 560, '#F1DCC0', 50)
    with g.clip_rect(140, 560, 700, 560, 50):
        fur(g, 140, 560, 700, 560, I.t, 1.0)


def s10(g, u, I):         # a million hairs in a stamp-sized spot
    with g.at(CX, 830):
        g.rrect(-200, -230, 400, 460, 16); g.fill('#FFFFFF')
        for k in range(16):
            g.circle(-200 + k * 26.6, -230, 9); g.circle(-200 + k * 26.6, 230, 9)
        g.fill('#7EC8F7')
        with g.clip_rect(-170, -200, 340, 400, 8):
            fur(g, -170, -200, 340, 400, I.t, 1.4)
    p = prog(u, .2, 2.4)
    with g.at(CX, 1150):
        g.pill(0, -20, 520, 100, '#FFD93D', None)
        g.counter(0, 0, 0, 1000000, p, '{:,.0f}', 60, NAVY)


def s11(g, u, I):         # question: Pip thinks, pocket items float
    mascots.draw(g, 'pip', CX, 920, 380, I.t, 'think')
    for k, (dx, dy) in enumerate(((-300, -260), (0, -330), (300, -260))):
        with g.at(CX + dx, 900 + dy + math.sin(I.t * 2 + k) * 14, out_back(prog(u, .3 + k * .3, .8 + k * .3))):
            g.circle(0, 0, 80); g.fill('#FFFFFF')
            if k == 0:
                rock(g, 0, 0, 1.3)
            elif k == 1:
                g.qmark(0, 0, 110, NAVY)
            else:
                g.star(0, 0, 46, '#FFD93D')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11])}
