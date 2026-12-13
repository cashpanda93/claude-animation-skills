"""Little Big Facts #8: why leaves change colour. Sunny park scenes. Visual zone y 520-1180, centre x 490."""
import math
import random

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, mix

CX = 490
NAVY = '#0B2A55'
GREEN = '#4CB85A'
GREEN_D = '#2F8A45'
YELLOW = '#FFD23F'
ORANGE = '#FF9A2E'
RED = '#E8403A'
PURPLE = '#9B4DCA'


def S(v):
    """Keep a scale above zero: cairo cannot draw through a zero-scale matrix."""
    return max(.001, v)


# ------------------------------------------------------------------ settings
def park(g, t, top='#8FD3FF', bot='#E3F6FF', ground=1080, grass='#8FD47A', grass2='#5DAE52', clouds=True, autumn=0.0):
    g.ctx.rectangle(-200, -200, 1480, 2320)
    g.paint(g.vgrad(0, ground, [(0, top), (1, bot)]))
    if clouds:
        for k in range(3):
            g.cloud((150 + k * 330 + t * 14) % 1200 - 100, 610 + (k % 2) * 70, .8, '#FFFFFF', .9)
    g.ctx.move_to(-200, ground)
    for x in range(-200, 1301, 40):
        g.ctx.line_to(x, ground - 70 - 45 * math.sin(x * .005 + 1))
    g.ctx.line_to(1300, 2200); g.ctx.line_to(-200, 2200); g.ctx.close_path()
    g.fill(mix('#A8DC8A', '#E6C47A', autumn))
    g.ctx.rectangle(-200, ground, 1480, 1200)
    g.paint(g.vgrad(ground, 1600, [(0, mix(grass, '#D9B36A', autumn * .6)), (1, mix(grass2, '#B89048', autumn * .6))]))
    R = random.Random(5)
    for i in range(26):
        x, y = R.uniform(0, 960), R.uniform(ground + 20, 1500)
        g.ctx.move_to(x, y); g.ctx.line_to(x - 6, y - 16); g.ctx.move_to(x, y); g.ctx.line_to(x + 6, y - 16)
        g.stroke('#4E9A45', 3, .6)


def leaf_path(g, kind='oval'):
    """Leaf outline in a unit box: tip at (0, -1), stem end at (0, 1)."""
    if kind == 'maple':
        pts = []
        for k in range(40):
            a = -math.pi / 2 + k * math.tau / 40
            lobe = abs(math.cos(2.5 * (a + math.pi / 2)))
            r = .55 + .45 * lobe ** 3
            if math.sin(a) > .55:          # flatten the bottom notch near the stem
                r *= .8
            pts.append((math.cos(a) * r, math.sin(a) * r * .95 + .05))
        g.poly(pts)
    else:
        g.ctx.move_to(0, -1)
        g.ctx.curve_to(.62, -.62, .62, .5, 0, .86)
        g.ctx.curve_to(-.62, .5, -.62, -.62, 0, -1)
        g.ctx.close_path()


def leaf(g, x, y, s, col, rot=0.0, kind='oval', a=1.0, veins=True):
    with g.at(x, y, s, rot=rot, alpha=a):
        g.ctx.move_to(0, .8); g.ctx.line_to(0, 1.25); g.stroke('#7A5230', .08 * 1)
        leaf_path(g, kind)
        g.paint(g.lgrad(-.5, -1, .5, 1, [(0, mix(col, '#FFFFFF', .18)), (1, mix(col, '#000000', .12))]))
        leaf_path(g, kind); g.stroke(mix(col, '#000000', .3), .045)
        if veins:
            g.ctx.move_to(0, .85); g.ctx.line_to(0, -.8); g.stroke(mix(col, '#FFFFFF', .35), .045)
            for k in range(3):
                yy = .45 - k * .45
                g.ctx.move_to(0, yy); g.ctx.line_to(.32, yy - .28); g.ctx.move_to(0, yy); g.ctx.line_to(-.32, yy - .28)
            g.stroke(mix(col, '#FFFFFF', .35), .035)


def crown_leaves(seed, n=46, rx=200, ry=160):
    R = random.Random(seed)
    out = []
    while len(out) < n:
        x, y = R.uniform(-1, 1), R.uniform(-1, 1)
        if x * x + y * y <= 1:
            out.append((x * rx, y * ry, R.uniform(-.8, .8), R.random(), R.random()))
    out.sort(key=lambda p: p[1])
    return out


def autumn_col(kind, r):
    if kind == 'red':
        return RED if r < .55 else (PURPLE if r < .8 else ORANGE)
    return YELLOW if r < .5 else ORANGE


def tree(g, x, y, s, t, turn=0.0, fall=0.0, kind='yellow', seed=3, blob=True):
    """Leafy tree, trunk base at (x, y). turn 0..1 = green to autumn, fall 0..1 = leaves drop."""
    with g.at(x, y, s):
        g.ctx.move_to(-34, 0); g.ctx.curve_to(-26, -120, -22, -220, -16, -300)
        g.ctx.line_to(16, -300); g.ctx.curve_to(22, -220, 26, -120, 34, 0); g.ctx.close_path()
        g.paint(g.lgrad(-34, 0, 34, 0, [(0, '#9A6A44'), (1, '#6E4528')]))
        for d in (-1, 1):
            g.ctx.move_to(0, -200); g.ctx.curve_to(40 * d, -240, 90 * d, -280, 120 * d, -330); g.stroke('#7E5232', 16)
        if blob and fall < .9:
            for (dx, dy, r) in ((-110, -380, 120), (100, -390, 125), (0, -470, 140), (-10, -340, 120)):
                g.circle(dx, dy, r)
            g.fill(mix(GREEN_D, '#E39A2A' if kind == 'yellow' else '#B8303A', clamp(turn)), clamp(1 - fall * 2))
        for k, (lx, ly, rot, r1, r2) in enumerate(crown_leaves(seed)):
            c = mix(GREEN, autumn_col(kind, r1), clamp(turn * 1.6 - r2 * .6))
            f = clamp(fall * 1.7 - r2 * .7)
            sway = math.sin(t * 1.8 + k) * .08
            px = -6 + lx + math.sin(f * 6 + k) * 60 * f
            py = -410 + ly + f * (440 - ly)
            leaf(g, px, py, 34, c, rot + sway + f * 3, 'maple' if kind == 'red' else 'oval', a=1 - clamp((f - .85) * 6) * .0, veins=False)


def label(g, x, y, text, p, w=340, col=YELLOW, size=40):
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p))):
        g.pill(0, 0, w, 80, col, text, NAVY, size)


def magnifier(g, x, y, r, rot=-.6):
    with g.at(x, y, 1, rot=rot):
        g.rrect(-14, r, 28, r * 1.1, 12); g.fill('#7A5230')
    g.circle(x, y, r); g.stroke(NAVY, 16)
    g.circle(x, y, r - 8); g.stroke('#FFFFFF', 4, .6)


def peeled_leaf(g, x, y, s, t, peel, rot=-.25):
    """A big green leaf; a corner lifts (peel 0..1) to show the orange underneath."""
    with g.at(x, y, s, rot=rot):
        g.ctx.move_to(0, .8); g.ctx.line_to(0, 1.3); g.stroke('#7A5230', .06)
        leaf_path(g, 'oval')
        g.paint(g.lgrad(-.5, -1, .5, 1, [(0, ORANGE), (1, '#F07A1E')]))
        g.ctx.save(); leaf_path(g, 'oval'); g.ctx.clip()
        for k in range(5):
            g.circle(-.2 + .1 * k, -.5 + .2 * k, .06); g.fill(YELLOW, .7)
        # the green layer, cut by a peel line across the upper-right
        c = lerp(1.4, -.3, peel)
        g.ctx.move_to(-2, 2); g.ctx.line_to(-2, -2); g.ctx.line_to(c - .9, -2); g.ctx.line_to(c + .9, 2); g.ctx.close_path()
        g.paint(g.lgrad(-.5, -1, .5, 1, [(0, '#6CD06A'), (1, GREEN_D)]))
        # the rolled edge of the peeled green layer
        g.ctx.move_to(c - .9, -2); g.ctx.line_to(c + .9, 2); g.stroke('#2F8A45', .16)
        g.ctx.move_to(c - .9, -2); g.ctx.line_to(c + .9, 2); g.stroke('#B8F0B0', .08)
        g.ctx.restore()
        leaf_path(g, 'oval'); g.stroke('#1F6B33', .035)
        g.ctx.save(); leaf_path(g, 'oval'); g.ctx.clip()
        g.ctx.move_to(-.02, .85); g.ctx.line_to(-.02, -.8); g.stroke('#A8E6A0', .035)
        g.ctx.restore()


def sparkle_ring(g, x, y, rx, ry, t, p, col=YELLOW, n=6):
    for k in range(n):
        a = k * math.tau / n + t * .7
        g.sparkle(x + math.cos(a) * rx, y + math.sin(a) * ry, 14, col, p)


def falling(g, t, n=8, seed=9, a=1.0, x0=80, x1=900, y0=560, y1=1150, kinds=('oval', 'maple')):
    R = random.Random(seed)
    for k in range(n):
        x = R.uniform(x0, x1); sp = R.uniform(.12, .22); ph = R.random()
        f = (t * sp + ph) % 1
        col = R.choice((YELLOW, ORANGE, RED, ORANGE))
        leaf(g, x + 50 * math.sin(t * 1.5 + k), lerp(y0, y1, f), 26, col, math.sin(t * 2 + k) * .9,
             kinds[k % len(kinds)], a=a * math.sin(f * math.pi), veins=False)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: a giant leaf peels back to show orange; Pip with a magnifier
    park(g, I.t, top='#9FD8FF', autumn=.4)
    tree(g, 790, 1090, .62, I.t, turn=.75, seed=4)
    falling(g, I.t, n=5, seed=2, x0=520, x1=900, y0=600, y1=1050)
    p = I.at('secret', .9, line=0)
    peeled_leaf(g, 470, 860, 230, I.t, .8 + .12 * p if I.line == 0 else .92)
    sparkle_ring(g, 560, 760, 110, 70, I.t, .6 + .4 * p, '#FFFFFF', 4)
    mascots.draw(g, 'pip', 170, 1000, 250, I.t, 'wow' if p > .4 and I.line == 0 else 'wave')


def s1(g, u, I):          # Pip waves in the park, a basket for leaves
    park(g, I.t)
    tree(g, 760, 1090, .7, I.t, turn=0, seed=6)
    mascots.draw(g, 'pip', 340, 960, 440 * S(out_back(prog(u, 0, .6))), I.t, 'wave')
    with g.at(600, 1130, S(out_back(I.at('hunt', .5)))):
        g.rrect(-80, -70, 160, 90, 20); g.fill('#C98A52')
        for k in range(4):
            g.ctx.move_to(-70 + k * 46, -66); g.ctx.line_to(-70 + k * 46, 16); g.stroke('#A86A38', 5)
        g.ctx.new_sub_path(); g.ctx.arc(0, -70, 70, math.pi, 0); g.stroke('#A86A38', 10)
        magnifier(g, 50, -120, 44, .5)


def s2(g, u, I):          # a big green summer tree in the sun
    park(g, I.t, top='#7EC8F7')
    g.sun(800, 640, 60, I.t)
    tree(g, CX, 1130, 1.0, I.t, turn=0, seed=3)
    for x in (150, 830):
        with g.at(x, 1150, S(out_back(I.at('green', .5)))):
            leaf(g, 0, 0, 60, GREEN, .5 if x > 500 else -.5, 'oval')
    label(g, CX, 1180, 'SUMMER', I.at('summer', .5), 260)


def s3(g, u, I):          # a leaf close up: tiny green helpers catch sunbeams
    park(g, I.t, top='#B5E3FF', clouds=False)
    g.sun(170, 640, 56, I.t)
    p = I.at('chlorophyll', .7)
    leaf(g, 560, 870, 260, GREEN, .35)
    R = random.Random(4)
    for k in range(14):
        a = R.uniform(0, math.tau); r = R.uniform(0, 1) ** .5
        x, y = 560 + math.cos(a) * r * 120, 880 + math.sin(a) * r * 170
        s = S(out_back(clamp(p * 1.6 - k / 20)))
        with g.at(x, y, s):
            g.ellipse(0, 0, 18, 12); g.fill('#1F8A3A')
            g.ellipse(-4, -3, 7, 4); g.fill('#9CF09C', .8)
    q = I.at('catches', .8)
    for k in range(4):
        x0, y0 = 220 + k * 10, 690 + k * 30
        x1, y1 = lerp(x0, 470 + k * 50, q), lerp(y0, 800 + k * 40, q)
        g.ctx.move_to(x0, y0); g.ctx.line_to(x1, y1); g.stroke('#FFC83D', 9, .8, dash=[20, 14])
    label(g, 560, 1180, 'CHLOROPHYLL', p, 360, '#7FE0C2', 36)


def s4(g, u, I):          # sunlight in, food flows down to the tree
    park(g, I.t, top='#CFEFFF')
    g.sun(820, 620, 54, I.t)
    tree(g, 430, 1140, .95, I.t, turn=0, seed=8)
    p = I.at('food', .4)
    for k in range(6):
        ph = (I.t * .45 + k / 6) % 1
        y = lerp(760, 1110, ph)
        with g.at(430 + 6 * math.sin(k + I.t), y, .6 + .4 * p, alpha=p * math.sin(ph * math.pi)):
            g.rrect(-14, -14, 28, 28, 7); g.fill('#FFF3C4')
            g.rrect(-14, -14, 28, 28, 7); g.stroke('#E0A82E', 4)
    for k in range(3):
        g.ctx.move_to(780 - k * 20, 670 + k * 20); g.ctx.line_to(lerp(780, 590, I.at('sunlight', .6)) - k * 30, lerp(670, 760, I.at('sunlight', .6)) + k * 30)
        g.stroke('#FFC83D', 9, .8, dash=[20, 14])
    label(g, 740, 1080, 'TREE FOOD', p, 300)


def s5(g, u, I):          # a magnifier shows yellow and orange hiding under the green
    park(g, I.t, top='#B5E3FF')
    leaf(g, 450, 880, 270, GREEN, -.2)
    p = I.at('hiding', .8)
    mx, my = lerp(720, 470, ease(p)), lerp(760, 830, ease(p))
    g.ctx.save(); g.circle(mx, my, 120); g.ctx.clip()
    leaf(g, 450, 880, 270, ORANGE, -.2)
    q = I.at('yellow', .6)
    for k in range(6):
        g.circle(mx - 60 + (k % 3) * 60, my - 30 + (k // 3) * 60, 18 * q); g.fill(YELLOW, .8)
    g.ctx.restore()
    magnifier(g, mx, my, 120)
    for k, (word, col, x) in enumerate((('yellow', YELLOW, 260), ('orange', ORANGE, 720))):
        label(g, x, 1170, word.upper(), I.at(word, .5), 250, col, 36)


def s6(g, u, I):          # fall: the sun sets earlier, days get shorter
    p = I.at('shorter', 1.2)
    park(g, I.t, top=mix('#8FD3FF', '#FF9E6B', p), bot=mix('#E3F6FF', '#FFE0B0', p), autumn=.5, clouds=False)
    g.sun(lerp(760, 820, p), lerp(650, 960, p), 56, I.t)
    tree(g, 300, 1120, .8, I.t, turn=.2, seed=5)
    with g.at(700, 1110):
        g.rrect(-200, -46, 400, 92, 46); g.fill('#FFFFFF', .95)
        w = lerp(360, 200, ease(p))
        g.rrect(-180, -26, w, 52, 26); g.fill('#FFC83D')
        g.rrect(-180 + w, -26, 360 - w, 52, 26); g.fill('#3A4A8A')
        g.text(-160 + w / 2, 14, 'DAY', 30, NAVY)
        g.moon(-170 + w + (360 - w) / 2, 0, 18, '#F4F1DE', '#3A4A8A')


def s7(g, u, I):          # the green fades from one big leaf
    park(g, I.t, top='#FFE6C9', bot='#FFF6E8', autumn=.6)
    p = ease(prog(I.t, I.word('stops'), I.word('away') + .5))
    leaf(g, CX, 870, 270, mix(GREEN, YELLOW, p), .25)
    g.ctx.save()
    leaf_path_at = (CX, 870, 270, .25)
    with g.at(*leaf_path_at[:3], rot=leaf_path_at[3]):
        leaf_path(g, 'oval'); g.ctx.clip()
        for k in range(5):
            g.circle(lerp(-.4, .4, k / 4), lerp(-.5, .5, (k * 3 % 5) / 4), .12 * p); g.fill(ORANGE, .7 * p)
    g.ctx.restore()
    with g.at(780, 650, S(out_back(I.at('stops', .5)))):
        g.circle(0, 0, 64); g.fill('#FFFFFF')
        g.circle(0, 0, 40); g.fill(GREEN, 1 - p)
        g.ctx.move_to(-46, -46); g.ctx.line_to(46, 46); g.stroke('#F0475E', 12)
    label(g, CX, 1180, 'GREEN FADES', I.at('fades', .5), 340)


def s8(g, u, I):          # the whole tree glows yellow and orange
    park(g, I.t, top='#9FD8FF', autumn=.8)
    p = ease(prog(u, 0, 2.2))
    tree(g, CX, 1150, 1.05, I.t, turn=.55 + .45 * p, seed=3)
    sparkle_ring(g, CX, 730, 330, 170, I.t, I.at('shine', .6), '#FFFFFF', 8)
    mascots.draw(g, 'pip', 150, 1080, 200, I.t, 'wow')


def s9(g, u, I):          # some trees make new reds and purples
    park(g, I.t, top='#B5E3FF', autumn=.9)
    tree(g, 280, 1130, .78, I.t, turn=1, seed=3)
    p = ease(prog(I.t, I.word('brand'), I.word('purples') + .4))
    tree(g, 700, 1130, .78, I.t, turn=p, kind='red', seed=12)
    for k, (word, col, x) in enumerate((('reds', RED, 560), ('purples', PURPLE, 820))):
        q = I.at(word, .5)
        with g.at(x, 650, S(out_back(q))):
            leaf(g, 0, 0, 62, col, -.3 + .6 * k, 'maple')
    label(g, 700, 1180, 'BRAND NEW!', I.at('brand', .5), 300, '#FF9AB2', 36)


def s10(g, u, I):         # leaves fall, the tree sleeps for winter
    p = ease(prog(I.t, I.word('fall'), I.word('rests')))
    w = I.at('winter', 1.0)
    park(g, I.t, top=mix('#B5E3FF', '#C9D8EE', w), autumn=.8, clouds=False)
    tree(g, CX, 1120, .95, I.t, turn=1, fall=p, seed=3)
    R = random.Random(2)
    for k in range(18):
        x = R.uniform(120, 860); y = 1110 + R.uniform(0, 70)
        leaf(g, x, y, 24, (YELLOW, ORANGE, RED)[k % 3], R.uniform(-1.5, 1.5), 'oval', a=clamp(p * 2 - k / 18), veins=False)
    for k in range(14):
        f = (I.t * .15 + k / 14) % 1
        g.circle(80 + (k * 67) % 820 + 20 * math.sin(I.t + k), lerp(560, 1150, f), 7); g.fill('#FFFFFF', w * .9)
    if w > 0:
        for k in range(3):
            g.text(640 + k * 40, 760 - k * 50 - 6 * math.sin(I.t * 2 + k), 'z', 46 + k * 10, NAVY, a=w)


def s11(g, u, I):         # question: which colour leaf would you pick up first?
    park(g, I.t, top='#B5E3FF', autumn=.6)
    mascots.draw(g, 'pip', 260, 1000, 360, I.t, 'think')
    for k, (y, col, kind) in enumerate(((640, GREEN, 'oval'), (830, ORANGE, 'oval'), (1020, RED, 'maple'))):
        x = 650 + (60 if k == 1 else 0)
        with g.at(x, y + 10 * math.sin(I.t * 2 + k), S(out_back(prog(u, .3 + k * .35, .8 + k * .35)))):
            g.circle(0, 0, 96); g.fill('#FFFFFF')
            leaf(g, 0, 0, 62, col, .3 - .3 * k, kind)
    with g.at(860, 830, S(out_back(prog(u, 1.4, 1.9)))):
        g.qmark(0, 0, 110, NAVY)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11])}
