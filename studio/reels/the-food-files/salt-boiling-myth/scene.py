"""The Food Files #17: salt doesn't make water boil faster. Warm kitchen. Visual zone y 520-1180, centre x 490."""
import math
import random

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, mix

CX = 490
INK = '#3A1608'
RED = '#E6392B'
ORANGE = '#FF8A1F'
GOLD = '#F2B84B'
BLUE = '#2E8BC4'
WATER = '#BFE6FF'
WATER_D = '#7CC4EE'
SALT = '#FFFFFF'
NA = '#8E5BD9'
CL = '#3FA35A'
STEEL = '#8E99A6'
SIL = '#2B2230'
GREEN_OK = '#3FA35A'
PASTA = '#F6D77A'
PASTA_D = '#E0B44A'
GREY = '#8E99A6'
WOOD_D = '#7A4A22'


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


# ------------------------------------------------------------------ kitchen props
def burner(g, x, y, s, t, heat=1.0):
    with g.at(x, y, s):
        g.rrect(-220, 0, 440, 40, 20); g.fill('#3A3F48')
    if heat > 0:
        for k in range(4):
            g.flame(x - 150 * s + k * 100 * s, y, .55 * s * S(heat), t + k * .7, a=clamp(heat * 1.5))


def pot(g, x, y, s, t, boil=1.0, pasta=0.0, burst=0.0, steam=True, seed=8):
    """Steel stock pot, side view, rim centre at (x, y); body hangs 280*s below."""
    with g.at(x, y, s):
        g.shadow(0, 290, 240, 22, .3)
        for k in (-1, 1):
            g.rrect(k * 230 - 30, 30, 60, 26, 13); g.fill('#3A3F48')
        g.rrect(-220, 0, 440, 280, 30); g.paint(g.lgrad(-220, 0, 220, 0, [(0, '#C7CED6'), (.45, '#F4F6F8'), (1, '#8E99A6')]))
        g.rrect(-180, 40, 40, 200, 20); g.fill('#FFFFFF', .35)
        g.ellipse(0, 0, 220, 50); g.fill('#5B6573')
        g.ellipse(0, 6, 206, 42); g.fill(WATER)
        if pasta > 0:                                                    # spaghetti ends sticking out
            for k in range(7):
                ang = -.5 + k * .16
                L = 150 * pasta
                with g.at(-60 + k * 22, 10, 1, rot=ang):
                    g.ctx.move_to(0, 0); g.ctx.line_to(0, -L); g.stroke(PASTA_D, 9)
                    g.ctx.move_to(0, 0); g.ctx.line_to(0, -L); g.stroke(PASTA, 5)
        R = random.Random(seed)
        for k in range(12):
            ph = (t * 1.8 + k / 12) % 1
            r = (3 + 9 * math.sin(ph * math.pi)) * boil
            if r > .5:
                g.circle(R.uniform(-170, 170), R.uniform(-20, 24), r); g.stroke('#FFFFFF', 3, .8)
        if burst > 0:                                                    # a sudden foam of bubbles
            R2 = random.Random(seed + 3)
            for k in range(34):
                bx = R2.uniform(-190, 190)
                rise = R2.uniform(10, 120) * ease_out(clamp(burst * 1.4))
                rr = R2.uniform(10, 26) * (1 - .3 * math.sin(t * 6 + k))
                a = clamp(burst * 3) * (1 - clamp((burst - .7) * 2) * .6)
                g.circle(bx, 10 - rise * (1 - abs(bx) / 260), rr); g.fill('#FFFFFF', .55 * a)
                g.circle(bx, 10 - rise * (1 - abs(bx) / 260), rr); g.stroke(WATER_D, 3, .8 * a)
        g.ellipse(0, 0, 220, 50); g.stroke('#5B6573', 8)
    if steam and boil > 0:
        g.smoke(x, y - 40 * s, t, s=.9 * s, col='#FFFFFF', a=.55 * boil, n=7)


def shaker_cap(x, y, s, rot):
    """World position of the shaker's pouring end."""
    L = 175 * s
    return x + math.sin(rot) * L, y - math.cos(rot) * L


def shaker(g, x, y, s, rot=0.0):
    """Glass salt shaker centred (x, y); its cap points up at rot 0."""
    with g.at(x, y, s, rot=rot):
        g.shadow(0, 130, 70, 10, .15 if abs(rot) < .3 else 0)
        g.ctx.move_to(-70, -90); g.ctx.line_to(-80, 120); g.ctx.curve_to(-80, 140, 80, 140, 80, 120); g.ctx.line_to(70, -90)
        g.ctx.close_path(); g.paint(g.lgrad(-80, 0, 80, 0, [(0, '#D6EAF5'), (.4, '#FFFFFF'), (1, '#B9D6E6')]))
        g.ctx.move_to(-74, 10); g.ctx.line_to(-80, 120); g.ctx.curve_to(-80, 140, 80, 140, 80, 120); g.ctx.line_to(74, 10)
        g.ctx.close_path(); g.fill('#FFFFFF')
        R = random.Random(4)
        for k in range(30):
            g.circle(R.uniform(-66, 66), R.uniform(20, 125), 3); g.fill('#D8DDE3')
        g.ctx.move_to(-70, -90); g.ctx.line_to(-80, 120); g.ctx.curve_to(-80, 140, 80, 140, 80, 120); g.ctx.line_to(70, -90)
        g.stroke('#8FB4C8', 5)
        g.ctx.move_to(-70, -90); g.ctx.curve_to(-70, -175, 70, -175, 70, -90); g.ctx.close_path()
        g.paint(g.lgrad(-70, 0, 70, 0, [(0, '#9AA6B2'), (.4, '#F4F6F8'), (1, '#7A8794')]))
        g.rrect(-74, -100, 148, 22, 10); g.fill('#7A8794')
        for k in range(-1, 2):
            g.circle(k * 26, -140 + abs(k) * 6, 6); g.fill('#3A3F48')
        g.circle(0, -158, 6); g.fill('#3A3F48')
        if abs(math.remainder(rot, math.tau)) > 1.57:                    # keep the word upright
            with g.at(0, 62, 1, rot=math.pi):
                g.text(0, 12, 'SALT', 34, INK)
        else:
            g.text(0, 75, 'SALT', 34, INK)


def grains(g, x0, y0, y1, t, p, n=14, spread=30, seed=2, size=6):
    """A falling stream of salt grains from (x0, y0) down to y1."""
    if p <= 0:
        return
    R = random.Random(seed)
    for k in range(n):
        ph = (t * 1.6 + k / n) % 1
        gx = x0 + R.uniform(-spread, spread) * (.3 + ph)
        gy = lerp(y0, y1, ph)
        with g.at(gx, gy, 1, rot=R.uniform(0, 3)):
            g.rrect(-size / 2, -size / 2, size, size, 1.5); g.fill(SALT, clamp(p * 2))
            g.rrect(-size / 2, -size / 2, size, size, 1.5); g.stroke('#B9C4CF', 1.5, clamp(p * 2))


def thermometer(g, x, y, s, level, col=RED, ticks=True, mark=None, mark_col=RED):
    """Bulb centre at (x, y + 50*s); tube top at y - 220*s. mark = dashed target level."""
    with g.at(x, y, s):
        g.rrect(-26, -220, 52, 250, 26); g.fill('#FFFFFF')
        g.rrect(-26, -220, 52, 250, 26); g.stroke(INK, 6)
        g.circle(0, 50, 44); g.fill(col)
        g.circle(0, 50, 44); g.stroke(INK, 6)
        h = 40 + 170 * clamp(level)
        g.rrect(-12, 30 - h, 24, h + 10, 12); g.fill(col)
        if ticks:
            for k in range(5):
                g.ctx.move_to(26, -180 + k * 40); g.ctx.line_to(10, -180 + k * 40)
            g.stroke(INK, 4)
        if mark is not None:
            my = 30 - (40 + 170 * mark)
            g.ctx.move_to(-60, my); g.ctx.line_to(60, my); g.stroke(mark_col, 6, dash=[12, 9])


def level_y(y, s, level):
    """World y of a thermometer's liquid top."""
    return y + s * (30 - (40 + 170 * level))


def stopwatch(g, x, y, s, t, hand=0.0):
    with g.at(x, y, s):
        g.shadow(0, 190, 140, 16, .2)
        g.rrect(-28, -205, 56, 40, 10); g.fill('#7A8794')
        g.rrect(-50, -225, 100, 30, 12); g.fill('#5B6573')
        with g.at(150, -130, 1, rot=.75):
            g.rrect(-18, -16, 36, 32, 8); g.fill('#7A8794')
        g.circle(0, 0, 175); g.paint(g.lgrad(-175, 0, 175, 0, [(0, '#C7CED6'), (.45, '#F4F6F8'), (1, '#8E99A6')]))
        g.circle(0, 0, 148); g.fill('#FFFFFF')
        for k in range(12):
            a = k * math.tau / 12
            r0 = 118 if k % 3 else 104
            g.ctx.move_to(math.sin(a) * r0, -math.cos(a) * r0); g.ctx.line_to(math.sin(a) * 136, -math.cos(a) * 136)
        g.stroke(INK, 6)
        a = hand * math.tau
        g.ctx.move_to(0, 0); g.ctx.line_to(math.sin(a) * 120, -math.cos(a) * 120); g.stroke(RED, 9)
        g.circle(0, 0, 14); g.fill(INK)


def h2o(g, x, y, r, rot=0.0, a=1.0, col=BLUE):
    """A water molecule: blue oxygen with two white hydrogens."""
    with g.at(x, y, 1, rot=rot, alpha=a):
        for sd in (-1, 1):
            g.circle(sd * r * .78, r * .62, r * .55); g.fill('#FFFFFF')
            g.circle(sd * r * .78, r * .62, r * .55); g.stroke('#9FC6DA', 2.5)
        g.circle(0, 0, r); g.paint(g.rgrad(-r * .3, -r * .3, r * 1.3, [(0, '#8FD3F7'), (1, col)]))


def ion(g, x, y, r, col, sign, a=1.0):
    g.circle(x, y, r); g.paint(g.rgrad(x - r * .3, y - r * .3, r * 1.4, [(0, '#FFFFFF'), (.35, col), (1, mix(col, '#000000', .3))]))
    g.text(x, y + r * .38, sign, r * 1.05, '#FFFFFF', a=a)


def salt_cube(g, x, y, s, rot=0.0, a=1.0):
    """A sugar-cube-like salt crystal, drawn in simple 3D."""
    with g.at(x, y, s, rot=rot, alpha=a):
        g.poly([(-60, -30), (0, -60), (60, -30), (0, 0)]); g.fill('#FFFFFF')
        g.poly([(-60, -30), (0, 0), (0, 70), (-60, 40)]); g.fill('#E6ECF2')
        g.poly([(60, -30), (0, 0), (0, 70), (60, 40)]); g.fill('#CBD5DF')
        g.poly([(-60, -30), (0, -60), (60, -30), (60, 40), (0, 70), (-60, 40)]); g.stroke('#9FB0C0', 4)
        g.ctx.move_to(0, 0); g.ctx.line_to(0, 70); g.ctx.move_to(-60, -30); g.ctx.line_to(0, 0); g.ctx.line_to(60, -30)
        g.stroke('#9FB0C0', 3)


def bubble(g, x, y, r, a=1.0):
    g.circle(x, y, r); g.fill('#FFFFFF', .55 * a)
    g.circle(x, y, r); g.stroke('#1F6FA8', max(2, r * .14), .75 * a)
    g.circle(x - r * .35, y - r * .35, r * .25); g.fill('#FFFFFF', .9 * a)


def magnifier(g, x, y, s, rot=.6):
    with g.at(x, y, s, rot=rot):
        g.rrect(-16, 90, 32, 160, 14); g.fill(WOOD_D)
        g.circle(0, 0, 100); g.stroke('#3A3F48', 16)
        g.ctx.arc(0, 0, 74, 3.6, 4.4); g.stroke('#FFFFFF', 9, .7)


def sea_card(g, x, y, w, h, t):
    """A rounded window onto the sea: sky, sun and rolling waves."""
    with g.at(x, y):
        g.shadow(0, h / 2 + 10, w * .5, 16, .2)
        g.rrect(-w / 2, -h / 2, w, h, 30); g.fill('#FFFFFF')
        cx = g.ctx
        cx.save(); g.rrect(-w / 2 + 10, -h / 2 + 10, w - 20, h - 20, 24); cx.clip()
        g.rrect(-w / 2, -h / 2, w, h, 0); g.paint(g.vgrad(-h / 2, h / 2, [(0, '#BFE6FF'), (1, '#FFF3E0')]))
        g.sun(w / 2 - 80, -h / 2 + 80, 40, t)
        for k, col in enumerate(('#5CB8E8', '#3A9AD4', '#2478B4')):
            base = -h * .05 + k * h * .16
            cx.move_to(-w / 2, h / 2)
            for i in range(25):
                xx = -w / 2 + i * w / 24
                cx.line_to(xx, base + math.sin(i * .9 + t * 2 + k) * 12)
            cx.line_to(w / 2, h / 2); cx.close_path(); g.fill(col)
        cx.restore()
        g.rrect(-w / 2 + 10, -h / 2 + 10, w - 20, h - 20, 24); g.stroke('#E8D6BC', 6)


def glass(g, x, y, s, t, salt=0.0):
    """A water glass, base centre (x, y), with a salt pile settling at the bottom."""
    with g.at(x, y, s):
        g.shadow(0, 0, 110, 14, .2)
        g.ctx.move_to(-95, -300); g.ctx.line_to(-80, 0); g.ctx.line_to(80, 0); g.ctx.line_to(95, -300); g.ctx.close_path()
        g.fill('#E8F6FF', .55)
        g.ctx.move_to(-91, -240); g.ctx.line_to(-80, 0); g.ctx.line_to(80, 0); g.ctx.line_to(91, -240); g.ctx.close_path()
        g.fill(WATER, .85)
        if salt > 0:
            g.ctx.move_to(-70 * salt, -6); g.ctx.curve_to(-30, -6 - 40 * salt, 30, -6 - 40 * salt, 70 * salt, -6); g.ctx.close_path()
            g.fill('#FFFFFF')
        g.ctx.move_to(-95, -300); g.ctx.line_to(-80, 0); g.ctx.line_to(80, 0); g.ctx.line_to(95, -300); g.stroke('#9FC6DA', 6)
        g.rrect(-60, -260, 14, 180, 7); g.fill('#FFFFFF', .5)


def chemist(g, x, y, h, t, arm=0.0):
    """A faceless modern chemist silhouette in a lab coat holding a flask. (x, y) = feet."""
    s = h / 600
    with g.at(x, y, s):
        g.shadow(0, 0, 120, 18, .25)
        g.rrect(-62, -200, 52, 200, 20); g.fill(SIL)
        g.rrect(10, -200, 52, 200, 20); g.fill(SIL)
        g.ctx.move_to(-120, -150); g.ctx.curve_to(-125, -300, -105, -400, -78, -440)
        g.ctx.line_to(78, -440); g.ctx.curve_to(105, -400, 125, -300, 120, -150); g.ctx.close_path()
        g.paint(g.lgrad(-120, 0, 120, 0, [(0, '#FFFFFF'), (1, '#D9DEE5')]))
        g.ctx.move_to(-120, -150); g.ctx.curve_to(-125, -300, -105, -400, -78, -440)
        g.ctx.line_to(78, -440); g.ctx.curve_to(105, -400, 125, -300, 120, -150); g.ctx.close_path(); g.stroke('#B8C0CA', 4)
        g.poly([(-34, -440), (34, -440), (0, -350)]); g.fill(SIL)
        g.ctx.move_to(0, -350); g.ctx.line_to(0, -160); g.stroke('#B8C0CA', 4)
        g.rrect(-24, -480, 48, 50, 12); g.fill(SIL)
        g.blob(0, -535, 62, SIL)
        ang = -.45 - arm * 1.3 + math.sin(t * 3) * .05
        with g.at(92, -420, 1, rot=ang):
            g.rrect(-24, 0, 48, 200, 24); g.fill('#EEF1F5')
            g.rrect(-24, 0, 48, 200, 24); g.stroke('#B8C0CA', 4)
            g.circle(0, 208, 22); g.fill(SIL)
            with g.at(0, 250, 1, rot=-ang):
                g.ctx.move_to(-14, -70); g.ctx.line_to(-14, -30); g.ctx.line_to(-55, 40); g.ctx.line_to(55, 40)
                g.ctx.line_to(14, -30); g.ctx.line_to(14, -70); g.ctx.close_path(); g.fill('#E8F6FF', .9)
                g.ctx.move_to(-38, 12); g.ctx.line_to(-55, 40); g.ctx.line_to(55, 40); g.ctx.line_to(38, 12)
                g.ctx.close_path(); g.fill(WATER_D)
                g.ctx.move_to(-14, -70); g.ctx.line_to(-14, -30); g.ctx.line_to(-55, 40); g.ctx.line_to(55, 40)
                g.ctx.line_to(14, -30); g.ctx.line_to(14, -70); g.stroke(INK, 4)
        with g.at(-92, -420, 1, rot=.15):
            g.rrect(-24, 0, 48, 200, 24); g.fill('#EEF1F5')
            g.rrect(-24, 0, 48, 200, 24); g.stroke('#B8C0CA', 4)


def eye(g, x, y, s, t, a=1.0):
    """A big cartoon eye with a swirly pupil: a trick of the eye."""
    with g.at(x, y, s, alpha=a):
        g.ctx.move_to(-150, 0); g.ctx.curve_to(-80, -110, 80, -110, 150, 0); g.ctx.curve_to(80, 110, -80, 110, -150, 0)
        g.ctx.close_path(); g.fill('#FFFFFF')
        g.ctx.move_to(-150, 0); g.ctx.curve_to(-80, -110, 80, -110, 150, 0); g.ctx.curve_to(80, 110, -80, 110, -150, 0)
        g.ctx.close_path(); g.stroke(INK, 8)
        g.circle(0, 0, 62); g.fill(BLUE)
        pts = []
        for k in range(60):
            f = k / 59
            ang = f * 3 * math.tau + t * 3
            pts.append((math.cos(ang) * 50 * f, math.sin(ang) * 50 * f))
        g.smooth(pts); g.stroke('#FFFFFF', 5)


def plate_pasta(g, x, y, s, t):
    """A plate with a domed nest of spaghetti, a basil leaf and a fork twirled in."""
    with g.at(x, y, s):
        g.shadow(0, 40, 280, 24, .25)
        g.ellipse(0, 0, 280, 74); g.fill('#FFFFFF')
        g.ellipse(0, 0, 280, 74); g.stroke('#D9CBB0', 6)
        g.ellipse(0, -2, 220, 54); g.fill('#F1E8D6')
        cx = g.ctx
        cx.move_to(-200, 0); cx.curve_to(-200, -230, 200, -230, 200, 0); cx.curve_to(120, 30, -120, 30, -200, 0); cx.close_path()
        g.paint(g.rgrad(-40, -120, 230, [(0, '#FFE9A0'), (.7, PASTA), (1, PASTA_D)]))
        cx.save()
        cx.move_to(-200, 0); cx.curve_to(-200, -230, 200, -230, 200, 0); cx.curve_to(120, 30, -120, 30, -200, 0); cx.close_path(); cx.clip()
        R = random.Random(6)
        for k in range(26):
            ex, ey = R.uniform(-170, 170), R.uniform(-150, -10)
            rx, ry = R.uniform(40, 110), R.uniform(15, 40)
            a0 = R.uniform(0, math.tau)
            cx.new_sub_path(); cx.save(); cx.translate(ex, ey); cx.scale(rx, ry); cx.arc(0, 0, 1, a0, a0 + 2.4); cx.restore()
        g.stroke('#D9A23A', 5)
        cx.restore()
        cx.move_to(-200, 0); cx.curve_to(-200, -230, 200, -230, 200, 0); g.stroke('#D9A23A', 5)
        with g.at(-70, -150, 1, rot=-.5):                                # basil leaf
            cx.move_to(-40, 0); cx.curve_to(-20, -30, 20, -30, 40, 0); cx.curve_to(20, 30, -20, 30, -40, 0); g.fill('#3FA34D')
            cx.move_to(-36, 0); cx.line_to(36, 0); g.stroke('#2F7A2A', 3)
        with g.at(70, -150, 1, rot=.45 + math.sin(t * 2) * .04):         # fork
            g.rrect(-10, -260, 20, 190, 10); g.paint(g.lgrad(-10, 0, 10, 0, [(0, '#E8EDF2'), (1, '#9AA6B2')]))
            for k in range(4):
                g.rrect(-20 + k * 12, -80, 7, 70, 3); g.fill('#C5CCD6')
            g.ellipse(0, 10, 50, 34); g.fill(PASTA)
            for k in range(3):
                g.ellipse(0, 10, 44 - k * 12, 28 - k * 7); g.stroke('#D9A23A', 4)
        for k in range(9):                                               # salt sparkle on top
            g.rrect(-120 + k * 30, -175 + (k % 3) * 18, 8, 8, 2); g.fill('#FFFFFF')


def noodle_card(g, x, y, r, t, soak=0.0):
    """Cross-section of a spaghetti strand in salty water: grains drift in and dissolve."""
    with g.at(x, y):
        g.shadow(0, r + 10, r * .9, 16, .2)
        g.circle(0, 0, r); g.fill('#FFFFFF')
        cx = g.ctx
        cx.save(); g.circle(0, 0, r - 12); cx.clip()
        g.circle(0, 0, r); g.paint(g.rgrad(0, 0, r, [(0, WATER), (1, WATER_D)]))
        nr = r * .5 * (1 + .12 * soak)
        g.circle(0, 0, nr); g.paint(g.rgrad(-nr * .3, -nr * .3, nr * 1.3, [(0, '#FFF1B8'), (1, PASTA_D)]))
        g.circle(0, 0, nr); g.stroke('#C9962E', 5)
        R = random.Random(11)
        for k in range(22):
            ang = R.uniform(0, math.tau)
            d0 = R.uniform(nr * 1.2, r - 20)
            d1 = R.uniform(0, nr * .85)
            q = clamp(soak * 1.6 - R.uniform(0, .6))
            d = lerp(d0, d1, ease(q))
            px, py = math.cos(ang + t * .2) * d, math.sin(ang + t * .2) * d
            g.rrect(px - 6, py - 6, 12, 12, 2); g.fill('#FFFFFF')
            g.rrect(px - 6, py - 6, 12, 12, 2); g.stroke('#9FB0C0', 1.5)
        for k in range(8):                                               # water drops sinking in too
            ang = k * math.tau / 8 + .4
            q = clamp(soak * 1.4 - k * .05)
            d = lerp(r - 30, nr * .6, ease(q))
            g.droplet(math.cos(ang) * d, math.sin(ang) * d, 9, '#5CC8FF', a=.8 * (1 - q * .5))
        cx.restore()
        g.circle(0, 0, r - 6); g.stroke('#3A3F48', 12)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: pasta pot on a burner, shaker pouring, stopwatch, MYTH!
    counter_top(g, 1150)
    burner(g, 360, 1110, 1.0, I.t)
    pot(g, 360, 820, .95, I.t, boil=1.0, pasta=1.0)
    rot = 2.45 + math.sin(I.t * 4) * .05
    shaker(g, 475, 615, .8, rot)
    sx, sy = shaker_cap(475, 615, .8, rot)
    grains(g, sx, sy, 830, I.t, 1.0, n=18, spread=16)
    stopwatch(g, 770, 1000, .62, I.t, hand=(I.t * .25) % 1)
    stamp(g, 760, 760, 'MYTH!', clamp(.6 + u * 2), rot=-.15, w=280, size=72)


def s1(g, u, I):          # salt raises water's boiling point a little
    counter_top(g, 1150)
    burner(g, 320, 1110, .9, I.t)
    pot(g, 320, 850, .85, I.t, boil=.8)
    up = I.at('raises', 1.0)
    lv = lerp(.55, .62, ease(I.at('little', .8)))
    thermometer(g, 770, 1040, 1.35, lv * clamp(up * 3), RED, mark=.55)
    q = I.at('boiling', .5)
    label(g, CX, 640, 'BOILING POINT', q, 360, RED)
    if up > 0:
        g.arrow(640, level_y(1040, 1.35, .55) + 30, 640, level_y(1040, 1.35, .55) - 60 * up, GREEN_OK, w=12, head=30, a=clamp(up * 2))
    g.text(770, 1200, 'a little', 44, INK, which='body', a=I.at('little', .5))


def s2(g, u, I):          # salt makes it harder for water to escape as steam
    R0 = 245
    x0, y0 = CX, 880
    with g.at(x0, y0):
        g.shadow(0, R0 + 10, R0 * .9, 16, .2)
        g.circle(0, 0, R0); g.fill('#FFFFFF')
        g.ctx.save(); g.circle(0, 0, R0 - 12); g.ctx.clip()
        g.rrect(-R0, -R0, 2 * R0, 2 * R0, 0); g.fill('#FFF8EC')
        surf = -40
        g.ctx.move_to(-R0, R0)
        for i in range(21):
            xx = -R0 + i * 2 * R0 / 20
            g.ctx.line_to(xx, surf + math.sin(i * .8 + I.t * 2) * 6)
        g.ctx.line_to(R0, R0); g.ctx.close_path(); g.paint(g.vgrad(surf, R0, [(0, WATER), (1, WATER_D)]))
        sp = I.at('salt', .8)
        hd = I.at('harder', 1.2)
        R = random.Random(3)
        for k in range(14):                                              # water molecules jiggling below
            px = R.uniform(-220, 220); py = R.uniform(10, 220)
            h2o(g, px + math.sin(I.t * 3 + k) * 6, py + math.cos(I.t * 2.6 + k) * 6, 20, rot=I.t + k)
        for k in range(4):                                               # escaping steam molecules
            ph = (I.t * .55 + k / 4) % 1
            px = -180 + k * 120
            top = lerp(-60, -230, ph)
            if hd > 0 and k % 2 == 0:                                    # these get held back
                top = lerp(top, -40 - 30 * abs(math.sin(I.t * 3 + k)), hd)
            h2o(g, px, top, 20, rot=k, a=.9, col='#5AA8D8')
            if hd <= 0 or k % 2:
                g.ctx.move_to(px, top + 34); g.ctx.line_to(px, top + 60); g.stroke('#FFFFFF', 4, .7)
        if sp > 0:                                                       # salt ions crowding the surface
            for k in range(6):
                q = clamp(sp * 2 - k * .12)
                ix = -200 + k * 80
                iy = lerp(-150, 20 + (k % 2) * 30, ease_out(q))
                ion(g, ix, iy, 24, NA if k % 2 == 0 else CL, '+' if k % 2 == 0 else '−', a=q)
        g.ctx.restore()
        g.circle(0, 0, R0 - 6); g.stroke('#3A3F48', 12)
    label(g, 290, 640, 'SALT', sp, 170, NA)
    label(g, 690, 640, 'STEAM', I.at('steam', .5), 190, BLUE)
    stamp(g, CX, 1165, 'HELD BACK', hd, rot=-.06, w=340, size=52)


def s3(g, u, I):          # but how much? barely anything
    counter_top(g, 1150)
    thermometer(g, 330, 1030, 1.4, .58, RED, mark=.55)
    q = I.at('much', .5)
    if q > 0:
        with g.at(330, level_y(1030, 1.4, .565), S(out_back(q))):
            g.ctx.save(); g.circle(0, 0, 100); g.ctx.clip()
            g.circle(0, 0, 100); g.fill('#FFFFFF')
            g.rrect(-24, -20, 48, 140, 12); g.fill(RED)
            g.ctx.move_to(-90, 0); g.ctx.line_to(90, 0); g.stroke(RED, 6, dash=[12, 9])
            g.ctx.move_to(-90, -20); g.ctx.line_to(90, -20); g.stroke(INK, 3)
            g.ctx.restore()
            magnifier(g, 0, 0, 1.0, rot=.6)
    g.qmark(720, 820, 220 * S(out_back(I.at('how', .6))), ORANGE)
    stamp(g, 690, 1040, 'BARELY', I.at('barely', .5), rot=-.12, w=300, size=62)


def s4(g, u, I):          # make water nearly as salty as the sea
    sea_card(g, 300, 900, 400, 400, I.t)
    counter_top(g, 1150)
    sp = I.at('salty', 1.2)
    glass(g, 730, 1150, 1.0, I.t, salt=ease(sp))
    rot = 2.5
    shaker(g, 700, 790, .5, rot)
    sx, sy = shaker_cap(700, 790, .5, rot)
    grains(g, sx, sy, 1080, I.t, clamp(sp * 3) * (1 - clamp((sp - .9) * 10)), n=14, spread=18)
    label(g, 300, 640, 'THE SEA', I.at('sea', .5), 220, BLUE)
    label(g, 730, 640, '29 g PER kg', I.at('nearly', .5), 260, INK, size=34)


def s5(g, u, I):          # and it boils only about half a degree hotter
    counter_top(g, 1160)
    hp = I.at('half', 1.0)
    thermometer(g, 300, 1050, 1.3, .55, BLUE, mark=.55, mark_col=BLUE)
    thermometer(g, 680, 1050, 1.3, lerp(.55, .6, ease(hp)), RED, mark=.55, mark_col=BLUE)
    g.text(300, 680, '100°C', 50, BLUE, a=I.at('boils', .5))
    g.text(680, 680, '{:.1f}°C'.format(lerp(100, 100.5, ease(hp))), 50, RED, a=I.at('boils', .5))
    label(g, 300, 1185, 'PLAIN', I.at('boils', .5), 170, BLUE, size=32)
    label(g, 680, 1185, 'SEA-SALTY', I.at('boils', .5), 230, RED, size=32)
    if hp > 0:
        with g.at(490, 880, S(out_back(hp))):
            g.circle(0, 0, 80); g.fill(ORANGE)
            g.text(0, 16, '+0.5', 46, '#FFFFFF')


def s6(g, u, I):          # a pinch in your pasta pot? even less
    counter_top(g, 1160)
    burner(g, 400, 1120, 1.0, I.t)
    pot(g, 400, 840, 1.0, I.t, boil=.6, pasta=.8)
    p = I.at('pinch', .6)
    rot = 2.6
    with g.at(0, (1 - ease_out(p)) * -80, 1, alpha=S(clamp(p * 2))):
        shaker(g, 560, 650, .65, rot)
    sx, sy = shaker_cap(560, 650, .65, rot)
    grains(g, sx, sy + (1 - ease_out(p)) * -80, 850, I.t, p * (1 - I.at('less', .4)), n=5, spread=10)
    label(g, 250, 640, 'A PINCH', p, 220, INK)
    stamp(g, 740, 960, 'EVEN LESS', I.at('less', .5), rot=-.12, w=330, size=52)


def race(g, u, I, faster=0.0, finish=0.0):
    """Two pots, plain and salty, with thermometers racing up."""
    counter_top(g, 1160)
    for k, (x, col, name) in enumerate(((290, BLUE, 'PLAIN'), (690, RED, 'SALTY'))):
        burner(g, x, 1120, .62, I.t)
        pot(g, x, 960, .62, I.t, boil=0.0, steam=False)
        base = .25 + .3 * ease(clamp(u * 1.2))
        lv = base + (.08 * faster if k == 1 else 0)
        mark = None
        if finish > 0:
            mark = .62 if k == 0 else .62 + .07 * ease_out(finish)
        thermometer(g, x + 70, 930, .95, lv, col, mark=mark, mark_col=GREEN_OK)
        label(g, x - 30, 1190, name, 1.0, 180, col, size=32)


def s7(g, u, I):          # salty water does heat up a bit faster
    f = I.at('faster', 1.0)
    race(g, u, I, faster=f)
    label(g, CX, 640, 'HEATS UP', I.at('heat', .5), 240, ORANGE)
    if f > 0:
        g.arrow(870, 760, 870, 700 - 40 * f, GREEN_OK, w=12, head=28, a=clamp(f * 2))


def s8(g, u, I):          # but it has to get hotter before it boils
    fi = I.at('hotter', 1.0)
    race(g, u, I, faster=1.0, finish=fi)
    label(g, CX, 640, 'FINISH LINE', I.at('hotter', .5), 280, GREEN_OK)
    if fi > 0:
        g.text(870, level_y(930, .95, .69) - 30, 'HIGHER', 36, GREEN_OK, a=fi, align='c')


def s9(g, u, I):          # one chemist: mere seconds, if that
    counter_top(g, 1160)
    chemist(g, 210, 1160, 520, I.t, arm=I.at('chemist', .6) * .4)
    sp = I.at('seconds', .8)
    stopwatch(g, 730, 900, .8, I.t, hand=.02 + .04 * ease(sp))
    label(g, 690, 640, 'MERE SECONDS', sp, 320, RED)
    g.text(730, 1140, 'if that!', 46, INK, which='body', a=I.at('that', .5))


def s10(g, u, I):         # that whoosh of bubbles when salt hits hot water?
    counter_top(g, 1160)
    burner(g, CX, 1120, 1.1, I.t)
    hits = I.at('hits', 1.4)
    wh = I.at('whoosh', 1.4)
    pot(g, CX, 850, 1.05, I.t, boil=.4, burst=max(wh, hits))
    rot = 2.6
    shaker(g, 690, 640, .6, rot)
    sx, sy = shaker_cap(690, 640, .6, rot)
    grains(g, sx, sy, 860, I.t, clamp(I.u * 4), n=16, spread=20)
    stamp(g, 250, 680, 'WHOOSH!', wh, rot=-.12, w=320, size=58)


def s11(g, u, I):         # salt grains just give bubbles new places to form
    R0 = 260
    with g.at(CX, 900):
        g.shadow(0, R0 + 10, R0 * .9, 16, .2)
        g.circle(0, 0, R0); g.fill('#FFFFFF')
        g.ctx.save(); g.circle(0, 0, R0 - 12); g.ctx.clip()
        g.circle(0, 0, R0); g.paint(g.rgrad(0, 0, R0, [(0, WATER), (1, WATER_D)]))
        salt_cube(g, 0, 90, 1.5, rot=math.sin(I.t) * .05)
        fp = I.at('form', 1.0)
        gp = I.at('grains', .6)
        spots = [(-80, 30), (0, -10), (80, 30), (-90, 140), (90, 140), (-40, 40), (40, 40)]
        for k, (bx, by) in enumerate(spots):
            ph = (I.t * .8 + k / len(spots)) % 1
            q = clamp(.3 + gp * 1.5) * (.5 + .5 * fp)
            r = 12 + 14 * min(ph * 3, 1)
            yy = by - max(0, ph - .33) * 330
            bubble(g, bx + math.sin(ph * 9 + k) * 6, yy, r, a=q)
        g.ctx.restore()
        g.circle(0, 0, R0 - 6); g.stroke('#3A3F48', 12)
    label(g, CX, 1180, 'BUBBLE STARTERS', I.at('form', .5), 380, BLUE, size=34)
    label(g, 270, 640, 'SALT GRAIN', I.at('grains', .5), 270, INK, size=34)


def s12(g, u, I):         # a trick of the eye, not a faster boil
    counter_top(g, 1160)
    burner(g, 330, 1120, .9, I.t)
    pot(g, 330, 870, .88, I.t, boil=.5, burst=.6)
    e = I.at('eye', .6)
    if e > 0:
        eye(g, 730, 860, S(out_back(e)) * .85, I.t)
    label(g, 730, 1040, 'TRICK OF THE EYE', I.at('trick', .5), 380, ORANGE, size=32)
    stamp(g, 420, 680, 'NOT FASTER', I.at('faster', .5), rot=-.1, w=360, size=54)


def s13(g, u, I):         # so why salt pasta water at all? flavour!
    counter_top(g, 1160)
    fl = I.at('flavour', .6)
    plate_pasta(g, 380, 1080, 1.05, I.t)
    for k in range(5):
        if fl > 0:
            ang = k * math.tau / 5 + I.t * .6
            g.sparkle(380 + math.cos(ang) * 260, 920 + math.sin(ang) * 120, 26 * fl, '#FFC94A', a=fl)
    mascots.draw(g, 'chef', 790, 1110, 170, I.t, 'wow' if fl > 0 else 'think')
    g.qmark(820, 760, 150 * S(out_back(I.at('why', .5))) * (1 - fl), ORANGE)
    label(g, 380, 660, 'FLAVOUR!', fl, 260, RED)


def s14(g, u, I):         # pasta soaks up salty water, seasoned all through
    sk = I.at('soaks', 2.6)
    noodle_card(g, 380, 900, 270, I.t, soak=sk)
    label(g, 380, 640, 'SOAKS IT UP', I.at('soaks', .5), 300, BLUE)
    q = I.at('seasoned', .5)
    if q > 0:
        with g.at(790, 900, S(out_back(q))):
            g.circle(0, 0, 100); g.fill(GREEN_OK)
            g.check(0, 0, 1.6, '#FFFFFF')
    label(g, 790, 1060, 'SEASONED', q, 240, GREEN_OK, size=34)


def s15(g, u, I):         # do you salt before the water boils, or after?
    counter_top(g, 1160)
    bp = I.at('before', .5)
    ap = I.at('after', .6)
    burner(g, 240, 1130, .62, I.t, heat=.5)
    pot(g, 240, 960, .62, I.t, boil=0.0, steam=False)
    burner(g, 740, 1130, .62, I.t)
    pot(g, 740, 960, .62, I.t, boil=1.0)
    ph = ease(clamp(ap * 1.2))
    shx = lerp(290, 700, ph) + math.sin(I.t * 3) * 6
    rot = lerp(-2.6, 2.6, ph) if bp > 0 else -.3
    shaker(g, shx, 770, .5, rot)
    if bp > 0:
        sx, sy = shaker_cap(shx, 770, .5, rot)
        grains(g, sx, sy, 950, I.t, clamp(bp * 2) * (1 - clamp(1 - abs(ph - .5) * 2.5)), n=8, spread=10)
    mascots.draw(g, 'chef', CX, 1130, 150, I.t, 'think')
    label(g, 240, 650, 'BEFORE', bp, 200, BLUE, size=34)
    label(g, 740, 650, 'AFTER', ap, 190, RED, size=34)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15])}
