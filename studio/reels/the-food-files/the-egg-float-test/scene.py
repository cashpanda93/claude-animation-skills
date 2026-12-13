"""The Food Files #14: the egg float test. Warm kitchen. Visual zone y 520-1180, centre x 490."""
import math
import random

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, mix

CX = 490
INK = '#3A1608'
RED = '#E6392B'
ORANGE = '#FF8A1F'
GREEN = '#3FA35A'
BLUE = '#3A8CD9'
SHELL = '#FBF3E6'
SHELL_D = '#D9C7A8'
WHITE_IN = '#FFF9EC'
YOLK = '#FFB51F'
YOLK_D = '#E58A00'
AIR = '#D6F0FF'
WATER = '#8FD3F2'
WATER_D = '#4FA9D6'
GLASS = '#E8F6FF'
GERM = '#7BC67E'


def S(v):
    """Keep a scale above zero: cairo cannot draw through a zero-scale matrix."""
    return max(.001, v)


def label(g, x, y, text, p, w=320, col=INK, tcol='#FFFFFF', size=38):
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p))):
        g.pill(0, 0, w, 76, col, text, tcol, size)


def stamp(g, x, y, text, p, rot=-.2, w=420, size=60):
    if p <= 0:
        return
    with g.at(x, y, S(lerp(1.8, 1, ease_out(p))), rot=rot, alpha=clamp(p * 2)):
        g.rrect(-w / 2, -60, w, 120, 16); g.fill('#FFFFFF', .7)
        g.rrect(-w / 2, -60, w, 120, 16); g.stroke(RED, 12)
        g.text(0, 22, text, size, RED)


def counter_top(g, y=1100):
    g.rrect(90, y, 800, 70, 24); g.paint(g.vgrad(y, y + 70, [(0, '#C98A52'), (1, '#9A6436')]))


def tag(g, x, y, text, p, col='#E0A400', tcol=INK, w=200, size=44):
    label(g, x, y, text, p, w, col, tcol, size)


# ------------------------------------------------------------------ the egg
RX, RY = 56, 74          # half width / half height at scale 1; the wide end is at +y (bottom)


def _egg_path(g, k=1.0):
    cx = g.ctx
    for i in range(61):
        a = i / 60 * 2 * math.pi
        s = math.sin(a)
        x = RX * k * math.cos(a) * (1 + .13 * s)
        y = RY * k * s
        if i == 0:
            cx.move_to(x, y)
        else:
            cx.line_to(x, y)
    cx.close_path()


def egg(g, x, y, s, rot=0.0, cut=0.0, air=0.0, shrink=0.0, pores=0.0, glow=0.0, col=SHELL, a=1.0, shadow=True, cap=0.0):
    """An egg centred at (x, y). cut opens a cutaway; air (0..1) sizes the air cell at the wide end."""
    with g.at(x, y, S(s), rot=rot, alpha=a):
        if shadow and abs(math.sin(rot)) < .1:
            g.shadow(0, RY + 6, RX * .9, 10, .2)
        _egg_path(g); g.paint(g.rgrad(-RX * .35, -RY * .4, RY * 1.4, [(0, '#FFFFFF'), (.55, col), (1, SHELL_D)]))
        if cut > 0:
            g.ctx.save(); _egg_path(g, .93); g.ctx.clip()
            g.ctx.rectangle(-RX * 2, -RY * 2, RX * 4, RY * 4); g.fill(WHITE_IN, cut)
            k = 1 - .05 * shrink
            with g.at(0, -RY * .05 * shrink, 1):
                _egg_path(g, .9 * k); g.fill('#FFF0C9', cut)
                g.circle(0, RY * .05, RX * .55 * k); g.paint(g.rgrad(-10, -6, RX * .6, [(0, '#FFE07A'), (1, YOLK)]))
                g.circle(0, RY * .05, RX * .55 * k); g.stroke(YOLK_D, 2.5, cut)
            if air > 0:
                h = RY * (.08 + .55 * air)
                g.ellipse(0, RY, RX * 1.1, h); g.fill(AIR, cut)
                g.ctx.save(); g.ctx.new_path(); g.ellipse(0, RY, RX * 1.1, h); g.stroke('#7FB9DA', 2.5, cut); g.ctx.restore()
                if glow > 0:
                    g.glow(0, RY - h * .4, RX * 1.2, '#BFE8FF', .5 * glow)
            g.ctx.restore()
        if cap > 0 and cut == 0:     # the air cell seen through the shell at the wide end
            g.ctx.save(); _egg_path(g, .97); g.ctx.clip()
            hh = RY * (.08 + .5 * cap)
            g.ellipse(0, RY, RX * 1.1, hh); g.fill('#CFEFFF', .9)
            g.ctx.new_path(); g.ellipse(0, RY, RX * 1.1, hh); g.stroke('#7FB9DA', 3, .9)
            g.ctx.restore()
        _egg_path(g); g.stroke(SHELL_D, 3)
        if pores > 0:
            R = random.Random(3)
            for k in range(int(70 * pores)):
                aa = R.uniform(0, 2 * math.pi); rr = math.sqrt(R.uniform(.05, .85))
                px, py = RX * rr * math.cos(aa), RY * rr * math.sin(aa)
                g.circle(px, py, 1.6); g.fill('#B8A27F', .8)
        g.ctx.move_to(-RX * .55, -RY * .35); g.ctx.curve_to(-RX * .5, -RY * .7, -RX * .2, -RY * .85, RX * .05, -RY * .85)
        g.stroke('#FFFFFF', 5, .7)


def water_glass(g, x, y, s, t, egg_state=None, level=.82, a=1.0):
    """A tall glass of water, (x, y) = bottom centre. egg_state = (lift 0..1, pose) where pose is
    'flat', 'stand' or 'float', with lift easing between flat (0) / stand (0.5) / float (1)."""
    w0, w1, h = 170, 210, 330
    top = -h * level
    with g.at(x, y, S(s), alpha=a):
        g.shadow(0, 4, w1 * .55, 14, .25)

        def path():
            g.ctx.move_to(-w1 / 2, -h); g.ctx.line_to(w1 / 2, -h); g.ctx.line_to(w0 / 2, 0); g.ctx.line_to(-w0 / 2, 0); g.ctx.close_path()
        path(); g.fill(GLASS, .35)
        g.ctx.save(); path(); g.ctx.clip()
        wob = 3 * math.sin(t * 2.4)
        g.ctx.move_to(-w1, top + wob); g.ctx.line_to(w1, top - wob); g.ctx.line_to(w1, 10); g.ctx.line_to(-w1, 10); g.ctx.close_path()
        g.paint(g.vgrad(top, 0, [(0, WATER), (1, WATER_D)]))
        if egg_state is not None:
            lift, air = egg_state
            # 0 = lying flat on the bottom, .5 = standing on its narrow end, 1 = floating
            if lift <= .5:
                q = ease(lift * 2)
                rot = lerp(math.pi / 2, math.pi, q)
                ey = lerp(-RX - 2, -RY - 2, q)
                ex = 0
            else:
                q = ease((lift - .5) * 2)
                rot = math.pi + .25 * q + .05 * math.sin(t * 2) * q
                ey = lerp(-RY - 2, top + 34 + 4 * math.sin(t * 2.4), q)
                ex = 8 * q
            egg(g, ex, ey, 1, rot=rot, cut=0, shadow=False, cap=air)
            # water tint over the submerged egg
            g.ctx.move_to(-w1, top + wob); g.ctx.line_to(w1, top - wob); g.ctx.line_to(w1, 10); g.ctx.line_to(-w1, 10); g.ctx.close_path()
            g.fill(WATER, .22)
            if air > 0:
                # the glowing air cell inside the wide end
                ax = ex + math.sin(rot) * -RY * .78
                ay = ey + math.cos(rot) * RY * .78
                g.glow(ax, ay, 46, '#FFFFFF', .55 * air)
                g.circle(ax, ay, 14 * air); g.fill('#FFFFFF', .8 * air)
        g.ctx.restore()
        g.ctx.move_to(-w1 / 2, top + wob); g.ctx.line_to(w1 / 2, top - wob); g.stroke('#FFFFFF', 4, .8)
        path(); g.stroke('#FFFFFF', 6, .95)
        path(); g.stroke('#9CC8E0', 2, .8)
        g.ctx.move_to(-w1 * .38, -h * .9); g.ctx.line_to(-w0 * .36, -20); g.stroke('#FFFFFF', 9, .5)


def magnifier(g, x, y, s, rot=.6):
    with g.at(x, y, s, rot=rot):
        g.rrect(-16, 80, 32, 150, 14); g.fill('#7A4518')
        g.circle(0, 0, 90); g.fill('#DDF3FF', .35)
        g.circle(0, 0, 90); g.stroke('#3A3F48', 16)
        g.ctx.arc(0, 0, 66, 3.6, 4.4); g.stroke('#FFFFFF', 9, .7)


def thermometer(g, x, y, s, level, col):
    with g.at(x, y, s):
        g.rrect(-26, -220, 52, 250, 26); g.fill('#FFFFFF')
        g.rrect(-26, -220, 52, 250, 26); g.stroke(INK, 6)
        g.circle(0, 50, 44); g.fill(col)
        g.circle(0, 50, 44); g.stroke(INK, 6)
        hh = 40 + 170 * clamp(level)
        g.rrect(-12, 30 - hh, 24, hh + 10, 12); g.fill(col)
        for k in range(5):
            g.ctx.move_to(26, -180 + k * 40); g.ctx.line_to(10, -180 + k * 40)
        g.stroke(INK, 4)


def calendar(g, x, y, s, text, flip=0.0):
    with g.at(x, y, s):
        g.shadow(0, 120, 120, 14, .2)
        g.rrect(-120, -110, 240, 230, 18); g.fill('#FFFFFF')
        g.rrect(-120, -110, 240, 66, 18); g.fill(RED)
        g.rrect(-120, -66, 240, 22, 0); g.fill(RED)
        for k in (-1, 1):
            g.rrect(k * 60 - 8, -130, 16, 46, 8); g.fill('#5B6573')
        g.text(0, 60, text, 62, INK)
        if 0 < flip < 1:
            with g.at(0, -44, 1, sy=S(1 - flip)):
                g.rrect(-116, 0, 232, 160, 10); g.fill('#F4F1EA')


def germ(g, x, y, r, t, k=0, a=1.0):
    with g.at(x, y + 4 * math.sin(t * 2 + k), 1, rot=t * .4 + k, alpha=a):
        for j in range(7):
            aa = j / 7 * 2 * math.pi
            g.ctx.move_to(math.cos(aa) * r * .8, math.sin(aa) * r * .8)
            g.ctx.line_to(math.cos(aa) * r * 1.3, math.sin(aa) * r * 1.3)
        g.stroke('#4E9A52', 5)
        g.circle(0, 0, r); g.paint(g.rgrad(-r * .3, -r * .3, r * 1.2, [(0, '#C8F0B0'), (1, GERM)]))
        g.circle(-r * .3, -r * .1, r * .15); g.fill('#4E9A52')
        g.circle(r * .25, r * .3, r * .1); g.fill('#4E9A52')


def bowl(g, x, y, s):
    """A blue mixing bowl, rim centre at (x, y)."""
    with g.at(x, y, s):
        g.shadow(0, 150, 230, 18, .25)
        g.ctx.move_to(-240, 0); g.ctx.curve_to(-230, 190, 230, 190, 240, 0); g.ctx.close_path()
        g.paint(g.lgrad(0, 0, 0, 160, [(0, '#5CC8FF'), (1, '#2F7FC0')]))
        g.ellipse(0, 0, 240, 34); g.fill('#7FD8FF')
        g.ellipse(0, 4, 212, 24); g.fill('#3E9AD6')


def shell_half(g, x, y, s, rot, side):
    """Half an eggshell with a zigzag broken edge, opening facing down."""
    with g.at(x, y, s, rot=rot):
        cx = g.ctx
        cx.move_to(-RX, 0)
        for i in range(31):
            a = math.pi + i / 30 * math.pi
            cx.line_to(RX * math.cos(a) * (1 + .1 * side), RY * math.sin(a))
        for i in range(8):
            cx.line_to(RX - i * RX * 2 / 7, (8 if i % 2 else -6))
        cx.close_path()
        g.paint(g.rgrad(-RX * .3, -RY * .5, RY * 1.2, [(0, '#FFFFFF'), (.6, SHELL), (1, SHELL_D)]))
        cx.move_to(-RX, 0)
        for i in range(8):
            cx.line_to(-RX + i * RX * 2 / 7, (-6 if i % 2 else 8))
        g.stroke(SHELL_D, 3)


def stink(g, x, y, t, p):
    if p <= 0:
        return
    for k in range(3):
        xx = x + (k - 1) * 60
        cx = g.ctx
        ph = (t * .6 + k * .3) % 1
        cx.move_to(xx, y - ph * 40)
        for j in range(1, 8):
            cx.line_to(xx + 14 * math.sin(j * 1.1 + t * 3 + k), y - ph * 30 - j * 14)
        g.stroke('#6FA84A', 9, p * .85)


def boiled_egg(g, x, y, s, t, peel=1.0):
    """A shiny peeled boiled egg with shell pieces dropping away."""
    with g.at(x, y, s):
        g.shadow(0, RY + 6, RX * .9, 10, .25)
        _egg_path(g); g.paint(g.rgrad(-RX * .3, -RY * .4, RY * 1.4, [(0, '#FFFFFF'), (.7, '#FBFBF7'), (1, '#E4E1D8')]))
        _egg_path(g); g.stroke('#D5D0C4', 2.5)
        g.ctx.move_to(-RX * .5, -RY * .4); g.ctx.curve_to(-RX * .45, -RY * .7, -RX * .15, -RY * .85, RX * .1, -RY * .85)
        g.stroke('#FFFFFF', 6, .9)
        for k in range(7):
            q = clamp(peel * 2 - k * .15)
            aa = k / 7 * 2 * math.pi + .3
            bx = RX * .78 * math.cos(aa) + math.cos(aa) * 70 * ease(q)
            by = min(RY * .78 * math.sin(aa) + 60 * q * q, 84)
            with g.at(bx, by, 1, rot=aa + 2 * q, alpha=1 - .3 * q):
                g.poly([(-18, -10), (14, -14), (20, 8), (-10, 14)]); g.fill(SHELL)
                g.poly([(-18, -10), (14, -14), (20, 8), (-10, 14)]); g.stroke(SHELL_D, 2)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: a floating egg in a glass, a sunken one beside it, BAD EGG?
    counter_top(g, 1110)
    water_glass(g, 380, 1110, 1.5, I.t, (1.0, 1.0))
    water_glass(g, 680, 1110, .95, I.t, (0.0, 0.0))
    g.qmark(200, 820, 120, RED)
    stamp(g, CX, 555, 'BAD EGG?', clamp(.6 + u * 2), rot=-.1, w=440, size=62)
    mascots.draw(g, 'chef', 850, 1010, 160, I.t, 'wow')


def s1(g, u, I):          # not exactly, a floating egg is just older
    counter_top(g, 1120)
    water_glass(g, 330, 1120, 1.35, I.t, (1.0, 1.0))
    calendar(g, 720, 900, 1.05, 'OLD', flip=clamp(I.at('floating', .8)))
    n = I.at('exactly', .5)
    if n > 0:
        with g.at(330, 650, S(out_back(n))):
            g.card(-130, -50, 260, 100, '#FFFFFF', 26)
            g.text(-30, 14, 'BAD', 40, INK)
            g.cross(75, 0, .7, RED)
    label(g, 720, 650, 'JUST OLDER', I.at('older', .5), 300, ORANGE)


def s2(g, u, I):          # every eggshell has thousands of tiny pores
    counter_top(g, 1150)
    p = I.at('every', .6)
    egg(g, 400, 900, 2.6 * S(lerp(.7, 1, out_back(p))) if p > 0 else 1.8, pores=I.at('thousands', 1.2))
    m = I.at('tiny', .6)
    if m > 0:
        with g.at(720, 820, S(out_back(m))):
            g.circle(0, 0, 120); g.paint(g.rgrad(-30, -30, 140, [(0, '#FFFFFF'), (1, SHELL)]))
            R = random.Random(2)
            for k in range(9):
                px, py = R.uniform(-80, 80), R.uniform(-80, 80)
                if px * px + py * py < 85 * 85:
                    g.ellipse(px, py, 11, 8); g.fill('#9C8462')
                    g.ellipse(px, py - 2, 6, 3); g.fill('#5E4A33')
            g.circle(0, 0, 120); g.stroke('#3A3F48', 18)
            g.ctx.arc(0, 0, 92, 3.6, 4.4); g.stroke('#FFFFFF', 9, .7)
        g.ctx.move_to(560, 860); g.ctx.line_to(610, 840); g.stroke('#3A3F48', 10, m)
    label(g, CX, 630, 'THOUSANDS OF PORES', I.at('pores', .5), 470, INK, '#FFFFFF', 34)


def s3(g, u, I):          # a new egg cools and shrinks a little
    counter_top(g, 1150)
    c = I.at('cools', 1.2)
    egg(g, 400, 880, 2.9, cut=1, shrink=I.at('shrinks', 1.0))
    thermometer(g, 760, 940, 1.0, lerp(.8, .3, c), mix(RED, BLUE, c))
    label(g, 760, 640, 'COOLING', c, 240, BLUE)
    s = I.at('shrinks', .6)
    if s > 0:
        for side in (-1, 1):
            g.arrow(400 + side * 210, 880, 400 + side * 150, 880, RED, 8, 24, s)


def s4(g, u, I):          # pulls in air, making a pocket at the wide end
    counter_top(g, 1150)
    a = I.at('air', 1.4)
    egg(g, 430, 860, 2.9, cut=1, shrink=1, air=.25 * a, glow=I.at('pocket', .6))
    for k in range(3):
        q = clamp(a * 1.5 - k * .2)
        if 0 < q < 1:
            xx = 330 + k * 100
            g.arrow(xx, 1170 - 40 * q, xx, 1130 - 40 * q, BLUE, 7, 20, math.sin(q * math.pi))
    label(g, 770, 860, 'AIR POCKET', I.at('pocket', .5), 280, BLUE)
    if I.at('pocket', .5) > 0:
        g.arrow(680, 900, 560, 1040, BLUE, 7, 22, I.at('pocket', .5))
    tag(g, 760, 1040, 'WIDE END', I.at('wide', .5), w=230, size=34)


def drops_out(g, x, y, t, p, n=8):
    """Water drops and gas bubbles drifting out through the shell, centred on an egg at (x, y)."""
    for k in range(n):
        aa = k / n * 2 * math.pi + .2
        ph = (t * .45 + k * .37) % 1
        r0, r1 = 190, 300
        rr = lerp(r0, r1, ph)
        px, py = x + math.cos(aa) * rr * .8, y + math.sin(aa) * rr
        al = p * math.sin(ph * math.pi)
        if k % 2:
            g.droplet(px, py, 16, WATER_D, a=al)
        else:
            g.circle(px, py, 13); g.stroke('#8E99A6', 4, al)
            g.circle(px - 4, py - 4, 3); g.fill('#FFFFFF', al)


def s5(g, u, I):          # day by day, water and gas escape through the pores
    counter_top(g, 1150)
    egg(g, 420, 870, 2.7, cut=1, shrink=1, air=.25 + .15 * I.at('escape', 2.0))
    drops_out(g, 420, 870, I.t, I.at('water', .6))
    calendar(g, 790, 760, .75, 'DAY %d' % (1 + int(13 * I.at('day', 3.2))))
    label(g, 420, 640, 'WATER + GAS OUT', I.at('gas', .5), 400, WATER_D)


def s6(g, u, I):          # air sneaks in to replace them, so the pocket grows
    counter_top(g, 1150)
    gr = I.at('grows', 1.2)
    egg(g, 430, 860, 2.9, cut=1, shrink=1, air=.4 + .6 * gr, glow=gr)
    a = I.at('air', 1.0)
    for k in range(4):
        q = (I.t * .8 + k * .25) % 1
        xx = 290 + k * 95
        g.arrow(xx, 1180 - 50 * q, xx, 1135 - 50 * q, BLUE, 7, 20, a * math.sin(q * math.pi))
    label(g, 780, 700, 'AIR IN', a, 200, BLUE)
    label(g, 780, 860, 'GROWS!', I.at('grows', .5), 220, RED)


def lineup(g, I, show, lift3=1.0):
    """Three glasses: fresh (flat), older (standing), old (floating)."""
    counter_top(g, 1130)
    xs = (215, 490, 765)
    states = ((0.0, .2), (.5, .5), (lift3, 1.0))
    for k in range(3):
        p = show[k]
        if p > 0:
            water_glass(g, xs[k], 1130, 1.08 * S(lerp(.6, 1, out_back(p))), I.t, states[k], a=clamp(p * 2))


def s7(g, u, I):          # fresh eggs sink and lie flat
    lineup(g, I, (I.at('fresh', .6) + .001, 0, 0))
    tag(g, 215, 660, 'FRESH', I.at('flat', .5), col=GREEN, tcol='#FFFFFF', w=200, size=38)


def s8(g, u, I):          # older ones still sink, but stand up on one end
    lineup(g, I, (1, I.at('older', .6) + .001, 0))
    tag(g, 215, 660, 'FRESH', 1, col=GREEN, tcol='#FFFFFF', w=200, size=38)
    tag(g, 490, 660, 'OLDER', I.at('stand', .5), col=ORANGE, tcol='#FFFFFF', w=200, size=38)


def s9(g, u, I):          # old enough, and that big air pocket floats it
    lineup(g, I, (1, 1, I.at('old', .6) + .001), lift3=lerp(.5, 1, I.at('floats', 1.2)))
    tag(g, 215, 660, 'FRESH', 1, col=GREEN, tcol='#FFFFFF', w=200, size=38)
    tag(g, 490, 660, 'OLDER', 1, col=ORANGE, tcol='#FFFFFF', w=200, size=38)
    tag(g, 765, 660, 'OLD', I.at('enough', .5), col=RED, tcol='#FFFFFF', w=170, size=38)


def s10(g, u, I):         # but floating doesn't mean spoiled
    counter_top(g, 1130)
    water_glass(g, 330, 1130, 1.45, I.t, (1.0, 1.0))
    n = I.at('spoiled', .5)
    if n > 0:
        with g.at(720, 860, S(out_back(n))):
            g.card(-170, -60, 340, 120, '#FFFFFF', 28)
            g.text(-30, 16, 'SPOILED', 44, INK)
            g.cross(120, 0, .8, RED)
    label(g, 330, 650, 'FLOATER', I.at('floating', .5), 240, BLUE)


def shield(g, x, y, s, p):
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p) * s)):
        g.shadow(0, 150, 120, 14, .2)
        g.ctx.move_to(0, -140); g.ctx.curve_to(70, -110, 110, -110, 130, -110)
        g.ctx.curve_to(130, 20, 80, 100, 0, 150); g.ctx.curve_to(-80, 100, -130, 20, -130, -110)
        g.ctx.curve_to(-110, -110, -70, -110, 0, -140); g.ctx.close_path()
        g.paint(g.lgrad(0, -140, 0, 150, [(0, '#6FD08A'), (1, GREEN)]))
        g.check(0, 0, 2.0, '#FFFFFF')


def s11(g, u, I):         # food safety experts say a floater may still be safe
    counter_top(g, 1130)
    water_glass(g, 300, 1130, 1.35, I.t, (1.0, 1.0))
    with g.at(720, 920, S(lerp(.6, 1, out_back(I.at('food', .6)))) if I.at('food', .6) > 0 else .001):
        g.card(-150, -190, 300, 380, '#FFFFFF', 24)
        g.rrect(-60, -210, 120, 40, 14); g.fill('#8E99A6')
        g.text(0, -120, 'FOOD', 40, INK)
        g.text(0, -74, 'SAFETY', 40, INK)
        for k in range(4):
            g.ctx.move_to(-100, -20 + k * 46); g.ctx.line_to(100 - (k % 2) * 40, -20 + k * 46)
        g.stroke('#C5CCD6', 8)
    shield(g, 720, 940, .7, I.at('safe', .5))
    label(g, 300, 650, 'MAY BE SAFE', I.at('may', .5), 320, GREEN)


def s12(g, u, I):         # and the test can't spot germs like salmonella
    counter_top(g, 1150)
    water_glass(g, 300, 1150, 1.3, I.t, (0.0, .2))
    gp = I.at('germs', .8)
    for k in range(5):
        q = clamp(gp * 2 - k * .2)
        if q > 0:
            germ(g, 640 + (k % 3) * 110, 830 + (k // 3) * 150 + (k % 2) * 30, 34, I.t, k, a=.5 * q)
    magnifier(g, 700, 880, 1.2 * S(I.at('spot', .5)) if I.at('spot', .5) > 0 else .001, rot=.5)
    g.qmark(700, 880, 110, RED, a=I.at('germs', .5))
    label(g, CX, 640, "CAN'T SEE GERMS", I.at('test', .5), 420, INK, '#FFFFFF', 34)


def s13(g, u, I):         # crack it into a bowl, bad eggs smell awful
    counter_top(g, 1150)
    bowl(g, 400, 1000, 1.0)
    c = I.at('crack', .8)
    d = 70 * ease(c)
    shell_half(g, 400 - d, 760 - 10 * c, 1.4, -.5 * c, -1)
    shell_half(g, 400 + d, 760 - 10 * c, 1.4, .5 * c + math.pi * 0, 1)
    b = I.at('bowl', .8)
    if b > 0:
        y = lerp(800, 1000, ease(b))
        g.ellipse(400, y, 120 * b, 26 * b); g.fill(WHITE_IN, .95)
        g.circle(400, y - 6, 40 * S(b)); g.paint(g.rgrad(390, y - 16, 48, [(0, '#FFE07A'), (1, YOLK)]))
    stink(g, 400, 975, I.t, I.at('smell', .8))
    mascots.draw(g, 'chef', 790, 990, 120, I.t, 'wow' if I.at('awful', .3) > 0 else 'think')
    label(g, 400, 640, 'SNIFF TEST', I.at('bad', .5), 280, GREEN)


def s14(g, u, I):         # bonus: older eggs often peel more easily
    counter_top(g, 1150)
    boiled_egg(g, 420, 920, 2.6, I.t, peel=I.at('peel', 1.4))
    tag(g, 420, 640, 'BONUS', I.at('bonus', .5), col='#E0A400', w=200, size=40)
    label(g, 770, 820, 'EASY PEEL', I.at('easily', .5), 260, RED)
    for k in range(4):
        g.sparkle(250 + k * 120, 720 + (k % 2) * 60, 22 * I.at('easily', .5), '#FFC94A')


def s15(g, u, I):         # have you ever tried the float test?
    counter_top(g, 1130)
    water_glass(g, 240, 1130, 1.15, I.t, (0.0, .2))
    water_glass(g, 560, 1130, 1.15, I.t, (1.0, 1.0))
    mascots.draw(g, 'chef', 820, 960, 120, I.t, 'think')
    label(g, 240, 650, 'SINK', I.at('tried', .5), 180, GREEN)
    label(g, 560, 650, 'FLOAT', I.at('float', .5), 200, BLUE)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15])}
