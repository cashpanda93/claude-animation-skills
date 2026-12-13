"""Little Big Facts #4: octopuses have three hearts and blue blood. Coral reef scenes. Visual zone y 520-1180, centre x 490."""
import math
import random

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
NAVY = '#0B2A55'
OCTO, OCTO_D, OCTO_L = '#F07A6A', '#C9534A', '#FFB4A2'
SUCK = '#FFE3D6'
BLUE = '#3F7BF2'


# ------------------------------------------------------------------ settings
def reef(g, t, top='#4FD1E8', bot='#1D6FB0', floor_y=1170):
    g.ctx.rectangle(-200, -200, 1480, 2320)
    g.paint(g.vgrad(0, 1500, [(0, top), (1, bot)]))
    for k in range(5):
        x0 = -80 + k * 240 + 30 * math.sin(t * .25 + k)
        g.poly([(x0, -100), (x0 + 100, -100), (x0 + 300, 1300), (x0 + 150, 1300)]); g.fill('#FFFFFF', .05)
    R = random.Random(11)
    for i in range(18):
        bx = R.uniform(20, 940); sp = R.uniform(40, 80)
        by = 1200 - ((t * sp + R.uniform(0, 800)) % 800)
        g.circle(bx + 8 * math.sin(t * 2 + i), by, R.uniform(4, 10)); g.stroke('#FFFFFF', 2.5, .5)
    g.ctx.move_to(-200, floor_y)
    for x in range(-200, 1300, 50):
        g.ctx.line_to(x, floor_y - 10 + 14 * math.sin(x * .012))
    g.ctx.line_to(1300, 2200); g.ctx.line_to(-200, 2200); g.ctx.close_path()
    g.paint(g.vgrad(floor_y - 20, 1600, [(0, '#F6DDA8'), (1, '#D8B070')]))
    coral(g, 90, floor_y, t, '#FF8FB1')
    coral(g, 860, floor_y + 5, t + 1, '#B48CFF', .8)
    for x, col in ((200, '#FFD166'), (760, '#7FE0C2')):
        for k in range(3):
            g.circle(x + k * 26 - 26, floor_y - 18 - (k % 2) * 16, 22); g.fill(col)
    seagrass(g, 300, floor_y, t)
    seagrass(g, 680, floor_y, t + 2)


def coral(g, x, y, t, col, s=1.0):
    def branch(x0, y0, ang, ln, d):
        x1, y1 = x0 + math.cos(ang) * ln, y0 + math.sin(ang) * ln
        g.ctx.move_to(x0, y0); g.ctx.line_to(x1, y1); g.stroke(col, 16 * s * (d / 3 + .3))
        if d > 0:
            sw = math.sin(t * 1.2 + d) * .05
            branch(x1, y1, ang - .45 + sw, ln * .72, d - 1)
            branch(x1, y1, ang + .45 + sw, ln * .72, d - 1)
        else:
            g.circle(x1, y1, 10 * s); g.fill(col)
    branch(x, y, -math.pi / 2, 90 * s, 3)


def seagrass(g, x, y, t, n=4):
    for k in range(n):
        g.ctx.move_to(x + k * 14, y)
        for j in range(1, 7):
            g.ctx.line_to(x + k * 14 + math.sin(t * 1.5 + j * .7 + k) * 12, y - j * 28)
        g.stroke('#2FB37A', 10, .9)


def heart(g, x, y, s, col='#FF5C7A', a=1.0, beat=0.0):
    s *= 1 + .12 * beat
    g.ctx.move_to(x, y + 30 * s)
    g.ctx.curve_to(x - 52 * s, y - 4 * s, x - 30 * s, y - 50 * s, x, y - 24 * s)
    g.ctx.curve_to(x + 30 * s, y - 50 * s, x + 52 * s, y - 4 * s, x, y + 30 * s)
    g.paint(g.rgrad(x - 14 * s, y - 16 * s, 60 * s, [(0, '#FFB0C0'), (.6, col), (1, '#C2304E')]))
    g.ellipse(x - 18 * s, y - 18 * s, 8 * s, 5 * s); g.fill('#FFFFFF', .5 * a)


def beat(t, rate=1.6, ph=0.0):
    return max(0.0, math.sin((t * rate + ph) * math.tau)) ** 6


# ------------------------------------------------------------------ the octopus
def arm(g, bx, by, a0, ln, t, ph, curl=1.6, wave=.35, r0=26, col=OCTO, suckers=True):
    n = 22
    pts, ang, x, y = [], a0, bx, by
    for i in range(n + 1):
        s = i / n
        pts.append((x, y, lerp(r0, 5, s)))
        ang = a0 + curl * s * s + wave * math.sin(t * 2.2 + s * 4 + ph)
        x += math.cos(ang) * ln / n
        y += math.sin(ang) * ln / n
    for (px, py, r) in pts:
        g.circle(px, py, r); g.fill(col)
    if suckers:
        for i in range(2, n - 2, 2):
            px, py, r = pts[i]
            nx, ny = pts[i + 1][0] - px, pts[i + 1][1] - py
            d = math.hypot(nx, ny) or 1
            ox, oy = -ny / d * r * .55, nx / d * r * .55
            g.circle(px + ox, py + oy, r * .38); g.fill(SUCK)
    return pts


def octopus(g, x, y, s, t, mood='happy', xray=0.0, beats=(1, 1, 1), swim=0.0, walk=0.0, col=OCTO, wave_arm=False):
    """Friendly octopus. (x, y) = centre of the eyes; mantle above, arms below."""
    with g.at(x, y, s):
        # arms: spread when relaxed, trailing when swimming
        for k in range(8):
            side = -1 if k < 4 else 1
            j = k if k < 4 else 7 - k
            base_ang = math.pi / 2 - side * (.3 + j * .34)
            a0 = lerp(base_ang, math.pi / 2 - side * .08 * j, swim)
            curl = lerp(-side * 1.4, -side * .3, swim)
            ln = lerp(260, 330, swim) - j * 6
            ph = k * .8 + walk * (k % 2) * math.pi
            wv = .35 + .25 * walk
            if wave_arm and k == 7:
                a0, curl, wv = -math.pi * .15, -1.6, .6
            arm(g, side * (20 + j * 14), 40, a0, ln, t * (1 + walk), ph, curl, wv, 28, col)
        # mantle
        g.ctx.move_to(-115, 40)
        g.ctx.curve_to(-160, -120, -100, -300, 0, -300)
        g.ctx.curve_to(100, -300, 160, -120, 115, 40)
        g.ctx.curve_to(60, 70, -60, 70, -115, 40)
        g.paint(g.rgrad(-40, -200, 280, [(0, OCTO_L), (.6, col), (1, OCTO_D)]))
        for (sx, sy, r) in ((-50, -220, 14), (40, -240, 10), (70, -170, 12), (-80, -140, 9), (10, -180, 8)):
            g.circle(sx, sy, r); g.fill(OCTO_D, .35)
        if xray > 0:
            g.ellipse(0, -120, 105, 150); g.fill('#FFFFFF', .55 * xray)
            for side in (-1, 1):
                with g.at(side * 55, -110, 1):
                    for k in range(6):
                        g.ctx.move_to(0, -50 + k * 18); g.ctx.line_to(side * 30, -44 + k * 18)
                    g.stroke('#FF9AAE', 7, xray)
                heart(g, side * 52, -60, .55, '#FF5C7A', xray, beats[0 if side < 0 else 1])
            heart(g, 0, -150, .85, '#FF5C7A', xray, beats[2])
        # eyes and face
        for side in (-1, 1):
            g.ellipse(side * 48, -10, 34, 40); g.fill('#FFFFFF')
            if mood == 'sleepy':
                g.ctx.move_to(side * 48 - 24, -6); g.ctx.line_to(side * 48 + 24, -6); g.stroke(NAVY, 6)
            else:
                g.circle(side * 48 + 4, -4, 20); g.fill(NAVY)
                g.circle(side * 48 - 4, -14, 7); g.fill('#FFFFFF')
        g.ctx.new_sub_path(); g.ctx.arc(0, 22, 20, .15 * math.pi, .85 * math.pi); g.stroke(NAVY, 6)
        for side in (-1, 1):
            g.ellipse(side * 92, 24, 18, 11); g.fill('#FF7FA0', .6)


def snorkel_pip(g, x, y, size, t, pose='wave'):
    mascots.draw(g, 'pip', x, y, size, t, pose)
    s = size / 300
    g.rrect(x - 75 * s, y - 70 * s, 150 * s, 62 * s, 26 * s); g.fill('#BFEFFF', .55)
    g.rrect(x - 75 * s, y - 70 * s, 150 * s, 62 * s, 26 * s); g.stroke('#2F6FE0', 7 * s)
    g.ctx.move_to(x + 75 * s, y - 40 * s); g.ctx.line_to(x + 118 * s, y - 40 * s); g.ctx.line_to(x + 118 * s, y - 160 * s)
    g.stroke('#FFD93D', 14 * s)


def label(g, x, y, text, p, w=360, col='#FFD93D', size=42):
    if p <= 0:
        return
    with g.at(x, y, out_back(p)):
        g.pill(0, 0, w, 84, col, text, NAVY, size)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: octopus, three hearts above, blue drop, Pip snorkelling
    reef(g, I.t)
    octopus(g, 590, 860, .95, I.t)
    for k, dx in enumerate((-110, 0, 110)):
        heart(g, 590 + dx, 560 + 10 * math.sin(I.t * 2 + k), .9, beat=beat(I.t, 1.4, k * .2))
    p = I.at('blue', .5)
    g.droplet(820, 700, 34 * (.75 + .25 * out_back(p)), BLUE)
    snorkel_pip(g, 170, 760, 250, I.t)


def s1(g, u, I):          # Pip dives in
    reef(g, I.t, '#7FE3F2', '#2C85C6')
    y = lerp(560, 860, ease(prog(u, 0, 1.4)))
    for k in range(8):
        ph = (I.t * .8 + k / 8) % 1
        g.circle(CX + 60 + 20 * math.sin(k), y - 150 - ph * 300, 8 + k % 3 * 4); g.stroke('#FFFFFF', 3, (1 - ph) * .8)
    snorkel_pip(g, CX, y, 420, I.t)
    for k, n in enumerate('123'):
        p = prog(I.t, I.word('count') + k * .25, I.word('count') + k * .25 + .3)
        with g.at(180 + k * 0, 640 + k * 150, out_back(p)):
            g.circle(0, 0, 56); g.fill('#FFFFFF')
            g.text(0, 22, n, 64, NAVY)


def s2(g, u, I):          # x-ray: two gill hearts
    reef(g, I.t, '#5BC7E6', '#1F5E9E')
    pg = I.at('two', .6)
    octopus(g, CX, 1000, 1.05, I.t, xray=pg, beats=(beat(I.t, 1.6), beat(I.t, 1.6, .5), 0))
    for side in (-1, 1):
        x0 = CX + side * 55 * 1.05
        for k in range(4):
            ph = (I.t * .7 + k / 4) % 1
            g.circle(x0 + side * 60 * ph, 1000 - 60 * 1.05 - ph * 80, 9); g.fill('#9FE3FF', pg * math.sin(ph * math.pi))
    label(g, 230, 640, 'GILL HEARTS', I.at('gills', .5), 340, '#FFFFFF', 36)
    label(g, 760, 640, 'OXYGEN', I.at('oxygen', .5), 260, '#7FE0C2', 36)


def s3(g, u, I):          # x-ray: the third heart pumps to the body, flow dots run down the arms
    reef(g, I.t, '#5BC7E6', '#1F5E9E')
    p = I.at('third', .5)
    octopus(g, CX, 960, 1.05, I.t, xray=1, beats=(0, 0, beat(I.t, 1.6) * p))
    for k in range(10):
        ph = (I.t * .6 + k / 10) % 1
        ang = math.pi / 2 + (k - 4.5) * .3
        r = 40 + ph * 300
        g.circle(CX + math.cos(ang) * r, 960 - 150 * 1.05 + 160 + math.sin(ang) * r * .8, 9); g.fill('#FFD93D', p * (1 - ph))
    with g.at(CX, 620, out_back(p)):
        g.circle(0, 0, 60); g.fill('#FFFFFF')
        g.text(0, 24, '3', 70, NAVY)


def s4(g, u, I):          # swimming: arms trail, heart three takes a pause
    reef(g, I.t, '#6ED6F0', '#2470B5')
    lift = ease(prog(u, 0, 3))
    octopus(g, 380, lerp(1020, 880, lift), .8, I.t, swim=.9)
    for k in range(6):
        ph = (I.t * 1.2 + k / 6) % 1
        g.circle(380 + math.sin(k * 2) * 40, lerp(1020, 880, lift) + 180 + ph * 160, 6 + k % 3 * 3); g.stroke('#FFFFFF', 3, 1 - ph)
    p = I.at('stops', .5)
    with g.at(770, 700, 1):
        g.circle(0, 0, 110); g.fill('#FFFFFF', .9)
        heart(g, 0, 10, 1.25, '#FF5C7A' if p < .5 else '#FF9AAE', beat=beat(I.t, 1.6) * (1 - p))
        if p > 0:
            with g.at(0, 4, out_back(p)):
                for k in (-1, 1):
                    g.rrect(k * 18 - 8, -26, 16, 52, 6); g.fill(NAVY)


def s5(g, u, I):          # crawling along the sand
    reef(g, I.t, '#7FE3F2', '#2C85C6', 1120)
    x = lerp(300, 620, ease(prog(u, 0, 3.2)))
    octopus(g, x, 830, .78, I.t, walk=1.0)
    g.ctx.move_to(120, 1150)
    for k in range(10):
        g.circle(130 + k * 45, 1150 + (k % 2) * 6, 6)
    g.fill('#C9A56A', .6)
    label(g, 760, 640, 'CRAWL', I.at('crawl', .5), 240)


def s6(g, u, I):          # blue blood: a big blue drop
    reef(g, I.t, '#B4F0FF', '#4FA6E0')
    p = I.at('blue', .6)
    g.glow(CX, 860, 360 * p, '#7FB3FF', .5)
    with g.at(CX, 880, lerp(.4, 1, out_back(p))):
        g.droplet(0, 0, 150, BLUE)
        for side in (-1, 1):
            g.circle(side * 50, 20, 18); g.fill('#FFFFFF')
            g.circle(side * 50 + 3, 24, 9); g.fill(NAVY)
        g.ctx.new_sub_path(); g.ctx.arc(0, 60, 22, .15 * math.pi, .85 * math.pi); g.stroke(NAVY, 6)
    octopus(g, 830, 1060, .35, I.t)


def tile(g, x, y, sym, name, col, a=1.0):
    with g.at(x, y, 1, alpha=a):
        g.rrect(-80, -80, 160, 160, 26); g.paint(g.lgrad(0, -80, 0, 80, [(0, col), (1, '#FFFFFF')]))
        g.rrect(-80, -80, 160, 160, 26); g.stroke(NAVY, 6)
        g.text(0, 20, sym, 70, NAVY)
        g.text(0, 62, name, 26, NAVY)


def s7(g, u, I):          # copper, not iron: two cards
    reef(g, I.t, '#B4F0FF', '#4FA6E0')
    pc, pi = I.at('copper', .5), I.at('iron', .5)
    with g.at(280, 860, lerp(.8, 1, out_back(pc)), alpha=.3 + .7 * pc):
        g.card(-190, -280, 380, 520, '#FFFFFF', 40)
        octopus(g, 0, -130, .32, I.t)
        g.droplet(-60, 40, 34, BLUE)
        tile(g, 60, 60, 'Cu', 'COPPER', '#F0A060')
        g.pill(0, 190, 280, 66, '#FFD93D', 'OCTOPUS', NAVY, 32)
    with g.at(700, 860, lerp(.8, 1, out_back(pi)), alpha=.3 + .7 * pi):
        g.card(-190, -280, 380, 520, '#FFFFFF', 40)
        mascots.draw(g, 'pip', 0, -140, 170, I.t, 'idle')
        g.droplet(-60, 40, 34, '#F0475E')
        tile(g, 60, 60, 'Fe', 'IRON', '#B8C2CF')
        g.pill(0, 190, 240, 66, '#7FE0C2', 'US', NAVY, 32)


def shell(g, x, y, s):
    with g.at(x, y, s):
        g.ctx.move_to(-60, 20); g.ctx.curve_to(-70, -60, 70, -60, 60, 20); g.ctx.close_path()
        g.paint(g.lgrad(0, -50, 0, 20, [(0, '#FFE7F0'), (1, '#FFB0C8')]))
        for k in range(-3, 4):
            g.ctx.move_to(0, 20); g.ctx.line_to(k * 18, -44)
        g.stroke('#E58AA8', 3)
        g.rrect(-24, 16, 48, 16, 6); g.fill('#E58AA8')


def s8(g, u, I):          # an arm reaches out and tastes a shell
    reef(g, I.t, '#6ED6F0', '#2470B5')
    octopus(g, 300, 800, .65, I.t)
    reach = ease(prog(I.t, I.word('taste') - .4, I.word('taste') + .5))
    arm(g, 360, 840, -.2, lerp(200, 380, reach), I.t, 0, .9 - .7 * reach, .15, 20)
    shell(g, 760, 1080, 1.2)
    for k in range(5):
        ang = k * math.tau / 5 + I.t
        g.sparkle(760 + math.cos(ang) * 110, 1040 + math.sin(ang) * 70, 12, '#FFE680', reach)
    label(g, 760, 900, 'YUM?', I.at('arms', .5), 200, '#FFFFFF')


def s9(g, u, I):          # close-up of suckers: touch and taste
    reef(g, I.t, '#B4F0FF', '#4FA6E0')
    with g.at(0, 0, 1):
        arm(g, -60, 1080, -.45, 950, I.t * .5, 0, .5, .08, 70, suckers=True)
    p1, p2 = I.at('touch', .5), I.at('taste', .5)
    label(g, 270, 640, 'TOUCH', p1, 250, '#FFFFFF')
    label(g, 680, 640, 'TASTE', p2, 250)
    for k in range(6):
        ph = (I.t * .7 + k / 6) % 1
        g.sparkle(200 + k * 120, 900 - 80 * math.sin(k) - ph * 120, 12, '#FFE680', p2 * math.sin(ph * math.pi))


def s10(g, u, I):         # recap: octopus waves, three hearts and a blue drop orbit
    reef(g, I.t)
    octopus(g, CX, 880, .85, I.t, wave_arm=True)
    for k in range(4):
        ang = k * math.tau / 4 + I.t * .8
        x, y = CX + math.cos(ang) * 320, 790 + math.sin(ang) * 170
        if k < 3:
            heart(g, x, y, .7, beat=beat(I.t, 1.4, k * .3))
        else:
            g.droplet(x, y, 30, BLUE)
    snorkel_pip(g, 170, 1020, 190, I.t)


def cone(g, x, y, s):
    with g.at(x, y, s):
        g.poly([(-40, -10), (40, -10), (0, 90)]); g.fill('#E8B06A')
        g.circle(0, -30, 46); g.fill('#FFC1D9')
        g.circle(-20, -56, 30); g.fill('#FFF1DC')


def apple(g, x, y, s):
    with g.at(x, y, s):
        g.circle(-20, 0, 50); g.circle(20, 0, 50); g.fill('#FF5C5C')
        g.ctx.move_to(0, -45); g.ctx.line_to(6, -75); g.stroke('#7A4A2A', 8)
        g.ellipse(30, -70, 24, 10); g.fill('#3FA34D')


def s11(g, u, I):         # question: what would you taste first?
    reef(g, I.t, '#9EEBFF', '#3D97D6')
    mascots.draw(g, 'pip', 300, 960, 380, I.t, 'think')
    items = ((600, 640, cone), (780, 840, apple), (580, 1010, None))
    for k, (x, y, fn) in enumerate(items):
        with g.at(x + 40, y + 10 * math.sin(I.t * 2 + k), out_back(prog(u, .3 + k * .35, .8 + k * .35))):
            g.circle(0, 0, 100); g.fill('#FFFFFF')
            if fn:
                fn(g, 0, 0, .9)
            else:
                g.qmark(0, 0, 130, NAVY)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11])}
