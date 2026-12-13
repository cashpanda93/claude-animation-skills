"""Mindblown Minute #20: Oxford is older than the Aztec Empire.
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
OXS = '#E8CF8E'          # honey-coloured Oxford stone
OXS2 = '#B8914A'
ROOF = '#5E6E96'
TURQ = '#2EC4B6'
LAKE = '#1E9FB8'
JADE = '#3FBF8F'
ADOBE = '#E9D6B4'
ADOBE2 = '#B99A6A'
OXC = '#FFB938'          # Oxford colour on charts
AZC = '#2EE6C8'          # Aztec colour on charts
TAU = math.pi * 2


def sat(g, x=0, y=0, s=1.0, **kw):
    """g.at with the scale kept off zero (a zero scale makes cairo's matrix singular)."""
    return g.at(x, y, s if abs(s) > .002 else .002, **kw)


def tag(g, x, y, text, col, p=1.0, w=150, size=30, tcol=NAVY):
    if p <= 0:
        return
    with sat(g, x, y, out_back(p)):
        g.pill(0, 0, w, 58, col, text, tcol, size)


def big(g, x, y, text, p, col=Y, w=300, h=86, size=46, rot=-.04):
    if p <= 0:
        return
    with sat(g, x, y, out_back(p), rot=rot):
        g.pill(0, 0, w, h, col, text, NAVY, size, glow=col)


def card(g, col='#0F2560'):
    g.card(90, 580, 800, 580, col, 36, border='#4A6AD0')


def clip_in(g, x=92, y=582, w=796, h=576, r=34):
    g.ctx.save(); g.rrect(x, y, w, h, r); g.ctx.clip()


def stamp(g, x, y, text, p, col=RED, w=300, rot=-.18, size=56):
    if p <= 0:
        return
    sc = lerp(1.8, 1.0, ease(p))
    with sat(g, x, y, sc, rot=rot, alpha=clamp(p * 2)):
        g.rrect(-w / 2, -50, w, 100, 18); g.fill('#FFFFFF', .94)
        g.rrect(-w / 2, -50, w, 100, 18); g.stroke(col, 10)
        g.text(0, size * .36, text, size, col)


# ------------------------------------------------------------------ props
def dawn_sky(g, top=582, bot=1158, x0=92, x1=888):
    g.rrect(x0, top, x1 - x0, bot - top, 0)
    g.paint(g.vgrad(top, bot, [(0, '#3E7BE0'), (.6, '#A9C8F5'), (1, '#FFE0B0')]))


def lake_sky(g, top=582, bot=1158, x0=92, x1=888):
    g.rrect(x0, top, x1 - x0, bot - top, 0)
    g.paint(g.vgrad(top, bot, [(0, '#2A8FE8'), (.7, '#9FE3F2'), (1, '#D9F6EE')]))


def spire(g, x, y, w, h, col=OXS):
    """A tall pointed spire on a square base; (x, y) = base centre."""
    g.rrect(x - w * .5, y - h * .38, w, h * .38, 2)
    g.paint(g.lgrad(x - w * .5, 0, x + w * .5, 0, [(0, '#FFF0C4'), (1, col)]))
    g.poly([(x - w * .42, y - h * .38), (x, y - h), (x + w * .42, y - h * .38)])
    g.paint(g.lgrad(x - w * .42, 0, x + w * .42, 0, [(0, '#F6DFA0'), (1, OXS2)]))
    for k in (-1, 1):
        g.poly([(x + k * w * .5 - 7, y - h * .38), (x + k * w * .5, y - h * .48), (x + k * w * .5 + 7, y - h * .38)])
        g.fill(OXS2)
    g.ctx.move_to(x, y - h); g.ctx.line_to(x, y - h - 18); g.stroke(Y, 4)


def gothic_window(g, x, y, w, h, col='#3B4F8A', a=1.0):
    g.ctx.move_to(x - w / 2, y); g.ctx.line_to(x - w / 2, y - h + w / 2)
    g.ctx.curve_to(x - w / 2, y - h + w * .1, x - w * .1, y - h, x, y - h)
    g.ctx.curve_to(x + w * .1, y - h, x + w / 2, y - h + w * .1, x + w / 2, y - h + w / 2)
    g.ctx.line_to(x + w / 2, y); g.ctx.close_path(); g.fill(col, a)


def oxford(g, x, y, s, t=0.0, grow=1.0, lit=0.0):
    """Oxford skyline of honey stone: hall with Gothic windows, a tower with pinnacles, two spires and a dome.
    (x, y) = ground centre, about 560 x 420 at s = 1. grow 0..1 raises the buildings one by one."""
    with sat(g, x, y, s):
        g.shadow(0, 4, 300, 18, .25)
        parts = [
            ('spire', -210, 80, 360),
            ('dome', 150, 150, 0),
            ('tower', -60, 120, 300),
            ('spire', 230, 60, 300),
            ('hall', 0, 520, 150),
        ]
        for k, (kind, px, w, h) in enumerate(parts):
            q = ease(clamp(grow * len(parts) - k)) if grow < 1 else 1.0
            if q <= 0:
                continue
            with g.at(px, 0, 1, sx=1, sy=max(q, .002)):
                if kind == 'spire':
                    spire(g, 0, 0, w, h)
                elif kind == 'tower':
                    g.rrect(-w / 2, -h, w, h, 2)
                    g.paint(g.lgrad(-w / 2, 0, w / 2, 0, [(0, '#FFF0C4'), (1, OXS)]))
                    for j in range(5):
                        g.rrect(-w / 2 + j * w / 4 - 7, -h - 26, 14, 30, 3); g.fill(OXS2)
                        g.poly([(-w / 2 + j * w / 4 - 9, -h - 26), (-w / 2 + j * w / 4, -h - 50), (-w / 2 + j * w / 4 + 9, -h - 26)]); g.fill(OXS2)
                    gothic_window(g, 0, -h + 130, 46, 90)
                    g.circle(0, -h + 190, 28); g.fill('#FFF6DA'); g.circle(0, -h + 190, 28); g.stroke(OXS2, 5)
                    g.ctx.move_to(0, -h + 190); g.ctx.line_to(0, -h + 172); g.stroke(NAVY, 4)
                    g.ctx.move_to(0, -h + 190); g.ctx.line_to(12, -h + 196); g.stroke(NAVY, 4)
                elif kind == 'dome':
                    g.rrect(-w / 2, -150, w, 150, 2); g.paint(g.lgrad(-w / 2, 0, w / 2, 0, [(0, '#FFF0C4'), (1, OXS)]))
                    for j in range(5):
                        g.rrect(-w / 2 + 8 + j * (w - 16) / 4 - 4, -140, 8, 130, 3); g.fill(OXS2, .7)
                    g.ctx.new_sub_path(); g.ctx.arc(0, -150, w * .45, math.pi, TAU); g.ctx.close_path()
                    g.paint(g.lgrad(-w * .45, 0, w * .45, 0, [(0, '#8FA0C8'), (1, ROOF)]))
                    g.rrect(-10, -150 - w * .45 - 30, 20, 34, 6); g.fill(OXS)
                    g.circle(0, -150 - w * .45 - 36, 7); g.fill(Y)
                else:  # hall
                    g.rrect(-w / 2, -h, w, h, 2)
                    g.paint(g.vgrad(-h, 0, [(0, '#FFEFC0'), (1, OXS)]))
                    for j in range(14):
                        g.rrect(-w / 2 + j * w / 13.5, -h - 16, 20, 18, 2); g.fill(OXS)
                    for j in range(6):
                        gothic_window(g, -w / 2 + 50 + j * (w - 100) / 5, -30, 34, 80, '#3B4F8A' if lit <= 0 else mix('#3B4F8A', '#FFE27A', lit))
                    gothic_window(g, 0, 0, 60, 100, '#5A3E1E')


def temple(g, x, y, s, t=0.0):
    """Stepped pyramid with a front stair and twin shrines (red and blue); (x, y) = base centre."""
    with sat(g, x, y, s):
        g.shadow(0, 4, 200, 16, .25)
        for k in range(4):
            w = 360 - k * 64
            g.rrect(-w / 2, -(k + 1) * 50, w, 52, 4)
            g.paint(g.lgrad(-w / 2, 0, w / 2, 0, [(0, '#F3E4C4'), (1, ADOBE2)]))
            g.ctx.move_to(-w / 2, -(k + 1) * 50 + 4); g.ctx.line_to(w / 2, -(k + 1) * 50 + 4); g.stroke('#FFF6DE', 3, .7)
        # stair
        g.poly([(-50, 0), (-26, -200), (26, -200), (50, 0)]); g.fill('#D9C29A')
        for k in range(10):
            yy = -k * 20
            ww = lerp(50, 26, k / 10)
            g.ctx.move_to(-ww, yy); g.ctx.line_to(ww, yy); g.stroke('#A8875A', 2, .7)
        # twin shrines
        for side, col in ((-1, '#D9483B'), (1, '#3F7FD9')):
            sx = side * 52
            g.rrect(sx - 40, -262, 80, 62, 4); g.fill(col)
            g.rrect(sx - 14, -240, 28, 40, 4); g.fill('#3A2410')
            g.rrect(sx - 46, -278, 92, 18, 4); g.fill(shade(col, -.25))
            for j in range(4):
                g.rrect(sx - 40 + j * 24, -292, 12, 14, 2); g.fill('#FFFFFF', .85)


def house(g, x, y, w, h, col=ADOBE):
    g.rrect(x - w / 2, y - h, w, h, 3); g.paint(g.lgrad(x - w / 2, 0, x + w / 2, 0, [(0, '#FFF6E2'), (1, col)]))
    g.rrect(x - w / 2 - 4, y - h - 6, w + 8, 8, 3); g.fill(ADOBE2)
    g.rrect(x - 7, y - 20, 14, 20, 3); g.fill('#5A3E1E')


def canoe(g, x, y, s, t=0.0, seed=0):
    bob = 3 * math.sin(t * 2.2 + seed)
    with sat(g, x, y + bob, s):
        g.ctx.move_to(-60, -6); g.ctx.curve_to(-30, 14, 30, 14, 60, -6); g.ctx.line_to(-60, -6); g.fill('#8A5A2B')
        g.circle(0, -22, 10); g.fill('#26305A')
        g.rrect(-6, -16, 12, 14, 4); g.fill('#26305A')
        g.ctx.move_to(10, -18); g.ctx.line_to(36, 16); g.stroke('#C9A060', 4)


def cactus_eagle(g, x, y, s, t=0.0):
    """The founding sign: an eagle on a prickly-pear cactus on a rock."""
    with sat(g, x, y, s):
        g.ellipse(0, 0, 60, 18); g.fill('#8A7F70')
        for (px, py, rx, ry, r) in ((0, -50, 26, 40, 0), (-34, -96, 22, 32, -.5), (32, -100, 22, 32, .5), (0, -130, 20, 28, 0)):
            with g.at(px, py, 1, rot=r):
                g.ellipse(0, 0, rx, ry); g.fill('#3FAF6A')
                g.ellipse(-rx * .3, -ry * .3, rx * .35, ry * .3); g.fill('#7FDB9A', .6)
        for (px, py) in ((-40, -126), (40, -130), (12, -156)):
            g.circle(px, py, 7); g.fill('#E8467C')
        # eagle, wings spread
        flap = .08 * math.sin(t * 4)
        with g.at(0, -186, 1):
            for side in (-1, 1):
                with g.at(side * 14, -6, 1, rot=side * (.35 + flap)):
                    g.ctx.move_to(0, 0); g.ctx.curve_to(side * 40, -50, side * 90, -40, side * 110, -10)
                    g.ctx.curve_to(side * 80, -6, side * 40, 10, 0, 14); g.ctx.close_path(); g.fill('#6B4A2A')
            g.ellipse(0, 6, 22, 30); g.fill('#7A5531')
            g.circle(0, -30, 15); g.fill('#F4EEDC')
            g.poly([(10, -34), (26, -28), (10, -24)]); g.fill(Y)


def lake_city(g, t, p=1.0, cx=490, wy=930, island_w=560):
    """Lake Texcoco with Tenochtitlan on its island. p 0..1 builds the city."""
    g.rrect(92, wy, 796, 1158 - wy, 0)
    g.paint(g.vgrad(wy, 1158, [(0, '#3CC7D8'), (1, LAKE)]))
    for k in range(8):
        yy = wy + 30 + k * 26
        off = (t * 30 + k * 57) % 140
        for xx in range(92 - 140, 900, 140):
            g.ctx.move_to(xx + off, yy); g.ctx.line_to(xx + off + 50, yy); g.stroke('#FFFFFF', 3, .25)
    # island
    g.ellipse(cx, wy + 40, island_w / 2, 54); g.fill('#7CC36A')
    g.ellipse(cx, wy + 30, island_w / 2 - 20, 40); g.fill('#C9B98A')
    if p <= 0:
        return
    R = random.Random(9)
    spots = [(-220, 0), (-170, 12), (-120, -4), (130, 2), (180, 12), (225, 0), (-60, 22), (80, 24)]
    for k, (hx, hy) in enumerate(spots):
        q = clamp(p * 4 - .4 - k * .25)
        if q > 0:
            with sat(g, cx + hx, wy + 40 + hy, out_back(q)):
                house(g, 0, 0, R.uniform(40, 56), R.uniform(36, 50))
    q = clamp(p * 2)
    if q > 0:
        temple(g, cx, wy + 36, .62 * out_back(q), t)


def scholar(g, x, y, h, col='#26305A', a=1.0, arm=0.0):
    """A faceless teacher in a hooded gown; (x, y) = feet. arm 0..1 raises the pointing arm."""
    s = h / 500
    with sat(g, x, y, s, alpha=a):
        g.shadow(0, 0, 110, 14, .25)
        g.poly([(-100, 0), (-62, -330), (62, -330), (100, 0)])
        g.paint(g.lgrad(-100, 0, 100, 0, [(0, shade(col, .25)), (1, col)]))
        g.rrect(-14, -320, 28, 300, 10); g.fill(Y, .8)
        # arm
        aa = lerp(1.2, -.3, arm)
        with g.at(50, -300, 1, rot=aa):
            g.rrect(0, -16, 150, 32, 16); g.fill(shade(col, .15))
        # hood and head
        g.circle(0, -390, 62); g.fill(shade(col, .1))
        g.circle(8, -392, 46); g.fill('#D9B48A')
        g.ctx.new_sub_path(); g.ctx.arc(0, -390, 62, math.pi * .95, math.pi * 1.75); g.stroke(shade(col, -.1), 16)


def student(g, x, y, h, col, a=1.0, bob=0.0):
    """A faceless seated student seen from behind; (x, y) = bench level."""
    s = h / 300
    with sat(g, x, y + bob, s, alpha=a):
        g.ctx.move_to(-70, 0); g.ctx.curve_to(-70, -120, -40, -170, 0, -170)
        g.ctx.curve_to(40, -170, 70, -120, 70, 0); g.ctx.close_path()
        g.paint(g.lgrad(-70, 0, 70, 0, [(0, shade(col, .2)), (1, col)]))
        g.circle(0, -215, 50); g.fill(shade(col, -.15))


def lectern(g, x, y, s, t=0.0):
    with sat(g, x, y, s):
        g.poly([(-40, 0), (-20, -150), (20, -150), (40, 0)]); g.fill('#8A5A2B')
        g.poly([(-80, -150), (80, -150), (70, -190), (-70, -190)]); g.fill('#A8703A')
        # open book
        g.poly([(-66, -186), (0, -176), (0, -206), (-60, -214)]); g.fill('#FBF3DC')
        g.poly([(66, -186), (0, -176), (0, -206), (60, -214)]); g.fill('#F1E4C0')
        for k in range(3):
            g.ctx.move_to(-52, -200 + k * 6); g.ctx.line_to(-12, -194 + k * 6); g.stroke('#7A5A2A', 2, .6)


def cake(g, x, y, s, t=0.0, qa=1.0):
    with sat(g, x, y, s):
        g.shadow(0, 6, 170, 16, .25)
        g.ellipse(0, 0, 170, 26); g.fill('#E1E4EC')
        g.rrect(-130, -150, 260, 150, 24); g.paint(g.vgrad(-150, 0, [(0, '#FF9EC4'), (1, '#E8679C')]))
        g.ctx.move_to(-130, -110)
        for k in range(9):
            g.ctx.curve_to(-130 + k * 32.5 + 8, -80, -130 + k * 32.5 + 24, -80, -130 + (k + 1) * 32.5, -110)
        g.ctx.line_to(130, -150); g.ctx.line_to(-130, -150); g.ctx.close_path(); g.fill('#FFF4F8')
        g.rrect(-12, -230, 24, 80, 8); g.fill(BLUE)
        g.flame(0, -238, .55, t)
        if qa > 0:
            g.qmark(0, -270, 90, Y, qa)


def crown(g, x, y, s, col=Y):
    with sat(g, x, y, s):
        g.poly([(-60, 0), (-70, -70), (-30, -30), (0, -84), (30, -30), (70, -70), (60, 0)]); g.fill(col)
        g.rrect(-62, -12, 124, 18, 6); g.fill(shade(col, -.2))
        for k, c in enumerate((RED, BLUE, RED)):
            g.circle(-34 + k * 34, -3, 7); g.fill(c)


def signpost(g, x, y, s, txt, col, flip=False):
    with sat(g, x, y, s):
        g.rrect(-8, -220, 16, 220, 6); g.fill('#8A5A2B')
        d = -1 if flip else 1
        pts = [(-d * 10, -200), (d * 160, -200), (d * 200, -170), (d * 160, -140), (-d * 10, -140)]
        g.poly(pts); g.fill(col)
        g.text(d * 90, -156, txt, 34, NAVY)


def globe(g, x, y, r, t, turn=0.0):
    g.glow(x, y, r * 1.8, BLUE, .25)
    g.circle(x, y, r); g.paint(g.rgrad(x - r * .3, y - r * .3, r * 1.3, [(0, '#7FD6FF'), (1, '#1E5FC8')]))
    g.ctx.save(); g.circle(x, y, r); g.ctx.clip()
    # crude continents, sliding with turn (Europe right, Americas left)
    off = turn * r * .9
    g.ellipse(x - r * .55 + off, y - r * .2, r * .28, r * .42); g.fill('#5CC86A')       # North America
    g.ellipse(x - r * .38 + off, y + r * .45, r * .16, r * .32); g.fill('#5CC86A')      # South America
    g.ellipse(x + r * .38 + off, y - r * .38, r * .2, r * .15); g.fill('#5CC86A')       # Europe
    g.ellipse(x + r * .42 + off, y + r * .2, r * .22, r * .36); g.fill('#5CC86A')       # Africa
    g.ctx.restore()
    g.circle(x, y, r); g.stroke('#FFFFFF', 4, .5)
    return off


def ship(g, x, y, s, t=0.0, a=1.0):
    bob = 4 * math.sin(t * 2)
    with sat(g, x, y + bob, s, alpha=a):
        g.ctx.move_to(-110, -20); g.ctx.line_to(110, -20); g.ctx.line_to(80, 20); g.ctx.line_to(-90, 20); g.ctx.close_path()
        g.fill('#6B4A2A')
        g.rrect(-4, -190, 8, 172, 3); g.fill('#4A3218')
        g.ctx.move_to(-70, -170); g.ctx.curve_to(-50, -120, -50, -80, -70, -40); g.ctx.line_to(70, -40)
        g.ctx.curve_to(50, -80, 50, -120, 70, -170); g.ctx.close_path(); g.fill('#F4EEDC')
        g.ctx.move_to(-10, -125); g.ctx.line_to(10, -125); g.stroke(RED, 8)
        g.ctx.move_to(0, -135); g.ctx.line_to(0, -115); g.stroke(RED, 8)


def grad_cap(g, x, y, s, rot=0.0, a=1.0):
    with sat(g, x, y, s, rot=rot, alpha=a):
        g.poly([(-60, 0), (0, -26), (60, 0), (0, 26)]); g.fill('#1B2350')
        g.rrect(-34, 4, 68, 26, 8); g.fill('#1B2350')
        g.ctx.move_to(0, 0); g.ctx.line_to(46, 20); g.ctx.line_to(46, 50); g.stroke(Y, 4)


# ------------------------------------------------------------------ timeline 1000 .. 2026
RANGE = [1000, 2026]          # each shot sets its own year range


def xof(yr, x0=150, x1=830):
    return lerp(x0, x1, (yr - RANGE[0]) / (RANGE[1] - RANGE[0]))


def axis(g, y, p, x0=150, x1=830, ticks=(1100, 1300, 1500, 1700, 1900)):
    if p <= 0:
        return
    g.rrect(x0 - 8, y - 6, (x1 - x0 + 16) * ease(clamp(p * 1.4)), 12, 6); g.fill('#FFFFFF', .3)
    for yr in ticks:
        xx = xof(yr, x0, x1)
        g.ctx.move_to(xx, y - 14); g.ctx.line_to(xx, y + 14); g.stroke('#FFFFFF', 3, .5 * p)
        g.text(xx, y + 48, str(yr), 24, '#9DB4EE', a=p)


def bar(g, ya, yb, y, col, p, label=None, h=44, x0=150, x1=830, tcol=NAVY, size=24):
    """A span bar from year ya to yb at height y, growing left to right with p."""
    if p <= 0:
        return
    xa, xb = xof(ya, x0, x1), xof(yb, x0, x1)
    xe = lerp(xa, xb, ease(clamp(p)))
    w = max(h, xe - xa)
    g.rrect(xa, y - h / 2, w, h, h / 2); g.paint(g.lgrad(xa, 0, xa + w, 0, [(0, shade(col, -.12)), (1, col)]))
    if label and p > .6:
        g.text(xa + 16, y + 9, label, size, tcol, align='l', a=clamp((p - .6) * 3))


def pinline(g, yr, y0, y1, col, txt, p, w=150, x0=150, x1=830, size=26):
    if p <= 0:
        return
    xx = xof(yr, x0, x1)
    g.ctx.move_to(xx, y0); g.ctx.line_to(xx, lerp(y0, y1, ease(p))); g.stroke(col, 4, dash=[8, 6])
    with sat(g, xx, y1, out_back(p)):
        g.pill(0, 0, w, 50, col, txt, NAVY, size)


def bracket(g, xa, xb, y, col, txt, p, up=True, size=30, w=None):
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
            g.pill(0, 0, w or max(180, g.tw(txt, size) + 50), 60, col, txt, NAVY, size)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: Oxford spires left, Tenochtitlan right, to-scale timeline
    RANGE[:] = [1000, 2026]
    card(g, '#0E2A66')
    clip_in(g)
    g.ctx.save(); g.rrect(92, 582, 398, 576, 0); g.ctx.clip()
    dawn_sky(g)
    g.sun(170, 700, 34, I.t, '#FFE07A')
    g.rrect(92, 1000, 400, 160, 0); g.paint(g.vgrad(1000, 1160, [(0, '#7FBF6A'), (1, '#4F9A4A')]))
    oxford(g, 300, 1010, .66, I.t)
    g.ctx.restore()
    g.ctx.save(); g.rrect(490, 582, 398, 576, 0); g.ctx.clip()
    lake_sky(g)
    lake_city(g, I.t, 1, cx=690, wy=930, island_w=380)
    for k, (cx_, cy_) in enumerate(((560, 1040), (820, 1010))):
        canoe(g, cx_, cy_, .7, I.t, k)
    g.ctx.restore()
    g.rrect(487, 582, 6, 576, 0); g.fill(Y, .4)
    # timeline band
    g.rrect(92, 1040, 796, 118, 0); g.fill('#06163F', .85)
    g.ctx.restore()
    bar(g, 1096, 2026, 1078, OXC, 1, 'OXFORD ~1096', 40, x0=150, x1=830, size=24)
    bar(g, 1428, 1521, 1130, AZC, 1, None, 40, x0=150, x1=830)
    g.text(xof(1521) + 14, 1139, 'AZTEC EMPIRE 1428-1521', 24, AZC, align='l')
    with sat(g, 600, 650, 1, rot=.03):
        g.pill(0, 0, 400, 84, Y, 'OXFORD IS OLDER!', NAVY, 38, glow=Y)
    mascots.draw(g, 'spark', 180, 700, 100, I.t, 'wow')


def s1(g, u, I):          # sounds impossible? let's check
    card(g)
    mascots.draw(g, 'spark', 250, 930, 150, I.t, 'think')
    q = clamp(I.u * 3)
    # calendar pad
    with sat(g, 640, 880, .95 * out_back(q), rot=.04):
        g.shadow(0, 230, 170, 16, .3)
        g.rrect(-170, -200, 340, 400, 28); g.fill('#FFFFFF')
        g.rrect(-170, -200, 340, 90, 28); g.fill(RED)
        g.rrect(-170, -140, 340, 30, 0); g.fill(RED)
        for k in range(4):
            g.circle(-110 + k * 73, -200, 14); g.fill('#C9CED9')
        g.text(0, -132, 'YEAR', 40, '#FFFFFF')
        flip = int(I.u * 6) % 4
        yrs = ('????', '1096', '1428', '????')
        g.text(0, 70, yrs[flip] if I.u < 2 else '?', 110 if I.u < 2 else 200, NAVY)
    for k, (bx, by) in enumerate(((160, 700), (320, 660), (420, 730))):
        qq = clamp(I.u * 3 - .3 - k * .3)
        if qq > 0:
            g.qmark(bx, by + 8 * math.sin(I.t * 3 + k), 60, Y if k != 1 else '#FFFFFF', qq)


def s2(g, u, I):          # no clear founding date
    card(g)
    clip_in(g)
    dawn_sky(g)
    g.rrect(92, 1060, 796, 100, 0); g.paint(g.vgrad(1060, 1160, [(0, '#7FBF6A'), (1, '#4F9A4A')]))
    oxford(g, 300, 1070, .62, I.t)
    g.ctx.restore()
    cake(g, 680, 1050, .95 * out_back(clamp(I.u * 3)), I.t, clamp(I.u * 3 - .6))
    sp = clamp((I.u - 1.0) * 2.5)
    stamp(g, 490, 700, 'NO FOUNDING DATE', sp, RED, 470, -.08, 44)


def s3(g, u, I):          # teaching existed in some form by 1096
    card(g, '#1A2A5E')
    # warm hall interior
    clip_in(g)
    g.rrect(92, 582, 796, 576, 0); g.paint(g.vgrad(582, 1158, [(0, '#4A3A6E'), (1, '#2A2050')]))
    for k in range(3):
        gothic_window(g, 240 + k * 250, 900, 110, 250, '#FFE7A0', .35 + .1 * math.sin(I.t * 2 + k))
    g.rrect(92, 1080, 796, 80, 0); g.fill('#5A3E2A')
    g.ctx.restore()
    ap = clamp(I.u * 3)
    lectern(g, 640, 1100, .9 * out_back(ap), I.t)
    scholar(g, 760, 1110, 380, '#26305A', ap, .6 + .4 * math.sin(I.t * 2) * .5)
    cols = ('#7A3E9A', '#2E6CC8', '#3F9A6A')
    for k in range(3):
        qq = clamp(I.u * 3 - .3 - k * .25)
        if qq > 0:
            student(g, 180 + k * 130, 1100, 220, cols[k], qq, 3 * math.sin(I.t * 2 + k))
    g.rrect(120, 1090, 420, 24, 8); g.fill('#8A5A2B')
    tp = max(I.at('teaching', .5), clamp((I.u - .6) * 2.5))
    big(g, 300, 680, 'BY 1096', tp, Y, 280, 86, 46)
    tag(g, 300, 770, 'IN SOME FORM', '#FFFFFF', clamp((I.u - 1.2) * 2.5), 250, 26)


def s4(g, u, I):          # grew fast after 1167
    card(g)
    clip_in(g)
    dawn_sky(g)
    g.rrect(92, 1060, 796, 100, 0); g.paint(g.vgrad(1060, 1160, [(0, '#7FBF6A'), (1, '#4F9A4A')]))
    gp = clamp(I.u / 1.6)
    oxford(g, 490, 1075, .9, I.t, gp, lit=gp)
    # students streaming in
    for k in range(8):
        ph = (I.u * .5 + k / 8) % 1
        sx = lerp(110, 360, ph) if k % 2 else lerp(870, 620, ph)
        g.circle(sx, 1118 - 6 * abs(math.sin(I.t * 8 + k)), 10); g.fill('#26305A', .9 * clamp(I.u * 2))
        g.rrect(sx - 10, 1124, 20, 26, 6); g.fill('#26305A', .9 * clamp(I.u * 2))
    g.ctx.restore()
    big(g, 280, 680, '1167', clamp((I.u - .4) * 2.5), Y, 220, 86, 50)
    tag(g, 470, 680, 'BOOM!', '#FFFFFF', clamp((I.u - .9) * 2.5), 140, 30)


def s5(g, u, I):          # Henry II stopped English students studying in Paris
    card(g)
    signpost(g, 660, 1110, 1.1 * out_back(clamp(I.u * 3)), 'PARIS', BLUE)
    signpost(g, 320, 1110, 1.1 * out_back(clamp(I.u * 3 - .3)), 'OXFORD', OXC, flip=True)
    cp = clamp(I.u * 2.5 - .2)
    crown(g, 490, 700, 1.1 * out_back(cp))
    tag(g, 490, 790, 'HENRY II', '#FFFFFF', cp, 190, 30)
    # barrier across the Paris road
    bp = max(I.at('Paris', .5), clamp((I.u - 2.0) * 2.5))
    if bp > 0:
        with sat(g, 720, 1020, out_back(bp)):
            g.rrect(-120, -24, 240, 48, 12); g.fill('#FFFFFF')
            for k in range(4):
                g.poly([(-110 + k * 60, -24), (-80 + k * 60, -24), (-110 + k * 60 + 10, 24), (-140 + k * 60 + 10, 24)]); g.fill(RED)
            g.rrect(-120, -24, 240, 48, 12); g.stroke(NAVY, 4)
    # students walk back towards Oxford
    for k in range(3):
        wp = clamp(I.u * .6 - k * .12)
        sx = lerp(560, 360, ease(wp)) - k * 50
        if wp > 0:
            g.circle(sx, 1090 - 5 * abs(math.sin(I.t * 7 + k)), 16); g.fill('#9DB4EE')
            g.rrect(sx - 16, 1100, 32, 44, 10); g.fill('#9DB4EE')


def s6(g, u, I):          # now jump to Mexico
    card(g)
    off = globe(g, CX, 880, 220, I.t, 0)
    r = 220
    ox, oy = CX + r * .38 + off, 880 - r * .38
    mx, my = CX - r * .62 + off, 880 - r * .02
    ap = clamp(I.u * 2.5)
    if ap > 0:
        g.circle(ox, oy, 14); g.fill(OXC, ap); g.circle(ox, oy, 14); g.stroke('#FFFFFF', 4, ap)
        g.circle(mx, my, 14); g.fill(AZC, ap); g.circle(mx, my, 14); g.stroke('#FFFFFF', 4, ap)
        # dotted jump arc
        n = 24
        jp = clamp((I.u - .5) * 1.5)
        for k in range(int(n * jp)):
            q = k / n
            xx = lerp(ox, mx, q)
            yy = lerp(oy, my, q) - math.sin(q * math.pi) * 200
            g.circle(xx, yy, 5); g.fill(Y)
    tag(g, ox + 40, oy - 90, 'OXFORD', OXC, ap, 170, 28)
    tag(g, mx - 40, my + 90, 'MEXICO', AZC, clamp((I.u - 1.0) * 3), 170, 28)


def s7(g, u, I):          # the Mexica founded Tenochtitlan on a lake island, around 1325
    card(g)
    clip_in(g)
    lake_sky(g)
    bp = clamp(I.u / 2.2)
    lake_city(g, I.t, bp, cx=520, wy=930, island_w=640)
    for k, (cx_, cy_) in enumerate(((180, 1060), (800, 1100), (330, 1130))):
        canoe(g, cx_ + 20 * math.sin(I.t * .5 + k), cy_, .8, I.t, k)
    g.ctx.restore()
    ep = clamp(I.u * 2.5 - .2)
    cactus_eagle(g, 190, 960, .6 * out_back(ep), I.t)
    ip = clamp((I.u - 2.4) * 2.5)
    tag(g, 520, 680, 'TENOCHTITLAN', '#FFFFFF', max(I.at('founded', .5), clamp((I.u - 1.2) * 2.5)), 300, 30)
    big(g, 520, 770, '~1325', ip, AZC, 220, 80, 44, .03)


def s8(g, u, I):          # Oxford had a head start of over two centuries
    RANGE[:] = [1050, 1550]
    card(g)
    axis(g, 1020, clamp(I.u * 3), ticks=(1100, 1200, 1300, 1400, 1500))
    bar(g, 1096, 1325, 860, OXC, clamp(I.u * 1.4), 'OXFORD TEACHING', 54, size=24)
    pinline(g, 1096, 1020, 790, OXC, '~1096', clamp(I.u * 3), 130)
    cp = clamp(I.u * 2 - .6)
    pinline(g, 1325, 1020, 790, AZC, '~1325', cp, 130)
    if cp > 0:
        with sat(g, xof(1325) + 110, 960, .4 * out_back(cp)):
            temple(g, 0, 0, 1, I.t)
    hp = clamp((I.u - 1.4) * 2)
    bracket(g, xof(1096), xof(1325), 1110, Y, '200+ YEARS', hp, up=False, size=30)
    with sat(g, 680, 680, out_back(clamp((I.u - 2.0) * 2.5)), rot=.04):
        g.pill(0, 0, 300, 76, Y, 'HEAD START!', NAVY, 36, glow=Y)


def s9(g, u, I):          # the Triple Alliance formed in 1428
    card(g)
    names = ('TEXCOCO', 'TENOCHTITLAN', 'TLACOPAN')
    cols = ('#5CA8FF', AZC, '#FF9E5C')
    jp = ease(clamp((I.u - .6) / 1.2))
    for k in range(3):
        q = clamp(I.u * 3 - k * .3)
        if q <= 0:
            continue
        sx = lerp((200, 490, 780)[k], (250, 490, 730)[k], jp)
        with sat(g, sx, 900, .9 * out_back(q)):
            g.shadow(0, 130, 110, 14, .3)
            g.ctx.move_to(-100, -110); g.ctx.line_to(100, -110); g.ctx.line_to(100, 30)
            g.ctx.curve_to(100, 90, 40, 120, 0, 140); g.ctx.curve_to(-40, 120, -100, 90, -100, 30); g.ctx.close_path()
            g.fill(cols[k])
            g.ctx.move_to(-100, -110); g.ctx.line_to(100, -110); g.ctx.line_to(100, 30)
            g.ctx.curve_to(100, 90, 40, 120, 0, 140); g.ctx.curve_to(-40, 120, -100, 90, -100, 30); g.ctx.close_path()
            g.stroke('#FFFFFF', 6)
            with g.at(0, 40, .3):
                temple(g, 0, 0, 1, I.t)
    for k in range(3):
        sx = lerp((200, 490, 780)[k], (250, 490, 730)[k], jp)
        tag(g, sx, 1070, names[k], cols[k], clamp(I.u * 3 - k * .3), 230 if k == 1 else 180, 22)
    ap = max(I.at('began', .5), clamp((I.u - 1.6) * 2.5))
    if ap > 0:
        for k in range(10):
            aa = k * TAU / 10 + I.t
            g.sparkle(490 + math.cos(aa) * 300 * ap, 900 + math.sin(aa) * 200 * ap, 10, Y, ap * .8)
    tag(g, 490, 660, 'TRIPLE ALLIANCE', '#FFFFFF', ap, 320, 30)
    big(g, 760, 690, '1428', clamp((I.u - 1.8) * 2.5), Y, 190, 80, 44, .05)


def s10(g, u, I):         # three cities teamed up; Tenochtitlan soon took the lead
    card(g)
    clip_in(g)
    lake_sky(g)
    lake_city(g, I.t, 0, cx=490, wy=960, island_w=760)
    g.ctx.restore()
    lp = max(I.at('lead', .5), clamp((I.u - 1.8) * 2.5))
    spots = ((210, 1010, 'TEXCOCO', '#5CA8FF'), (490, 1000, 'TENOCHTITLAN', AZC), (770, 1010, 'TLACOPAN', '#FF9E5C'))
    for k, (x, y, name, col) in enumerate(spots):
        q = clamp(I.u * 3 - k * .3)
        if q <= 0:
            continue
        s = .5 if k != 1 else lerp(.5, .78, ease(lp))
        temple(g, x, y, s * out_back(q), I.t)
        tag(g, x, y + 60, name, col, q, 260 if k == 1 else 190, 24)
    if lp > 0:
        crown(g, 490, 1000 - 292 * lerp(.5, .78, ease(lp)) - 6, .8 * out_back(lp))
    big(g, 490, 645, 'IN THE LEAD', lp, Y, 320, 72, 36, -.03)


def s11(g, u, I):         # Oxford had been teaching over three hundred years
    RANGE[:] = [1050, 1550]
    card(g)
    axis(g, 1060, clamp(I.u * 3), ticks=(1100, 1200, 1300, 1400, 1500))
    bar(g, 1096, 1428, 900, OXC, clamp(I.u * 1.3), 'OXFORD TEACHING', 54, size=24)
    pinline(g, 1428, 1060, 790, AZC, '1428', clamp(I.u * 2 - .5), 130)
    hp = max(I.at('hundred', .5), clamp((I.u - 1.8) * 2.5))
    bracket(g, xof(1096), xof(1428), 970, Y, '300+ YEARS', hp, up=False, size=30)
    scholar(g, 790, 1000, 200, '#3F5CC8', clamp(I.u * 2), .8)
    with sat(g, 330, 690, out_back(hp), rot=-.04):
        g.pill(0, 0, 330, 76, Y, 'ALREADY OLD!', NAVY, 36, glow=Y)


def s12(g, u, I):         # the empire fell to Spanish forces in 1521
    card(g)
    clip_in(g)
    lake_sky(g)
    dp = clamp((I.u - 1.2) * 1.2)
    lake_city(g, I.t, 1, cx=600, wy=950, island_w=420)
    g.rrect(92, 582, 796, 576, 0); g.fill('#1A2550', .35 * dp)
    sp = clamp(I.u / 2)
    for k in range(3):
        ship(g, lerp(-80, 170 + k * 70, ease(sp)) , 1060 + k * 40, .55, I.t + k, 1)
    g.ctx.restore()
    big(g, 300, 690, '1521', clamp((I.u - .5) * 2.5), RED, 200, 80, 44)
    tag(g, 620, 690, 'SPANISH CONQUEST', '#FFFFFF', clamp((I.u - 1.2) * 2.5), 330, 28)
    tag(g, 620, 770, 'ONLY 93 YEARS', AZC, clamp((I.u - 1.8) * 2.5), 250, 26)


def s13(g, u, I):         # Oxford is still teaching today
    card(g)
    clip_in(g)
    dawn_sky(g)
    g.rrect(92, 1060, 796, 100, 0); g.paint(g.vgrad(1060, 1160, [(0, '#7FBF6A'), (1, '#4F9A4A')]))
    oxford(g, 490, 1075, .85, I.t, 1, lit=1)
    g.ctx.restore()
    cp = clamp(I.u * 1.5)
    for k in range(6):
        ph = clamp(cp * 1.4 - k * .08)
        if ph > 0:
            xx = 160 + k * 120
            yy = 980 - math.sin(ph * math.pi) * 300
            grad_cap(g, xx, yy, .7, ph * 6 + k, 1)
    sp = max(I.at('still', .5), clamp((I.u - .6) * 2.5))
    big(g, 490, 680, 'STILL TEACHING', sp, Y, 400, 84, 42, .03)
    tag(g, 490, 770, '900+ YEARS', '#FFFFFF', clamp((I.u - 1.2) * 2.5), 210, 28)


def s14(g, u, I):         # question
    card(g)
    mascots.draw(g, 'spark', 250, 960, 140, I.t, 'think')
    ip = clamp(I.u * 2.5)
    if ip > 0:
        oxford(g, 560, 1060, .36 * out_back(ip), I.t)
        temple(g, 770, 1060, .45 * out_back(clamp(ip * 1.3 - .3)), I.t)
    g.text(665, 1120, 'OLDER THAN...?', 34, Y, a=ip)
    for k, (bx, by) in enumerate(((170, 720), (320, 670), (470, 720))):
        q = clamp(I.u * 3 - .4 - k * .3)
        if q > 0:
            g.qmark(bx, by + 8 * math.sin(I.t * 3 + k), 64, Y if k != 1 else '#FFFFFF', q)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14])}
