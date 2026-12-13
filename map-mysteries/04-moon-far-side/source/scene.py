"""Map Mysteries #4: The Far Side of the Moon. Visual zone y 520-1180, centre x 490."""
import math
import random

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, shade

CX = 490
PARCH = '#E8D7A8'
OCEAN = '#0E3E63'
MOON = '#D8CFC0'
MARE = '#8A8578'


def S(v):
    return max(.001, v)


def craters(g, cx, cy, r, seed=1, n=14, col='#A8A090'):
    R = random.Random(seed)
    for _ in range(n):
        a, d = R.uniform(0, math.tau), R.uniform(0, .85)
        x, y = cx + math.cos(a) * r * d, cy + math.sin(a) * r * d
        cr = R.uniform(.04, .13) * r
        if (x - cx) ** 2 + (y - cy) ** 2 < (r * .97) ** 2:
            g.circle(x, y, cr); g.fill(col, .55)


def moon_near(g, x, y, r):
    g.glow(x, y, r * 1.7, '#FFFFFF', .2)
    g.circle(x, y, r); g.paint(g.rgrad(x - r * .3, y - r * .3, r * 1.6, [(0, '#F2EDE2'), (1, MOON)]))
    for dx, dy, rr in [(-.3, -.2, .32), (.2, .1, .22), (-.1, .35, .18), (.35, -.3, .14)]:
        g.ellipse(x + dx * r, y + dy * r, rr * r, rr * r * .78); g.fill(MARE, .85)
    craters(g, x, y, r, seed=3, n=6)


def moon_far(g, x, y, r):
    g.glow(x, y, r * 1.7, '#FFFFFF', .2)
    g.circle(x, y, r); g.paint(g.rgrad(x - r * .3, y - r * .3, r * 1.6, [(0, '#F2EDE2'), (1, MOON)]))
    craters(g, x, y, r, seed=7, n=28)


# ------------------------------------------------------------------ shots
def s0(g, u, I):     # poster: half familiar, half unknown
    with g.clip_rect(70, 560, 420, 620):
        moon_near(g, CX, 850, 300)
    with g.clip_rect(490, 560, 420, 620):
        moon_far(g, CX, 850, 300)
    g.ctx.move_to(CX, 560); g.ctx.line_to(CX, 1180); g.stroke(OCEAN, 6, .6, dash=[16, 10])
    mascots.draw(g, 'atlas', CX, 1230, 170, I.t, 'wow')


def s1(g, u, I):     # not once, until 1959
    with g.at(CX, 850, 1):
        moon_near(g, 0, 0, 280)
    p = I.at('1959', .6)
    with g.at(CX, 1150, S(out_back(p))):
        g.rrect(-200, -60, 400, 120, 24); g.fill('#D81E3A')
        g.text(0, 20, '1959', 76, '#FFFFFF')


def s2(g, u, I):     # the Moon is tidally locked to Earth
    g.circle(220, 900, 90); g.paint(g.rgrad(190, 870, 120, [(0, '#5CC8FF'), (1, OCEAN)]))
    ang = I.t * .5
    mx, my = 220 + math.cos(ang) * 320, 900 + math.sin(ang) * 220
    g.ctx.arc(220, 900, 320, 0, math.tau); g.stroke(PARCH, 2, .3, dash=[6, 10])
    with g.at(mx, my, 1, rot=ang):
        moon_near(g, 0, 0, 80)


def s3(g, u, I):     # it spins exactly once for every orbit
    g.pill(CX, 650, 420, 76, OCEAN, '1 SPIN = 1 ORBIT', PARCH, 32)
    g.circle(220, 950, 90); g.paint(g.rgrad(190, 920, 120, [(0, '#5CC8FF'), (1, OCEAN)]))
    ang = I.t * .5
    mx, my = 220 + math.cos(ang) * 300, 950 + math.sin(ang) * 200
    with g.at(mx, my, 1, rot=ang):
        moon_near(g, 0, 0, 75)


def s4(g, u, I):     # we only ever see one face
    moon_near(g, CX, 850, 280)
    p = I.at('face', .8)
    with g.at(CX, 1170, S(out_back(p))):
        g.pill(0, 0, 340, 76, OCEAN, 'ALWAYS THIS FACE', PARCH, 30)


def s5(g, u, I):     # Luna 3 launches
    p = ease_out(I.at('launched', 2.0))
    with g.at(lerp(CX, CX + 40, p), lerp(1150, 650, p), 1, rot=-p * .6):
        g.poly([(-30, 60), (30, 60), (16, -80), (-16, -80)]); g.fill('#C9CBD0')
        g.poly([(-16, -80), (0, -150), (16, -80)]); g.fill('#E8622C')
        g.poly([(-30, 60), (-60, 110), (-20, 70)]); g.fill('#8A8D94')
        g.poly([(30, 60), (60, 110), (20, 70)]); g.fill('#8A8D94')
    if p > .05:
        g.glow(lerp(CX, CX + 40, p), lerp(1150, 650, p) + 70, 60 + 40 * p, '#FFB347', .6)
    g.pill(CX, 1200, 300, 64, '#D81E3A', 'LUNA 3', '#FFFFFF', 30)


def s6(g, u, I):     # swings around, snaps photos
    g.circle(720, 850, 70); g.paint(g.rgrad(700, 830, 90, [(0, '#5CC8FF'), (1, OCEAN)]))
    p = I.t * .3
    px, py = 720 + math.cos(p) * 220, 850 + math.sin(p) * 160
    with g.at(px, py, .5, rot=p):
        g.rrect(-30, -20, 60, 40, 8); g.fill('#C9CBD0')
    flash = I.at('snapping', .3) * (1 - I.at('snapping', .3))
    if (I.t % 1.2) < .15:
        g.glow(px, py, 90, '#FFFFFF', .6)


def s7(g, u, I):     # 29 grainy photos
    R = random.Random(5)
    for i in range(6):
        x, y = 200 + (i % 3) * 260, 700 + (i // 3) * 260
        g.rrect(x - 80, y - 80, 160, 160, 10); g.fill('#3A3A3A')
        for _ in range(30):
            g.circle(x + R.uniform(-70, 70), y + R.uniform(-70, 70), 1.5); g.fill('#9A9A9A', .6)
    p = ease_out(prog(u, .2, 1.4))
    with g.at(CX, 1150, 1):
        g.rrect(-200, -56, 400, 112, 22); g.fill(OCEAN, .9)
        g.counter(0, 18, 0, 29, p, '{:.0f} photos', 44, PARCH)


def s8(g, u, I):     # 70 percent of a hidden world revealed
    moon_far(g, CX, 850, 280)
    p = ease_out(I.at('seventy', 1.6))
    with g.clip_rect(70, 560, int(840 * p), 620):
        g.glow(CX, 850, 1, '#00000000', 0)
    with g.at(CX, 1170, 1):
        g.rrect(-220, -60, 440, 120, 24); g.fill(OCEAN, .9)
        g.counter(0, 20, 0, 70, p, '{:.0f}% revealed', 42, PARCH)


def s9(g, u, I):     # it stunned astronomers
    g.glow(CX, 850, 420, '#5CC8FF', .3)
    p = I.at('stunned', .6)
    with g.at(CX, 850, S(out_back(p))):
        g.text(0, 30, '!', 220, PARCH)
    mascots.draw(g, 'atlas', CX, 1080, 220, I.t, 'wow')


def s10(g, u, I):    # near side: dark lava seas
    moon_near(g, CX, 850, 280)
    g.pill(CX, 1170, 380, 74, OCEAN, 'SMOOTH LAVA SEAS', PARCH, 30)


def s11(g, u, I):    # far side: craters and mountains
    moon_far(g, CX, 850, 280)
    g.pill(CX, 1170, 380, 74, OCEAN, 'CRATERS AND MOUNTAINS', PARCH, 26)


def s12(g, u, I):    # fewer than 1 in 10
    p = ease_out(prog(u, .2, 1.6))
    with g.at(CX, 850, 1):
        g.counter(0, 20, 0, 1, p, '{:.0f} in 10', 140, PARCH)
    g.text(CX, 1000, 'far-side seas, at most', 36, PARCH, which='body')


def s13(g, u, I):    # still a real mystery
    g.glow(CX, 820, 420, '#5CC8FF', .3)
    g.qmark(CX, 850, 220, PARCH, a=.3 + .2 * math.sin(I.t * 3))
    mascots.draw(g, 'atlas', CX, 990, 230, I.t, 'think')


def s14(g, u, I):    # which side is stranger?
    with g.clip_rect(70, 560, 420, 620):
        moon_near(g, CX, 850, 300)
    with g.clip_rect(490, 560, 420, 620):
        moon_far(g, CX, 850, 300)
    g.ctx.move_to(CX, 560); g.ctx.line_to(CX, 1180); g.stroke(OCEAN, 6, .6, dash=[16, 10])
    with g.at(CX, 650, S(out_back(prog(u, .3, .8)))):
        g.pill(0, 0, 460, 90, OCEAN, 'WHICH SIDE IS STRANGER?', PARCH, 32)
    mascots.draw(g, 'atlas', CX, 1230, 170, I.t, 'point')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14])}
