"""Little Big Facts #6: penguins give pebbles. Snowy Antarctic scenes, gentoo and Adelie penguins. Visual zone y 520-1180, centre x 490."""
import math
import random

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
NAVY = '#0B2A55'
INK = '#1E2433'
BEAK = '#FF7A2E'


# ------------------------------------------------------------------ settings
def snowland(g, t, ground=1080, top='#A9DDFF', bot='#E6F6FF', bergs=True, flakes=True):
    g.ctx.rectangle(-200, -200, 1480, 2320)
    g.paint(g.vgrad(0, ground, [(0, top), (1, bot)]))
    if bergs:
        for (x, w, h) in ((140, 260, 160), (520, 320, 230), (850, 240, 140)):
            g.poly([(x - w / 2, ground - 40), (x - w * .2, ground - 40 - h), (x + w * .1, ground - 40 - h * .8), (x + w / 2, ground - 40)])
            g.paint(g.lgrad(x - w / 2, 0, x + w / 2, 0, [(0, '#FFFFFF'), (1, '#BFE3F5')]))
    g.ctx.move_to(-200, ground)
    for x in range(-200, 1301, 50):
        g.ctx.line_to(x, ground - 30 + 20 * math.sin(x * .008))
    g.ctx.line_to(1300, 2200); g.ctx.line_to(-200, 2200); g.ctx.close_path()
    g.paint(g.vgrad(ground - 40, 1600, [(0, '#FFFFFF'), (1, '#CFE8F7')]))
    for k in range(5):
        g.ellipse(100 + k * 210, ground + 60 + (k % 2) * 40, 90, 14); g.fill('#B8DCF2', .6)
    if flakes:
        R = random.Random(4)
        for i in range(40):
            x0, sp = R.uniform(0, 1000), R.uniform(30, 70)
            y = (R.uniform(0, 1400) + t * sp) % 1400 + 100
            g.circle(x0 + 20 * math.sin(t + i), y, R.uniform(3, 7)); g.fill('#FFFFFF', .85)


def pebble(g, x, y, r, col='#8A93A3', shine=0.0):
    g.ellipse(x, y, r * 1.25, r); g.paint(g.rgrad(x - r * .4, y - r * .4, r * 1.6, [(0, '#C9CED6'), (1, col)]))
    if shine:
        g.sparkle(x + r * .4, y - r * .5, r * .7, '#FFFFFF', shine)


def nest(g, x, y, s=1.0, eggs=0, t=0.0):
    R = random.Random(7)
    with g.at(x, y, s):
        g.shadow(0, 20, 170, 24, .2)
        for ring in range(3):
            n = 16 - ring * 4
            for i in range(n):
                ang = math.pi + i * math.pi / (n - 1)
                px = math.cos(ang) * (150 - ring * 40)
                py = 10 + math.sin(ang) * (30 - ring * 8) - ring * 22
                pebble(g, px, py, R.uniform(16, 22), R.choice(('#8A93A3', '#9AA2AE', '#7D8592', '#A8A29A')))
        for i in range(17):
            ang = i * math.pi / 16
            pebble(g, math.cos(ang) * 150, 10 + math.sin(ang) * 30, R.uniform(16, 22), R.choice(('#8A93A3', '#9AA2AE', '#7D8592')))
        for k in range(eggs):
            g.ellipse(-30 + k * 60, -50, 30, 38); g.paint(g.rgrad(-38 + k * 60, -64, 44, [(0, '#FFFFFF'), (1, '#E8E2D2')]))


def penguin(g, x, y, s, t, kind='gentoo', d=1, waddle=0.0, beak_pebble=False, bow=0.0, flap=0.0, eyes='open', sit=False):
    """Penguin in three-quarter view facing direction d (1 right, -1 left). (x, y) = feet."""
    rock = math.sin(t * 7) * .09 * waddle
    with g.at(x, y, s, rot=rock):
        g.shadow(0, 4, 90, 14, .25)
        if not sit:
            for k in (-1, 1):
                g.ellipse(k * 32 + d * 10, -4, 30, 12); g.fill(BEAK)
        with g.at(0, -120, 1, rot=d * bow * .5):
            with g.at(0, 120, 1):
                # body
                g.ctx.move_to(0, -268)
                g.ctx.curve_to(62, -268, 100, -170, 96, -80)
                g.ctx.curve_to(92, -10, 52, 6, 0, 6)
                g.ctx.curve_to(-52, 6, -92, -10, -96, -80)
                g.ctx.curve_to(-100, -170, -62, -268, 0, -268)
                g.paint(g.lgrad(-100, 0, 100, 0, [(0, '#2C3448'), (1, INK)]))
                g.ctx.move_to(d * 12, -190)
                g.ctx.curve_to(d * 12 + 62, -190, d * 12 + 70, -40, d * 12 + 30, -8)
                g.ctx.curve_to(d * 12, 2, d * 12 - 10, 2, d * 12 - 40, -8)
                g.ctx.curve_to(d * 12 - 74, -40, d * 12 - 62, -190, d * 12, -190)
                g.paint(g.rgrad(d * 4, -140, 140, [(0, '#FFFFFF'), (1, '#E4ECF4')]))
                # flippers
                for k in (-1, 1):
                    ang = k * .25 - k * flap * (.9 + .35 * math.sin(t * 12))
                    with g.at(k * 86, -160, 1, rot=ang):
                        g.ctx.move_to(-10, 0); g.ctx.curve_to(-26, 60, -14, 120, 6, 140); g.ctx.curve_to(20, 100, 18, 40, 10, 0); g.ctx.close_path()
                        g.fill('#151A26')
                # head
                hx, hy = d * 8, -228
                if kind == 'gentoo':
                    with g.at(hx + d * 18, hy - 26, 1, rot=-d * .35):
                        g.ellipse(0, 0, 30, 11); g.fill('#FFFFFF')
                ex, ey = hx + d * 26, hy - 4
                if kind == 'adelie':
                    g.circle(ex, ey, 17); g.fill('#FFFFFF')
                if eyes == 'closed':
                    g.ctx.new_sub_path(); g.ctx.arc(ex, ey + 2, 9, math.pi * 1.1, math.pi * 1.9); g.stroke('#FFFFFF' if kind == 'gentoo' else INK, 4)
                else:
                    g.circle(ex, ey, 9); g.fill('#FFFFFF' if kind == 'gentoo' else INK)
                    g.circle(ex + d * 2, ey, 5.5); g.fill(INK if kind == 'gentoo' else '#FFFFFF')
                bc = BEAK if kind == 'gentoo' else '#2A2A2A'
                g.poly([(hx + d * 50, hy + 4), (hx + d * 98, hy + 16), (hx + d * 50, hy + 24)]); g.fill(bc)
                g.ellipse(hx + d * 40, hy + 26, 14, 8); g.fill('#FF9AB2', .5)
                if beak_pebble:
                    pebble(g, hx + d * 100, hy + 22, 16, shine=.8)


def pip_hat(g, x, y, size, t, pose='wave', look=(0, 0)):
    mascots.draw(g, 'pip', x, y, size, t, pose, look)
    s = size / 300
    bob = abs(math.sin(t * 3)) * -10 * s if pose in ('wave', 'wow') else math.sin(t * 2.2) * 5 * s
    rot = math.sin(t * 1.6) * .05 + (.15 if pose == 'think' else 0)
    with g.at(x, y + bob, 1, rot=rot):
        g.ctx.move_to(-100 * s, -78 * s); g.ctx.curve_to(-90 * s, -190 * s, 90 * s, -190 * s, 100 * s, -78 * s); g.ctx.close_path()
        g.fill('#5E95D0')
        g.rrect(-108 * s, -96 * s, 216 * s, 34 * s, 16 * s); g.fill('#FFFFFF')
        g.circle(0, -172 * s, 24 * s); g.fill('#FFFFFF')


def label(g, x, y, text, p, w=340, col='#FFD93D', size=40):
    if p <= 0:
        return
    with g.at(x, y, out_back(p)):
        g.pill(0, 0, w, 80, col, text, NAVY, size)


def heart(g, x, y, s, col='#FF6F91', a=1.0):
    g.ctx.move_to(x, y + 22 * s)
    g.ctx.curve_to(x - 40 * s, y - 6 * s, x - 22 * s, y - 38 * s, x, y - 18 * s)
    g.ctx.curve_to(x + 22 * s, y - 38 * s, x + 40 * s, y - 6 * s, x, y + 22 * s)
    g.fill(col, a)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: a pebble gift beside a nest
    snowland(g, I.t)
    nest(g, 600, 1130, .8)
    penguin(g, 470, 1080, 1.05, I.t, 'gentoo', 1, beak_pebble=True, bow=.15)
    penguin(g, 780, 1080, 1.05, I.t + 1, 'gentoo', -1)
    p = I.at('pebbles', .6)
    heart(g, 625, 700 - 10 * math.sin(I.t * 2), 1.6 + .4 * out_back(p))
    pip_hat(g, 170, 930, 240, I.t, 'wave')


def s1(g, u, I):          # Pip waddles in, woolly hat
    snowland(g, I.t, top='#9ED6FF')
    x = lerp(300, CX, ease(prog(u, 0, 1.2)))
    with g.at(x, 900, 1, rot=math.sin(I.t * 7) * .06):
        pip_hat(g, 0, 0, 460, I.t, 'wave')
    for k in range(5):
        g.ellipse(120 + k * 70, 1150 + (k % 2) * 18, 16, 9); g.fill('#B8DCF2')


def s2(g, u, I):          # gentoo and Adelie live around Antarctica
    snowland(g, I.t, top='#8ECFFF')
    penguin(g, 290, 1100, 1.25, I.t, 'gentoo', 1, waddle=.4)
    penguin(g, 690, 1100, 1.25, I.t + .6, 'adelie', -1, waddle=.4)
    label(g, 300, 1160, 'GENTOO', I.at('gentoo', .5), 240, '#FFFFFF', 36)
    label(g, 680, 1160, 'ADELIE', I.at('adelie', .5), 240, '#FFFFFF', 36)
    label(g, CX, 640, 'ANTARCTICA', I.at('antarctica', .5), 360)


def s3(g, u, I):          # no sticks, so pebble nests
    snowland(g, I.t, bergs=False)
    p_st = I.at('sticks', .5)
    with g.at(220, 700, out_back(p_st)):
        g.circle(0, 0, 100); g.fill('#FFFFFF')
        g.ctx.move_to(-50, 40); g.ctx.line_to(50, -40); g.ctx.move_to(0, 0); g.ctx.line_to(30, 30); g.stroke('#8A5A3C', 14)
        g.ctx.move_to(-70, -70); g.ctx.line_to(70, 70); g.stroke('#F0475E', 12)
    build = prog(I.t, I.word('build') - .2, I.word('nests') + .6)
    nest(g, 560, 1120, .55 + .35 * ease(build))
    label(g, 560, 900, 'PEBBLES!', I.at('nests', .5), 280)
    carry = (I.t * .6) % 1
    penguin(g, lerp(900, 760, ease(carry)), 1100, .95, I.t, 'adelie', -1, waddle=1, beak_pebble=carry < .85)


def s4(g, u, I):          # eggs up off the cold ground (cut-away)
    snowland(g, I.t, ground=1000, bergs=False, flakes=False)
    g.ctx.rectangle(-200, 1040, 1480, 300); g.paint(g.vgrad(1040, 1300, [(0, '#BFE6FA'), (1, '#86C9EE')]))
    for k in range(6):
        g.ctx.move_to(80 + k * 150, 1080); g.ctx.line_to(120 + k * 150, 1110); g.stroke('#FFFFFF', 5, .7)
    nest(g, CX, 1010, 1.0, eggs=2)
    p = I.at('cold', .5)
    label(g, 220, 1170, 'COLD', p, 200, '#7FD3FF')
    g.arrow(CX + 260, 1120, CX + 260, 900, '#FFD93D', 12, 36, a=I.at('eggs', .5))
    label(g, CX + 260, 840, 'UP!', I.at('up', .5), 160)


def s5(g, u, I):          # coming home with a stone
    snowland(g, I.t, top='#FFC9A8', bot='#FFF0E0')
    nest(g, 300, 1130, .75)
    penguin(g, 240, 1080, 1.15, I.t, 'gentoo', 1)
    walk = ease(prog(u, 0, 2.4))
    has = I.since('stone') < .5
    penguin(g, lerp(950, 600, walk), 1090, 1.15, I.t + .5, 'gentoo', -1, waddle=1 - walk, beak_pebble=has)
    if not has:
        pebble(g, 420, 1110, 18, shine=1)
        for k in range(5):
            ang = k * math.tau / 5 + I.t
            g.sparkle(420 + math.cos(ang) * 60, 1100 + math.sin(ang) * 40, 10, '#FFE680', clamp(1.4 - I.since('stone') * .4))


def s6(g, u, I):          # the pair bow together, hearts float
    snowland(g, I.t, top='#FFD6E6', bot='#FFF1F6')
    nest(g, CX, 1140, .85, eggs=0)
    b = (math.sin(I.t * 2) * .5 + .5) * I.at('pair', .5)
    penguin(g, CX - 150, 1100, 1.25, I.t, 'gentoo', 1, bow=b, eyes='closed')
    penguin(g, CX + 150, 1100, 1.25, I.t, 'gentoo', -1, bow=b, eyes='closed')
    p = I.at('close', .6)
    for k in range(6):
        ph = (I.t * .4 + k / 6) % 1
        heart(g, CX - 150 + k * 60, 780 - ph * 200, 1.2, '#FF6F91', p * math.sin(ph * math.pi))


def s7(g, u, I):          # cheeky penguin sneaks a stone from next door
    snowland(g, I.t, top='#BFEFDF', bot='#EFFFF8')
    nest(g, 280, 1130, .7)
    penguin(g, 220, 1090, 1.1, I.t, 'adelie', -1)
    tip = ease(prog(I.t, I.word('sneak') - .3, I.word('neighbors') + .3))
    x = lerp(440, 790, tip)
    penguin(g, x, 1090 - 10 * abs(math.sin(I.t * 9)) * (tip > 0 and tip < 1), 1.1, I.t, 'adelie', 1, waddle=1.4, beak_pebble=True)
    with g.at(200, 690, out_back(I.at('cheeky', .5))):
        g.circle(0, 0, 60); g.fill('#FFFFFF')
        g.qmark(0, 0, 80, NAVY)
    for k in range(3):
        g.ellipse(x - 120 - k * 60, 1110, 14, 8); g.fill('#B8DCF2', 1 - k * .3)


def s8(g, u, I):          # usually two eggs
    snowland(g, I.t, top='#B9E4FF', flakes=False)
    nest(g, CX, 1060, 1.3, eggs=2)
    with g.at(CX, 660, out_back(I.at('two', .5))):
        g.circle(0, 0, 80); g.fill('#FFD93D')
        g.text(0, 30, '2', 90, NAVY)
    for k in range(4):
        ang = k * math.tau / 4 + I.t
        g.sparkle(CX + math.cos(ang) * 200, 900 + math.sin(ang) * 60, 12, '#FFFFFF', .8)


def s9(g, u, I):          # parents take turns: one sits, one arrives, swap arrows
    snowland(g, I.t, top='#D6CCFF', bot='#F4F0FF')
    nest(g, 360, 1120, .9, eggs=2)
    penguin(g, 360, 1100, 1.15, I.t, 'gentoo', 1, sit=True, eyes='closed')
    penguin(g, 740, 1100, 1.15, I.t + .4, 'gentoo', -1, flap=.3)
    p = I.at('turns', .5)
    with g.at(560, 660, out_back(p)):
        for k in (0, 1):
            g.ctx.new_sub_path(); g.ctx.arc(0, 0, 70, k * math.pi + .3, k * math.pi + math.pi - .3); g.stroke(NAVY, 12)
            ang = k * math.pi + math.pi - .3
            g.arrow(math.cos(ang - .3) * 70, math.sin(ang - .3) * 70, math.cos(ang) * 70, math.sin(ang) * 70, NAVY, 12, 34)
    label(g, 560, 800, 'TAKING TURNS', p, 380, '#FFFFFF', 36)


def s10(g, u, I):         # a big little gift: glowing pebble held up
    snowland(g, I.t, top='#FFE9B8', bot='#FFF8E6')
    g.glow(CX, 820, 360, '#FFE680', .5)
    pebble(g, CX, 820, 110, shine=1)
    penguin(g, 210, 1110, 1.1, I.t, 'gentoo', 1, flap=.6)
    penguin(g, 770, 1110, 1.1, I.t + .3, 'adelie', -1, flap=.6)
    for k in range(6):
        ang = k * math.tau / 6 + I.t * .7
        g.sparkle(CX + math.cos(ang) * 200, 820 + math.sin(ang) * 160, 14, '#FFFFFF', .9)


def s11(g, u, I):         # question: who gets your pebble?
    snowland(g, I.t, top='#B9E4FF')
    pip_hat(g, 290, 960, 380, I.t, 'think')
    for k, (x, y, kind) in enumerate(((600, 650, 'pebble'), (790, 830, 'heart'), (600, 1010, 'q'))):
        with g.at(x + 40, y + 10 * math.sin(I.t * 2 + k), out_back(prog(u, .3 + k * .35, .8 + k * .35))):
            g.circle(0, 0, 100); g.fill('#FFFFFF')
            if kind == 'pebble':
                pebble(g, 0, 0, 44, shine=.8)
            elif kind == 'heart':
                heart(g, 0, 10, 2.0)
            else:
                g.qmark(0, 0, 130, NAVY)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11])}
