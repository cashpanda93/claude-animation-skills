"""Mindblown Minute #15: Bees understand zero. Visual zone y 560-1180 (panel x 90-890), centre x 490."""
import math
import random

import mascots
from core.gfx import ease, out_back, prog, lerp, clamp, shade, mix, rgb

CX = 490
Y = '#FFD700'
BLUE = '#5CE1FF'
GREEN = '#5CFF9D'
RED = '#FF4D6D'
NAVY = '#0A1A40'
INK = '#14183A'
BEE_Y, BEE_L, BEE_D = '#FFCC33', '#FFE680', '#E89A10'
STRIPE = '#3A2A20'
PINK = '#FF7FA8'
STONE, STONE_D = '#E8DCC0', '#B9A882'
TAU = math.pi * 2


def sat(g, x=0, y=0, s=1.0, **kw):
    """g.at with the scale kept off zero (a zero scale makes cairo's matrix singular)."""
    return g.at(x, y, s if abs(s) > .002 else .002, **kw)


def S(v):
    return v if abs(v) > .002 else .002


def label(g, x, y, text, p, w=320, col=Y, tcol=NAVY, size=36):
    if p <= 0:
        return
    with sat(g, x, y, out_back(p)):
        g.pill(0, 0, w, 72, col, text, tcol, size)


def card(g, col='#0F2560'):
    g.card(90, 580, 800, 580, col, 36, border='#4A6AD0')


def clip_in(g, x=92, y=582, w=796, h=576, r=34):
    g.ctx.save(); g.rrect(x, y, w, h, r); g.ctx.clip()


def stamp(g, x, y, text, p, col=RED, w=300, rot=-.18, size=60):
    if p <= 0:
        return
    sc = lerp(1.8, 1.0, ease(p))
    with sat(g, x, y, sc, rot=rot, alpha=clamp(p * 2)):
        g.rrect(-w / 2, -50, w, 100, 18); g.fill('#FFFFFF', .94)
        g.rrect(-w / 2, -50, w, 100, 18); g.stroke(col, 10)
        g.text(0, size * .36, text, size, col)


# ------------------------------------------------------------------ the bee
def bee(g, x, y, s, t, rot=0.0, face=1, flap=1.0, mood='smile', seed=0.0, a=1.0):
    """A round cartoon honeybee, side view, heading right (face=-1 heads left)."""
    if s <= 0:
        return
    with sat(g, x, y + 6 * math.sin(t * 3 + seed) * s, 1, rot=rot, alpha=a):
        with sat(g, 0, 0, s, sx=s * face):
            ph = .55 + .45 * math.sin(t * 40 + seed) * flap if flap > 0 else 1
            for dx, rw in ((-40, -.75), (-8, -.4)):
                with sat(g, dx, -52, 1, rot=rw):
                    with sat(g, 0, 0, 1, sy=S(ph)):
                        g.ellipse(0, -48, 34, 56); g.fill('#E8F7FF', .8)
                        g.ellipse(0, -48, 34, 56); g.stroke('#9CC9E8', 4, .9)
            for lx in (-40, -10, 20):
                g.ctx.move_to(lx, 50); g.ctx.line_to(lx - 8, 76 + 4 * math.sin(t * 9 + lx)); g.stroke(STRIPE, 8)
            g.poly([(-110, -6), (-138, 2), (-110, 10)]); g.fill(STRIPE)
            g.ellipse(-20, 0, 96, 66)
            g.paint(g.rgrad(-40, -24, 110, [(0, BEE_L), (.55, BEE_Y), (1, BEE_D)]))
            g.ctx.save()
            g.ellipse(-20, 0, 96, 66); g.ctx.clip()
            for sx_ in (-78, -40, -2):
                g.ctx.move_to(sx_ - 4, -80); g.ctx.curve_to(sx_ + 10, -30, sx_ + 10, 30, sx_ - 4, 80)
                g.ctx.line_to(sx_ + 18, 80); g.ctx.curve_to(sx_ + 32, 30, sx_ + 32, -30, sx_ + 18, -80); g.ctx.close_path()
                g.fill(STRIPE)
            g.ellipse(-30, -34, 40, 14); g.fill('#FFFFFF', .35)
            g.ctx.restore()
            g.ellipse(-20, 0, 96, 66); g.stroke(STRIPE, 6)
            for ax, tip in ((70, (98, -118)), (88, (132, -100))):
                g.ctx.move_to(ax, -40); g.ctx.curve_to(ax + 6, -80, tip[0] - 16, tip[1] + 10, tip[0], tip[1]); g.stroke(STRIPE, 6)
                g.circle(tip[0], tip[1], 9); g.fill(STRIPE)
            g.circle(86, -4, 48); g.paint(g.rgrad(74, -20, 56, [(0, BEE_L), (1, BEE_Y)]))
            g.circle(86, -4, 48); g.stroke(STRIPE, 6)
            blink = (t * .8 + seed) % 3.3 < .12
            if mood == 'happy' or blink:
                g.ctx.new_sub_path(); g.ctx.arc(100, -12, 12, math.pi * 1.1, math.pi * 1.9); g.stroke(STRIPE, 6)
            else:
                g.ellipse(100, -14, 12, 15); g.fill(STRIPE)
                g.circle(104, -19, 5); g.fill('#FFFFFF')
            g.ellipse(112, 12, 11, 7); g.fill(PINK, .6)
            if mood == 'wow':
                g.ellipse(104, 16, 8, 10); g.fill(STRIPE)
            else:
                g.ctx.new_sub_path(); g.ctx.arc(98, 6, 14, .15 * math.pi, .75 * math.pi); g.stroke(STRIPE, 5)


def bee_trail(g, pts, p=1.0, col='#FFFFFF', w=6, a=.8):
    n = max(2, int(len(pts) * clamp(p)))
    g.ctx.move_to(*pts[0])
    for q in pts[1:n]:
        g.ctx.line_to(*q)
    g.stroke(col, w, a, dash=[2, 16])


# ------------------------------------------------------------------ stimulus cards
LAYOUTS = {   # (x, y, r, kind) inside a 220 x 280 card; mixed sizes and shapes like the study's stimuli
    1: [(0, 0, 34, 'dot')],
    2: [(-44, -60, 28, 'dot'), (40, 56, 36, 'tri')],
    3: [(-50, -70, 26, 'dot'), (46, -10, 32, 'tri'), (-30, 74, 30, 'dot')],
    4: [(-50, -76, 26, 'tri'), (48, -60, 22, 'dot'), (-40, 40, 28, 'dot'), (50, 80, 26, 'tri')],
    5: [(-54, -86, 22, 'dot'), (44, -74, 26, 'tri'), (0, 0, 24, 'dot'), (-50, 82, 26, 'tri'), (52, 70, 22, 'dot')],
    6: [(-54, -88, 22, 'dot'), (50, -84, 20, 'dot'), (-6, -18, 26, 'tri'), (-58, 50, 20, 'tri'), (50, 30, 22, 'dot'), (0, 96, 22, 'dot')],
}


def shape(g, x, y, r, kind, a=1.0):
    if kind == 'tri':
        g.poly([(x, y - r * 1.1), (x + r * 1.05, y + r * .75), (x - r * 1.05, y + r * .75)]); g.fill(INK, a)
    else:
        g.circle(x, y, r); g.fill(INK, a)


def stim(g, x, y, n, s=1.0, glow=0.0, pop=1.0, rot=0.0, a=1.0, ring=None):
    """A white stimulus card with n black shapes (n = 0 is the blank card); (x, y) = card centre."""
    if s <= 0:
        return
    with sat(g, x, y, s, rot=rot, alpha=a):
        if glow > 0:
            g.glow(0, 0, 230, Y, .55 * glow)
        g.shadow(0, 150, 110, 14, .3)
        g.rrect(-110, -140, 220, 280, 22); g.fill('#FFFFFF')
        g.rrect(-110, -140, 220, 280, 22); g.stroke(ring or '#C9D4F0', 7 if ring else 5)
        for k, (px, py, r, kind) in enumerate(LAYOUTS.get(n, [])):
            q = clamp(pop * len(LAYOUTS[n]) - k) if pop < 1 else 1
            if q > 0:
                shape(g, px, py, r * out_back(q), kind)
        if n == 0 and glow > 0:
            for k, (sx, sy) in enumerate(((-60, -90), (64, -40), (-40, 80))):
                g.sparkle(sx, sy, 16 + 6 * math.sin(g_time[0] * 4 + k), Y, .9 * glow)


g_time = [0.0]


def stand(g, x0, x1, y):
    """A little shelf the cards sit on."""
    g.rrect(x0, y, x1 - x0, 26, 13); g.fill('#3B5BB8')
    g.rrect(x0, y, x1 - x0, 10, 5); g.fill('#6E8AE0')


def droplet(g, x, y, r, col, face=None):
    g.droplet(x, y, r, col)
    if face == 'yum':
        for sx in (-.3, .3):
            g.circle(x + sx * r, y + r * .25, r * .09); g.fill(INK)
        g.ctx.new_sub_path(); g.ctx.arc(x, y + r * .4, r * .22, .15 * math.pi, .85 * math.pi); g.stroke(INK, 4)
    elif face == 'yuck':
        for sx in (-.3, .3):
            g.ctx.move_to(x + sx * r - 7, y + r * .2); g.ctx.line_to(x + sx * r + 7, y + r * .3); g.stroke(INK, 4)
        g.ctx.move_to(x - r * .25, y + r * .6)
        for k in range(5):
            g.ctx.line_to(x - r * .25 + k * r * .125, y + r * (.55 if k % 2 else .65))
        g.stroke(INK, 4)


# ------------------------------------------------------------------ badges and heads
def primate(g, x, y, s, col='#8A5A3C', face='#E8C39E', chimp=False):
    with sat(g, x, y, s):
        for side in (-1, 1):
            g.circle(side * 92, 0, 34); g.fill(col)
            g.circle(side * 92, 0, 20); g.fill(face)
        g.circle(0, 0, 92); g.fill(col)
        if chimp:
            g.ellipse(0, 18, 70, 66); g.fill(face)
        else:
            g.ctx.move_to(-62, 0); g.ctx.curve_to(-62, -60, -8, -50, 0, -24); g.ctx.curve_to(8, -50, 62, -60, 62, 0)
            g.ctx.curve_to(62, 64, -62, 64, -62, 0); g.fill(face)
        for side in (-1, 1):
            g.circle(side * 26, -4, 11); g.fill(INK)
            g.circle(side * 26 + 3, -8, 4); g.fill('#FFFFFF')
        g.ellipse(0, 40, 30, 20); g.fill(shade(face, -.12))
        for side in (-1, 1):
            g.circle(side * 8, 36, 4); g.fill(INK)
        g.ctx.new_sub_path(); g.ctx.arc(0, 46, 14, .2 * math.pi, .8 * math.pi); g.stroke(INK, 4)


def parrot(g, x, y, s):
    """An African grey parrot: grey head and body, pale face, dark beak, red tail."""
    with sat(g, x, y, s):
        g.poly([(-20, 60), (20, 60), (10, 120), (-10, 120)]); g.fill('#E8344A')
        g.ellipse(0, 40, 66, 76); g.paint(g.rgrad(-20, 10, 90, [(0, '#C9CED8'), (1, '#8C93A3')]))
        g.circle(0, -40, 64); g.paint(g.rgrad(-20, -60, 80, [(0, '#D6DAE2'), (1, '#9AA1B0')]))
        g.circle(12, -46, 26); g.fill('#F2F2F2')
        g.circle(16, -48, 10); g.fill(INK)
        g.circle(19, -51, 3.5); g.fill('#FFFFFF')
        g.ctx.move_to(44, -50); g.ctx.curve_to(86, -46, 84, 0, 60, 6); g.ctx.curve_to(66, -14, 56, -24, 40, -22)
        g.ctx.close_path(); g.fill('#2A2A30')
        g.ctx.move_to(-30, 20); g.ctx.curve_to(-10, 60, -30, 90, -50, 80); g.stroke('#7A8192', 6)


def badge(g, x, y, p, title, draw, ring='#FFFFFF', tcol='#FFFFFF'):
    if p <= 0:
        return
    with sat(g, x, y, out_back(p)):
        g.circle(0, 0, 112); g.fill('#0A1A48')
        g.circle(0, 0, 112); g.stroke(ring, 7)
        g.ctx.save(); g.circle(0, 0, 108); g.ctx.clip()
        draw()
        g.ctx.restore()
        g.text(0, 166, title, 30, tcol)


def head_side(g, x, y, s, col='#2A3C7A', brain_glow=1.0, t=0.0):
    """A faceless side-view head (facing right) with a glowing brain inside; (x, y) = head centre."""
    with sat(g, x, y, s):
        g.ctx.move_to(-40, 170); g.ctx.line_to(-40, 110)
        g.ctx.curve_to(-150, 80, -170, -40, -120, -110)
        g.ctx.curve_to(-60, -190, 90, -190, 140, -90)
        g.ctx.curve_to(160, -50, 150, -20, 175, 20)
        g.ctx.line_to(150, 30); g.ctx.curve_to(160, 70, 140, 100, 100, 100)
        g.ctx.line_to(90, 170); g.ctx.close_path()
        g.paint(g.lgrad(-170, 0, 175, 0, [(0, shade(col, .1)), (1, shade(col, -.15))]))
        g.glow(-5, -60, 230, PINK, .35 * brain_glow)
        g.ellipse(-5, -65, 118, 82); g.paint(g.rgrad(-30, -90, 130, [(0, '#FFC2D4'), (1, '#E86A93')]))
        for k in range(4):
            yy = -115 + k * 28
            g.ctx.move_to(-105, yy + 10)
            g.ctx.curve_to(-60, yy - 14, -10, yy + 24, 40, yy - 6)
            g.ctx.curve_to(70, yy - 20, 95, yy + 12, 105, yy)
            g.stroke('#B83E6A', 5, .7)
        R = random.Random(4)
        for k in range(60):
            px, py = R.uniform(-100, 100), R.uniform(-130, -5)
            if ((px + 5) / 112) ** 2 + ((py + 65) / 78) ** 2 < 1:
                tw = .5 + .5 * math.sin(t * R.uniform(2, 6) + k)
                g.circle(px, py, 3); g.fill('#FFFFFF', .85 * tw * brain_glow)


def numeral_tablet(g, x, y, s, t, q_p=0.0, cross_p=0.0):
    """A stone tablet with Roman numerals and an empty slot where zero would go."""
    with sat(g, x, y, s):
        g.shadow(0, 200, 330, 22, .35)
        g.rrect(-340, -170, 680, 340, 40); g.paint(g.vgrad(-170, 170, [(0, STONE), (1, STONE_D)]))
        g.rrect(-340, -170, 680, 340, 40); g.stroke('#8C7A55', 8)
        for k, (cx_, cy_) in enumerate(((-250, -120), (230, 130), (270, -100))):
            g.ctx.move_to(cx_, cy_); g.ctx.line_to(cx_ + 24, cy_ + 18); g.ctx.line_to(cx_ + 14, cy_ + 40); g.stroke('#A08F68', 4)
        # empty slot for zero
        g.rrect(-300, -120, 150, 150, 18); g.stroke('#7A6A48', 6, .9, dash=[14, 10])
        if q_p > 0 and cross_p <= 0:
            with sat(g, -225, -45, out_back(q_p)):
                g.qmark(0, 0, 100, '#7A6A48')
        for k, num in enumerate(('I', 'II', 'III', 'IV')):
            g.text(-70 + k * 120, 0, num, 76, '#4A3A20', shadow=0)
        for k, num in enumerate(('V', 'X', 'L', 'C', 'M')):
            g.text(-230 + k * 115, 120, num, 64, '#6A5A38')
        if cross_p > 0:
            with sat(g, -225, -45, out_back(cross_p)):
                g.text(0, 40, '0', 120, RED, a=.85)
                g.ctx.move_to(-60, -60); g.ctx.line_to(60, 60); g.stroke(RED, 14)


def bar_meter(g, x, y, h, lvl, col, chance=.5, label_txt=None, p=1.0):
    """A vertical bar from y (bottom) up to h at full; a dashed CHANCE line at chance."""
    g.rrect(x - 50, y - h, 100, h, 20); g.fill('#0A1844')
    g.rrect(x - 50, y - h, 100, h, 20); g.stroke('#4A6AD0', 5)
    hh = h * lvl * ease(p)
    if hh > 2:
        g.rrect(x - 42, y - hh + 6, 84, hh - 12 if hh > 14 else 2, 14); g.fill(col)
    cy = y - h * chance
    g.ctx.move_to(x - 80, cy); g.ctx.line_to(x + 80, cy); g.stroke('#FFFFFF', 5, .9, dash=[12, 9])
    g.text(x - 80, cy + 8, 'CHANCE', 24, '#FFFFFF', align='r', a=.85)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: a bee picks the blank card; a giant gold zero glows behind
    g_time[0] = I.t
    card(g)
    clip_in(g)
    g.glow(745, 930, 260, Y, .5)
    g.ctx.restore()
    g.text(745, 1075, '0', 440, Y, outline='#FFFFFF', ow=8, shadow=1)
    stand(g, 130, 850, 1100)
    stim(g, 245, 965, 3, .72, rot=-.06)
    stim(g, 480, 950, 0, .9, glow=1, ring=Y)
    bee(g, 420, 745, .58, I.t, rot=.25, mood='happy')
    with sat(g, 690, 650, 1, rot=.05):
        g.pill(0, 0, 290, 82, Y, 'BEES GET 0!', NAVY, 42, glow=Y)
    mascots.draw(g, 'spark', 205, 720, 105, I.t, 'wow')


def s1(g, u, I):          # Roman numerals had no symbol for zero
    card(g, '#13306E')
    numeral_tablet(g, CX, 860, .98, I.t, q_p=clamp(I.u * 2.5 - .3), cross_p=I.at('symbol', .5))
    label(g, CX, 655, 'ROMAN NUMERALS', clamp(I.u * 3), 380, '#FFFFFF', NAVY, 34)
    stamp(g, 690, 1080, 'NO ZERO', I.at('symbol', .5), RED, 300, -.1, 54)


def s2(g, u, I):          # 2018: bees were shown pairs of cards
    g_time[0] = I.t
    card(g)
    stand(g, 170, 810, 1100)
    cp = clamp(I.u * 3)
    stim(g, 340, 950, 2, .82 * out_back(cp), pop=1)
    stim(g, 640, 950, 4, .82 * out_back(clamp(cp * 1.2 - .15)), pop=1)
    fp = ease(prog(I.t, I.start + .2, I.start + 2.2))
    pts = [(lerp(130, 490, k / 40), 760 - 60 * math.sin(k / 40 * math.pi * 1.5)) for k in range(41)]
    bee_trail(g, pts, fp)
    bx, by = pts[min(40, int(fp * 40))]
    bee(g, bx, by, .5, I.t)
    label(g, 230, 655, '2018', clamp(I.u * 4), 160, Y, NAVY, 38)
    label(g, 700, 655, 'PAIRS', I.at('pairs', .5), 190, '#FFFFFF', NAVY, 34)


def s3(g, u, I):          # each card shows a different number of shapes
    g_time[0] = I.t
    card(g)
    stand(g, 170, 810, 1060)
    p1 = prog(I.t, I.start, I.start + 1.0)
    p2 = prog(I.t, I.start + .5, I.word('number') + .6)
    stim(g, 330, 880, 2, 1.0, pop=p1)
    stim(g, 650, 880, 5, 1.0, pop=p2)
    for x, n, p in ((330, '2', I.at('different', .5)), (650, '5', I.at('shapes', .5))):
        if p > 0:
            with sat(g, x, 1110, out_back(p)):
                g.circle(0, 0, 40); g.fill(Y)
                g.text(0, 17, n, 48, NAVY)


def s4(g, u, I):          # fewer shapes = sugar water, more = bitter drink
    g_time[0] = I.t
    card(g)
    stand(g, 170, 810, 950)
    stim(g, 330, 800, 3, .8)
    stim(g, 650, 800, 5, .8)
    sp = I.at('sugar', .5)
    bp = I.at('bitter', .5)
    lp = ease(prog(I.t, I.start, I.word('sugar')))
    bee(g, lerp(160, 300, lp), lerp(650, 660, lp), .42, I.t, rot=.1, mood='happy' if sp > .5 else 'smile')
    if sp > 0:
        with sat(g, 330, 1050, out_back(sp)):
            droplet(g, 0, 0, 62, Y, 'yum')
        g.check(240, 1040, 1.1 * out_back(sp), GREEN)
        label(g, 330, 1130, 'SUGAR', sp, 180, Y, NAVY, 30)
    if bp > 0:
        with sat(g, 650, 1050, out_back(bp)):
            droplet(g, 0, 0, 62, '#8CD35A', 'yuck')
        g.cross(740, 1040, 1.1 * out_back(bp), RED)
        label(g, 650, 1130, 'BITTER', bp, 180, '#8CD35A', NAVY, 30)


PAIRS = ((1, 4), (2, 3), (3, 6), (2, 5))


def s5(g, u, I):          # with one to six shapes, they learned to pick fewer
    g_time[0] = I.t
    card(g)
    for k, (a, b) in enumerate(PAIRS):
        col, row = k % 2, k // 2
        x0, y0 = 290 + col * 400, 760 + row * 250
        q = clamp(I.u * 2.2 - k * .45)
        if q <= 0:
            continue
        with sat(g, x0, y0, out_back(q)):
            g.rrect(-180, -110, 360, 220, 26); g.fill('#0A1A48')
            stim(g, -82, 0, a, .62)
            stim(g, 82, 0, b, .62)
        ck = clamp(q * 2 - 1)
        if ck > 0:
            g.check(x0 - 82, y0 + 88, .8 * out_back(ck), GREEN)
    label(g, 290, 645, '1 TO 6 SHAPES', I.at('six', .5), 320, '#FFFFFF', NAVY, 32)
    label(g, 690, 645, 'FEWER WINS', I.at('fewer', .5), 280, Y, NAVY, 32)


def s6(g, u, I):          # a card they'd never seen: a blank one
    g_time[0] = I.t
    card(g)
    stand(g, 170, 810, 1100)
    sp = ease(prog(I.t, I.start, I.word('blank')))
    stim(g, lerp(990, 600, sp), 950, 0, .95, glow=I.at('blank', .6), ring=Y if sp >= 1 else None)
    bee(g, 300, 880, .7, I.t, mood='wow' if sp > .8 else 'smile')
    for k, (qx, qy) in enumerate(((240, 700), (370, 680))):
        q = clamp(I.u * 2.5 - .4 - k * .3)
        if q > 0:
            with sat(g, qx, qy + 6 * math.sin(I.t * 2 + k), out_back(q)):
                g.qmark(0, 0, 70, '#FFFFFF')
    label(g, 640, 680, 'NEVER SEEN', clamp(I.u * 3), 270, '#FFFFFF', NAVY, 32)
    with sat(g, 770, 765, out_back(I.at('blank', .5)), rot=.12):
        g.pill(0, 0, 150, 60, Y, 'NEW!', NAVY, 32, glow=Y)


def pair_test(g, I, n, lvl, tag, tcol):
    g_time[0] = I.t
    card(g)
    stand(g, 120, 600, 1050)
    pick = ease(prog(I.t, I.start + .3, I.start + 1.8))
    stim(g, 240, 920, 0, .78, glow=pick, ring=Y if pick > .5 else None)
    stim(g, 480, 920, n, .78)
    bee(g, lerp(380, 270, pick), lerp(690, 740, pick), .45, I.t, rot=lerp(0, .3, pick), face=-1 if pick > .05 else 1,
        mood='happy' if pick > .9 else 'smile')
    g.text(240, 1125, '0', 44, Y)
    g.text(480, 1125, str(n), 44, '#FFFFFF')
    bar_meter(g, 770, 1100, 400, lvl, tcol, p=prog(I.t, I.start + .5, I.start + 2.2))
    label(g, 690, 645, tag, prog(I.t, I.start + 1.6, I.start + 2.1), 300, tcol, NAVY, 30)


def s7(g, u, I):          # blank vs one shape: above chance
    pair_test(g, I, 1, .62, 'ABOVE CHANCE', BLUE)


def s8(g, u, I):          # blank vs six: even better
    pair_test(g, I, 6, .86, 'EVEN BETTER', Y)


def s9(g, u, I):          # zero at the very bottom of the number line
    g_time[0] = I.t
    card(g)
    y_line = 1010
    xs = [170 + k * 112 for k in range(7)]
    g.ctx.move_to(130, y_line); g.ctx.line_to(860, y_line); g.stroke('#FFFFFF', 8)
    g.arrow(840, y_line, 880, y_line, '#FFFFFF', 8, 26)
    for k, x in enumerate(xs):
        g.ctx.move_to(x, y_line - 16); g.ctx.line_to(x, y_line + 16); g.stroke('#FFFFFF', 6)
        show = k > 0 or True
        if k > 0 and show:
            stim(g, x, 890, k, .36)
            g.text(x, y_line + 68, str(k), 40, '#FFFFFF')
    zp = ease(prog(I.t, I.word('rank') - .2, I.word('below') + .4))
    stim(g, lerp(560, xs[0], zp), lerp(700, 890, zp), 0, lerp(.6, .36, zp), glow=I.at('bottom', .6), ring=Y)
    if zp > .9:
        g.text(xs[0], y_line + 68, '0', 48, Y)
    bp = I.at('bottom', .5)
    if bp > 0:
        for k in range(6):
            a = k * math.pi / 3 + I.t
            g.sparkle(xs[0] + math.cos(a) * 80, 890 + math.sin(a) * 100, 18 * out_back(bp), Y)
    label(g, 640, 680, 'ZERO < ONE', I.at('below', .5), 270, Y, NAVY, 34)
    if bp > 0:
        g.arrow(xs[0] + 90, 1118, xs[0] + 10, 1118, Y, 8, 24, bp)
        g.text(xs[0] + 190, 1130, 'LOWEST', 32, Y, a=bp)


def s10(g, u, I):         # seen before in monkeys, a chimp and a parrot
    g_time[0] = I.t
    card(g)
    badge(g, 220, 800, max(I.at('monkeys', .5), clamp(I.u * 3 - 0 * .35)), 'MONKEYS', lambda: primate(g, 0, 10, .9, '#B07A4A', '#F0D0A8'))
    badge(g, 490, 800, max(I.at('chimp', .5), clamp(I.u * 3 - 1 * .35)), 'A CHIMP', lambda: primate(g, 0, 10, .9, '#3A2A24', '#C9A07E', chimp=True))
    badge(g, 760, 800, max(I.at('parrot', .5), clamp(I.u * 3 - 2 * .35)), 'A PARROT', lambda: parrot(g, -10, 20, .95))
    zp = clamp(I.u * 3)
    with sat(g, CX, 655, out_back(zp)):
        g.pill(0, 0, 330, 70, '#FFFFFF', 'ZERO CLUB', NAVY, 34)
    nb = prog(u, .82, 1.0)
    if nb > 0:
        bee(g, lerp(990, 640, ease(nb)), 1070, .42, I.t, face=-1)


def s11(g, u, I):         # bees: fewer than a million brain cells
    g_time[0] = I.t
    card(g)
    bx, by = 430, 900
    bee(g, bx, by, 1.45, I.t, mood='happy')
    # tiny glowing brain in the bee's head (head centre at local 86, -4)
    hx, hy = bx + 86 * 1.45, by - 4 * 1.45 + 6 * math.sin(I.t * 3) * 1.45
    gp = I.at('brain', .6)
    if gp > 0:
        g.glow(hx, hy - 10, 90, PINK, .7 * gp)
        g.ellipse(hx - 4, hy - 16, 26 * gp + .1, 18 * gp + .1); g.fill('#FF9FC0')
        g.circle(hx + 150, hy - 150, 70 * out_back(gp)); g.stroke('#FFFFFF', 5, .8)
        g.ctx.move_to(hx + 20, hy - 30); g.ctx.line_to(hx + 100, hy - 100); g.stroke('#FFFFFF', 5, .8 * gp)
        with sat(g, hx + 150, hy - 150, out_back(gp)):
            g.ellipse(0, 0, 50, 36); g.paint(g.rgrad(-10, -10, 60, [(0, '#FFC2D4'), (1, '#E86A93')]))
            for k in range(3):
                g.ctx.move_to(-40, -18 + k * 16); g.ctx.curve_to(-10, -30 + k * 16, 10, -6 + k * 16, 40, -18 + k * 16)
                g.stroke('#B83E6A', 3, .7)
    mp = I.at('million', .5)
    with sat(g, CX, 1110, out_back(mp)):
        g.pill(0, 0, 440, 76, Y, '< 1 MILLION NEURONS', NAVY, 34)


def s12(g, u, I):         # you: about 86 billion
    g_time[0] = I.t
    card(g)
    hp = out_back(clamp(I.u * 3))
    head_side(g, 420, 880, 1.15 * hp, brain_glow=clamp(I.u * 2), t=I.t)
    bee(g, 760, 760, .3, I.t, face=-1, mood='wow')
    g.text(760, 850, 'BEE', 26, '#FFFFFF', a=.8)
    rp = I.at('billion', .5)
    with sat(g, CX, 1110, out_back(rp)):
        g.pill(0, 0, 400, 80, Y, '~86 BILLION', NAVY, 40, glow=Y)


def s13(g, u, I):         # question: what else could a bee learn?
    g_time[0] = I.t
    card(g)
    mascots.draw(g, 'spark', 230, 960, 130, I.t, 'think')
    bee(g, 640, 900, .8, I.t, face=-1)
    for k, (sym, qx, qy) in enumerate((('+', 520, 700), ('−', 680, 670), ('×', 820, 740), ('?', 410, 760))):
        q = clamp(I.u * 3 - k * .3)
        if q > 0:
            with sat(g, qx, qy + 8 * math.sin(I.t * 2 + k), out_back(q)):
                g.circle(0, 0, 48); g.fill('#0A1A48')
                g.circle(0, 0, 48); g.stroke(Y, 5)
                g.text(0, 22, sym, 62, Y)
    with sat(g, CX, 1110, out_back(prog(u, .3, .8))):
        g.pill(0, 0, 320, 76, Y, 'WHAT ELSE?', NAVY, 36)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13])}
