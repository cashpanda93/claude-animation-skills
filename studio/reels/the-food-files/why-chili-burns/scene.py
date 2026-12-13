"""The Food Files #8: why does chili burn? Visual zone y 520-1180, centre x 490."""
import math
import random

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, mix

CX = 490
INK = '#3A1608'
RED = '#E6392B'
CHILI, CHILI_D = '#E0281E', '#9E1410'
ORANGE = '#FF8A1F'
LEAF, LEAF2 = '#3FA34D', '#2E7D3A'
COOL = '#3FA9F5'
PINK = '#F28A9A'
CREAM = '#FFF6E8'


def S(v):
    """Keep a scale above zero: cairo cannot draw through a zero-scale matrix."""
    return max(.001, v)


def hexcol(a, b, x):
    r = mix(a, b, clamp(x))
    return '#%02X%02X%02X' % tuple(int(v * 255) for v in r[:3])


# ------------------------------------------------------------------ props
def chili(g, x, y, s, t, rot=0.0, col=CHILI, face=None, ph=0.0):
    """A curved chili pepper; (x, y) = stem top. Body curls down and to the right."""
    with g.at(x, y, s, rot=rot + math.sin(t * 1.6 + ph) * .03):
        cx = g.ctx
        cx.move_to(-60, 20)
        cx.curve_to(-70, 140, -30, 300, 120, 380)
        cx.curve_to(150, 395, 160, 380, 140, 360)
        cx.curve_to(40, 280, 50, 140, 60, 20)
        cx.curve_to(30, -5, -30, -5, -60, 20); cx.close_path()
        g.paint(g.lgrad(-70, 0, 70, 0, [(0, hexcol(col, '#FFFFFF', .2)), (.6, col), (1, hexcol(col, '#000000', .3))]))
        cx.move_to(-40, 40); cx.curve_to(-46, 140, -20, 240, 60, 320); g.stroke('#FFFFFF', 10, .35)
        # calyx and stem
        g.ctx.move_to(-62, 22)
        for k in range(6):
            g.ctx.line_to(-62 + k * 25, 22 + (14 if k % 2 else -6))
        g.ctx.line_to(62, 22); g.ctx.curve_to(30, -20, -30, -20, -62, 22); g.fill(LEAF2)
        g.ctx.move_to(0, -6); g.ctx.curve_to(4, -50, 30, -80, 50, -86); g.stroke(LEAF, 16)
        if face:
            for k in (-1, 1):
                g.circle(k * 22, 100, 11); g.fill('#FFFFFF'); g.circle(k * 22 + 2, 102, 6); g.fill(INK)
            if face == 'smirk':
                g.ctx.move_to(-18, 136); g.ctx.curve_to(-4, 150, 14, 146, 22, 128); g.stroke(INK, 5)
            else:
                g.ctx.arc(0, 136, 14, .15 * math.pi, .85 * math.pi); g.stroke(INK, 5)


def flame(g, x, y, s, t, ph=0.0, a=1.0):
    with g.at(x, y, s, alpha=a):
        w = 1 + .08 * math.sin(t * 9 + ph)
        g.ctx.move_to(0, 0)
        g.ctx.curve_to(-60 * w, -10, -50, -90, 0, -160 - 14 * math.sin(t * 7 + ph))
        g.ctx.curve_to(50, -90, 60 * w, -10, 0, 0)
        g.paint(g.lgrad(0, -160, 0, 0, [(0, '#FFD34D'), (1, ORANGE)]))
        g.ctx.move_to(0, -6)
        g.ctx.curve_to(-26, -14, -20, -60, 0, -90)
        g.ctx.curve_to(20, -60, 26, -14, 0, -6)
        g.fill('#FFF3B0')


def thermometer(g, x, y, s, level, col):
    with g.at(x, y, s):
        g.rrect(-26, -220, 52, 250, 26); g.fill('#FFFFFF')
        g.rrect(-26, -220, 52, 250, 26); g.stroke(INK, 6)
        g.circle(0, 50, 44); g.fill(col)
        g.circle(0, 50, 44); g.stroke(INK, 6)
        h = 40 + 170 * clamp(level)
        g.rrect(-12, 30 - h, 24, h + 10, 12); g.fill(col)
        for k in range(5):
            g.ctx.move_to(26, -180 + k * 40); g.ctx.line_to(10, -180 + k * 40)
        g.stroke(INK, 4)


def tongue(g, x, y, s, t, glow=0.0):
    """A cartoon tongue seen from above, sensor bumps that glow red with glow 0..1."""
    with g.at(x, y, s):
        g.ctx.move_to(-200, -150); g.ctx.curve_to(-230, 60, -120, 220, 0, 220)
        g.ctx.curve_to(120, 220, 230, 60, 200, -150); g.ctx.close_path()
        g.paint(g.lgrad(0, -150, 0, 220, [(0, '#F7A3AE'), (1, '#E27383')]))
        g.ctx.move_to(0, -140); g.ctx.line_to(0, 140); g.stroke('#D9606F', 8)
        R = random.Random(3)
        for k in range(16):
            px, py = R.uniform(-160, 160), R.uniform(-120, 170)
            if abs(px) > 150 - max(0, py) * .5:
                continue
            g.circle(px, py, 12); g.fill(mix('#FFD1D8', RED, glow * (.6 + .4 * math.sin(t * 6 + k))))
            if glow > .05:
                g.glow(px, py, 30, RED, .35 * glow)


def receptor(g, x, y, s, on=0.0, key=0.0):
    """A sensor as a cup-shaped lock; key 0..1 slides a capsaicin key in; on lights it."""
    with g.at(x, y, s):
        if on > 0:
            g.glow(0, 0, 120, RED, .45 * on)
        g.rrect(-60, -20, 120, 120, 26); g.fill(mix('#F4D7B5', RED, on))
        g.rrect(-60, -20, 120, 120, 26); g.stroke(INK, 6)
        g.ctx.new_sub_path(); g.ctx.arc(0, -20, 40, math.pi, 0); g.stroke(INK, 14)
        g.circle(0, 34, 14); g.fill(INK)
        g.rrect(-5, 34, 10, 34, 4); g.fill(INK)
        if key > 0:
            ky = lerp(-260, 40, ease(key))
            with g.at(0, ky - 120, 1, alpha=clamp(key * 3)):
                g.circle(0, -40, 34); g.fill(ORANGE); g.circle(0, -40, 14); g.fill(CREAM)
                g.rrect(-8, -10, 16, 90, 4); g.fill(ORANGE)
                g.rrect(8, 50, 18, 10, 3); g.rrect(8, 66, 14, 10, 3); g.fill(ORANGE)


def label(g, x, y, text, p, w=320, col=INK, tcol='#FFFFFF', size=38):
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p))):
        g.pill(0, 0, w, 76, col, text, tcol, size)


def glass(g, x, y, s, fill_col, level=.75, a=1.0):
    with g.at(x, y, s, alpha=a):
        g.ctx.move_to(-90, -150); g.ctx.line_to(90, -150); g.ctx.line_to(70, 150); g.ctx.line_to(-70, 150); g.ctx.close_path()
        g.fill('#FFFFFF', .45)
        top = lerp(150, -150, level)
        wt = lerp(70, 90, (150 - top) / 300)
        g.ctx.move_to(-wt, top); g.ctx.line_to(wt, top); g.ctx.line_to(70, 150); g.ctx.line_to(-70, 150); g.ctx.close_path()
        g.fill(fill_col)
        g.ctx.move_to(-90, -150); g.ctx.line_to(90, -150); g.ctx.line_to(70, 150); g.ctx.line_to(-70, 150); g.ctx.close_path()
        g.stroke(INK, 6)
        g.ctx.move_to(-60, -120); g.ctx.line_to(-46, 120); g.stroke('#FFFFFF', 8, .6)


def bird(g, x, y, s, t, flap=0.0, d=1, peck=0.0):
    with g.at(x, y, 1, sx=s * d, sy=s):
        g.ellipse(0, 0, 90, 70); g.paint(g.lgrad(0, -70, 0, 70, [(0, '#7FB7E8'), (1, '#4A86C5')]))
        g.ellipse(10, 24, 56, 38); g.fill('#E9F3FF')
        with g.at(-10, -10, 1, rot=-.4 - .9 * flap * (.5 + .5 * math.sin(t * 14))):
            g.ellipse(-40, 0, 60, 28); g.fill('#3A6FAE')
        g.poly([(-80, -10), (-150, -40), (-140, 10)]); g.fill('#3A6FAE')
        with g.at(70, -50 + 30 * peck, 1, rot=.5 * peck):
            g.circle(0, 0, 46); g.fill('#7FB7E8')
            g.circle(14, -8, 10); g.fill('#FFFFFF'); g.circle(17, -8, 6); g.fill(INK)
            g.poly([(40, -4), (80, 8), (40, 18)]); g.fill('#F2B02E')
        for k in (-20, 20):
            g.ctx.move_to(k, 66); g.ctx.line_to(k, 96); g.stroke('#C98A3A', 6)


def sliced_chili(g, x, y, s, t, scrape=0.0, hot=0.0):
    """A chili cut open lengthwise: red wall, pale ribs (placenta) down the middle, seeds."""
    with g.at(x, y, s):
        g.ctx.move_to(-300, -10); g.ctx.curve_to(-280, -110, 200, -110, 330, -10)
        g.ctx.curve_to(200, 100, -280, 100, -300, -10); g.ctx.close_path()
        g.paint(g.lgrad(0, -100, 0, 100, [(0, '#FF5A4A'), (1, CHILI_D)]))
        g.ctx.move_to(-270, -10); g.ctx.curve_to(-250, -76, 180, -76, 290, -10)
        g.ctx.curve_to(180, 66, -250, 66, -270, -10); g.ctx.close_path(); g.fill('#FFB3A0')
        a = 1 - scrape
        if a > 0:
            if hot > 0:
                g.glow(-60, -10, 200, RED, .5 * hot)
            g.ctx.move_to(-230, -10); g.ctx.curve_to(-140, -40, 60, -40, 150, -10)
            g.ctx.curve_to(60, 22, -140, 22, -230, -10); g.ctx.close_path()
            g.fill(mix('#FFF2D6', '#FF6A4A', hot * .7), a)
            R = random.Random(6)
            for k in range(11):
                sx_, sy_ = -190 + k * 30 + R.uniform(-6, 6), -10 + R.uniform(-14, 14)
                g.ellipse(sx_, sy_, 11, 8); g.fill('#F5E6B8', a)
                g.ellipse(sx_, sy_, 11, 8); g.stroke('#C9B47A', 2, a)
        g.ctx.move_to(-300, -10); g.ctx.line_to(-350, -30); g.stroke(LEAF2, 16)


def sprout(g, x, y, s, p):
    with g.at(x, y, S(s * p)):
        g.ctx.move_to(0, 0); g.ctx.line_to(0, -60); g.stroke(LEAF2, 8)
        g.ellipse(-22, -60, 24, 12); g.fill(LEAF)
        g.ellipse(22, -66, 24, 12); g.fill(LEAF)


def counter_top(g, y=1100):
    g.rrect(90, y, 800, 70, 24); g.paint(g.vgrad(y, y + 70, [(0, '#C98A52'), (1, '#9A6436')]))


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: a chili in flames, but the thermometer reads cool
    counter_top(g, 1110)
    g.shadow(520, 1110, 230, 20, .25)
    for k, (fx, fy, fs) in enumerate(((380, 760, .9), (520, 700, 1.1), (660, 770, .85))):
        flame(g, fx, fy, fs, I.t, ph=k)
    chili(g, 440, 700, 1.2, I.t, rot=-.35, face='smirk')
    thermometer(g, 820, 940, .95, .25, COOL)
    with g.at(820, 1080, 1):
        g.pill(0, 0, 200, 58, COOL, 'NOT HOT', '#FFFFFF', 28)
    mascots.draw(g, 'chef', 190, 1000, 230, I.t, 'wow')


def s1(g, u, I):          # meet capsaicin: oily droplets rise from the chili
    counter_top(g, 1110)
    chili(g, 360, 660, 1.25, I.t, rot=-.2, face='smirk')
    p = I.at('capsaicin', .6)
    R = random.Random(2)
    for k in range(9):
        f = (I.t * .3 + k / 9) % 1
        x = 600 + R.uniform(-60, 140) + 20 * math.sin(I.t * 2 + k)
        y = lerp(1000, 640, f)
        g.circle(x, y, 18 + 6 * (k % 3)); g.fill(ORANGE, .75 * p * math.sin(f * math.pi))
        g.circle(x - 6, y - 6, 6); g.fill('#FFFFFF', .6 * p * math.sin(f * math.pi))
    label(g, 680, 1040, 'CAPSAICIN', p, 330, RED)


def s2(g, u, I):          # your tongue's heat sensors, and a bowl of hot soup
    tongue(g, 420, 860, 1.05, I.t)
    p = I.at('sensors', .6)
    R = random.Random(3)
    for k in range(4):
        x, y = 330 + k * 60, 820 + (k % 2) * 60
        with g.at(x, y, S(out_back(clamp(p * 1.4 - k * .1)))):
            g.circle(0, 0, 26); g.stroke(INK, 5)
    with g.at(780, 1040, 1):
        g.ctx.move_to(-110, -40); g.ctx.curve_to(-100, 60, 100, 60, 110, -40); g.ctx.close_path(); g.fill('#F2F2F2')
        g.ctx.move_to(-110, -40); g.ctx.curve_to(-100, 60, 100, 60, 110, -40); g.stroke(INK, 6)
        g.ellipse(0, -40, 110, 22); g.fill('#E8A040')
        for k in range(3):
            g.ctx.move_to(-40 + k * 40, -70)
            g.ctx.curve_to(-60 + k * 40, -110 - 6 * math.sin(I.t * 3 + k), -20 + k * 40, -140, -40 + k * 40, -180)
            g.stroke('#FFFFFF', 8, .7)
    label(g, 420, 1140, 'HEAT SENSORS', p, 330)


def s3(g, u, I):          # capsaicin keys switch the sensors on
    p = prog(I.t, I.word('switches'), I.word('switches') + .9)
    on = I.at('on', .5)
    for k, x in enumerate((250, 490, 730)):
        receptor(g, x, 960, 1.15, on=clamp(on * 1.3 - k * .15), key=clamp(p * 1.3 - k * .15))
    label(g, CX, 1140, 'SWITCHED ON', on, 300, RED)


def s4(g, u, I):          # the brain gets the message: fire!
    tongue(g, 260, 1040, .5, I.t, glow=1)
    p = prog(I.t, I.word('brain'), I.word('message') + .3)
    g.ctx.move_to(300, 960); g.ctx.curve_to(380, 820, 480, 760, 600, 760); g.stroke(RED, 10, .4, dash=[18, 12])
    x = lerp(300, 600, ease(p)); yv = lerp(960, 760, ease(p))
    g.glow(x, yv, 50, RED, .7 * (1 - clamp(p - .95) * 20))
    q = I.at('fire', .5)
    with g.at(700, 760, 1 + .05 * q * math.sin(I.t * 20)):
        g.card(-170, -150, 340, 290, '#FFFFFF', 40)
        bc = mix('#F7B8C4', '#FF7A7A', q)
        for d in (-1, 1):
            g.ctx.move_to(0, -90); g.ctx.curve_to(d * 60, -110, d * 130, -70, d * 120, -10)
            g.ctx.curve_to(d * 120, 40, d * 60, 50, 0, 40); g.ctx.close_path(); g.fill(bc)
            for k in range(3):
                g.ctx.move_to(d * 20, -60 + k * 30); g.ctx.curve_to(d * 50, -80 + k * 30, d * 80, -40 + k * 30, d * 100, -50 + k * 30)
            g.stroke('#D9607A', 5)
        g.ctx.move_to(0, -90); g.ctx.line_to(0, 40); g.stroke('#D9607A', 5)
        if q > 0:
            g.text(0, 110, 'FIRE!', 54, RED)
    for k in range(3):
        flame(g, 620 + k * 80, 620, .35, I.t, ph=k, a=q)


def s5(g, u, I):          # nothing is actually hot: thermometer stays cool
    tongue(g, 380, 900, .8, I.t, glow=.6)
    thermometer(g, 760, 960, 1.15, .25, COOL)
    p = I.at('actually', .6)
    with g.at(380, 680, S(out_back(p))):
        g.pill(0, 0, 330, 80, COOL, 'NO REAL HEAT', '#FFFFFF', 36)


def s6(g, u, I):          # a Nobel Prize medal, 2021
    p = I.at('nobel', .7)
    with g.at(CX, 860, S(lerp(1.0, 1.25, out_back(p)))):
        g.poly([(-90, -300), (-20, -110), (20, -110), (90, -300)]); g.fill('#2E5AAC')
        g.glow(0, 0, 260, '#FFD34D', .45)
        g.circle(0, 0, 170); g.paint(g.rgrad(-50, -60, 230, [(0, '#FFE58A'), (1, '#C9902A')]))
        g.circle(0, 0, 170); g.stroke('#A8741E', 10)
        g.circle(0, 0, 130); g.stroke('#E8B84A', 5)
        for k in range(8):
            a = math.pi * .6 + k * .17
            for d in (-1, 1):
                g.ellipse(d * math.cos(a) * 110, -math.sin(a) * 110 + 40, 12, 20); g.fill('#B8862A')
        g.text(0, 34, '2021', 64, '#7A4E10')
    with g.at(CX, 1140, S(out_back(I.at('sensor', .5)))):
        g.pill(0, 0, 340, 70, INK, 'SENSOR FOUND', '#FFFFFF', 34)


def s7(g, u, I):          # why doesn't water help much?
    counter_top(g, 1110)
    glass(g, 400, 920, 1.35, '#9ED8FF', .7)
    p = I.at('water', .6)
    g.qmark(700, 840, 160, RED, a=p)
    mascots.draw(g, 'chef', 760, 1020, 160, I.t, 'think')


def s8(g, u, I):          # oil and water don't mix: droplets sit apart
    counter_top(g, 1110)
    glass(g, CX, 900, 1.5, '#9ED8FF', .75)
    p = I.at('oil', .8)
    R = random.Random(5)
    for k in range(9):
        x = CX + R.uniform(-80, 80) + 6 * math.sin(I.t * 2 + k)
        y = lerp(1050, 780 + R.uniform(0, 60), ease(clamp(p * 1.4 - k * .05)))
        g.circle(x, y, 16 + 8 * R.random()); g.fill(ORANGE, .9)
        g.circle(x - 5, y - 5, 5); g.fill('#FFFFFF', .7)
    label(g, CX, 640, "DON'T MIX", I.at('mix', .5), 280, RED)


def s9(g, u, I):          # milk: a top fix, even skim
    counter_top(g, 1110)
    with g.at(300, 1110, 1):
        g.rrect(-90, -300, 180, 300, 14); g.fill('#FFFFFF')
        g.poly([(-90, -300), (0, -380), (90, -300)]); g.fill('#E8F1FF')
        g.rrect(-90, -230, 180, 110, 0); g.fill('#3FA9F5')
        g.text(0, -160, 'MILK', 44, '#FFFFFF')
        g.rrect(-90, -300, 180, 300, 14); g.stroke(INK, 6)
    glass(g, 600, 950, .9, '#FFFFFF', .8)
    p = I.at('top', .5)
    for k in range(6):
        a = k * math.tau / 6 + I.t
        g.sparkle(600 + math.cos(a) * 160, 920 + math.sin(a) * 160, 16, '#FFD34D', p)
    with g.at(780, 700, S(out_back(I.at('skim', .5)))):
        g.pill(0, 0, 230, 70, COOL, 'SKIM TOO', '#FFFFFF', 34)
    with g.at(470, 640, S(out_back(I.at('study', .5)))):
        g.pill(0, 0, 300, 64, INK, '72 TASTERS', '#FFFFFF', 30)


def s10(g, u, I):         # fizzy drinks did poorly
    counter_top(g, 1110)
    with g.at(420, 1110, 1):
        g.rrect(-90, -330, 180, 330, 40); g.paint(g.lgrad(-90, 0, 90, 0, [(0, '#FF8A80'), (1, '#C9302A')]))
        g.rrect(-80, -350, 160, 30, 12); g.fill('#C9C9C9')
        g.rrect(-90, -230, 180, 90, 0); g.fill('#FFFFFF', .85)
        g.text(0, -170, 'FIZZ', 46, RED)
    for k in range(10):
        f = (I.t * .6 + k / 10) % 1
        g.circle(360 + (k * 37) % 140, lerp(760, 560, f), 8 + k % 3 * 3); g.stroke('#FFFFFF', 4, 1 - f)
    p = I.at('poorly', .5)
    with g.at(720, 860, S(out_back(p))):
        g.circle(0, 0, 110); g.fill('#FFFFFF')
        g.circle(0, 0, 110); g.stroke(RED, 10)
        g.cross(0, 0, 2.2, RED)


def s11(g, u, I):         # want a milder chili? scrape out the pale ribs
    counter_top(g, 1110)
    g.rrect(130, 820, 720, 280, 40); g.paint(g.vgrad(820, 1100, [(0, '#F0C48A'), (1, '#D9A060')]))
    p = prog(I.t, I.word('scrape'), I.word('inside') + .6)
    sliced_chili(g, CX + 20, 950, 1.15, I.t, scrape=ease(p) * .85)
    with g.at(lerp(250, 640, ease(p)), 900, 1, rot=-.5):
        g.ellipse(0, 0, 46, 30); g.fill('#D8DEE8')
        g.rrect(30, -8, 200, 16, 8); g.fill('#B8C0CC')
    label(g, CX, 680, 'MILDER', I.at('milder', .5), 240, COOL)


def s12(g, u, I):         # the hottest part is the ribs, not the seeds
    counter_top(g, 1110)
    g.rrect(130, 820, 720, 280, 40); g.paint(g.vgrad(820, 1100, [(0, '#F0C48A'), (1, '#D9A060')]))
    p = I.at('hottest', .6)
    sliced_chili(g, CX + 20, 950, 1.15, I.t, hot=p)
    with g.at(380, 700, S(out_back(p))):
        g.pill(0, 0, 260, 70, RED, 'RIBS: HOT', '#FFFFFF', 34)
    g.ctx.move_to(380, 740); g.ctx.line_to(430, 900); g.stroke(RED, 6, p)
    q = I.at('seeds', .5)
    with g.at(700, 700, S(out_back(q))):
        g.pill(0, 0, 260, 70, '#F5E6B8', 'SEEDS: MILD', INK, 30)
    g.ctx.move_to(680, 740); g.ctx.line_to(600, 920); g.stroke(INK, 6, q)


def s13(g, u, I):         # birds don't seem to feel the burn
    g.ctx.move_to(200, 1100); g.ctx.curve_to(400, 1060, 700, 1080, 880, 1040); g.stroke('#7A4E2A', 18)
    for k, x in enumerate((380, 520, 660)):
        chili(g, x, 1070, .45, I.t, rot=-.1, ph=k)
    p = I.at('burn', .5)
    peck = .5 + .5 * math.sin(I.t * 6) if I.t > I.word('birds') else 0
    bird(g, 290, 940, 1.3, I.t, peck=peck * .6)
    with g.at(720, 760, S(out_back(p))):
        g.card(-150, -80, 300, 160, '#FFFFFF', 36)
        g.text(0, 18, 'NO BURN', 46, COOL)


def s14(g, u, I):         # they eat chilies and spread the seeds
    g.rrect(90, 1060, 800, 110, 30); g.paint(g.vgrad(1060, 1170, [(0, '#8FBF5A'), (1, '#6A9A3E')]))
    p = prog(u, 0, 3.0)
    bx, by = lerp(160, 820, p), 700 + 30 * math.sin(p * 6)
    bird(g, bx, by, 1.0, I.t, flap=1)
    R = random.Random(8)
    for k in range(6):
        sx_ = 200 + k * 110
        drop = clamp((bx - sx_) / 120)
        if drop > 0:
            yy = lerp(760, 1060, clamp(drop * 1.5))
            if drop < .7:
                g.ellipse(sx_, yy, 9, 6); g.fill('#F5E6B8')
            else:
                sprout(g, sx_, 1080, 1.0, clamp((drop - .7) * 3))
    with g.at(CX, 600, S(out_back(I.at('spread', .5)))):
        g.pill(0, 0, 320, 70, LEAF2, 'SEED SPREADERS', '#FFFFFF', 32)


def s15(g, u, I):         # question: spiciest thing you've ever eaten?
    counter_top(g, 1110)
    mascots.draw(g, 'chef', 250, 1000, 300, I.t, 'think')
    for k, (col, x, y) in enumerate((('#7CC04A', 560, 1000), (ORANGE, 690, 960), (CHILI, 820, 920))):
        with g.at(x, y, S(out_back(prog(u, .3 + k * .3, .8 + k * .3)))):
            chili(g, 0, -180, .5 + .1 * k, I.t, rot=-.2, col=col, ph=k)
            for j in range(k + 1):
                flame(g, -30 + j * 30, -230, .22, I.t, ph=j)
    with g.at(700, 650, S(out_back(prog(u, 1.4, 1.9)))):
        g.qmark(0, 0, 120, RED)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15])}
