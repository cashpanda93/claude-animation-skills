"""Little Big Facts #11: how rainbows happen. Sky after rain. Visual zone y 520-1180, centre x 490."""
import math
import random

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, mix

CX = 490
NAVY = '#0B2A55'
YELLOW = '#FFD93D'
MINT = '#7FE0C2'
BANDS = ['#FF4B4B', '#FF9A3C', '#FFD93D', '#4CD27A', '#3FA9F5', '#5B5BD6', '#9B5DE5']


def S(v):
    """Keep a scale above zero: cairo cannot draw through a zero-scale matrix."""
    return max(.001, v)


def label(g, x, y, text, p, w=340, col=YELLOW, size=40, tcol=NAVY):
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p))):
        g.pill(0, 0, w, 80, col, text, tcol, size)


# ------------------------------------------------------------------ setting
def sky(g, t, top='#6FBEF2', bot='#D6F0FF', ground=1110, hills=True, rain=0.0):
    g.ctx.rectangle(-200, -200, 1480, 2320)
    g.paint(g.vgrad(0, ground, [(0, top), (1, bot)]))
    if rain > 0:
        R = random.Random(7)
        for k in range(46):
            x = R.uniform(-100, 1180)
            y = (R.uniform(0, 1) + t * .9) % 1 * 700 + 450
            g.ctx.move_to(x, y); g.ctx.line_to(x - 8, y + 34)
        g.stroke('#FFFFFF', 5, .45 * rain)
    if hills:
        g.ctx.move_to(-200, ground)
        for x in range(-200, 1301, 40):
            g.ctx.line_to(x, ground - 70 - 45 * math.sin(x * .004 + 1.1))
        g.ctx.line_to(1300, 2200); g.ctx.line_to(-200, 2200); g.ctx.close_path(); g.fill('#9AD98A')
        g.ctx.rectangle(-200, ground, 1480, 1200)
        g.paint(g.vgrad(ground, 1600, [(0, '#7CCB6E'), (1, '#4FA34A')]))


def rain_cloud(g, x, y, s, t, a=1.0):
    with g.at(x, y + 6 * math.sin(t * 1.2), s, alpha=a):
        g.cloud(0, 0, 1.6, '#B9C6D6')
        g.cloud(-10, -16, 1.35, '#D3DCE6')
        for k in range(5):
            d = (t * 1.4 + k * .23) % 1
            g.droplet(-90 + k * 45, 110 + d * 150, 10, '#5CC8FF', a=1 - d)


def rainbow(g, x, y, r, w, p=1.0, a=1.0, flip=False, a0=math.pi, a1=math.tau):
    """Bands drawn as arcs around (x, y); outer band red unless flipped. p sweeps the arc in from the left."""
    if p <= 0:
        return
    cols = BANDS[::-1] if flip else BANDS
    end = a0 + (a1 - a0) * clamp(p)
    for k, col in enumerate(cols):
        rr = r - k * w
        g.ctx.new_path(); g.ctx.arc(x, y, rr, a0, end)
        g.stroke(col, w + 1.5, a, cap=0)


def dotted_half(g, x, y, r, p, col='#FFFFFF', w=10):
    if p <= 0:
        return
    g.ctx.new_path(); g.ctx.arc(x, y, r, math.tau, math.tau + math.pi * clamp(p))
    g.stroke(col, w, .95, dash=[4, 26])


def big_drop(g, x, y, r, a=1.0):
    """A round raindrop seen up close."""
    g.glow(x, y, r * 1.4, '#BFE8FF', .35 * a)
    g.circle(x, y, r)
    g.paint(g.rgrad(x - r * .35, y - r * .35, r * 1.4, [(0, (1, 1, 1, .95 * a)), (.45, (0.62, 0.86, 1, .8 * a)), (1, (0.25, 0.6, 0.9, .9 * a))]))
    g.circle(x, y, r); g.stroke('#FFFFFF', 6, .8 * a)
    g.ellipse(x - r * .4, y - r * .45, r * .18, r * .1); g.fill('#FFFFFF', .85 * a)


def beam(g, pts, p, col='#FFFFFF', w=16, a=1.0):
    """A polyline drawn up to fraction p of its length."""
    if p <= 0:
        return
    segs = [(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    lens = [math.dist(a_, b_) for a_, b_ in segs]
    left = sum(lens) * clamp(p)
    g.ctx.new_path(); g.ctx.move_to(*pts[0])
    for (a_, b_), L in zip(segs, lens):
        f = min(1, left / L) if L else 1
        g.ctx.line_to(lerp(a_[0], b_[0], f), lerp(a_[1], b_[1], f))
        left -= L
        if left <= 0:
            break
    g.stroke(col, w, a)


def plane(g, x, y, s, t):
    with g.at(x, y + 6 * math.sin(t * 1.5), s):
        g.ctx.move_to(-40, -10); g.ctx.line_to(30, -110); g.ctx.line_to(70, -110); g.ctx.line_to(40, -10); g.ctx.close_path(); g.fill('#C9D6E8')
        g.rrect(-190, -40, 380, 80, 40); g.fill('#FFFFFF')
        g.ctx.move_to(130, -40); g.ctx.curve_to(190, -40, 200, 0, 190, 20); g.ctx.line_to(130, 20); g.ctx.close_path(); g.fill('#E8F0FA')
        g.ctx.move_to(-170, -30); g.ctx.line_to(-230, -110); g.ctx.line_to(-190, -110); g.ctx.line_to(-130, -30); g.ctx.close_path(); g.fill('#FF7A59')
        for k in range(5):
            g.circle(-90 + k * 45, -8, 11); g.fill('#7FC8FF')
        g.ctx.move_to(-30, 10); g.ctx.line_to(40, 110); g.ctx.line_to(80, 110); g.ctx.line_to(40, 10); g.ctx.close_path(); g.fill('#B5C5DC')
        g.rrect(-190, 18, 380, 10, 5); g.fill('#FF7A59')


def hose(g, x, y, s, t, spray=1.0):
    """A green garden hose coiled on the grass; the nozzle at (x, y) sprays to the right."""
    with g.at(x, y, s):
        g.ctx.move_to(-200, 150); g.ctx.curve_to(-280, 80, -260, -30, -150, 10); g.ctx.curve_to(-90, 40, -60, 20, -20, 0)
        g.stroke('#2E9E4F', 26)
        g.ctx.move_to(-200, 150); g.ctx.curve_to(-280, 80, -260, -30, -150, 10); g.ctx.curve_to(-90, 40, -60, 20, -20, 0)
        g.stroke('#5CCB74', 10, .6)
        g.rrect(-30, -18, 80, 36, 12); g.fill('#FFB43A')
        g.rrect(40, -12, 26, 24, 6); g.fill('#E08A1A')
        if spray > 0:
            R = random.Random(3)
            for k in range(60):
                d = (R.uniform(0, 1) + t * 1.2) % 1
                ang = -.55 + R.uniform(-.28, .28)
                dist = 70 + d * 520
                px = 66 + math.cos(ang) * dist
                py = math.sin(ang) * dist + 300 * (d * d) * .9
                g.circle(px, py, 6 + 5 * R.uniform(0, 1)); g.fill('#3FA9F5', .55 * spray * (1 - d * .7))
                g.circle(px - 2, py - 2, 3); g.fill('#FFFFFF', .8 * spray * (1 - d * .7))


def paint_dot(g, x, y, r, col):
    g.blob(x, y, r, col, outline='#FFFFFF', ow=8)


# ------------------------------------------------------------------ shots
def ghost_half(g, x, y, r, w, p, a=.5):
    """The usually hidden lower half of the rainbow, see-through, swept in by p."""
    if p <= 0:
        return
    for k, col in enumerate(BANDS):
        g.ctx.new_path(); g.ctx.arc(x, y, r - k * w, 0, math.pi * clamp(p))
        g.stroke(col, w + 1.5, a, cap=0)
    dotted_half(g, x, y, r + w * .9, p, '#FFFFFF', 10)


def s0(g, u, I):          # poster: a big rainbow with its hidden lower half drawn in, making a circle
    sky(g, I.t, ground=930)
    # the opening frame is the poster, so the whole circle shows from the start and glows on 'circle'
    k = I.at('circle', .8, line=0) if I.line == 0 else 1
    rainbow(g, CX, 880, 300, 26, 1)
    ghost_half(g, CX, 880, 300, 26, 1, .45 + .2 * math.sin(math.pi * k))
    g.cloud(250, 870, .7, '#FFFFFF'); g.cloud(740, 875, .65, '#FFFFFF')
    big_drop(g, 830, 600, 50)
    g.sparkle(872, 560, 20, '#FFFFFF')
    mascots.draw(g, 'pip', 140, 1150, 210, I.t, 'wow')


def s1(g, u, I):          # Pip says hi; a rainbow sweeps in behind
    sky(g, I.t)
    rainbow(g, 560, 1080, 400, 24, ease(prog(I.t, I.word('rainbows') - .4, I.word('happen') + .6)))
    rain_cloud(g, 820, 620, .8, I.t)
    mascots.draw(g, 'pip', 320, 980, 400 * S(out_back(prog(u, 0, .5))), I.t, 'wave')
    g.qmark(820, 860, 120 * S(out_back(I.at('happen', .5))), YELLOW)


def s2(g, u, I):          # sunlight looks white, but it is many colours mixed together
    sky(g, I.t, hills=False)
    g.sun(200, 680, 90, I.t, '#FFF1A8')
    sp = I.at('colours', 1.2)
    # a white beam that opens out into its colour strands
    for k, col in enumerate(BANDS):
        off = (k - 3) * 22 * sp
        g.ctx.new_path(); g.ctx.move_to(300, 700); g.ctx.curve_to(520, 700, 640, 760 + off * .4, 940, 820 + off * 3)
        g.stroke(col, 18, sp)
    g.ctx.new_path(); g.ctx.move_to(300, 700); g.ctx.curve_to(520, 700, 640, 760, 940, 820)
    g.stroke('#FFFFFF', 46, 1 - .85 * sp)
    label(g, 480, 590, 'WHITE?', I.at('white', .5) * (1 - sp), 240, '#FFFFFF')
    label(g, 640, 1060, 'MANY COLOURS!', sp, 420, YELLOW)


def s3(g, u, I):          # sunlight shines into a raindrop and bends
    sky(g, I.t, hills=False, top='#5DAFEA')
    big_drop(g, 560, 860, 230)
    p = I.at('shines', 1.0)
    beam(g, [(40, 740), (360, 740)], p * 1.2)
    if p > .8:
        beam(g, [(360, 740), (560, 790), (760, 900)], I.at('bends', .8))
    if I.at('bends', .3) > 0:
        g.arrow(330, 650, 420, 700, YELLOW, 10, 34, I.at('bends', .4))
        label(g, 270, 600, 'BEND!', I.at('bends', .5), 200)


def s4(g, u, I):          # bounces off the back, then bends again
    sky(g, I.t, hills=False, top='#5DAFEA')
    big_drop(g, 560, 860, 230)
    beam(g, [(40, 740), (360, 740), (560, 790), (760, 900)], 1)
    b = I.at('bounces', .8)
    beam(g, [(760, 900), (520, 1060)], b)
    a2 = I.at('again', .8)
    beam(g, [(520, 1060), (330, 1020), (20, 1100)], a2)
    if b > 0:
        with g.at(800, 910, S(out_back(b))):
            g.star(0, 0, 30, YELLOW, n=8, inner=.5)
        label(g, 800, 1140, 'BOUNCE!', b, 240)
    label(g, 210, 960, 'BEND!', a2, 200)


def s5(g, u, I):          # that spreads the colours apart, like a fan
    sky(g, I.t, hills=False, top='#5DAFEA')
    big_drop(g, 640, 780, 170)
    beam(g, [(1180, 700), (760, 720)], 1, w=18)
    p = I.at('spreads', 1.2)
    for k, col in enumerate(BANDS):
        ang = math.pi * .72 + (k - 3) * .085 * (.25 + .75 * p)
        L = 120 + 330 * p
        g.ctx.new_path(); g.ctx.move_to(520, 860)
        g.ctx.line_to(520 + math.cos(ang) * L, 860 + math.sin(ang) * L)
        g.stroke(col, 20, cap=0)
    label(g, 280, 590, 'A COLOUR FAN!', I.at('fan', .5), 400)
    for k in range(3):
        g.sparkle(160 + k * 110, 1090 - k * 50, 16 * I.at('fan', .4), '#FFFFFF')


def s6(g, u, I):          # red goes on top, violet on the bottom
    sky(g, I.t)
    rainbow(g, CX, 1180, 470, 34, ease(prog(u, 0, .45)))
    label(g, 820, 620, 'RED', I.at('red', .5), 160, BANDS[0], 44, '#FFFFFF')
    g.arrow(760, 660, 700, 740, '#FFFFFF', 10, 30, I.at('red', .5))
    label(g, CX, 1000, 'VIOLET', I.at('violet', .5), 220, BANDS[6], 44, '#FFFFFF')
    mascots.draw(g, 'pip', 160, 1090, 200, I.t, 'idle')


def s7(g, u, I):          # to see one, the sun must be behind you
    sky(g, I.t, rain=.8)
    g.sun(150, 640, 80, I.t)
    rain_cloud(g, 820, 600, .85, I.t)
    rainbow(g, 820, 1110, 260, 18, I.at('behind', 1.0))
    mascots.draw(g, 'pip', 420, 1060, 260, I.t, 'wow')
    sp = I.at('sun', .6)
    if sp > 0:
        g.arrow(220, 700, lerp(220, 640, sp), lerp(700, 840, sp), YELLOW, 12, 40, 1)
    label(g, 220, 840, 'SUN BEHIND', I.at('behind', .5), 300)
    label(g, 790, 790, 'RAIN IN FRONT', I.at('you', .5), 340, MINT, 36)


def s8(g, u, I):          # here's the secret: rainbows are really whole circles
    sky(g, I.t, ground=930)
    rainbow(g, CX, 870, 300, 26, 1)
    p = I.at('whole', 1.2)
    ghost_half(g, CX, 870, 300, 26, p, .5)
    label(g, CX, 870, 'A CIRCLE!', I.at('circles', .5), 280)
    g.qmark(860, 600, 110 * S(out_back(I.at('secret', .5))) * (1 - p), YELLOW)
    mascots.draw(g, 'pip', 140, 1150, 200, I.t, 'wow')


def s9(g, u, I):          # from up in a plane, you might see the whole ring
    sky(g, I.t, top='#4FA8F0', bot='#BFE6FF', hills=False)
    for k in range(5):
        g.cloud(-40 + k * 260, 1120 + (k % 2) * 30, 1.2, '#FFFFFF', .95)
    p = I.at('whole', 1.0)
    rainbow(g, 560, 980, 190, 16, 1, a0=-math.pi / 2, a1=-math.pi / 2 + math.tau * (.5 + .5 * p))
    x = lerp(-250, 380, ease_out(prog(u, 0, .45)))
    plane(g, x, 640, .9, I.t)
    label(g, 250, 960, 'WHOLE RING!', I.at('ring', .5), 300)


def s10(g, u, I):         # a second, fainter rainbow, with its colours flipped
    sky(g, I.t, top='#5AA5DD')
    rainbow(g, CX, 1120, 360, 24, 1)
    p = I.at('second', 1.0)
    rainbow(g, CX, 1120, 520, 18, p, a=.55, flip=True)
    label(g, 820, 600, 'FLIPPED!', I.at('flipped', .5), 260)
    if I.at('flipped', .3) > 0:
        a = I.at('flipped', .4)
        g.arrow(780, 650, 850, 760, '#FFFFFF', 10, 30, a)
    mascots.draw(g, 'pip', 160, 1100, 200, I.t, 'wow')


def s11(g, u, I):         # make one with a garden hose on a sunny day
    sky(g, I.t, top='#7CCBFA')
    g.sun(140, 620, 70, I.t)
    sp = I.at('hose', .8)
    hose(g, 330, 1000, 1.25, I.t, sp)
    rainbow(g, 700, 1000, 220, 14, I.at('sunny', 1.0), a=.8)
    mascots.draw(g, 'pip', 860, 1100, 200, I.t, 'wow')
    label(g, 290, 860, 'GARDEN HOSE', sp, 340, MINT)


def s12(g, u, I):         # question: which rainbow colour is your favourite?
    sky(g, I.t, top='#8ED2FF')
    rainbow(g, CX, 1150, 470, 20, 1, a=.5)
    mascots.draw(g, 'pip', 230, 1060, 290, I.t, 'think')
    for k, col in enumerate(BANDS):
        ang = math.pi * (1.1 + k * .13)
        x, y = 640 + math.cos(ang + 1.5) * 0 + (k % 2) * 140, 640 + k * 75
        with g.at(x, y + 8 * math.sin(I.t * 2 + k), S(out_back(prog(u, .1 + k * .08, .4 + k * .08)))):
            paint_dot(g, 0, 0, 46, col)
    g.qmark(900, 700, 120 * S(out_back(I.at('favourite', .5))), '#FFFFFF')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12])}
