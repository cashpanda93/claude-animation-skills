"""The Food Files #12: caramel vs toasting. Warm kitchen. Visual zone y 520-1180, centre x 490."""
import math
import random

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, mix

CX = 490
INK = '#3A1608'
RED = '#E6392B'
ORANGE = '#FF8A1F'
AMBER = '#C8701E'
AMBER_L = '#F2A93B'
CARAMEL = '#B35A12'
CRUST = '#D9A35A'
CRUMB = '#F6E2B8'
SUGAR_C = '#FFB347'
AMINO = '#4FB06A'
SIL = '#2B2230'
CREAM = '#FFF6E8'
STEEL = '#8E99A6'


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


# ------------------------------------------------------------------ toast
def slice_(g, x, y, s, toast=0.0, rot=0.0, face=None, t=0.0):
    """A slice of bread, centre (x, y); toast 0..1 browns it."""
    with g.at(x, y, s, rot=rot):
        cx = g.ctx

        def shape(k):
            cx.move_to(-150 * k, 170 * k)
            cx.line_to(-150 * k, -40 * k)
            cx.curve_to(-210 * k, -60 * k, -200 * k, -200 * k, -90 * k, -190 * k)
            cx.curve_to(-60 * k, -240 * k, 60 * k, -240 * k, 90 * k, -190 * k)
            cx.curve_to(200 * k, -200 * k, 210 * k, -60 * k, 150 * k, -40 * k)
            cx.line_to(150 * k, 170 * k)
            cx.close_path()
        g.shadow(0, 185, 170, 18, .25)
        shape(1); g.fill(mix(CRUST, '#7A3B10', toast))
        shape(.9); g.paint(g.rgrad(-30, -40, 220, [(0, mix('#FFF6DE', '#F2B45A', toast)), (1, mix(CRUMB, '#C9782E', toast))]))
        for k in range(14):                      # crumb holes
            hx, hy = math.sin(k * 3.1) * 100, math.cos(k * 1.7) * 110 - 10
            g.ellipse(hx, hy, 7 + k % 3 * 3, 5 + k % 2 * 3); g.fill(mix('#E8C98F', '#A85C22', toast), .8)
        if face:
            for k in (-1, 1):
                g.circle(k * 45, -40, 14); g.fill('#FFFFFF'); g.circle(k * 45 + 2, -37, 8); g.fill(INK)
            cx.arc(0, 0, 26, .15 * math.pi, .85 * math.pi); g.stroke(INK, 7)


def toaster(g, x, y, s, t, glow=0.0):
    """Chrome toaster, centre of its body at (x, y). Slots at y - 110."""
    with g.at(x, y, s):
        g.shadow(0, 150, 240, 20, .3)
        g.rrect(-230, -110, 460, 260, 90); g.paint(g.lgrad(0, -110, 0, 150, [(0, '#F7F9FB'), (1, '#AEB8C2')]))
        for k in (-1, 1):
            g.rrect(k * 100 - 80, -122, 160, 26, 12); g.fill('#3A3F48')
        g.rrect(-250, -10, 40, 80, 14); g.fill('#3A3F48')
        g.ellipse(-120, -60, 60, 16); g.fill('#FFFFFF', .5)
        g.text(0, 70, 'TOAST', 34, '#8E99A6')
        if glow > 0:
            g.glow(0, -110, 220, '#FF7A1A', .5 * glow)


# ------------------------------------------------------------------ sugar and caramel
def sugar_cube(g, x, y, s, rot=0.0, a=1.0):
    with g.at(x, y, s, rot=rot, alpha=a):
        g.shadow(0, 46, 46, 8, .18)
        g.rrect(-40, -40, 80, 80, 12); g.paint(g.lgrad(-40, -40, 40, 40, [(0, '#FFFFFF'), (1, '#DDE3EA')]))
        g.rrect(-40, -40, 80, 80, 12); g.stroke('#C5CCD6', 3)
        R = random.Random(int(x * 7 + y))
        for k in range(7):
            g.circle(R.uniform(-28, 28), R.uniform(-28, 28), 3); g.fill('#C5CCD6', .7)


def saucepan(g, x, y, s, t, cook=0.0, cubes=0.0, bubble=0.0, drip=0.0, loops=False):
    """Saucepan side view, rim centre at (x, y). cook 0..1 turns white sugar to amber caramel."""
    with g.at(x, y, s):
        g.shadow(0, 250, 230, 22, .3)
        if loops:                                                            # two short side handles
            for k in (-1, 1):
                g.rrect(k * 215 - 28, 40, 56, 24, 12); g.fill('#3A3F48')
        else:
            g.rrect(-410, -10, 220, 40, 20); g.fill('#3A3F48')             # long handle, to the left
        cx = g.ctx
        cx.move_to(-200, 0); cx.line_to(-180, 220); cx.curve_to(-170, 250, 170, 250, 180, 220); cx.line_to(200, 0)
        cx.close_path(); g.paint(g.lgrad(-200, 0, 200, 0, [(0, '#C7CED6'), (.45, '#F4F6F8'), (1, '#8E99A6')]))
        col = mix('#FFFFFF', CARAMEL, cook) if cook < .99 else CARAMEL
        g.ellipse(0, 0, 200, 46); g.fill('#5B6573')
        g.ellipse(0, 6, 186, 38); g.paint(g.rgrad(-40, -4, 190, [(0, mix('#FFFFFF', AMBER_L, cook)), (1, col)]))
        if cook > .3:                                                        # glossy swirl
            cx.move_to(-110, 8); cx.curve_to(-50, -18, 40, 26, 110, 0); g.stroke('#FFFFFF', 6, .35 * cook)
        if bubble > 0:
            R = random.Random(3)
            for k in range(9):
                ph = (t * 1.4 + k / 9) % 1
                bx, by = R.uniform(-150, 150), R.uniform(-18, 22)
                g.circle(bx, by, (4 + 10 * math.sin(ph * math.pi)) * bubble); g.stroke('#FFFFFF', 3, .6 * bubble)
        if cubes > 0:
            for k, (dx, dy, r) in enumerate(((-90, -20, .2), (0, -40, -.3), (85, -18, .4), (-40, -70, .1), (45, -72, -.2))):
                c = clamp(cubes * 1.6 - k * .15)
                if c > 0:
                    yy = lerp(-420, dy, ease(c))
                    sugar_cube(g, dx, yy, .75, rot=r + (1 - c) * 2, a=clamp(1 - cook * 1.5))
        g.ellipse(0, 0, 200, 46); g.stroke('#5B6573', 8)
        if drip > 0:                                                         # caramel drip over the lip
            cx.move_to(150, 20); cx.curve_to(162, 60, 168, 60 + 90 * drip, 160, 70 + 110 * drip)
            cx.curve_to(150, 70 + 120 * drip, 140, 60 + 90 * drip, 138, 30); cx.close_path()
            g.paint(g.lgrad(130, 0, 170, 0, [(0, AMBER_L), (1, CARAMEL)]))


def spoon_drizzle(g, x, y, t, a=1.0):
    """A wooden spoon held above the pan, a ribbon of caramel falling from it. Bowl of the spoon at (x, y)."""
    with g.at(x, y, 1, rot=-.5, alpha=a):
        g.rrect(20, -14, 150, 28, 14); g.fill('#C98A52')
        g.ellipse(0, 0, 50, 34); g.fill('#B07440')
        g.ellipse(0, -6, 40, 22); g.fill(CARAMEL)
        g.ellipse(-10, -12, 14, 6); g.fill('#FFFFFF', .5)
    cx = g.ctx
    w = 6 + 2 * math.sin(t * 4)
    cx.move_to(x - 30, y + 18)
    cx.curve_to(x - 34 + 6 * math.sin(t * 3), y + 90, x - 40, y + 150, x - 44, y + 210)
    cx.line_to(x - 44 + w, y + 210)
    cx.curve_to(x - 40 + w, y + 150, x - 30 + w + 6 * math.sin(t * 3), y + 90, x - 18, y + 18)
    cx.close_path(); g.paint(g.lgrad(x - 50, 0, x - 10, 0, [(0, AMBER_L), (1, CARAMEL)]))


def burner(g, x, y, s, t, heat=1.0):
    with g.at(x, y, s):
        g.rrect(-220, 0, 440, 40, 20); g.fill('#3A3F48')
    if heat > 0:
        for k in range(4):
            g.flame(x - 150 * s + k * 100 * s, y, .55 * s * S(heat), t + k * .7, a=clamp(heat * 1.5))


def hexagon(g, x, y, r, col, rot=0.0, a=1.0, label_=None):
    pts = [(x + math.cos(rot + i * math.pi / 3) * r, y + math.sin(rot + i * math.pi / 3) * r) for i in range(6)]
    g.poly(pts); g.fill(col, a)
    g.poly(pts); g.stroke('#FFFFFF', max(3, r * .12), a=a)
    if label_:
        g.text(x, y + r * .22, label_, r * .55, '#FFFFFF', a=a)


def sucrose(g, x, y, s, split=0.0, t=0.0, col=SUGAR_C):
    """Sugar molecule: two rings joined by a bridge, which snaps apart as split goes 0..1."""
    with g.at(x, y, s):
        d = 60 * ease(split)
        sh = math.sin(t * 30) * 4 * clamp(split * 4) * (1 - split)
        if split < .3:
            g.ctx.move_to(-60, 0); g.ctx.line_to(60, 0); g.stroke('#FFFFFF', 12, 1 - split * 3)
        hexagon(g, -80 - d + sh, -d * .4, 70, col)
        hexagon(g, 80 + d - sh, d * .4, 62, mix(col, RED, .25), rot=.5)
        if split > .05:
            for k in range(6):
                a = k * math.tau / 6
                g.sparkle(math.cos(a) * 50 * split, math.sin(a) * 50 * split, 16 * (1 - split), '#FFE08A')


def amino(g, x, y, s, col=AMINO, n=4, a=1.0):
    """Amino acids as a short chain of beads."""
    with g.at(x, y, s, alpha=a):
        g.ctx.move_to(-(n - 1) * 30, 0)
        for k in range(n):
            g.ctx.line_to(-(n - 1) * 30 + k * 60, 14 * math.sin(k * 1.7))
        g.stroke('#FFFFFF', 10)
        for k in range(n):
            g.blob(-(n - 1) * 30 + k * 60, 14 * math.sin(k * 1.7), 28, mix(col, '#2E7BC4', (k % 2) * .5))


def flavour_bubble(g, x, y, r, col, a=1.0):
    g.circle(x, y, r); g.fill(col, .85 * a)
    g.circle(x, y, r); g.stroke('#FFFFFF', 4, a)
    g.circle(x - r * .35, y - r * .35, r * .25); g.fill('#FFFFFF', .6 * a)


def aroma(g, x, y, t, p, w=1.0, n=3):
    """Wavy rising aroma lines."""
    if p <= 0:
        return
    for k in range(n):
        ph = (t * .5 + k / n) % 1
        xx = x + (k - (n - 1) / 2) * 70 * w
        cx = g.ctx
        cx.move_to(xx, y - ph * 60)
        for j in range(1, 9):
            cx.line_to(xx + 16 * math.sin(j * .9 + t * 3 + k), y - ph * 60 - j * 22)
        g.stroke('#FFFFFF', 9, p * math.sin(ph * math.pi) * .9)


def thermometer(g, x, y, s, level, col, ticks=True):
    """Bulb centre at (x, y + 50*s); tube top at y - 220*s."""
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


# ------------------------------------------------------------------ the chemist and the foods
def chemist(g, x, y, h, t, arm=0.0, flask=1.0):
    """A dark, faceless early-1900s scientist in a long lab coat holding a flask. (x, y) = feet."""
    s = h / 600
    with g.at(x, y, s):
        g.shadow(0, 0, 120, 18, .25)
        g.rrect(-62, -200, 52, 200, 20); g.fill(SIL)
        g.rrect(10, -200, 52, 200, 20); g.fill(SIL)
        g.ctx.move_to(-120, -150); g.ctx.curve_to(-125, -300, -105, -400, -78, -440)       # lab coat
        g.ctx.line_to(78, -440); g.ctx.curve_to(105, -400, 125, -300, 120, -150); g.ctx.close_path()
        g.paint(g.lgrad(-120, 0, 120, 0, [(0, '#FFFFFF'), (1, '#D9DEE5')]))
        g.ctx.move_to(-120, -150); g.ctx.curve_to(-125, -300, -105, -400, -78, -440)
        g.ctx.line_to(78, -440); g.ctx.curve_to(105, -400, 125, -300, 120, -150); g.ctx.close_path(); g.stroke('#B8C0CA', 4)
        g.poly([(-34, -440), (34, -440), (0, -350)]); g.fill(SIL)
        g.ctx.move_to(0, -350); g.ctx.line_to(0, -160); g.stroke('#B8C0CA', 4)
        for k in range(3):
            g.circle(-14, -320 + k * 55, 6); g.fill('#B8C0CA')
        g.rrect(-24, -480, 48, 50, 12); g.fill(SIL)
        g.blob(0, -535, 62, SIL)
        g.ctx.move_to(-55, -560); g.ctx.curve_to(-30, -600, 30, -600, 55, -560); g.stroke(SIL, 22)   # hair
        ang = -.45 - arm * 1.3 + math.sin(t * 3) * .05
        with g.at(92, -420, 1, rot=ang):
            g.rrect(-24, 0, 48, 200, 24); g.fill('#EEF1F5')
            g.rrect(-24, 0, 48, 200, 24); g.stroke('#B8C0CA', 4)
            g.circle(0, 208, 22); g.fill(SIL)
            if flask > 0:
                with g.at(0, 250, S(flask), rot=-ang):
                    g.ctx.move_to(-14, -70); g.ctx.line_to(-14, -30); g.ctx.line_to(-55, 40); g.ctx.line_to(55, 40)
                    g.ctx.line_to(14, -30); g.ctx.line_to(14, -70); g.ctx.close_path(); g.fill('#E8F6FF', .9)
                    g.ctx.move_to(-38, 12); g.ctx.line_to(-55, 40); g.ctx.line_to(55, 40); g.ctx.line_to(38, 12)
                    g.ctx.close_path(); g.fill(AMBER)
                    g.ctx.move_to(-14, -70); g.ctx.line_to(-14, -30); g.ctx.line_to(-55, 40); g.ctx.line_to(55, 40)
                    g.ctx.line_to(14, -30); g.ctx.line_to(14, -70); g.stroke(INK, 4)
        with g.at(-92, -420, 1, rot=.15):
            g.rrect(-24, 0, 48, 200, 24); g.fill('#EEF1F5')
            g.rrect(-24, 0, 48, 200, 24); g.stroke('#B8C0CA', 4)


def tile(g, x, y, p, w=300, h=250):
    with g.at(x, y, S(out_back(p))):
        g.card(-w / 2, -h / 2, w, h, '#FFFFFF', 32)


def steak(g, x, y, s):
    with g.at(x, y, s):
        g.ctx.move_to(-110, -20); g.ctx.curve_to(-120, -80, 20, -90, 90, -60); g.ctx.curve_to(140, -30, 120, 60, 40, 70)
        g.ctx.curve_to(-60, 80, -110, 40, -110, -20); g.ctx.close_path()
        g.paint(g.rgrad(0, 0, 130, [(0, '#A0522D'), (1, '#5E2A12')]))
        g.ctx.move_to(-110, -20); g.ctx.curve_to(-120, -80, 20, -90, 90, -60); g.ctx.curve_to(140, -30, 120, 60, 40, 70)
        g.ctx.curve_to(-60, 80, -110, 40, -110, -20); g.ctx.close_path(); g.stroke('#F2D7B8', 8)
        for k in range(4):
            g.ctx.move_to(-70 + k * 45, -50); g.ctx.line_to(-30 + k * 45, 50)
        g.stroke('#3A1608', 9, .6)


def coffee_beans(g, x, y, s):
    with g.at(x, y, s):
        for k, (dx, dy, r) in enumerate(((-55, 10, .4), (40, -20, -.5), (20, 45, .9))):
            with g.at(dx, dy, 1, rot=r):
                g.ellipse(0, 0, 46, 32); g.paint(g.rgrad(-10, -10, 50, [(0, '#8B5A33'), (1, '#4A2A14')]))
                g.ctx.move_to(-36, 0); g.ctx.curve_to(-10, -12, 10, 12, 36, 0); g.stroke('#2A160A', 6)


def chocolate(g, x, y, s):
    with g.at(x, y, s, rot=-.15):
        g.rrect(-110, -70, 220, 140, 14); g.fill('#5A2E14')
        for i in range(3):
            for j in range(2):
                g.rrect(-100 + i * 70, -60 + j * 65, 60, 55, 8); g.paint(g.lgrad(0, -60 + j * 65, 0, -5 + j * 65, [(0, '#7A4422'), (1, '#4E2610')]))
        g.ctx.move_to(-110, 70); g.ctx.line_to(-110, 10); g.ctx.line_to(-40, 70); g.ctx.close_path(); g.fill(RED)


def drumstick(g, x, y, s):
    with g.at(x, y, s, rot=-.5):
        g.rrect(40, -12, 90, 24, 12); g.fill('#F6EBD9')
        g.circle(135, -14, 16); g.fill('#F6EBD9'); g.circle(135, 14, 16); g.fill('#F6EBD9')
        g.ellipse(-20, 0, 80, 58); g.paint(g.rgrad(-40, -20, 90, [(0, '#E8A245'), (1, '#A8561C')]))
        R = random.Random(5)
        for k in range(16):
            g.circle(R.uniform(-80, 40), R.uniform(-40, 40), R.uniform(4, 8)); g.fill('#F3C26A', .8)


def pot(g, x, y, s, t, boil=1.0):
    """Stock pot side view, rim centre at (x, y), with boiling water and pale dumplings."""
    with g.at(x, y, s):
        g.shadow(0, 290, 240, 22, .3)
        for k in (-1, 1):
            g.rrect(k * 230 - 30, 30, 60, 26, 13); g.fill('#3A3F48')
        g.rrect(-220, 0, 440, 280, 30); g.paint(g.lgrad(-220, 0, 220, 0, [(0, '#C7CED6'), (.45, '#F4F6F8'), (1, '#8E99A6')]))
        g.ellipse(0, 0, 220, 50); g.fill('#5B6573')
        g.ellipse(0, 6, 206, 42); g.fill('#BFE6FF')
        for k, (dx, dy) in enumerate(((-90, 0), (20, 8), (110, -4))):
            bob = math.sin(t * 4 + k * 2) * 6 * boil
            g.ellipse(dx, dy + bob, 46, 22); g.fill('#FBF4E4')
            g.ellipse(dx, dy + bob, 46, 22); g.stroke('#E2D6BC', 3)
        R = random.Random(8)
        for k in range(10):
            ph = (t * 1.8 + k / 10) % 1
            g.circle(R.uniform(-170, 170), R.uniform(-20, 24), (3 + 9 * math.sin(ph * math.pi)) * boil); g.stroke('#FFFFFF', 3, .8)
        g.ellipse(0, 0, 220, 50); g.stroke('#5B6573', 8)
    if boil > 0:
        g.smoke(x, y - 40 * s, t, s=.9 * s, col='#FFFFFF', a=.55 * boil, n=7)


def frying_pan(g, x, y, s, t, brown=0.0, soda=0.0):
    """Frying pan seen from above at a slant, onion strands browning. Centre (x, y)."""
    with g.at(x, y, s):
        g.shadow(0, 140, 300, 26, .3)
        g.rrect(250, -22, 260, 44, 22); g.fill('#2E3440')                         # handle to the right, kept short
        g.ellipse(0, 0, 300, 150); g.fill('#5B6573')
        g.ellipse(0, 0, 270, 128); g.paint(g.rgrad(-60, -40, 290, [(0, '#E9EDF1'), (1, '#AEB8C2')]))
        R = random.Random(11)
        for k in range(26):
            ox, oy = R.uniform(-200, 200), R.uniform(-80, 80)
            if (ox / 230) ** 2 + (oy / 105) ** 2 > 1:
                continue
            ang = R.uniform(0, math.pi)
            b = clamp(brown * (1.1 - R.uniform(0, .3)))
            col = mix('#F5EBD0', '#9A4E14', b)
            g.ctx.arc(ox, oy, 42, ang, ang + 2.2); g.stroke(mix(col, '#000000', .25), 19)
            g.ctx.arc(ox, oy, 42, ang, ang + 2.2); g.stroke(col, 14)
            g.ctx.arc(ox, oy, 42, ang, ang + 2.2); g.stroke('#FFFFFF', 3, .25)
        if soda > 0:
            for k in range(16):
                g.circle(R.uniform(-150, 150), R.uniform(-60, 60), 5); g.fill('#FFFFFF', soda * .9)
        g.ellipse(0, 0, 300, 150); g.stroke('#3A3F48', 6)


def soda_box(g, x, y, s, rot=0.0):
    with g.at(x, y, s, rot=rot):
        g.shadow(0, 150, 110, 14, .2)
        g.rrect(-100, -150, 200, 300, 14); g.paint(g.lgrad(-100, 0, 100, 0, [(0, '#FF9A3A'), (1, '#E26A10')]))
        g.rrect(-100, -150, 200, 40, 14); g.fill('#FFFFFF', .3)
        g.rrect(-80, -60, 160, 110, 14); g.fill(CREAM)
        g.text(0, -18, 'BAKING', 30, INK)
        g.text(0, 22, 'SODA', 34, RED)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: golden toast vs a pan of caramel, VS badge
    counter_top(g, 1100)
    slice_(g, 245, 905, .92, toast=.75, rot=-.06)
    with g.at(255, 860, 1, rot=.15):                  # a melting butter pat on the toast
        g.rrect(-55, -32, 110, 64, 12); g.fill('#FFE48A')
        g.rrect(-55, -32, 110, 18, 8); g.fill('#FFFFFF', .45)
        g.ctx.move_to(-30, 32); g.ctx.curve_to(-26, 60, -10, 60, -6, 32); g.fill('#FFE48A')
    saucepan(g, 715, 905, .78, I.t, cook=1, drip=.9, loops=True)
    spoon_drizzle(g, 760, 690, I.t)
    with g.at(475, 730, 1, rot=-.12):
        g.circle(0, 0, 78); g.fill(RED)
        g.circle(0, 0, 78); g.stroke('#FFFFFF', 8)
        g.text(0, 20, 'VS', 60, '#FFFFFF')
    mascots.draw(g, 'chef', 475, 1060, 140, I.t, 'wow')


def s1(g, u, I):          # caramel is just sugar and heat
    counter_top(g, 1140)
    burner(g, CX, 1110, 1.0, I.t, heat=I.at('heat', .6))
    saucepan(g, CX, 860, .95, I.t, cook=0, cubes=I.at('sugar', 1.2))
    label(g, 260, 600, 'SUGAR', I.at('sugar', .5), 220, SUGAR_C, INK)
    label(g, 720, 600, 'HEAT', I.at('heat', .5), 200, RED)
    if I.at('heat', .5) > 0:
        g.text(CX, 625, '+', 70, INK, a=I.at('heat', .5))


def s2(g, u, I):          # around 170 C, sugar breaks apart
    counter_top(g, 1140)
    lv = I.at('around', 2.2)
    thermometer(g, 170, 960, 1.35, lv, RED)
    g.counter(180, 600, 20, 170, lv, fmt='{:.0f}°C', size=70, col=RED)
    sucrose(g, 570, 860, 1.35, split=I.at('breaks', .9), t=I.t)
    label(g, 570, 1060, 'SUGAR', 1, 200, SUGAR_C, INK, 34)


def s3(g, u, I):          # the pieces rebuild into brown, buttery-tasting molecules
    counter_top(g, 1140)
    burner(g, CX, 1110, 1.0, I.t, heat=1)
    c = I.at('pieces', 2.0)
    saucepan(g, CX, 900, .95, I.t, cook=c, bubble=1)
    R = random.Random(4)
    rb = I.at('rebuild', 1.0)
    for k in range(6):
        ph = (I.t * .4 + k / 6) % 1
        x = CX + R.uniform(-240, 240)
        y = 820 - ph * 150
        with g.at(x, y, S(rb * .95), rot=I.t + k):
            hexagon(g, -26, 0, 28, mix(SUGAR_C, CARAMEL, rb))
            hexagon(g, 26, 10, 24, mix(SUGAR_C, '#7A3B10', rb), rot=.5)
    p = I.at('buttery', .5)
    if p > 0:
        with g.at(790, 600, S(out_back(p)), rot=.1):
            g.rrect(-60, -30, 120, 60, 10); g.fill('#FFE48A')
            g.rrect(-60, -30, 120, 20, 8); g.fill('#FFFFFF', .4)
    label(g, 560, 600, 'BUTTERY', p, 250, AMBER, '#FFFFFF')


def s4(g, u, I):          # bread also has protein
    counter_top(g, 1120)
    slice_(g, 300, 900, 1.2, toast=0)
    p1, p2 = I.at('bread', .5), I.at('protein', .5)
    label(g, 710, 680, 'SUGARS', p1, 250, SUGAR_C, INK, 40)
    label(g, 710, 900, '+ PROTEIN', p2, 290, AMINO, '#FFFFFF', 40)
    if p1 > 0:
        hexagon(g, 710, 785, 50 * S(out_back(p1)), SUGAR_C)
    if p2 > 0:
        amino(g, 710, 1010, 1.0 * S(out_back(p2)))


def s5(g, u, I):          # heat both, and you get the Maillard reaction
    counter_top(g, 1140)
    pop = I.at('maillard', .6)
    br = I.at('heat', 1.8)
    sy = lerp(950, 760, out_back(pop)) if pop > 0 else 950
    with g.at(0, 0, 1):
        slice_(g, CX - 100, sy, .55, toast=br * .85)
        slice_(g, CX + 100, sy + 10, .55, toast=br * .85)
    toaster(g, CX, 1000, 1.0, I.t, glow=br * (1 - pop))
    with g.at(CX, 610, S(out_back(pop))):
        g.pill(0, 0, 420, 96, RED, 'MAILLARD', '#FFFFFF', 54)
    for k in range(4):
        g.sparkle(CX - 260 + k * 170, 720 + (k % 2) * 50, 18 * pop, '#FFE08A')


def s6(g, u, I):          # sugars react with amino acids, the building blocks of protein
    counter_top(g, 1140)
    j = I.at('react', 1.0)
    sx = lerp(230, 380, ease(j))
    ax = lerp(730, 600, ease(j))
    col = mix(SUGAR_C, CARAMEL, I.at('amino', 1.0))
    hexagon(g, sx, 850, 110, col, label_='SUGAR' if j < .5 else None)
    amino(g, ax, 850, 1.35, a=1)
    if j > .8:
        g.glow(500, 850, 220, '#FFB347', .5 * (j - .8) * 5 * (1 - I.at('building', 1.0) * .6))
    label(g, 230, 1010, 'SUGAR', I.at('sugars', .5), 220, SUGAR_C, INK, 34)
    label(g, 720, 1010, 'AMINO ACIDS', I.at('amino', .5), 300, AMINO, '#FFFFFF', 34)
    p = I.at('building', .5)
    if p > 0:
        with g.at(CX, 640, S(out_back(p))):
            g.card(-260, -50, 520, 100, '#FFFFFF', 30)
            g.text(0, 14, 'protein building blocks', 36, INK)


def s7(g, u, I):          # hundreds of flavour compounds: that toasty smell
    counter_top(g, 1120)
    slice_(g, CX, 980, .8, toast=.8, face='happy')
    aroma(g, CX, 800, I.t, I.at('toasty', .6), n=3)
    hp = I.at('hundreds', 2.0)
    R = random.Random(13)
    cols = ['#FFB347', '#E6392B', '#B35A12', '#4FB06A', '#F2A93B', '#7A3B10']
    for k in range(26):
        q = clamp(hp * 1.8 - k * .05)
        if q <= 0:
            continue
        ang = R.uniform(0, math.tau)
        rad = R.uniform(240, 330)
        x = CX + math.cos(ang) * rad * 1.05
        y = 820 + math.sin(ang) * rad * .7
        if x > 900 or x < 80:
            continue
        flavour_bubble(g, x, y + math.sin(I.t * 2 + k) * 6, 22 * S(out_back(q)), cols[k % 6])
    g.counter(CX, 640, 0, 100, I.at('hundreds', 1.2), fmt='{:.0f}s', size=90, col=RED)


def s8(g, u, I):          # it starts lower, around 140 degrees
    counter_top(g, 1140)
    thermometer(g, 280, 980, 1.3, .85, CARAMEL, ticks=False)
    g.text(280, 640, '170°C', 56, CARAMEL)
    label(g, 280, 1130, 'CARAMEL', 1, 240, CARAMEL, '#FFFFFF', 32)
    lv = lerp(.85, .62, I.at('lower', 1.0))
    thermometer(g, 680, 980, 1.3, lv, '#D98A3A', ticks=False)
    g.text(680, 640, '140°C', 56, '#D98A3A', a=I.at('around', .5))
    label(g, 680, 1130, 'MAILLARD', 1, 260, '#D98A3A', '#FFFFFF', 32)
    if I.at('lower', .6) > 0:
        g.arrow(800, 720, 800, 820, RED, 10, 30, I.at('lower', .6))


def s9(g, u, I):          # Louis Camille Maillard described it in 1912
    counter_top(g, 1140)
    chemist(g, 300, 1140, 580, I.t, arm=I.at('described', .8))
    label(g, 680, 650, '1912', I.at('nineteen', .5), 200, '#E0A400', INK, 44)
    p = I.at('french', .5)
    if p > 0:
        with g.at(680, 800, S(out_back(p))):
            g.card(-170, -50, 340, 100, '#FFFFFF', 26)
            g.text(0, 14, 'L.-C. MAILLARD', 32, INK)
    if I.at('described', .6) > 0:                 # a little notebook with a browning curve
        with g.at(680, 990, S(out_back(I.at('described', .6))), rot=.06):
            g.rrect(-140, -100, 280, 200, 14); g.fill(CREAM)
            g.rrect(-140, -100, 280, 200, 14); g.stroke(INK, 5)
            for k in range(4):
                g.ctx.move_to(-110, -60 + k * 40); g.ctx.line_to(110, -60 + k * 40)
            g.stroke('#C9B8A0', 3)
            g.ctx.move_to(-110, 70); g.ctx.curve_to(-20, 60, 20, -20, 110, -70); g.stroke(CARAMEL, 8)


def s10(g, u, I):         # steak, coffee beans, chocolate and fried chicken
    items = (('steak', 300, 720, steak, .95, 'STEAK'), ('coffee', 680, 720, coffee_beans, 1.1, 'COFFEE'),
             ('chocolate', 300, 1010, chocolate, .9, 'CHOCOLATE'), ('fried', 680, 1010, drumstick, .95, 'CHICKEN'))
    for k, (w, x, y, fn, sc, name) in enumerate(items):
        p = I.at(w, .5)
        if p <= 0:
            continue
        tile(g, x, y, p, 330, 260)
        with g.at(x, y - 20, S(out_back(p))):
            fn(g, 0, 0, sc)
            g.text(0, 110, name, 30, INK)


def s11(g, u, I):         # why doesn't boiled food go brown?
    counter_top(g, 1160)
    burner(g, CX, 1130, 1.1, I.t, heat=1)
    pot(g, CX, 820, 1.05, I.t, boil=1)
    g.qmark(800, 700, 140 * S(out_back(I.at('brown', .5))), RED)
    label(g, 220, 640, 'PALE', I.at('boiled', .5), 180, '#8E99A6', '#FFFFFF')


def s12(g, u, I):         # water keeps it near 100 degrees. too cool!
    counter_top(g, 1160)
    pot(g, 330, 880, .72, I.t, boil=1)
    lv = .5
    thermometer(g, 720, 1000, 1.4, lv * I.at('water', 1.0), '#5CC8FF')
    g.text(720, 640, '100°C', 54, '#2E8BC4', a=I.at('near', .5))
    # the target the browning needs, dashed above
    q = I.at('cool', .5)
    yt = 1000 - 1.4 * (40 + 170 * .62) + 1.4 * 30
    if q > 0:
        g.ctx.move_to(540, yt); g.ctx.line_to(860, yt); g.stroke(RED, 6, q, dash=[16, 12])
        g.text(540, yt - 18, '140°C', 40, RED, a=q, align='l')
    label(g, 330, 620, 'TOO COOL!', q, 300, '#2E8BC4')


def s13(g, u, I):         # plot twist: caramelized onions are mostly Maillard too
    counter_top(g, 1140)
    burner(g, 420, 1110, 1.0, I.t, heat=1)
    frying_pan(g, 420, 930, .95, I.t, brown=lerp(.35, .95, I.at('caramelized', 2.0)))
    aroma(g, 420, 840, I.t, .8, n=3)
    stamp(g, CX, 640, 'MAILLARD TOO!', I.at('maillard', .5), rot=-.1, w=520, size=56)
    g.qmark(800, 700, 120 * S(out_back(I.at('twist', .5))) * (1 - I.at('maillard', .3)), RED)


def s14(g, u, I):         # a pinch of baking soda browns them even faster
    counter_top(g, 1140)
    burner(g, 400, 1110, 1.0, I.t, heat=1)
    sp = I.at('pinch', .8)
    frying_pan(g, 400, 940, .9, I.t, brown=lerp(.55, 1.0, I.at('browns', 1.2)), soda=sp * (1 - I.at('browns', 1.0)))
    soda_box(g, 730, lerp(900, 700, ease(sp)), .85, rot=-.9 * ease(sp))
    if sp > 0:                                        # the falling pinch
        R = random.Random(2)
        for k in range(14):
            ph = (I.t * 1.3 + k / 14) % 1
            g.circle(620 - ph * 140 + R.uniform(-20, 20), 760 + ph * 160, 5); g.fill('#FFFFFF', sp * (1 - ph))
    f = I.at('faster', .5)
    label(g, 330, 640, 'FASTER', f, 240, RED)
    if f > 0:
        for k in range(3):
            g.ctx.move_to(200 - k * 30, 690 + k * 22); g.ctx.line_to(250 - k * 30, 690 + k * 22)
        g.stroke(RED, 7, f)


def s15(g, u, I):         # crispy toast or sticky caramel: which brown wins?
    counter_top(g, 1110)
    slice_(g, 250, 900, .85, toast=.75)
    saucepan(g, 715, 880, .72, I.t, cook=1, drip=.8, loops=True)
    mascots.draw(g, 'chef', CX, 660, 160, I.t, 'think')
    g.text(470, 930, 'or', 64, INK)
    label(g, 250, 1160, 'TOAST', I.at('toast', .5), 200, '#D98A3A', '#FFFFFF', 34)
    label(g, 720, 1160, 'CARAMEL', I.at('caramel', .5), 250, CARAMEL, '#FFFFFF', 34)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15])}
