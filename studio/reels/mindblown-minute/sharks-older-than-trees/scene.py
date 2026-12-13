"""Mindblown Minute #11: Sharks are older than trees. Visual zone y 520-1180, centre x 490."""
import math
import random

import mascots
from core.gfx import ease, out_back, prog, lerp, clamp, shade, mix

CX = 490
Y = '#FFD700'
BLUE = '#5CE1FF'
GREEN = '#5CFF9D'
RED = '#FF4D6D'
NAVY = '#0A1A40'
SEA, SEA_D = '#1E9AB0', '#0A3A5A'
SHARK, SHARK_D = '#8AA4C8', '#5A7298'
BELLY = '#E6EEF8'
BARK, BARK_D = '#8A5A3A', '#5A3A22'
LEAF, LEAF_D = '#4CC06A', '#2A8A48'
ROCK, ROCK_D = '#C8A27A', '#8A6A4A'


def sat(g, x=0, y=0, s=1.0, **kw):
    """g.at with the scale kept off zero (a zero scale makes cairo's matrix singular)."""
    return g.at(x, y, s if abs(s) > .002 else .002, **kw)


# ------------------------------------------------------------------ helpers
def sea_box(g, x=90, y=560, w=800, h=620, r=36, t=0.0):
    g.ctx.save(); g.rrect(x, y, w, h, r); g.ctx.clip()
    g.rrect(x, y, w, h, r); g.paint(g.vgrad(y, y + h, [(0, '#3CC8D8'), (1, SEA_D)]))
    for k in range(4):
        x0 = x + 60 + k * w / 4
        g.ctx.move_to(x0, y); g.ctx.line_to(x0 + 60, y); g.ctx.line_to(x0 - 40, y + h); g.ctx.line_to(x0 - 120, y + h)
        g.ctx.close_path(); g.fill('#FFFFFF', .05)
    R = random.Random(4)
    for k in range(10):
        bx = x + R.uniform(20, w - 20); sp = R.uniform(.15, .3)
        f = (t * sp + R.random()) % 1
        g.circle(bx + 6 * math.sin(t * 2 + k), lerp(y + h, y + 20, f), 4 + 4 * R.random()); g.stroke('#DFF8FF', 3, .7 * (1 - f))
    g.ctx.restore()


def shark(g, x, y, s, t, d=1, a=1.0):
    """A sleek friendly cartoon shark facing right (d=1) or left (d=-1)."""
    sw = math.sin(t * 3) * .12
    with sat(g, x, y, 1, sx=s * d, sy=s, alpha=a):
        with sat(g, -170, 0, 1, rot=sw):
            g.poly([(0, 0), (-90, -80), (-60, 0), (-80, 60)]); g.fill(SHARK_D)
        g.smooth([(-180, 0), (-100, -45), (20, -62), (150, -40), (230, 0), (150, 34), (20, 50), (-100, 30)], close=True)
        g.paint(g.vgrad(-62, 50, [(0, SHARK), (1, SHARK_D)]))
        g.smooth([(-120, 18), (0, 44), (150, 30), (210, 8), (140, 14), (0, 22)], close=True)
        g.fill(BELLY)
        g.poly([(-10, -58), (30, -130), (60, -52)]); g.fill(SHARK_D)
        g.poly([(20, 36), (60, 100), (90, 34)]); g.fill(SHARK_D)
        for k in range(3):
            g.ctx.move_to(100 + k * 14, -18); g.ctx.line_to(94 + k * 14, 14); g.stroke(SHARK_D, 4)
        g.circle(170, -14, 9); g.fill(NAVY)
        g.circle(173, -17, 3); g.fill('#FFFFFF')


def tree(g, x, y, s, grow=1.0, t=0.0):
    """An early tree (Archaeopteris-like): woody trunk, frond-like layered branches."""
    if grow <= 0:
        return
    with sat(g, x, y, s * (.3 + .7 * grow)):
        g.shadow(0, 4, 90, 14, .3)
        g.ctx.move_to(-22, 0); g.ctx.line_to(-12, -300); g.ctx.line_to(12, -300); g.ctx.line_to(22, 0); g.ctx.close_path()
        g.paint(g.lgrad(-22, 0, 22, 0, [(0, BARK), (1, BARK_D)]))
        for k, (yy, w) in enumerate(((-140, 120), (-200, 100), (-255, 80), (-300, 56))):
            sway = 4 * math.sin(t * 1.5 + k)
            g.ellipse(sway, yy, w, 34); g.fill(LEAF_D if k % 2 else LEAF)
            g.ellipse(sway - w * .3, yy - 8, w * .4, 10); g.fill('#FFFFFF', .15)


def sprouts(g, x0, x1, y, n=14, seed=2, t=0.0):
    """Tiny low ground plants (no trees yet)."""
    R = random.Random(seed)
    for k in range(n):
        x = R.uniform(x0, x1)
        h = R.uniform(10, 22)
        g.ctx.move_to(x, y); g.ctx.curve_to(x - 6, y - h * .6, x + 4 + 2 * math.sin(t + k), y - h, x + 2, y - h)
        g.stroke(LEAF, 4)


def label(g, x, y, text, p, w=320, col=Y, tcol=NAVY, size=36):
    if p <= 0:
        return
    with sat(g, x, y, out_back(p)):
        g.pill(0, 0, w, 72, col, text, tcol, size)


def denticle(g, x, y, s, col='#E8D8B8'):
    with sat(g, x, y, s):
        g.smooth([(-20, 14), (-16, -6), (0, -22), (16, -6), (20, 14), (0, 6)], close=True); g.fill(col)
        g.ctx.move_to(-8, -2); g.ctx.line_to(0, -16); g.ctx.line_to(8, -2); g.stroke(shade(col, -.25), 2)


def timeline(g, y, p_sh, p_tr, t):
    """A deep-time strip from 460M to 360M years ago, with flags."""
    x0, x1 = 130, 850
    g.rrect(x0, y - 10, x1 - x0, 20, 10); g.fill('#FFFFFF', .25)
    def xof(m):
        return lerp(x0, x1, (460 - m) / 100)
    for m in (450, 425, 400, 375):
        g.ctx.move_to(xof(m), y - 18); g.ctx.line_to(xof(m), y + 18); g.stroke('#FFFFFF', 3, .5)
    if p_sh > 0:
        with sat(g, xof(450), y, out_back(p_sh)):
            g.rrect(-3, -110, 6, 110, 3); g.fill('#FFFFFF')
            g.pill(70, -110, 150, 50, Y, '450M', NAVY, 28)
            g.text(0, 56, 'SHARKS', 26, Y)
    if p_tr > 0:
        with sat(g, xof(385), y, out_back(p_tr)):
            g.rrect(-3, -110, 6, 110, 3); g.fill('#FFFFFF')
            g.pill(70, -110, 150, 50, GREEN, '385M', NAVY, 28)
            g.text(0, 56, 'TREES', 26, GREEN)
    return xof


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: a shark in the ancient sea, bare shore above, timeline with sharks first
    g.ctx.save(); g.rrect(90, 560, 800, 620, 36); g.ctx.clip()
    g.rrect(90, 560, 800, 160, 0); g.paint(g.vgrad(560, 720, [(0, '#8ADCF0'), (1, '#D8F4FA')]))
    g.ctx.move_to(90, 720); g.ctx.curve_to(300, 690, 500, 730, 890, 700); g.ctx.line_to(890, 760); g.ctx.line_to(90, 760); g.ctx.close_path()
    g.fill(ROCK)
    sprouts(g, 120, 860, 712, 18, t=I.t)
    sea_box(g, 90, 750, 800, 430, r=0, t=I.t)
    shark(g, 420, 900, 1.05, I.t)
    g.rrect(90, 1030, 800, 150, 0); g.fill(NAVY, .55)
    timeline(g, 1110, 1, 1, I.t)
    g.ctx.restore()
    mascots.draw(g, 'spark', 790, 650, 130, I.t, 'wow')


def s1(g, u, I):          # shark-like scales in rock about 450M years old
    g.rrect(90, 560, 800, 620, 36); g.paint(g.vgrad(560, 1180, [(0, ROCK), (1, ROCK_D)]))
    for k in range(6):
        g.ctx.move_to(90, 640 + k * 95); g.ctx.curve_to(300, 620 + k * 95, 600, 660 + k * 95, 890, 630 + k * 95); g.stroke(ROCK_D, 4, .6)
    cx, cy, r = 470, 860, 220
    g.ctx.move_to(cx + r * .7, cy + r * .7); g.ctx.line_to(cx + r * 1.15, cy + r * 1.1); g.stroke('#5A4A3A', 36)
    g.circle(cx, cy, r + 14); g.fill('#E6EDF7')
    g.circle(cx, cy, r); g.fill('#B8926A')
    p = I.at('scales', .8)
    R = random.Random(6)
    g.ctx.save(); g.circle(cx, cy, r); g.ctx.clip()
    for k in range(16):
        q = clamp(p * 1.5 - k / 24)
        if q > 0:
            denticle(g, cx + R.uniform(-170, 170), cy + R.uniform(-170, 170), 1.4 * out_back(q))
    g.ctx.restore()
    label(g, 760, 640, '~450M YEARS', I.at('four', .5), 270)


def s2(g, u, I):          # the first true trees, about 385M years ago
    g.rrect(90, 560, 800, 620, 36); g.paint(g.vgrad(560, 1180, [(0, '#8ADCF0'), (.7, '#D8F4FA'), (1, '#C8E6C0')]))
    g.ctx.save(); g.rrect(90, 560, 800, 620, 36); g.ctx.clip()
    g.ctx.move_to(90, 1080); g.ctx.curve_to(300, 1050, 600, 1090, 890, 1060); g.ctx.line_to(890, 1180); g.ctx.line_to(90, 1180); g.ctx.close_path()
    g.fill('#7A9A5A')
    gr = ease(prog(I.t, I.word('first') - .2, I.word('three') + .2))
    tree(g, 420, 1080, 1.4, gr, I.t)
    g.ctx.restore()
    label(g, 740, 660, '~385M YEARS', I.at('three', .5), 270, GREEN)


def s3(g, u, I):          # the gap: roughly 60 million years
    g.card(90, 580, 800, 580, '#0F2560', 36, border='#4A6AD0')
    xof = timeline(g, 950, 1, 1, I.t)
    p = ease(prog(I.t, I.word('gap'), I.word('sixty') + .3))
    xa, xb = xof(450), lerp(xof(450), xof(385), p)
    g.ctx.move_to(xa, 1050); g.ctx.line_to(xb, 1050); g.stroke(Y, 8)
    g.ctx.move_to(xa, 1035); g.ctx.line_to(xa, 1065); g.stroke(Y, 6)
    if p > .98:
        g.ctx.move_to(xb, 1035); g.ctx.line_to(xb, 1065); g.stroke(Y, 6)
    with sat(g, (xa + xof(385)) / 2, 1112, out_back(I.at('sixty', .5))):
        g.pill(0, 0, 300, 72, Y, '~60M YEARS', NAVY, 34)
    shark(g, 260, 690, .45, I.t)
    tree(g, 700, 790, .5, 1, I.t)


def s4(g, u, I):          # shores with no forests: a fin passes a bare coast
    g.ctx.save(); g.rrect(90, 560, 800, 620, 36); g.ctx.clip()
    g.rrect(90, 560, 800, 620, 0); g.paint(g.vgrad(560, 1180, [(0, '#9ADCF0'), (1, '#E0F6FA')]))
    g.ctx.move_to(90, 800); g.ctx.curve_to(260, 760, 420, 840, 600, 820); g.ctx.line_to(600, 1180); g.ctx.line_to(90, 1180); g.ctx.close_path()
    g.paint(g.vgrad(760, 1180, [(0, ROCK), (1, ROCK_D)]))
    sprouts(g, 110, 580, 812, 22, t=I.t)
    g.rrect(560, 900, 330, 280, 0); g.paint(g.vgrad(900, 1180, [(0, '#3CC8D8'), (1, SEA_D)]))
    x = lerp(860, 620, (I.t * .15) % 1)
    g.poly([(x, 900), (x + 30, 830), (x + 60, 900)]); g.fill(SHARK_D)
    g.ctx.move_to(x - 30, 902); g.ctx.line_to(x + 90, 902); g.stroke('#FFFFFF', 4, .6)
    g.ctx.restore()
    with sat(g, 330, 680, out_back(I.at('forests', .5)), rot=-.06):
        g.rrect(-150, -46, 300, 92, 14); g.fill('#FFFFFF')
        g.rrect(-150, -46, 300, 92, 14); g.stroke(RED, 7)
        g.text(0, 14, 'NO FORESTS', 38, RED)


def s5(g, u, I):          # the catch: what counts as a shark? a magnifier on fine print
    g.card(110, 600, 760, 540, '#FFFFFF', 30)
    for k in range(8):
        g.rrect(160, 650 + k * 52, 660 - (k % 3) * 80, 16, 8); g.fill('#D8E2F2')
    p = ease(prog(I.t, I.word('catch') - .2, I.word('counts')))
    mx, my = lerp(300, 520, p), lerp(760, 960, p)
    g.circle(mx, my, 140); g.fill('#FFFFFF')
    g.text(mx, my - 10, 'what counts', 34, NAVY, which='body')
    g.text(mx, my + 34, 'as a shark?', 34, NAVY, which='body')
    g.circle(mx, my, 140); g.stroke('#3A4A7A', 14)
    g.ctx.move_to(mx + 100, my + 100); g.ctx.line_to(mx + 180, my + 180); g.stroke('#3A4A7A', 26)
    mascots.draw(g, 'spark', 800, 1060, 120, I.t, 'think')


def s6(g, u, I):          # mostly scales, not whole skeletons
    g.rrect(90, 560, 800, 620, 36); g.paint(g.vgrad(560, 1180, [(0, ROCK), (1, ROCK_D)]))
    with sat(g, CX, 860, 1.25):
        g.smooth([(-180, 0), (-100, -45), (20, -62), (150, -40), (230, 0), (150, 34), (20, 50), (-100, 30)], close=True)
        g.stroke('#FFFFFF', 4, .7, dash=[12, 10])
    R = random.Random(3)
    p = I.at('scales', .8)
    for k in range(14):
        q = clamp(p * 1.5 - k / 20)
        if q > 0:
            denticle(g, CX + R.uniform(-200, 240), 860 + R.uniform(-50, 50), 1.5 * out_back(q))
    label(g, 300, 1110, 'SCALES', I.at('scales', .5), 220)
    with sat(g, 680, 1110, out_back(I.at('skeletons', .5))):
        g.pill(0, 0, 300, 72, '#FFFFFF', 'NO SKELETON', RED, 32)


def s7(g, u, I):          # cartilage skeleton falls apart; teeth last
    sea_box(g, t=I.t)
    fall = ease(prog(I.t, I.word('after'), I.word('apart') + .5))
    R = random.Random(9)
    for k in range(16):
        x = 220 + k * 34
        dy = fall * R.uniform(60, 260); dx = fall * R.uniform(-60, 60)
        rot = fall * R.uniform(-1.2, 1.2)
        with sat(g, x + dx, 860 + dy, 1, rot=rot):
            g.rrect(-12, -50, 24, 100, 10); g.fill('#E6EEF8', .9 - .5 * fall)
    g.rrect(200, 840, 560, 34, 16); g.fill('#E6EEF8', .9 * (1 - fall))
    for k in range(5):
        with sat(g, 300 + k * 90, 1120, out_back(I.at('apart', .5))):
            g.poly([(-16, 14), (0, -26), (16, 14)]); g.fill('#FFFFFF')
    label(g, CX, 660, 'CARTILAGE', I.at('cartilage', .5), 260, '#FFFFFF')
    label(g, 780, 1050, 'TEETH LAST', I.at('apart', .5), 240, Y)


def s8(g, u, I):          # modern sharks, around 195M years ago, the age of dinosaurs
    sea_box(g, t=I.t)
    g.ctx.save(); g.rrect(90, 560, 800, 620, 36); g.ctx.clip()
    with sat(g, 760, 760, 1, alpha=.25):
        g.smooth([(-160, 40), (-60, -20), (60, -30), (120, -140), (150, -150), (130, -110), (90, 10), (120, 60), (-120, 70)], close=True)
        g.fill(NAVY)
    g.ctx.restore()
    shark(g, 430, 880, 1.25, I.t)
    label(g, 430, 1100, '~195M YEARS AGO', I.at('hundred', .5), 340)
    label(g, 720, 640, 'MODERN SHARKS', I.at('modern', .5), 300, '#FFFFFF')


def s9(g, u, I):          # still first: shark ahead of the tree on the timeline
    g.card(90, 580, 800, 580, '#0F2560', 36, border='#4A6AD0')
    xof = timeline(g, 1000, 1, 1, I.t)
    p = ease(prog(I.t, I.word('cruising') - .4, I.word('forest')))
    shark(g, lerp(xof(450) + 40, xof(450) + 150, p), 780, .55, I.t)
    tree(g, xof(385), 855, .55, I.at('forest', .6), I.t)
    with sat(g, 300, 640, out_back(I.at('long', .5))):
        g.pill(0, 0, 260, 70, Y, 'SHARKS 1ST', NAVY, 34)


def s10(g, u, I):         # oldest fossil forest: New York, about 386M years
    g.rrect(90, 560, 800, 620, 36); g.paint(g.vgrad(560, 1180, [(0, '#B89A7A'), (1, '#6A5038')]))
    g.ctx.save(); g.rrect(90, 560, 800, 620, 36); g.ctx.clip()
    R = random.Random(5)
    for k in range(7):
        x = 160 + k * 110 + R.uniform(-20, 20); y = 900 + R.uniform(-40, 140)
        g.ellipse(x, y, 46, 18); g.fill('#4A3A2A')
        g.ellipse(x, y - 4, 38, 13); g.fill('#9A7A5A')
        for j in range(4):
            a = j * math.tau / 4 + .3
            g.ctx.move_to(x, y); g.ctx.curve_to(x + math.cos(a) * 60, y + math.sin(a) * 20, x + math.cos(a) * 100, y + 40,
                                                x + math.cos(a) * 140, y + math.sin(a) * 30 + 30)
            g.stroke('#5A4430', 5, .7)
    g.ctx.restore()
    label(g, 300, 650, 'NEW YORK', I.at('york', .5), 250, '#FFFFFF')
    label(g, 700, 650, '~386M YEARS', I.at('oldest', .5), 270, Y)
    mascots.draw(g, 'spark', 790, 1060, 120, I.t, 'wow')


def s11(g, u, I):         # question: sharks or forest?
    g.ctx.save(); g.rrect(90, 560, 800, 620, 36); g.ctx.clip()
    sea_box(g, 90, 560, 400, 620, r=0, t=I.t)
    g.rrect(490, 560, 400, 620, 0); g.paint(g.vgrad(560, 1180, [(0, '#9ADCF0'), (1, '#C8E6C0')]))
    g.rrect(490, 1080, 400, 100, 0); g.fill('#7A9A5A')
    shark(g, 290, 800, .7, I.t)
    tree(g, 690, 1085, 1.1, 1, I.t)
    g.ctx.restore()
    mascots.draw(g, 'spark', CX, 1010, 150, I.t, 'think')
    with sat(g, CX, 640, out_back(prog(u, .3, .8))):
        g.pill(0, 0, 300, 76, Y, 'WHICH ONE?', NAVY, 36)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11])}
