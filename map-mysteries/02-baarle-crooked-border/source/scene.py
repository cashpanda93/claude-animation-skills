"""Map Mysteries #2: Baarle, the town split by a crooked border. Visual zone y 520-1180, centre x 490."""
import math
import random

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, shade

CX = 490
NL = '#E8622C'   # Dutch orange
BE = '#1E3A8A'   # Belgian blue
PARCH = '#E8D7A8'
OCEAN = '#0E3E63'


def S(v):
    return max(.001, v)


def roof_house(g, x, y, s, col):
    with g.at(x, y, s):
        g.rrect(-50, -10, 100, 90, 6); g.fill(col)
        g.poly([(-64, -10), (0, -72), (64, -10)]); g.fill(shade(col, -.25))
        g.rrect(-16, 30, 32, 50, 4); g.fill('#3B2A20')


def zigzag(g, pts, col, w=6, dash=None):
    g.ctx.move_to(*pts[0])
    for p in pts[1:]:
        g.ctx.line_to(*p)
    g.stroke(col, w, dash=dash)


BORDER = [(70, 1150), (260, 1150), (260, 980), (440, 980), (440, 1080), (620, 1080), (620, 900), (900, 900)]


# ------------------------------------------------------------------ shots
def s0(g, u, I):     # poster: street grid, zig-zag border, flags, Atlas surprised on the line
    g.rrect(70, 560, 840, 600, 20); g.fill('#8FAE86')
    for gx in range(140, 900, 140):
        g.ctx.move_to(gx, 560); g.ctx.line_to(gx, 1160)
    g.stroke('#6E8E68', 10, .5)
    R = random.Random(4)
    for k in range(10):
        roof_house(g, 160 + (k % 5) * 150, 650 + (k // 5) * 260, .62, '#C9533A' if k % 2 else '#D8A24A')
    zigzag(g, BORDER, '#FFFFFF', 7, dash=[18, 12])
    p = I.at('two', .5, line=0)
    mascots.draw(g, 'atlas', 440, 1080, 170 * lerp(1, 1.15, p), I.t, 'wow' if p > .5 else 'idle')
    g.pill(300, 650, 180, 56, BE, 'BELGIUM', '#FFFFFF', 28)
    g.pill(700, 650, 180, 56, NL, 'NETHERLANDS', '#FFFFFF', 26)


def s1(g, u, I):     # welcome to Baarle
    with g.at(CX, 850, S(out_back(I.at('baarle', .6)))):
        g.rrect(-220, -140, 220, 280, 20); g.fill(BE)
        g.rrect(0, -140, 220, 280, 20); g.fill(NL)
        g.text(0, 20, 'BAARLE', 70, '#FFFFFF')


def s2(g, u, I):     # looks like a jigsaw puzzle exploded
    R = random.Random(8)
    p = ease_out(I.at('exploded', 1.2))
    for k in range(14):
        a = k * math.tau / 14
        x = CX + math.cos(a) * 320 * p
        y = 850 + math.sin(a) * 320 * p * .8
        with g.at(x, y, .55, rot=a + p * 2):
            g.rrect(-50, -50, 100, 100, 14); g.fill(BE if k % 3 else NL)


def s3(g, u, I):     # 22 Belgian islands inside the Netherlands
    g.rrect(70, 560, 840, 600, 24); g.fill(NL, .35)
    R = random.Random(3)
    p = ease_out(prog(u, .2, 1.8))
    n = int(lerp(0, 22, p))
    for k in range(n):
        x, y = R.uniform(140, 880), R.uniform(600, 1120)
        g.circle(x, y, R.uniform(14, 26)); g.fill(BE)
    with g.at(CX, 1150, 1):
        g.rrect(-200, -46, 400, 92, 20); g.fill(OCEAN, .9)
        g.counter(0, 14, 0, 22, p, '{:.0f} islands', 44, PARCH)


def s4(g, u, I):     # 7 of those hide a Dutch patch inside
    R = random.Random(3)
    g.rrect(70, 560, 840, 600, 24); g.fill(NL, .35)
    blobs = [(R.uniform(140, 880), R.uniform(600, 1120)) for _ in range(22)]
    for x, y in blobs:
        g.circle(x, y, R.uniform(14, 26)); g.fill(BE)
    p = I.at('seven', 1.4)
    for i, (x, y) in enumerate(blobs[:7]):
        q = ease_out(clamp(p * 7 - i))
        g.circle(x, y, 8 * q); g.fill(NL)
    g.pill(CX, 1150, 420, 80, OCEAN, '7 HIDE A DUTCH PATCH', PARCH, 32)


def s5(g, u, I):     # 26 pieces total
    p = ease_out(prog(u, .25, 1.8))
    with g.at(CX, 850, 1):
        g.counter(0, 20, 0, 26, p, '{:.0f}', 180, PARCH)
    g.text(CX, 1000, 'separate pieces of land', 36, PARCH, which='body')


def s6(g, u, I):     # so how do you know which country you're standing in?
    g.glow(CX, 820, 420, '#5CC8FF', .3)
    g.qmark(CX, 850, 220, PARCH, a=.3 + .2 * math.sin(I.t * 3))
    mascots.draw(g, 'atlas', CX, 990, 230, I.t, 'think')


def s7(g, u, I):     # white crosses along the street
    g.rrect(70, 560, 840, 600, 20); g.fill('#5A6B5A')
    zigzag(g, BORDER, '#FFFFFF', 10)
    p = prog(I.t, I.word('crosses'), I.word('street') + .6)
    n = int(lerp(0, 9, ease_out(p)))
    for i in range(n):
        t = i / 8
        idx = min(int(t * (len(BORDER) - 1)), len(BORDER) - 2)
        a, b = BORDER[idx], BORDER[idx + 1]
        f = t * (len(BORDER) - 1) - idx
        x, y = lerp(a[0], b[0], f), lerp(a[1], b[1], f)
        g.ctx.move_to(x - 14, y); g.ctx.line_to(x + 14, y)
        g.ctx.move_to(x, y - 14); g.ctx.line_to(x, y + 14)
        g.stroke('#FFFFFF', 7)


def s8(g, u, I):     # cross it and your taxes and mailbox change country
    p = I.at('cross', 1.4, line=0)
    x = lerp(300, 700, ease(p))
    g.ctx.move_to(500, 580); g.ctx.line_to(500, 1150); g.stroke('#FFFFFF', 8, dash=[18, 12])
    with g.at(x, 850, 1):
        g.rrect(-70, -90, 140, 180, 20); g.fill('#3A4652')
        g.rrect(-50, -20, 100, 60, 8); g.fill(PARCH)
        g.text(0, 16, '>', 36, OCEAN)
    flag = BE if x < 500 else NL
    g.pill(CX, 1140, 300, 70, flag, 'NOW IN ' + ('BELGIUM' if x < 500 else 'NETHERLANDS'), '#FFFFFF', 26)


def s9(g, u, I):     # one house on Loveren street sits on the line
    roof_house(g, CX, 880, 1.6, PARCH)
    g.ctx.move_to(CX, 760); g.ctx.line_to(CX, 1020); g.stroke('#FFFFFF', 8, dash=[16, 10])
    g.pill(300, 1130, 220, 60, BE, 'No. 2', '#FFFFFF', 30)
    g.pill(690, 1130, 220, 60, NL, 'No. 19', '#FFFFFF', 30)


def s10(g, u, I):    # its front door decides everything
    roof_house(g, CX, 900, 2.0, PARCH)
    p = I.at('decides', 1.0)
    g.ellipse(CX - 32 * 2, 962, 34 * (1 + .4 * p), 50 * (1 + .4 * p))
    g.stroke('#D81E3A', 7, .8)
    g.text(CX, 1150, 'the front door decides', 36, PARCH, which='body')


def s11(g, u, I):    # they moved the door to pick their country
    p = ease_out(I.at('moved', 1.2))
    roof_house(g, CX, 900, 2.0, PARCH)
    dx = lerp(-32, 90, p) * 2
    g.rrect(CX + dx - 16, 920, 32, 50, 4); g.fill(NL if dx > 0 else BE)
    g.pill(CX, 1160, 360, 64, OCEAN, 'DOOR MOVED, COUNTRY CHOSEN', PARCH, 26)


def s12(g, u, I):    # shops closed on different days depending on the side
    for i, (x, col) in enumerate(((300, BE), (690, NL))):
        g.rrect(x - 110, 760, 220, 240, 14); g.fill('#C9A26A')
        g.rrect(x - 110, 760, 220, 60, 14); g.fill(col)
        p = I.at('closing', 1.2)
        open_ = (i == 0) if (I.t * .6) % 2 < 1 else (i == 1)
        g.pill(x, 960, 180, 60, '#D81E3A' if not open_ else '#2FAE5C', 'CLOSED' if not open_ else 'OPEN', '#FFFFFF', 28)


def s13(g, u, I):    # one country's law stopped at a kitchen wall
    g.rrect(140, 620, 800, 480, 20); g.fill('#F3ECE0')
    g.ctx.move_to(CX, 620); g.ctx.line_to(CX, 1100); g.stroke('#8A6A3A', 14)
    p = I.at('wall', 1.0)
    g.rrect(180, 760, 290 * (1 - .3 * p), 60, 10); g.fill(BE, .8)
    g.rrect(610, 760, 290 * (1 - .3 * p), 60, 10); g.fill(NL, .8)
    g.text(CX, 1150, "law stops at the wall", 36, PARCH, which='body')


def s14(g, u, I):    # would you want two addresses?
    roof_house(g, 300, 880, 1.5, PARCH)
    roof_house(g, 690, 880, 1.5, PARCH)
    g.ctx.move_to(CX, 760); g.ctx.line_to(CX, 1080); g.stroke('#FFFFFF', 8, dash=[16, 10])
    with g.at(CX, 650, S(out_back(prog(u, .3, .8)))):
        g.pill(0, 0, 520, 90, OCEAN, 'TWO ADDRESSES. WOULD YOU?', PARCH, 34)
    mascots.draw(g, 'atlas', CX, 1140, 180, I.t, 'point')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14])}
