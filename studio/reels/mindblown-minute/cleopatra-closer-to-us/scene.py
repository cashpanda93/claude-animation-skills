"""Mindblown Minute #19: Cleopatra lived closer to the Moon landing than to the Great Pyramid.
Visual zone y 580-1160 (panel x 90-890), centre x 490."""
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
SAND = '#F2C46B'
SAND2 = '#D99A3E'
STONE = '#E9C27A'
STONE2 = '#B9863A'
MOONG = '#C9CED9'
GOLD = '#F2C230'
CLEO = '#FFB938'
TAU = math.pi * 2

# timeline years (BC negative); there is no year zero
T_PYR, T_CLEO, T_MOON = -2560, -30, 1969


def sat(g, x=0, y=0, s=1.0, **kw):
    """g.at with the scale kept off zero (a zero scale makes cairo's matrix singular)."""
    return g.at(x, y, s if abs(s) > .002 else .002, **kw)


def label(g, x, y, text, p, w=320, col=Y, tcol=NAVY, size=36):
    if p <= 0:
        return
    with sat(g, x, y, out_back(p)):
        g.pill(0, 0, w, 72, col, text, tcol, size)


def tag(g, x, y, text, col, p=1.0, w=150, size=30, tcol=NAVY):
    if p <= 0:
        return
    with sat(g, x, y, out_back(p)):
        g.pill(0, 0, w, 58, col, text, tcol, size)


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


# ------------------------------------------------------------------ props
def desert_sky(g, top=582, bot=1158, x0=92, x1=888):
    g.rrect(x0, top, x1 - x0, bot - top, 0)
    g.paint(g.vgrad(top, bot, [(0, '#3B8CF0'), (.65, '#9ED3FF'), (1, '#FFE3A8')]))


def dunes(g, y, x0=92, x1=888, a=1.0):
    g.ctx.move_to(x0, y + 20)
    g.ctx.curve_to(x0 + 200, y - 30, x0 + 380, y + 30, x0 + 560, y - 10)
    g.ctx.curve_to(x0 + 680, y - 30, x1 - 60, y + 10, x1, y - 6)
    g.ctx.line_to(x1, 1160); g.ctx.line_to(x0, 1160); g.ctx.close_path()
    g.paint(g.vgrad(y - 30, 1160, [(0, SAND), (1, SAND2)]))


def pyramid(g, x, y, w, h, t=0.0, cracks=0.0, a=1.0):
    """The Great Pyramid; (x, y) = base centre, two lit faces, block courses."""
    hw = w / 2
    apex = (x + w * .06, y - h)
    g.shadow(x + w * .1, y + 4, hw * 1.1, 14, .25 * a)
    # left lit face, right shaded face
    g.poly([(x - hw, y), apex, (x + w * .18, y)])
    g.paint(g.lgrad(x - hw, 0, x + w * .18, 0, [(0, '#FFE2A0'), (1, STONE)]))
    g.poly([(x + w * .18, y), apex, (x + hw, y)])
    g.paint(g.lgrad(x + w * .18, 0, x + hw, 0, [(0, STONE2), (1, shade(STONE2, -.2))]))
    # courses
    for k in range(1, 9):
        q = k / 9
        yy = y - h * q
        lx = lerp(x - hw, apex[0], q)
        rx = lerp(x + hw, apex[0], q)
        mx = lerp(x + w * .18, apex[0], q)
        g.ctx.move_to(lx, yy); g.ctx.line_to(mx, yy); g.stroke('#C99A4A', 2.5, .55 * a)
        g.ctx.move_to(mx, yy); g.ctx.line_to(rx, yy); g.stroke('#7E5A22', 2.5, .55 * a)
    g.ctx.move_to(x + w * .18, y); g.ctx.line_to(*apex); g.stroke('#FFF1C9', 3, .6 * a)
    if cracks > 0:
        R = random.Random(4)
        for k in range(5):
            q0 = R.uniform(.15, .7)
            cx_ = lerp(x - hw * .7, x + hw * .5, R.random())
            cy_ = y - h * q0 * .8
            g.ctx.move_to(cx_, cy_)
            for j in range(3):
                cx_ += R.uniform(-14, 14); cy_ += R.uniform(10, 24)
                g.ctx.line_to(cx_, cy_)
            g.stroke('#6B4A1A', 3, cracks * .8)
        # missing chunks near the base
        for k in range(4):
            bx = lerp(x - hw * .8, x + hw * .6, k / 3)
            g.circle(bx, y - 6, 10 + 4 * (k % 2)); g.fill(SAND2, cracks)


def sun(g, x, y, r, t):
    g.glow(x, y, r * 3, '#FFE27A', .55)
    for k in range(12):
        aa = k * TAU / 12 + t * .3
        g.ctx.move_to(x + math.cos(aa) * r * 1.2, y + math.sin(aa) * r * 1.2)
        g.ctx.line_to(x + math.cos(aa) * r * 1.6, y + math.sin(aa) * r * 1.6)
    g.stroke('#FFE27A', 6, .8)
    g.circle(x, y, r); g.paint(g.rgrad(x - r * .3, y - r * .3, r * 1.4, [(0, '#FFF6C8'), (1, '#FFC93C')]))


def stars(g, x0, y0, x1, y1, n, t, seed=3, a=1.0):
    R = random.Random(seed)
    for k in range(n):
        sx, sy = R.uniform(x0, x1), R.uniform(y0, y1)
        tw = .5 + .5 * math.sin(t * 3 + k * 1.7)
        g.sparkle(sx, sy, R.uniform(4, 8), '#FFFFFF', a * (.35 + .5 * tw))


def earth(g, x, y, r):
    g.glow(x, y, r * 2, BLUE, .3)
    g.circle(x, y, r); g.paint(g.rgrad(x - r * .3, y - r * .3, r * 1.3, [(0, '#7FD6FF'), (1, '#1E5FC8')]))
    g.ctx.save(); g.circle(x, y, r); g.ctx.clip()
    g.ellipse(x - r * .3, y - r * .1, r * .35, r * .5); g.fill('#5CC86A')
    g.ellipse(x + r * .35, y + r * .35, r * .3, r * .25); g.fill('#5CC86A')
    g.ellipse(x + r * .1, y - r * .6, r * .5, r * .14); g.fill('#FFFFFF', .7)
    g.ctx.restore()


def moon_ground(g, y, x0=92, x1=888, seed=2):
    g.ctx.move_to(x0, y + 10)
    g.ctx.curve_to(x0 + 220, y - 20, x0 + 470, y + 25, x1, y - 8)
    g.ctx.line_to(x1, 1160); g.ctx.line_to(x0, 1160); g.ctx.close_path()
    g.paint(g.vgrad(y - 20, 1160, [(0, '#D9DDE6'), (1, '#8A90A2')]))
    R = random.Random(seed)
    for k in range(7):
        cx_ = R.uniform(x0 + 30, x1 - 30)
        cy_ = R.uniform(y + 40, 1140)
        rr = R.uniform(14, 34)
        g.ellipse(cx_, cy_, rr, rr * .35); g.fill('#7C8296', .7)
        g.ellipse(cx_, cy_ - 3, rr * .8, rr * .25); g.fill('#A4AABA', .8)


def lander(g, x, y, s, t=0.0):
    """Apollo-style lunar module; (x, y) = footpads level."""
    with sat(g, x, y, s):
        g.shadow(0, 4, 140, 14, .35)
        # legs
        for side in (-1, 1):
            g.ctx.move_to(side * 60, -100); g.ctx.line_to(side * 120, -6); g.stroke('#C9CED9', 9)
            g.ctx.move_to(side * 40, -70); g.ctx.line_to(side * 120, -6); g.stroke('#9AA1B4', 6)
            g.ellipse(side * 120, -4, 26, 8); g.fill('#E1E4EC')
        # descent stage (gold foil)
        g.poly([(-90, -150), (90, -150), (110, -110), (90, -70), (-90, -70), (-110, -110)])
        g.paint(g.lgrad(-110, 0, 110, 0, [(0, '#FFE58A'), (.5, GOLD), (1, '#B88A10')]))
        for k in range(4):
            g.ctx.move_to(-80 + k * 50, -145); g.ctx.line_to(-70 + k * 50, -75); g.stroke('#FFF3B0', 2, .5)
        g.rrect(-30, -80, 60, 14, 4); g.fill('#5B6A92')
        # ascent stage
        g.poly([(-70, -150), (-80, -210), (-40, -250), (40, -250), (80, -210), (70, -150)])
        g.paint(g.lgrad(-80, 0, 80, 0, [(0, '#F1F3F8'), (1, '#A9B0C2')]))
        g.poly([(-30, -222), (0, -238), (24, -222), (6, -200)]); g.fill('#26305A')
        g.rrect(-2, -290, 4, 40, 2); g.fill('#C9CED9')
        g.circle(0, -292, 12); g.fill('#E1E4EC')


def flag(g, x, y, s, t=0.0):
    """A simple striped flag on a pole; (x, y) = pole base."""
    with sat(g, x, y, s):
        g.rrect(-4, -230, 8, 230, 4); g.fill('#E1E4EC')
        g.rrect(0, -226, 130, 6, 3); g.fill('#E1E4EC')
        g.ctx.save(); g.rrect(4, -220, 124, 80, 4); g.ctx.clip()
        for k in range(7):
            g.rrect(4, -220 + k * 80 / 7, 124, 80 / 7 + .5, 0); g.fill(RED if k % 2 == 0 else '#FFFFFF')
        g.rrect(4, -220, 54, 44, 0); g.fill('#2E4A9A')
        for k in range(6):
            g.circle(14 + (k % 3) * 16, -208 + (k // 3) * 18, 3); g.fill('#FFFFFF')
        g.ctx.restore()


def footprint(g, x, y, s, a=1.0):
    with sat(g, x, y, s, alpha=a):
        g.rrect(-16, -40, 32, 80, 16); g.fill('#7C8296', .8)
        for k in range(5):
            g.rrect(-14, -34 + k * 15, 28, 5, 2); g.fill('#A4AABA')


def cleo(g, x, y, h, col=CLEO, a=1.0, face=1, glow=0.0):
    """Cleopatra as a faceless profile silhouette with a royal headdress; (x, y) = bottom of the shoulders.
    face = 1 looks right, -1 looks left."""
    s = h / 400
    with sat(g, x, y, s, alpha=a, sx=s * face, sy=s):
        if glow > 0:
            g.glow(0, -200, 260, col, .35 * glow)
        dk = shade(col, -.25)
        # shoulders
        g.ctx.move_to(-150, 0); g.ctx.curve_to(-150, -90, -80, -120, -10, -125)
        g.ctx.curve_to(60, -125, 130, -95, 140, 0); g.ctx.close_path()
        g.paint(g.lgrad(-150, 0, 140, 0, [(0, dk), (1, col)]))
        # broad collar
        for k in range(3):
            g.ctx.new_sub_path(); g.ctx.arc(-5, -125, 62 + k * 18, math.pi * .15, math.pi * .85)
            g.stroke(Y if k != 1 else BLUE, 10, .95)
        # neck
        g.rrect(-28, -200, 62, 90, 20); g.fill(col)
        # head: back of skull, forehead, nose, lips, chin (no features drawn)
        g.ctx.move_to(-70, -230)
        g.ctx.curve_to(-80, -320, -10, -360, 40, -340)
        g.ctx.curve_to(70, -330, 78, -300, 80, -282)
        g.ctx.line_to(98, -252)
        g.ctx.line_to(82, -246)
        g.ctx.curve_to(86, -236, 80, -226, 84, -220)
        g.ctx.curve_to(80, -206, 70, -196, 50, -192)
        g.ctx.curve_to(30, -190, 10, -186, 0, -178)
        g.ctx.line_to(-60, -190); g.ctx.close_path()
        g.fill(col)
        # headdress: vulture-style cap that falls behind the neck
        g.ctx.move_to(-82, -230)
        g.ctx.curve_to(-96, -330, -20, -372, 40, -352)
        g.ctx.curve_to(66, -344, 76, -318, 74, -298)
        g.ctx.line_to(20, -300)
        g.ctx.curve_to(-10, -290, -20, -250, -24, -150)
        g.ctx.line_to(-86, -140); g.ctx.close_path()
        g.paint(g.lgrad(-96, 0, 76, 0, [(0, '#1E3A8A'), (1, '#3F6AD8')]))
        for k in range(5):
            yy = -330 + k * 40
            g.ctx.move_to(-84 + k * 1.5, yy); g.ctx.line_to(-26 if k > 1 else 40 - k * 30, yy - 6); g.stroke(Y, 5, .9)
        # diadem band and cobra (uraeus) at the brow
        g.ctx.move_to(-70, -300); g.ctx.curve_to(-20, -318, 40, -318, 74, -300); g.stroke(Y, 9)
        g.ctx.move_to(70, -300); g.ctx.curve_to(92, -312, 92, -340, 80, -350); g.stroke(Y, 10)
        g.circle(80, -352, 10); g.fill(Y)
        # earring
        g.circle(-6, -206, 9); g.fill(Y)


def pin(g, x, y, col, top, txt, sub, p, w=170, below=False):
    """A timeline pin: stem from (x, y) up to a pill showing txt, with sub under the strip."""
    if p <= 0:
        return
    with sat(g, x, y, out_back(p)):
        g.rrect(-3, -top, 6, top, 3); g.fill('#FFFFFF')
        g.circle(0, 0, 13); g.fill(col)
        g.circle(0, 0, 13); g.stroke('#FFFFFF', 4)
        g.pill(0, -top, w, 52, col, txt, NAVY, 26)
        if sub:
            g.text(0, 50, sub, 24, col)


def xof(yr, x0=140, x1=840):
    return lerp(x0, x1, (yr - T_PYR) / (T_MOON - T_PYR))


def timeline(g, y, p, t, pins=(1, 1, 1), x0=140, x1=840, tops=(80, 80, 80), small=False):
    """To-scale strip from 2560 BC to 1969 with three pins."""
    if p <= 0:
        return
    q = ease(clamp(p * 1.5))
    g.rrect(x0 - 10, y - 9, (x1 - x0 + 20) * q, 18, 9); g.fill('#FFFFFF', .3)
    xs = [xof(v, x0, x1) for v in (T_PYR, T_CLEO, T_MOON)]
    cols = (SAND, CLEO, MOONG)
    txt = ('~2560 BC', '30 BC', '1969')
    sub = ('PYRAMID', 'CLEOPATRA', 'MOON')
    for k in range(3):
        pin(g, xs[k], y, cols[k], tops[k], txt[k], None if small else sub[k], pins[k], 150 if k else 170)
    return xs


def bracket(g, xa, xb, y, col, txt, p, up=True, size=34, w=None):
    """A horizontal bracket from xa to xb with a label pill."""
    if p <= 0:
        return
    xe = lerp(xa, xb, ease(clamp(p * 1.4)))
    d = -1 if up else 1
    g.ctx.move_to(xa, y - d * 16); g.ctx.line_to(xa, y); g.ctx.line_to(xe, y)
    if p > .7:
        g.ctx.line_to(xe, y - d * 16)
    g.stroke(col, 6)
    q = clamp((p - .5) * 2)
    if q > 0:
        with sat(g, (xa + xb) / 2, y + d * 42, out_back(q)):
            g.pill(0, 0, w or max(180, g.tw(txt, size) + 50), 62, col, txt, NAVY, size)


def chalk_eq(g, x, y, parts, p, size=78, col='#FFFFFF', hi=Y):
    """Write an equation part by part (list of (text, colour)), centred at x; p 0..1 reveals."""
    n = len(parts)
    ws = [g.tw(t_, size) + 18 for t_, _ in parts]
    tot = sum(ws)
    xx = x - tot / 2
    for k, ((t_, c), w) in enumerate(zip(parts, ws)):
        q = clamp(p * n - k)
        if q > 0:
            with sat(g, xx + w / 2, y, out_back(q)):
                g.text(0, 0, t_, size, c or col)
        xx += w


def coin(g, x, y, r, t, p=1.0):
    """A gold coin with Cleopatra's faceless profile."""
    if p <= 0:
        return
    with sat(g, x, y, out_back(p)):
        g.shadow(0, r + 16, r * .9, 14, .3)
        g.glow(0, 0, r * 1.5, Y, .3)
        g.circle(0, 0, r); g.paint(g.rgrad(-r * .3, -r * .3, r * 1.4, [(0, '#FFF3A0'), (.6, '#F2C230'), (1, '#B88A10')]))
        g.circle(0, 0, r * .86); g.stroke('#FFF1B0', 5)
        for k in range(30):
            aa = k * TAU / 30
            g.circle(math.cos(aa) * r * .93, math.sin(aa) * r * .93, 3); g.fill('#FFF1B0')
    with sat(g, x, y, out_back(p)):
        g.ctx.save(); g.circle(0, 0, r * .84); g.ctx.clip()
        cleo(g, -r * .05, r * .78, r * 1.5, '#B88A10', 1)
        g.ctx.restore()


def scroll(g, x, y, s, p, t):
    """An unrolling papyrus scroll with Greek-style text lines and a pyramid sketch."""
    if p <= 0:
        return
    with sat(g, x, y, s):
        w = 520 * ease(clamp(p * 1.3))
        g.shadow(0, 200, 280, 16, .3)
        g.rrect(-w / 2, -170, w, 340, 10); g.paint(g.vgrad(-170, 170, [(0, '#FBE9C0'), (1, '#E7C98A')]))
        g.ctx.save(); g.rrect(-w / 2, -170, w, 340, 10); g.ctx.clip()
        R = random.Random(7)
        for k in range(7):
            yy = -130 + k * 40
            xx = -230
            while xx < 20:
                ln = R.uniform(18, 46)
                g.ctx.move_to(xx, yy); g.ctx.line_to(xx + ln, yy)
                xx += ln + 12
            g.stroke('#7A5A2A', 5, .65 * clamp(p * 2 - .4 - k * .08))
        q = clamp(p * 2 - .8)
        if q > 0:
            g.poly([(60, 110), (160, -90), (250, 110)]); g.stroke('#7A5A2A', 6, q)
            g.ctx.move_to(160, -90); g.ctx.line_to(180, 110); g.stroke('#7A5A2A', 4, q * .7)
        g.ctx.restore()
        for side in (-1, 1):
            g.rrect(side * w / 2 - 22, -190, 44, 380, 22)
            g.paint(g.lgrad(side * w / 2 - 22, 0, side * w / 2 + 22, 0, [(0, '#C9A060'), (.5, '#F6DDA2'), (1, '#A8803F')]))


def quill(g, x, y, s, t):
    with sat(g, x, y, s, rot=.5 + .06 * math.sin(t * 5)):
        g.ctx.move_to(0, 0); g.ctx.curve_to(-30, -80, -10, -200, 30, -260)
        g.ctx.curve_to(40, -180, 30, -80, 0, 0); g.fill('#FFFFFF')
        g.ctx.move_to(0, 0); g.ctx.line_to(20, -240); g.stroke('#C9D2E6', 3)


def greek(g, x, y, h, col='#2A3C7A', a=1.0):
    """A faceless figure in a draped robe (Herodotus); (x, y) = feet."""
    s = h / 600
    with sat(g, x, y, s, alpha=a):
        g.shadow(0, 0, 110, 16, .25)
        g.poly([(-110, 0), (-80, -430), (80, -430), (115, 0)]); g.paint(g.lgrad(-110, 0, 115, 0, [(0, '#F4F1E8'), (1, '#C9C2B0')]))
        g.ctx.move_to(-80, -420); g.ctx.line_to(70, -150); g.stroke('#A8A090', 12, .8)
        for k in range(4):
            g.ctx.move_to(-60 + k * 40, -100); g.ctx.line_to(-50 + k * 40, -5); g.stroke('#B8B0A0', 4, .7)
        g.rrect(-22, -500, 44, 80, 12); g.fill(col)
        g.circle(0, -560, 72); g.fill(col)
        # laurel
        for k in range(6):
            aa = math.pi * (1.05 + k * .16)
            g.ellipse(math.cos(aa) * 70, -560 + math.sin(aa) * 70, 14, 8); g.fill(GREEN)


def calc(g, x, y, s, t, disp='?'):
    with sat(g, x, y, s):
        g.shadow(0, 230, 160, 16, .3)
        g.rrect(-150, -220, 300, 440, 40); g.paint(g.vgrad(-220, 220, [(0, '#3F5CC8'), (1, '#24399A')]))
        g.rrect(-150, -220, 300, 440, 40); g.stroke('#8FA6FF', 5)
        g.rrect(-115, -185, 230, 100, 18); g.fill('#D8F7E0')
        g.text(95, -112, disp, 64, NAVY, align='r')
        for r in range(4):
            for c in range(3):
                bx, by = -80 + c * 80, -30 + r * 62
                g.rrect(bx - 30, by - 24, 60, 48, 14); g.fill('#FFFFFF' if (r + c) % 4 else Y)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: pyramid desert left, Moon right, Cleopatra between, to-scale timeline
    card(g, '#0E2A66')
    clip_in(g)
    # left: desert
    g.ctx.save(); g.rrect(92, 582, 400, 576, 0); g.ctx.clip()
    desert_sky(g)
    sun(g, 300, 665, 30, I.t)
    dunes(g, 1000)
    pyramid(g, 300, 1010, 330, 230, I.t)
    g.ctx.restore()
    # right: Moon
    g.ctx.save(); g.rrect(492, 582, 396, 576, 0); g.ctx.clip()
    g.rrect(492, 582, 396, 576, 0); g.paint(g.vgrad(582, 1158, [(0, '#050C26'), (1, '#1B2D66')]))
    stars(g, 500, 600, 880, 960, 22, I.t)
    earth(g, 820, 790, 34)
    moon_ground(g, 1000, 492)
    lander(g, 700, 1035, .62, I.t)
    flag(g, 800, 1030, .55)
    g.ctx.restore()
    # seam glow
    g.rrect(488, 582, 8, 576, 0); g.fill(Y, .35)
    # timeline band
    g.rrect(92, 1050, 796, 108, 0); g.fill('#06163F', .82)
    g.ctx.restore()
    xs = timeline(g, 1110, 1, I.t, (1, 1, 1), x0=200, x1=780, tops=(0, 0, 0), small=True)
    # Cleopatra hero, standing on the seam, looking towards the Moon
    cleo(g, 520, 1040, 330, CLEO, 1, 1, glow=.8)
    with sat(g, 640, 652, 1, rot=.04):
        g.pill(0, 0, 420, 80, Y, 'CLOSER TO THE MOON!', NAVY, 34, glow=Y)
    mascots.draw(g, 'spark', 180, 690, 100, I.t, 'wow')


def s0b(g, u, I):         # than to the Great Pyramid: to-scale strip, long gap back, short gap forward
    card(g)
    y = 1020
    xs = timeline(g, y, 1, I.t, (clamp(I.u * 3), clamp(I.u * 3 - .3), clamp(I.u * 3 - .6)), x0=210, x1=770, tops=(0, 0, 0), small=True)
    ip = clamp(I.u * 2.5)
    if ip > 0:
        with sat(g, xs[0], y - 40, out_back(ip)):
            pyramid(g, 0, 0, 190, 140, I.t)
        cleo(g, xs[1], y - 40, 170, CLEO, ip, 1, glow=.6)
        with sat(g, xs[2], y - 40, .42 * out_back(ip)):
            lander(g, 0, 0, 1, I.t)
    pp = max(I.at('Pyramid', .5), clamp((I.u - 1.2) * 2.5))
    # long arrow back to the pyramid, short arrow forward to the Moon
    if pp > 0:
        g.arrow(xs[1] - 20, 690, lerp(xs[1] - 20, xs[0] + 20, ease(pp)), 690, SAND, 10, 30)
        g.arrow(xs[1] + 20, 690, lerp(xs[1] + 20, xs[2] - 20, ease(pp)), 690, MOONG, 10, 30)
    tag(g, (xs[0] + xs[1]) / 2, 760, 'WAY BACK', SAND, pp, 200, 28)
    tag(g, (xs[1] + xs[2]) / 2, 760, 'CLOSER', MOONG, pp, 170, 28)
    with sat(g, CX, 1110, out_back(pp), rot=-.03):
        g.pill(0, 0, 360, 76, Y, 'DRAWN TO SCALE', NAVY, 32, glow=Y)


def s1(g, u, I):          # sounds wrong? let's do the math
    card(g)
    mascots.draw(g, 'spark', 270, 900, 150, I.t, 'think')
    mp = I.at('math', .5)
    calc(g, 650, 880, .95 * out_back(clamp(I.u * 3)), I.t, '?' if mp <= 0 else '= ?')
    for k, (bx, by) in enumerate(((180, 680), (330, 650), (420, 720))):
        q = clamp(I.u * 3 - .3 - k * .3)
        if q > 0:
            g.qmark(bx, by + 8 * math.sin(I.t * 3 + k), 60, Y if k != 1 else '#FFFFFF', q)
    for k, sym in enumerate(('+', '−', '=')):
        q = clamp((mp - .2) * 3 - k * .4)
        if q > 0:
            with sat(g, 500 + k * 70, 1100, out_back(q)):
                g.circle(0, 0, 30); g.fill('#FFFFFF')
                g.text(0, 15, sym, 44, NAVY)


def s2(g, u, I):          # the Great Pyramid, around 2560 BC
    card(g)
    clip_in(g)
    desert_sky(g)
    sun(g, 760, 690, 44, I.t)
    dunes(g, 1060)
    gp = ease(clamp(I.u / 1.2))
    pyramid(g, 770, 1085, 170, 120, I.t, a=.9)
    pyramid(g, 470, 1080, 560 * lerp(.85, 1, gp), 380 * gp, I.t)
    g.ctx.restore()
    dp = clamp((I.u - .9) * 2.5)
    with sat(g, 270, 690, out_back(dp), rot=-.04):
        g.pill(0, 0, 300, 86, Y, '~2560 BC', NAVY, 46, glow=Y)
    tag(g, 270, 770, 'AROUND', '#FFFFFF', dp, 150, 26)


def s3(g, u, I):          # a giant tomb for Khufu: cutaway with burial chamber and cartouche
    card(g)
    clip_in(g)
    g.rrect(92, 582, 796, 576, 0); g.paint(g.vgrad(582, 1158, [(0, '#2E6CC8'), (1, '#9ED3FF')]))
    dunes(g, 1100)
    x, y, w, h = 400, 1110, 560, 420
    pyramid(g, x, y, w, h, I.t)
    cp = ease(clamp(I.u / 1.2))
    # cutaway window
    if cp > 0:
        g.ctx.save()
        g.poly([(x - 150, y - 30), (x + 10, y - 360), (x + 140, y - 30)]); g.ctx.clip()
        g.rrect(x - 200, y - 380, 400, 380, 0); g.fill('#4A3412', .9 * cp)
        # passages
        g.ctx.move_to(x - 110, y - 40); g.ctx.line_to(x - 10, y - 150); g.ctx.line_to(x + 30, y - 210)
        g.stroke('#E9C27A', 14, cp)
        # chamber with sarcophagus
        g.rrect(x - 10, y - 250, 110, 56, 6); g.fill('#E9C27A', cp)
        g.rrect(x + 20, y - 232, 54, 30, 4); g.fill('#7E5A22', cp)
        g.ctx.restore()
        g.poly([(x - 150, y - 30), (x + 10, y - 360), (x + 140, y - 30)]); g.stroke('#FFF1C9', 4, .6 * cp)
    tag(g, x + 45, y - 300, 'BURIAL CHAMBER', '#FFFFFF', clamp((I.u - .6) * 3), 260, 24)
    g.ctx.restore()
    # cartouche
    kp = max(I.at('Khufu', .5), clamp((I.u - 1.8) * 3))
    if kp > 0:
        with sat(g, 760, 830, out_back(kp), rot=.05):
            g.ellipse(0, 0, 70, 170); g.fill('#FBE9C0')
            g.ellipse(0, 0, 70, 170); g.stroke('#B88A10', 8)
            g.rrect(-60, 168, 120, 14, 6); g.fill('#B88A10')
            # simple glyph shapes
            g.circle(0, -105, 24); g.stroke('#2E4A9A', 7)
            g.ctx.move_to(-10, -112); g.ctx.line_to(10, -98); g.stroke('#2E4A9A', 5)
            g.ellipse(0, -30, 30, 16); g.fill('#C8553D')
            g.ctx.move_to(-28, 30); g.ctx.curve_to(-10, 10, 10, 50, 28, 30); g.stroke('#2E4A9A', 7)
            g.circle(0, 100, 22); g.stroke('#2E4A9A', 7)
            g.ctx.move_to(-10, 100); g.ctx.line_to(10, 100); g.stroke('#2E4A9A', 5)
        tag(g, 760, 1050, 'KHUFU', Y, kp, 170, 30)


def s4(g, u, I):          # Cleopatra died in 30 BC
    card(g)
    g.glow(330, 880, 260, CLEO, .25)
    coin(g, 330, 880, 210, I.t, clamp(I.u * 2.5))
    dp = max(I.at('died', .5), clamp((I.u - .9) * 3))
    with sat(g, 690, 790, out_back(dp), rot=.04):
        g.pill(0, 0, 250, 90, CLEO, '30 BC', NAVY, 52, glow=CLEO)
    tag(g, 690, 900, 'CLEOPATRA VII', '#FFFFFF', clamp(I.u * 3 - .3), 270, 26)
    tag(g, 690, 980, 'QUEEN OF EGYPT', BLUE, clamp(I.u * 3 - .8), 270, 26)


def s5(g, u, I):          # 2560 - 30 = 2,530 years
    card(g)
    xs = timeline(g, 1080, 1, I.t, (1, 1, .0), x0=200, x1=780, tops=(60, 60, 60))
    ep = clamp(I.u / 1.6)
    chalk_eq(g, CX, 690, [('2560', SAND), ('−', None), ('30', CLEO), ('=', None)], ep, 80)
    rp = max(I.at('five', .5), clamp((I.u - 1.8) * 2.5))
    with sat(g, CX, 790, out_back(rp)):
        g.text(0, 30, '2,530', 110, Y)
    g.text(CX, 852, 'YEARS', 32, '#FFFFFF', a=rp)
    bracket(g, xs[0], xs[1], 968, Y, '2,530 YRS', clamp(rp * 1.2), up=True, size=26)


def s6(g, u, I):          # Apollo 11, 1969
    card(g)
    clip_in(g)
    g.rrect(92, 582, 796, 576, 0); g.paint(g.vgrad(582, 1158, [(0, '#050C26'), (1, '#1B2D66')]))
    stars(g, 100, 600, 880, 980, 34, I.t, 5)
    earth(g, 760, 720, 70)
    moon_ground(g, 1010)
    lp = ease(clamp(I.u / 1.4))
    ly = lerp(820, 1070, lp)
    if lp < 1:
        for k in range(3):
            g.glow(420, ly + 10, 40 + k * 20, '#FFE27A', .3 * (1 - lp))
    lander(g, 420, ly, .95, I.t)
    fp = clamp((I.u - 1.4) * 2)
    flag(g, 650, 1080, .9 * out_back(fp))
    for k in range(4):
        footprint(g, 560 + k * 34, 1120 - (k % 2) * 16, .45, clamp(fp * 3 - k * .5))
    g.ctx.restore()
    ap = max(I.at('Apollo', .5), clamp(I.u * 2 - .3))
    tag(g, 250, 680, 'APOLLO 11', '#FFFFFF', ap, 220, 30)
    yp = max(I.at('1969', .5), clamp((I.u - 1.6) * 3))
    with sat(g, 250, 770, out_back(yp), rot=-.04):
        g.pill(0, 0, 230, 90, MOONG, '1969', NAVY, 52, glow=MOONG)


def s7(g, u, I):          # no year zero: 30 + 1969 - 1 = 1,998
    card(g)
    # number line 2 BC .. 2 AD with an empty 0 slot crossed out
    labels = ('2 BC', '1 BC', '0', 'AD 1', 'AD 2')
    nl = clamp(I.u * 2.5)
    g.rrect(130, 712, 720 * ease(nl), 14, 7); g.fill('#FFFFFF', .35)
    for k, t_ in enumerate(labels):
        q = clamp(nl * 5 - k * .8)
        if q <= 0:
            continue
        x = 180 + k * 155
        if t_ == '0':
            zp = max(I.at('zero', .4), clamp((I.u - .9) * 3))
            with sat(g, x, 718, out_back(q)):
                g.circle(0, 0, 42); g.fill('#0A1A48')
                g.circle(0, 0, 42); g.stroke('#FFFFFF', 4, .6, dash=[10, 8])
                g.text(0, 20, '0', 54, '#FFFFFF', a=.5)
            if zp > 0:
                g.ctx.move_to(x - 40, 678); g.ctx.line_to(x - 40 + 80 * ease(zp), 678 + 80 * ease(zp)); g.stroke(RED, 10)
            tag(g, x, 805, 'NO YEAR 0', RED, zp, 200, 26, '#FFFFFF')
        else:
            with sat(g, x, 718, out_back(q)):
                g.circle(0, 0, 50); g.fill(CLEO if 'BC' in t_ else MOONG)
                g.text(0, 11, t_, 28, NAVY)
    if nl > .6:
        g.arrow(330, 650, 470, 650, Y, 7, 22, clamp((nl - .6) * 3))
        g.arrow(330, 650, 180 + 3 * 155 - 22, 650, Y, 7, 22, clamp((I.u - 1.2) * 3))
    ep = clamp((I.u - 1.0) / 1.8)
    chalk_eq(g, CX, 950, [('30', CLEO), ('+', None), ('1969', MOONG), ('−', None), ('1', RED)], ep, 72)
    rp = max(I.at('under', .5), clamp((I.u - 2.6) * 2.5))
    with sat(g, CX, 1080, out_back(rp)):
        g.pill(0, 0, 340, 96, Y, '= 1,998', NAVY, 56, glow=Y)


def s8(g, u, I):          # two gaps on one scale: Cleopatra is 500+ years closer to the Moon
    card(g)
    x0, sc = 150, 680 / 2530          # px per year, one scale for both bars
    rows = ((760, 'PYRAMID TO CLEOPATRA', 2530, SAND, '2,530'), (920, 'CLEOPATRA TO MOON', 1998, MOONG, '1,998'))
    for k, (yy, name, yrs, col, txt) in enumerate(rows):
        q = clamp(I.u * 2.5 - k * .5)
        if q <= 0:
            continue
        g.text(x0, yy - 50, name, 30, '#FFFFFF', align='l', a=q)
        fw = max(20, yrs * sc * ease(q))
        g.rrect(x0, yy - 30, fw, 64, 32); g.paint(g.lgrad(x0, 0, x0 + fw, 0, [(0, shade(col, -.15)), (1, col)]))
        g.text(x0 + fw - 20, yy + 14, txt, 34, NAVY, align='r', a=clamp(q * 2 - 1))
    cp = max(I.at('closer', .5), clamp((I.u - 2.4) * 2.5))
    if cp > 0:
        xa, xb = x0 + 1998 * sc, x0 + 2530 * sc
        g.ctx.move_to(xa, 900); g.ctx.line_to(xa, 640); g.stroke(Y, 4, cp, dash=[10, 8])
        bracket(g, xa, xb, 1000, Y, '532', cp, up=False, size=30, w=130)
    with sat(g, 380, 1095, out_back(cp), rot=-.03):
        g.pill(0, 0, 420, 80, Y, '500+ YEARS CLOSER!', NAVY, 36, glow=Y)


def s9(g, u, I):          # even the latest pyramid dates keep it true
    card(g)
    x0, x1 = 170, 760
    # zoomed strip 2700 BC .. 1 BC
    def xb(yr):
        return lerp(x0, x1, (yr + 2700) / 2700)
    sp = clamp(I.u * 3)
    g.rrect(x0 - 10, 891, (x1 - x0 + 20) * ease(sp), 18, 9); g.fill('#FFFFFF', .3)
    for yr, t_ in ((-2500, '2500 BC'), (-2000, '2000 BC'), (-1500, '1500 BC'), (-1000, '1000 BC')):
        g.ctx.move_to(xb(yr), 885); g.ctx.line_to(xb(yr), 915); g.stroke('#FFFFFF', 3, .5 * sp)
        g.text(xb(yr), 970, t_.replace(' BC', ''), 26, '#9DB4EE', a=sp)
    g.text(118, 912, 'BC', 26, '#9DB4EE', a=sp)
    # fuzzy band of scholars' dates for Khufu (radiocarbon start ~2629 to Hornung's end ~2483)
    bp = clamp(I.u * 2 - .3)
    if bp > 0:
        g.rrect(xb(-2629), 860, (xb(-2483) - xb(-2629)) * ease(bp), 80, 18); g.fill(SAND, .55)
        g.rrect(xb(-2629), 860, (xb(-2483) - xb(-2629)) * ease(bp), 80, 18); g.stroke(SAND, 3)
        with sat(g, xb(-2556), 856, out_back(bp)):
            pyramid(g, 0, 0, 150, 104, I.t)
        tag(g, xb(-2556) + 90, 690, 'PYRAMID DATES', SAND, bp, 250, 26)
    cp = clamp(I.u * 2.5 - .5)
    pin(g, xb(-30), 900, CLEO, 120, '30 BC', 'CLEOPATRA', cp, 150)
    # shortest possible gap: from the latest date to 30 BC
    lp = max(I.at('true', .5), clamp((I.u - 1.6) * 2))
    bracket(g, xb(-2483), xb(-30), 1010, Y, 'STILL 2,400+ YRS', lp, up=False, size=28)
    if lp > 0:
        with sat(g, 700, 1110, out_back(lp)):
            g.circle(0, 0, 40); g.fill(GREEN)
            g.check(0, 0, .7, NAVY)
        g.text(640, 1122, '> 1,998', 36, GREEN, align='r', a=lp)


def s10(g, u, I):         # to Cleopatra, the pyramid was already ancient
    card(g)
    clip_in(g)
    desert_sky(g)
    sun(g, 200, 700, 36, I.t)
    dunes(g, 1060)
    ap = max(I.at('ancient', .6), clamp((I.u - 1.2) * 2))
    pyramid(g, 560, 1070, 480, 330, I.t, cracks=ap)
    # dust drifting off
    R = random.Random(5)
    for k in range(10):
        ph = (I.t * .3 + R.random()) % 1
        g.circle(R.uniform(380, 760) + ph * 60, 1040 - ph * 200, 4 + 3 * R.random()); g.fill('#FFE8B8', .6 * ap * math.sin(math.pi * ph))
    g.ctx.restore()
    cleo(g, 210, 1158, 300, CLEO, clamp(I.u * 3), 1)
    tag(g, 610, 660, 'ALREADY', '#FFFFFF', ap, 170, 28)
    with sat(g, 610, 735, out_back(ap), rot=.03):
        g.pill(0, 0, 360, 80, Y, '~2,500 YEARS OLD', NAVY, 34, glow=Y)


def s11(g, u, I):         # Herodotus wrote about it centuries before Cleopatra
    card(g)
    greek(g, 220, 1140, 430, '#2A3C7A', clamp(I.u * 3))
    sp = clamp((I.u - .3) / 1.6)
    scroll(g, 600, 860, .85, sp, I.t)
    if sp > .5:
        quill(g, 760, 960, .6, I.t)
    hp = max(I.at('Herodotus', .5), clamp(I.u * 2 - .4))
    tag(g, 220, 640, 'HERODOTUS', '#FFFFFF', hp, 230, 28)
    tag(g, 220, 710, '~430 BC', SAND, hp, 160, 28)
    cp = max(I.at('centuries', .5), clamp((I.u - 2.2) * 2.5))
    with sat(g, 600, 1090, out_back(cp), rot=-.03):
        g.pill(0, 0, 420, 76, Y, 'CENTURIES BEFORE HER', NAVY, 32, glow=Y)


def s12(g, u, I):         # the pyramid was older to her than she is to us
    card(g)
    x0, sc = 150, 680 / 2530
    rows = ((760, 'PYRAMID TO HER', 2530, SAND, '2,530'), (930, 'HER TO TODAY', 2055, BLUE, '~2,055'))
    for k, (yy, name, yrs, col, txt) in enumerate(rows):
        q = clamp(I.u * 2.5 - k * .5)
        if q <= 0:
            continue
        g.text(x0, yy - 50, name, 30, '#FFFFFF', align='l', a=q)
        fw = max(20, yrs * sc * ease(q))
        g.rrect(x0, yy - 30, fw, 64, 32); g.paint(g.lgrad(x0, 0, x0 + fw, 0, [(0, shade(col, -.15)), (1, col)]))
        g.text(x0 + fw - 20, yy + 14, txt, 34, NAVY, align='r', a=clamp(q * 2 - 1))
    op = max(I.at('older', .5), clamp((I.u - 1.6) * 2.5))
    with sat(g, CX, 1080, out_back(op), rot=.03):
        g.pill(0, 0, 360, 84, Y, 'OLDER TO HER!', NAVY, 40, glow=Y)


def s13(g, u, I):         # question: your wildest timeline twist?
    card(g)
    mascots.draw(g, 'spark', 250, 940, 140, I.t, 'think')
    xs = timeline(g, 1100, 1, I.t, (1, 1, 1), x0=450, x1=800, tops=(60, 60, 60), small=True)
    icons = clamp(I.u * 2)
    if icons > 0:
        pyramid(g, xs[0], 960, 150 * ease(icons), 100 * ease(icons), I.t)
        cleo(g, xs[1], 960, 120, CLEO, icons, 1)
        g.moon(xs[2], 880, 40 * ease(icons))
    for k, (bx, by) in enumerate(((170, 700), (320, 660), (470, 710))):
        q = clamp(I.u * 3 - .4 - k * .3)
        if q > 0:
            g.qmark(bx, by + 8 * math.sin(I.t * 3 + k), 64, Y if k != 1 else '#FFFFFF', q)


SHOTS = {i: f for i, f in enumerate([s0, s0b, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13])}
