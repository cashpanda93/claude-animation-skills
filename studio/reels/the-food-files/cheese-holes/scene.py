"""The Food Files #18: how Swiss cheese gets its holes. Warm kitchen. Visual zone y 520-1180, centre x 490."""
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
GREEN_OK = '#3FA35A'
CHEESE = '#FFD966'
CHEESE_L = '#FFEAA0'
CHEESE_D = '#F0B84A'
RIND = '#E09A2E'
HAY = '#E8C15A'
HAY_D = '#B88A2A'
BUG = '#3FB8A8'
BUG_D = '#23857A'
SIL = '#2B2230'
STEEL = '#8E99A6'
WOOD = '#B07A45'
WOOD_D = '#7A4A22'
MILK = '#FFFFFF'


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


# ------------------------------------------------------------------ cheese
def hole(g, x, y, r, a=1.0, eyes=0.0, t=0.0, k=0):
    """A round cheese hole: a shaded hollow. eyes > 0 turns it into a cartoon eye."""
    if r <= .5:
        return
    g.circle(x, y, r); g.paint(g.rgrad(x + r * .35, y + r * .35, r * 1.35, [(0, '#FBE08A'), (.6, '#EDB54A'), (1, '#C98A22')]))
    g.ctx.arc(x, y, r, 3.5, 5.6); g.stroke('#B9781A', max(2, r * .12), .7 * a)
    if eyes > 0:
        blink = 1 - clamp(1 - abs(((t * .7 + k * .37) % 3) - 1.5) * 12)   # quick blink now and then
        with g.at(x, y, S(out_back(eyes)), sy=S(out_back(eyes)) * max(.08, blink)):
            g.circle(0, 0, r * .86); g.fill('#FFFFFF')
            g.circle(0, 0, r * .86); g.stroke(INK, max(2, r * .1))
            px, py = math.sin(t * 1.3 + k) * r * .25, r * .1
            g.circle(px, py, r * .42); g.fill(INK)
            g.circle(px - r * .14, py - r * .14, r * .13); g.fill('#FFFFFF')


WEDGE_HOLES = [(-200, -30, 20), (-110, -62, 32), (-20, -30, 22), (40, -110, 36), (130, -60, 30), (200, -150, 26),
               (-60, -120, 16), (150, -190, 18), (90, -20, 16), (215, -40, 18)]


def wedge(g, x, y, s, t=0.0, holes=1.0, n=None, eyes=0.0, grow=1.0, plain=False, col=None):
    """A cheese wedge in 3/4 view, base centre (x, y). Thin end left, rind face right."""
    F = [(-280, 0), (240, 0), (240, -230), (-280, -40)]
    T = [(-280, -40), (240, -230), (280, -280), (-240, -90)]
    Rf = [(240, 0), (280, -50), (280, -280), (240, -230)]
    base = col or CHEESE
    with g.at(x, y, s):
        g.shadow(10, 6, 300, 24, .3)
        g.poly(F); g.paint(g.lgrad(-280, 0, 240, -230, [(0, mix(base, '#FFFFFF', .25)), (1, base)]))
        g.poly(T); g.fill(mix(base, '#FFFFFF', .45))
        g.poly(Rf); g.fill(mix(base, RIND, .55) if not plain else mix(base, '#000000', .12))
        if not plain:
            cx = g.ctx
            cx.save(); g.poly(F); cx.clip()
            hs = WEDGE_HOLES if n is None else WEDGE_HOLES[:n]
            for k, (hx, hy, hr) in enumerate(hs):
                q = clamp(holes * 1.4 - k * .04) * grow
                hole(g, hx, hy, hr * q, eyes=eyes, t=t, k=k)
            cx.restore()
            cx.save(); g.poly(T); cx.clip()
            for (hx, hy, rx, ry) in ((-120, -78, 24, 8), (60, -170, 30, 10), (170, -228, 18, 6)):
                if n is None or n > 4:
                    g.ellipse(hx, hy, rx * grow * holes, ry * grow * holes); g.fill('#EDB54A')
            cx.restore()
        for poly in (F, T, Rf):
            g.poly(poly); g.stroke(mix(base, '#7A4A10', .45), 5)


def wheel(g, x, y, s, col=CHEESE):
    """A whole cheese wheel, side view, base centre (x, y)."""
    with g.at(x, y, s):
        g.shadow(0, 4, 170, 16, .3)
        g.ctx.move_to(-150, -110); g.ctx.line_to(-150, 0); g.ctx.curve_to(-150, 50, 150, 50, 150, 0)
        g.ctx.line_to(150, -110); g.ctx.close_path()
        g.paint(g.lgrad(-150, 0, 150, 0, [(0, mix(col, RIND, .7)), (.45, mix(col, RIND, .25)), (1, mix(col, RIND, .85))]))
        g.ellipse(0, -110, 150, 42); g.fill(mix(col, '#FFFFFF', .2))
        g.ellipse(0, -110, 150, 42); g.stroke(mix(col, '#7A4A10', .4), 5)
        g.ctx.move_to(-150, -110); g.ctx.line_to(-150, 0); g.ctx.curve_to(-150, 50, 150, 50, 150, 0)
        g.ctx.line_to(150, -110); g.stroke(mix(col, '#7A4A10', .4), 5)
        g.ellipse(0, -110, 60, 16); g.stroke(mix(col, RIND, .5), 4, .6)


def cheese_window(g, x, y, R, t, spots=(), sizes=(), cracks=0.0, extra=None):
    """A round cutaway into the cheese paste: holes of given sizes at given spots."""
    with g.at(x, y):
        g.shadow(0, R + 10, R * .9, 16, .2)
        g.circle(0, 0, R); g.fill('#FFFFFF')
        cx = g.ctx
        cx.save(); g.circle(0, 0, R - 12); cx.clip()
        g.circle(0, 0, R); g.paint(g.rgrad(-R * .3, -R * .3, R * 1.4, [(0, CHEESE_L), (1, CHEESE)]))
        Rr = random.Random(9)
        for k in range(40):                                              # curd grain
            g.circle(Rr.uniform(-R, R), Rr.uniform(-R, R), Rr.uniform(3, 7)); g.fill('#FFF6D0', .5)
        if cracks > 0:                                                   # weak spots in the curd
            for (sx, sy) in spots:
                for j in range(3):
                    a0 = j * 2.1 + sx * .01
                    cx.move_to(sx, sy); cx.line_to(sx + math.cos(a0) * 34, sy + math.sin(a0) * 34)
                g.stroke('#D9A23A', 4, clamp(cracks * 2) * .8)
        for (sx, sy), r in zip(spots, sizes):
            hole(g, sx, sy, r)
        if extra:
            extra(g)
        cx.restore()
        g.circle(0, 0, R - 6); g.stroke('#E8D6BC', 12)


# ------------------------------------------------------------------ characters and props
def bacterium(g, x, y, r, t, rot=0.0, chomp=0.0, a=1.0, k=0):
    """A friendly rod-shaped bacterium (capsule) with dot eyes. chomp opens its mouth."""
    with g.at(x, y, 1, rot=rot + math.sin(t * 2 + k) * .08, alpha=a):
        L = r * 1.5
        g.rrect(-L, -r, 2 * L, 2 * r, r); g.paint(g.lgrad(0, -r, 0, r, [(0, '#7FE0D2'), (1, BUG)]))
        g.rrect(-L, -r, 2 * L, 2 * r, r); g.stroke(BUG_D, max(2, r * .1))
        g.rrect(-L + r * .4, -r * .7, L, r * .3, r * .15); g.fill('#FFFFFF', .35)
        for sd in (-1, 1):
            g.circle(L * .35 + sd * r * .32, -r * .15, r * .18); g.fill(INK)
        m = abs(math.sin(t * 8)) * chomp
        g.ellipse(L * .55, r * .38, r * .24, r * (.06 + .22 * m)); g.fill(INK)


def co2(g, x, y, r, a=1.0, rot=0.0):
    """Carbon dioxide: grey-black carbon between two red oxygens."""
    with g.at(x, y, 1, rot=rot, alpha=a):
        for sd in (-1, 1):
            g.circle(sd * r * 1.25, 0, r * .85); g.paint(g.rgrad(sd * r * 1.25 - r * .3, -r * .3, r * 1.2, [(0, '#FF8A80'), (1, RED)]))
        g.circle(0, 0, r); g.paint(g.rgrad(-r * .3, -r * .3, r * 1.3, [(0, '#6B6B6B'), (1, '#222222')]))


def acid_drop(g, x, y, r, a=1.0):
    g.droplet(x, y, r, '#7CC4EE', a=a)


def mouse(g, x, y, s, t):
    """A grey cartoon mouse sitting, facing right; (x, y) = feet."""
    with g.at(x, y, s):
        g.shadow(0, 0, 110, 14, .25)
        g.ctx.move_to(-90, -20); g.ctx.curve_to(-170, -10, -190, -90, -150, -120 + math.sin(t * 3) * 8); g.stroke('#E8A0A8', 8)
        g.ellipse(-10, -80, 95, 80); g.paint(g.rgrad(-30, -110, 120, [(0, '#C9CED6'), (1, '#8E99A6')]))
        g.ellipse(70, -150, 62, 54); g.paint(g.rgrad(50, -170, 80, [(0, '#D6DAE0'), (1, '#9AA6B2')]))
        for ex, ey in ((30, -205), (95, -210)):
            g.circle(ex, ey, 34); g.fill('#9AA6B2')
            g.circle(ex, ey, 22); g.fill('#F4B6C0')
        g.circle(130, -140, 12); g.fill('#F07A8A')
        g.circle(92, -160, 8); g.fill(INK)
        for k in (-1, 1):
            g.ctx.move_to(128, -138); g.ctx.line_to(175, -138 + k * 16); g.stroke('#6B7480', 3)
        g.ellipse(30, -10, 26, 12); g.fill('#F4B6C0')
        g.ellipse(-50, -10, 26, 12); g.fill('#F4B6C0')


def thermometer(g, x, y, s, level, col=RED):
    with g.at(x, y, s):
        g.rrect(-26, -220, 52, 250, 26); g.fill('#FFFFFF')
        g.rrect(-26, -220, 52, 250, 26); g.stroke(INK, 6)
        g.circle(0, 50, 44); g.fill(col)
        g.circle(0, 50, 44); g.stroke(INK, 6)
        h = 40 + 170 * clamp(level)
        g.rrect(-12, 30 - h, 24, h + 10, 12); g.fill(col)
        for k in range(5):
            g.ctx.move_to(26, -180 + k * 40); g.ctx.line_to(10, -180 + k * 40)
        g.stroke(INK, 4)


def magnifier(g, x, y, s, rot=-.6, inner=None):
    """Magnifier with lens radius 100*s; inner(g) draws the magnified view in lens-local coords."""
    with g.at(x, y, s, rot=rot):
        g.rrect(-16, 100, 32, 160, 14); g.fill(WOOD_D)
        g.rrect(-22, 92, 44, 30, 8); g.fill('#3A3F48')
    with g.at(x, y, s):
        if inner:
            g.ctx.save(); g.circle(0, 0, 96); g.ctx.clip()
            g.circle(0, 0, 100); g.fill('#FFFFFF')
            inner(g)
            g.ctx.restore()
        g.circle(0, 0, 100); g.stroke('#3A3F48', 16)
        g.ctx.arc(0, 0, 74, 3.6, 4.4); g.stroke('#FFFFFF', 9, .7)


def hay_strand(g, x, y, L, rot, w=10, a=1.0):
    with g.at(x, y, 1, rot=rot, alpha=a):
        g.ctx.move_to(-L / 2, 0); g.ctx.curve_to(-L / 6, -L * .05, L / 6, L * .05, L / 2, 0); g.stroke(HAY_D, w + 4)
        g.ctx.move_to(-L / 2, 0); g.ctx.curve_to(-L / 6, -L * .05, L / 6, L * .05, L / 2, 0); g.stroke(HAY, w)
        g.ctx.move_to(-L / 2 + 6, -w * .2); g.ctx.line_to(L / 2 - 10, -w * .2); g.stroke('#FFF0B0', max(1.5, w * .25), .7)


def speck(g, x, y, r, rot=0.0, a=1.0):
    """A tiny hay fragment."""
    with g.at(x, y, 1, rot=rot, alpha=a):
        pts = [(-r * 1.3, -r * .12), (-r * .4, -r * .3), (r * .9, -r * .22), (r * 1.35, r * .02), (r * .5, r * .28), (-r * 1.1, r * .2)]
        g.poly(pts); g.paint(g.lgrad(0, -r * .3, 0, r * .3, [(0, '#F7DC86'), (1, HAY)]))
        g.poly(pts); g.stroke(HAY_D, max(1.5, r * .1))
        g.ctx.move_to(-r * 1.1, 0); g.ctx.line_to(r * 1.1, -r * .05)
        g.ctx.move_to(-r * .6, r * .12); g.ctx.line_to(r * .7, r * .1); g.stroke(HAY_D, max(1, r * .05), .6)


def hay_bundle(g, x, y, s, t, a=1.0):
    """A tied bundle of hay, centre (x, y)."""
    Rr = random.Random(5)
    with g.at(x, y, s, alpha=a):
        g.shadow(0, 150, 220, 18, .2)
        for k in range(34):
            ang = Rr.uniform(-.35, .35) + math.sin(t * 1.5 + k) * .02
            L = Rr.uniform(300, 380)
            hay_strand(g, Rr.uniform(-40, 40), Rr.uniform(-30, 30), L, ang + math.pi / 2, w=Rr.uniform(7, 11))
        g.rrect(-70, -18, 140, 36, 14); g.fill('#C0392B')
        g.rrect(-70, -18, 140, 36, 14); g.stroke('#8E2A1F', 4)


def hay_bale(g, x, y, s):
    """A rectangular hay bale, base centre (x, y)."""
    with g.at(x, y, s):
        g.shadow(0, 0, 170, 14, .25)
        g.rrect(-160, -150, 320, 150, 18); g.paint(g.vgrad(-150, 0, [(0, '#F3D57A'), (1, '#D9A93E')]))
        Rr = random.Random(3)
        for k in range(46):
            px, py = Rr.uniform(-150, 150), Rr.uniform(-140, -10)
            ang = Rr.uniform(-.5, .5)
            g.ctx.move_to(px, py); g.ctx.line_to(px + math.cos(ang) * 40, py + math.sin(ang) * 10)
        g.stroke(HAY_D, 3, .6)
        for bx in (-70, 70):
            g.rrect(bx - 8, -152, 16, 154, 6); g.fill('#8E2A1F')
        g.rrect(-160, -150, 320, 150, 18); g.stroke('#B88A2A', 5)


def pail(g, x, y, s, t):
    """An open steel milk pail, base centre (x, y)."""
    with g.at(x, y, s):
        g.shadow(0, 0, 130, 14, .25)
        g.ctx.arc(0, -200, 120, math.pi, 0); g.stroke('#5B6573', 7)
        g.poly([(-120, -200), (120, -200), (95, 0), (-95, 0)])
        g.paint(g.lgrad(-120, 0, 120, 0, [(0, '#C7CED6'), (.45, '#F4F6F8'), (1, '#8E99A6')]))
        for yy in (-150, -50):
            g.ctx.move_to(-115 + (yy + 200) * .125, yy); g.ctx.line_to(115 - (yy + 200) * .125, yy); g.stroke('#8E99A6', 5)
        g.ellipse(0, -200, 120, 26); g.fill('#5B6573')
        g.ellipse(0, -196, 110, 20); g.fill(MILK)


def tank(g, x, y, s, t, shut=1.0):
    """A closed stainless milk tank with a pipe, base centre (x, y)."""
    with g.at(x, y, s):
        g.shadow(0, 0, 260, 20, .3)
        for lx in (-170, 170):
            g.rrect(lx - 14, -60, 28, 60, 8); g.fill('#5B6573')
        g.rrect(-250, -330, 500, 280, 120)
        g.paint(g.lgrad(-250, 0, 250, 0, [(0, '#AEB7C2'), (.4, '#F4F6F8'), (1, '#7A8794')]))
        g.rrect(-200, -300, 40, 200, 20); g.fill('#FFFFFF', .4)
        g.rrect(-250, -330, 500, 280, 120); g.stroke('#5B6573', 6)
        # lid on top: swings shut
        with g.at(-50, -330, 1, rot=-(1 - shut) * 1.1):
            g.rrect(0, -24, 100, 24, 10); g.fill('#7A8794')
            g.rrect(0, -24, 100, 24, 10); g.stroke('#5B6573', 4)
        # pipe from the left
        g.ctx.move_to(-420, -400); g.ctx.line_to(-260, -400); g.ctx.curve_to(-200, -400, -180, -380, -180, -320)
        g.stroke('#5B6573', 30);
        g.ctx.move_to(-420, -400); g.ctx.line_to(-260, -400); g.ctx.curve_to(-200, -400, -180, -380, -180, -320)
        g.stroke('#C7CED6', 18)
        g.circle(0, -190, 46); g.fill('#FFFFFF')
        g.circle(0, -190, 46); g.stroke('#5B6573', 5)
        g.text(0, -176, 'MILK', 28, INK)


def calendar(g, x, y, s, week):
    with g.at(x, y, s):
        g.shadow(0, 190, 170, 16, .2)
        g.rrect(-170, -170, 340, 350, 28); g.fill('#FFFFFF')
        g.rrect(-170, -170, 340, 350, 28); g.stroke('#E8D6BC', 6)
        g.ctx.save(); g.rrect(-170, -170, 340, 350, 28); g.ctx.clip()
        g.rrect(-170, -170, 340, 100, 0); g.fill(RED)
        g.ctx.restore()
        for rx in (-90, 90):
            g.rrect(rx - 10, -195, 20, 50, 10); g.fill('#5B6573')
        g.text(0, -100, 'WEEK', 50, '#FFFFFF')
        g.text(0, 120, str(week), 190, INK)


def chemist(g, x, y, h, t, arm=0.0, flask=True):
    """A faceless lab-coat silhouette holding a flask. (x, y) = feet."""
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
            if flask:
                with g.at(0, 250, 1, rot=-ang):
                    g.ctx.move_to(-14, -70); g.ctx.line_to(-14, -30); g.ctx.line_to(-55, 40); g.ctx.line_to(55, 40)
                    g.ctx.line_to(14, -30); g.ctx.line_to(14, -70); g.ctx.close_path(); g.fill('#E8F6FF', .9)
                    g.ctx.move_to(-38, 12); g.ctx.line_to(-55, 40); g.ctx.line_to(55, 40); g.ctx.line_to(38, 12)
                    g.ctx.close_path(); g.fill('#FFFFFF')
                    g.ctx.move_to(-14, -70); g.ctx.line_to(-14, -30); g.ctx.line_to(-55, 40); g.ctx.line_to(55, 40)
                    g.ctx.line_to(14, -30); g.ctx.line_to(14, -70); g.stroke(INK, 4)
        with g.at(-92, -420, 1, rot=.15):
            g.rrect(-24, 0, 48, 200, 24); g.fill('#EEF1F5')
            g.rrect(-24, 0, 48, 200, 24); g.stroke('#B8C0CA', 4)


def swiss_flag(g, x, y, sz, a=1.0):
    with g.at(x, y, 1, alpha=a):
        g.shadow(0, sz / 2 + 8, sz * .5, 12, .2)
        g.rrect(-sz / 2, -sz / 2, sz, sz, sz * .08); g.fill('#D52B1E')
        g.rrect(-sz * .1, -sz * .31, sz * .2, sz * .62, 2); g.fill('#FFFFFF')
        g.rrect(-sz * .31, -sz * .1, sz * .62, sz * .2, 2); g.fill('#FFFFFF')


def ct_ring(g, x, y, R, t, a=1.0):
    """A CT scanner ring seen face on (back half drawn here)."""
    with g.at(x, y, 1, alpha=a):
        g.circle(0, 0, R + 70); g.paint(g.lgrad(-R, -R, R, R, [(0, '#FFFFFF'), (1, '#C9D1DA')]))
        g.circle(0, 0, R + 70); g.stroke('#8E99A6', 6)
        g.circle(0, 0, R); g.fill('#2B3440')
        g.circle(0, 0, R); g.stroke('#8E99A6', 6)
        g.rrect(-40, -R - 58, 80, 30, 10); g.fill('#5CC8FF', .5 + .4 * math.sin(t * 6))


def jar(g, x, y, s, t):
    """A glass jar of hay flower powder with a flower and grass label, base centre (x, y)."""
    with g.at(x, y, s):
        g.shadow(0, 0, 130, 14, .25)
        g.rrect(-120, -330, 240, 330, 40); g.fill('#E8F6FF', .6)
        g.rrect(-112, -240, 224, 236, 34); g.paint(g.vgrad(-240, 0, [(0, '#D8C26A'), (1, '#A89040')]))
        Rr = random.Random(7)
        for k in range(40):
            g.circle(Rr.uniform(-100, 100), Rr.uniform(-230, -12), 3); g.fill('#7A9A3A', .6)
        g.rrect(-120, -330, 240, 330, 40); g.stroke('#9FC6DA', 6)
        g.rrect(-130, -380, 260, 60, 16); g.fill(WOOD)
        g.rrect(-130, -380, 260, 60, 16); g.stroke(WOOD_D, 4)
        g.rrect(-96, -200, 192, 140, 16); g.fill('#FFFFFF')
        g.rrect(-96, -200, 192, 140, 16); g.stroke('#E8D6BC', 4)
        for k, col in enumerate(('#F2C94C', '#E86A92', '#8E5BD9')):
            fx = -50 + k * 50
            g.ctx.move_to(fx, -80); g.ctx.line_to(fx, -125); g.stroke('#3FA34D', 4)
            for j in range(5):
                ang = j * math.tau / 5 + t * .5
                g.circle(fx + math.cos(ang) * 9, -132 + math.sin(ang) * 9, 7); g.fill(col)
            g.circle(fx, -132, 5); g.fill('#FFC94A')
        g.text(0, -168, 'HAY FLOWER', 22, INK)


def gavel(g, x, y, s, swing=0.0):
    """A judge's gavel above a sound block; swing 0..1 strikes."""
    with g.at(x, y, s):
        g.shadow(0, 10, 150, 14, .25)
        g.ellipse(0, 0, 130, 34); g.fill(WOOD_D)
        g.ellipse(0, -14, 130, 34); g.fill(WOOD)
        ang = lerp(.9, .05, swing)
        with g.at(140, -60, 1, rot=ang):
            g.rrect(-200, -12, 200, 24, 12); g.fill(WOOD)
            g.rrect(-200, -12, 200, 24, 12); g.stroke(WOOD_D, 4)
            g.rrect(-260, -60, 90, 120, 22); g.fill(WOOD_D)
            g.rrect(-275, -60, 18, 120, 8); g.fill('#E0B44A')
            g.rrect(-185, -60, 18, 120, 8); g.fill('#E0B44A')


def block(g, x, y, s, col='#F59A3A'):
    """A smooth block of hole-free cheese, base centre (x, y)."""
    with g.at(x, y, s):
        g.shadow(0, 4, 190, 16, .3)
        g.poly([(-180, 0), (140, 0), (140, -200), (-180, -200)]); g.paint(g.lgrad(-180, 0, 140, -200, [(0, mix(col, '#FFFFFF', .2)), (1, col)]))
        g.poly([(-180, -200), (140, -200), (190, -250), (-130, -250)]); g.fill(mix(col, '#FFFFFF', .4))
        g.poly([(140, 0), (190, -50), (190, -250), (140, -200)]); g.fill(mix(col, '#000000', .15))
        for poly in ([(-180, 0), (140, 0), (140, -200), (-180, -200)], [(-180, -200), (140, -200), (190, -250), (-130, -250)],
                     [(140, 0), (190, -50), (190, -250), (140, -200)]):
            g.poly(poly); g.stroke(mix(col, '#5A2A00', .45), 5)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: holey wedge, magnifier on a bacterium and hay, WHO DID THIS?
    counter_top(g, 1150)
    wedge(g, 400, 1150, 1.15, I.t)

    def inner(g):
        g.circle(0, 0, 100); g.paint(g.rgrad(-30, -30, 130, [(0, CHEESE_L), (1, CHEESE)]))
        hole(g, 10, 20, 52 + 4 * math.sin(I.t * 2))
        hay_strand(g, 10, 30, 70, -.4, w=7)
        bacterium(g, -50, -45, 22, I.t, rot=.3)
        for k in range(3):
            ph = (I.t * .6 + k / 3) % 1
            co2(g, -20 + ph * 30, -20 + ph * 30, 8, a=math.sin(ph * math.pi))
    magnifier(g, 720, 790, 1.35, rot=-.6, inner=inner)
    stamp(g, 360, 650, 'WHO DID THIS?', clamp(.6 + u * 2), rot=-.08, w=480, size=56)


def s1(g, u, I):          # not mice! cheesemakers call them eyes
    counter_top(g, 1150)
    mouse(g, 200, 1150, 1.25, I.t)
    x = I.at('mice', .5)
    if x > 0:
        with g.at(230, 1000, S(out_back(x))):
            g.circle(0, 0, 120); g.stroke(RED, 14, .9)
            g.cross(0, 0, 2.2, RED)
    e = I.at('eyes', .6)
    wedge(g, 650, 1150, .78, I.t, eyes=e)
    label(g, 650, 690, 'EYES', e, 180, RED, size=44)
    label(g, 240, 690, 'NOT MICE', x, 240, INK, size=36)


def s2(g, u, I):          # the real hole makers are tiny bacteria
    b = I.at('bacteria', .8)
    t0 = I.at('tiny', .6)

    def extra(g):
        Rr = random.Random(2)
        for k in range(7):
            q = clamp(max(b, t0) * 1.6 - k * .1)
            if q <= 0:
                continue
            bx = Rr.uniform(-170, 170) + math.sin(I.t + k) * 12
            by = Rr.uniform(-150, 150) + math.cos(I.t * .8 + k) * 10
            bacterium(g, bx, by, 26 * S(out_back(q)), I.t, rot=Rr.uniform(-1, 1), k=k)
    cheese_window(g, CX, 880, 270, I.t, spots=[(-150, 160), (170, -120)], sizes=[30, 24], extra=extra)
    label(g, CX, 1180, 'TINY BACTERIA', b, 340, BUG_D)
    label(g, 280, 640, 'HOLE MAKERS', I.at('real', .5), 300, INK, size=34)


def s3(g, u, I):          # as the cheese ripens somewhere warm
    # cellar shelves with wheels
    for sy in (820, 1100):
        g.rrect(110, sy, 560, 30, 10); g.fill(WOOD)
        g.rrect(110, sy, 560, 30, 10); g.stroke(WOOD_D, 4)
    for k, (wx, wy) in enumerate(((250, 820), (520, 820), (250, 1100), (520, 1100))):
        wheel(g, wx, wy, .72 + .02 * k)
    for px in (130, 650):
        g.rrect(px, 560, 20, 570, 8); g.fill(WOOD_D)
    w = I.at('warm', .8)
    thermometer(g, 820, 1030, 1.1, .35 + .35 * ease(w), ORANGE)
    if w > 0:
        g.glow(820, 900, 170, '#FFB347', .45 * w)
    label(g, 820, 1185, 'ABOUT 21°C', w, 230, ORANGE, size=32)
    label(g, 790, 640, 'WARM ROOM', w, 260, ORANGE, size=34)
    label(g, 390, 640, 'RIPENING', I.at('ripens', .5), 240, INK, size=34)


def s4(g, u, I):          # they snack on lactic acid from the milk
    sn = I.at('snack', 2.2)
    bacterium(g, 360, 890, 95, I.t, chomp=clamp(sn * 3), rot=0)
    Rr = random.Random(6)
    for k in range(6):
        ph = (I.t * .45 + k / 6) % 1
        sx = lerp(860, 560, ph)
        sy = 760 + Rr.uniform(0, 260) * (1 - ph) + 130 * ph
        a = clamp(sn * 3) * (1 - clamp((ph - .8) * 5))
        acid_drop(g, sx, sy, 34 * (1 - .5 * ph), a=a)
    # milk bottle source on the right
    with g.at(820, 1130, .9):
        g.shadow(0, 0, 80, 10, .2)
        g.ctx.move_to(-60, -200); g.ctx.line_to(-70, 0); g.ctx.line_to(70, 0); g.ctx.line_to(60, -200)
        g.ctx.curve_to(40, -230, 30, -260, 30, -280); g.ctx.line_to(-30, -280); g.ctx.curve_to(-30, -260, -40, -230, -60, -200)
        g.ctx.close_path(); g.fill('#FFFFFF')
        g.ctx.move_to(-60, -200); g.ctx.line_to(-70, 0); g.ctx.line_to(70, 0); g.ctx.line_to(60, -200)
        g.ctx.curve_to(40, -230, 30, -260, 30, -280); g.ctx.line_to(-30, -280); g.ctx.curve_to(-30, -260, -40, -230, -60, -200)
        g.ctx.close_path(); g.stroke('#9FC6DA', 6)
        g.rrect(-36, -300, 72, 26, 8); g.fill(BLUE)
        g.text(0, -80, 'MILK', 34, BLUE)
    label(g, 620, 640, 'LACTIC ACID', I.at('lactic', .5), 300, BLUE)


def s5(g, u, I):          # and give off carbon dioxide gas
    gv = I.at('give', 2.5)
    bacterium(g, 340, 930, 95, I.t, rot=-.05)
    for k in range(7):
        ph = (I.t * .4 + k / 7) % 1
        q = clamp(gv * 2 - k * .1)
        if q <= 0:
            continue
        ang = -.9 + (k * .37) % 1 * 1.1
        cx_ = 490 + math.cos(ang) * ph * 380 + math.sin(I.t * 2 + k) * 14
        cy_ = 900 + math.sin(ang) * ph * 330 + math.cos(I.t * 1.7 + k) * 12
        co2(g, cx_, cy_, 26 * (.7 + .3 * ph), a=q * math.sin(min(1, ph * 1.2) * math.pi * .95 + .1), rot=I.t + k)
    c = I.at('carbon', .5)
    label(g, CX, 1180, 'CARBON DIOXIDE', c, 380, INK)
    if c > 0:
        with g.at(720, 1010, S(out_back(c))):
            co2(g, 0, 0, 40)
            g.text(0, 110, 'CO2', 54, INK)


def s6(g, u, I):          # the gas collects at weak spots, puffing up bubbles
    spots = [(-120, -90), (110, -40), (-40, 120), (150, 150), (-170, 60)]
    wk = I.at('weak', .6)
    pf = I.at('puffing', 2.0)
    sizes = [lerp(4, 46 - 6 * k, ease(clamp(pf * 1.4 - k * .1))) * clamp(wk * 3) for k in range(len(spots))]

    def extra(g):
        Rr = random.Random(4)
        for k in range(14):                                              # gas drifting to the spots
            tx, ty = spots[k % len(spots)]
            ph = (I.t * .5 + k / 14) % 1
            sx, sy = Rr.uniform(-230, 230), Rr.uniform(-230, 230)
            co2(g, lerp(sx, tx, ph), lerp(sy, ty, ph), 9, a=(1 - ph) * .9)
    cheese_window(g, CX, 880, 280, I.t, spots=spots, sizes=sizes, cracks=wk, extra=extra)
    label(g, 270, 640, 'WEAK SPOTS', wk, 270, INK, size=34)
    label(g, CX, 1185, 'BUBBLES', I.at('bubbles', .5), 230, ORANGE)


def s7(g, u, I):          # that takes about four weeks
    week = 1 + min(3, int(u / .4))
    calendar(g, 270, 880, .95, week)
    q = clamp(u / 1.6)
    spots = [(-90, -70), (80, -60), (-30, 90), (110, 110), (-130, 70)]
    sizes = [lerp(6, 44 - 5 * k, ease(q)) for k in range(5)]
    cheese_window(g, 700, 880, 220, I.t, spots=spots, sizes=sizes)
    label(g, CX, 1185, 'ABOUT 4 WEEKS', I.at('four', .5), 340, RED)


def s8(g, u, I):          # but why do holes start where they do?
    counter_top(g, 1150)
    wedge(g, 470, 1150, 1.05, I.t)
    w = I.at('why', .6)
    for k, (hx, hy) in enumerate(((-110, -62), (40, -110), (130, -60))):
        q = clamp(w * 2 - k * .3)
        if q <= 0:
            continue
        px, py = 470 + hx * 1.05, 1150 + hy * 1.05
        bob = math.sin(I.t * 4 + k) * 8
        g.ctx.move_to(px, py - 30); g.ctx.line_to(px, py - 120 + bob); g.stroke(ORANGE, 6, q * .8, dash=[8, 8])
        g.qmark(px, py - 150 + bob, 90 * S(out_back(q)), RED)
    g.qmark(820, 760, 200 * S(out_back(I.at('start', .6))), ORANGE)
    label(g, 300, 660, 'WHY HERE?', I.at('where', .5), 250, RED)


def s9(g, u, I):          # in 2015, Swiss scientists found a surprise
    counter_top(g, 1160)
    sc = I.at('scientists', .6)
    chemist(g, 200, 1160, 500, I.t, arm=sc * .5)
    chemist(g, 400, 1160, 460, I.t + 1, arm=0, flask=False)
    swiss_flag(g, 740, 760, 190 * S(out_back(I.at('swiss', .5))))
    label(g, 740, 940, '2015', I.at('twenty', .5), 180, RED, size=44)
    sp = I.at('surprise', .7)
    if sp > 0:
        for k in range(6):
            ang = k * math.tau / 6 + I.t
            g.sparkle(740 + math.cos(ang) * 120 * sp, 1080 + math.sin(ang) * 50 * sp, 20 * sp, '#FFC94A', a=sp)
        stamp(g, 720, 1060, 'SURPRISE!', sp, rot=-.1, w=330, size=52)


def s10(g, u, I):         # tiny bits of hay!
    h = I.at('hay', .7)
    hay_bundle(g, CX, 870, S(lerp(.5, 1.25, out_back(max(h, clamp(u * 2) * .5)))), I.t)
    Rr = random.Random(8)
    for k in range(12):
        ph = (I.t * .3 + k / 12) % 1
        speck(g, Rr.uniform(150, 830), lerp(1150, 600, ph), Rr.uniform(8, 16), rot=I.t + k, a=math.sin(ph * math.pi) * h)
    label(g, CX, 640, 'HAY!', h, 170, ORANGE, size=46)


def s11(g, u, I):         # hay dust from the barn drifts into the milk
    W, Hh = 800, 600
    x0, y0 = CX, 870
    with g.at(x0, y0):
        g.shadow(0, Hh / 2 + 10, W * .45, 16, .2)
        g.rrect(-W / 2, -Hh / 2, W, Hh, 34); g.fill('#FFFFFF')
        cx = g.ctx
        cx.save(); g.rrect(-W / 2 + 12, -Hh / 2 + 12, W - 24, Hh - 24, 26); cx.clip()
        g.rrect(-W / 2, -Hh / 2, W, Hh, 0); g.fill('#B8432F')
        for k in range(9):
            g.ctx.move_to(-W / 2 + k * 100, -Hh / 2); g.ctx.line_to(-W / 2 + k * 100, Hh / 2)
        g.stroke('#8E2A1F', 5)
        g.rrect(-W / 2, Hh / 2 - 90, W, 90, 0); g.fill('#C9A46A')
        for k in range(8):
            hay_strand(g, -W / 2 + 40 + k * 95, Hh / 2 - 60 + (k % 2) * 20, 90, .3 * (k % 3 - 1), w=7, a=.8)
        hay_bale(g, -210, Hh / 2 - 60, .95)
        pail(g, 210, Hh / 2 - 60, .95, I.t)
        d = I.at('drifts', 1.0)
        Rr = random.Random(12)
        for k in range(16):
            ph = (I.t * .35 + k / 16) % 1
            sx, sy = -210 + Rr.uniform(-120, 120), 90 + Rr.uniform(-20, 40)
            tx, ty = 210 + Rr.uniform(-80, 80), 70
            px = lerp(sx, tx, ph)
            py = lerp(sy, ty, ph) - math.sin(ph * math.pi) * 230
            speck(g, px, py, 9, rot=I.t * 2 + k, a=clamp(.35 + d) * math.sin(ph * math.pi))
        cx.restore()
        g.rrect(-W / 2 + 12, -Hh / 2 + 12, W - 24, Hh - 24, 26); g.stroke('#E8D6BC', 6)
    label(g, 290, 1185, 'BARN', I.at('barn', .5), 170, RED, size=36)
    label(g, 690, 1185, 'MILK', I.at('milk', .5), 170, BLUE, size=36)


def s12(g, u, I):         # each speck holds tiny air bubbles where holes start
    R0 = 270
    ai = I.at('air', .8)
    st = I.at('where', 1.4)
    with g.at(CX, 880):
        g.shadow(0, R0 + 10, R0 * .9, 16, .2)
        g.circle(0, 0, R0); g.fill('#FFFFFF')
        cx = g.ctx
        cx.save(); g.circle(0, 0, R0 - 12); cx.clip()
        g.circle(0, 0, R0); g.paint(g.rgrad(-60, -60, R0 * 1.4, [(0, CHEESE_L), (1, CHEESE)]))
        if st > 0:
            hole(g, 0, 0, lerp(40, 190, ease(st)))
        with g.at(0, 0, S(lerp(1, .7, ease(st)))):
            with g.at(0, 0, 1, rot=-.2 + math.sin(I.t) * .04):          # a chopped bit of hay straw
                pts = [(-160, -34), (-120, -44), (140, -40), (170, -22), (150, -4), (168, 18), (130, 40), (-130, 42), (-150, 20), (-172, 6)]
                g.poly(pts); g.paint(g.lgrad(0, -44, 0, 42, [(0, '#FBE6A0'), (.5, HAY), (1, '#C9982E')]))
                for yy in (-22, -4, 16, 30):
                    g.ctx.move_to(-140, yy); g.ctx.line_to(140, yy + 2)
                g.stroke(HAY_D, 3, .55)
                g.poly(pts); g.stroke(HAY_D, 5)
            for k, (bx, by, br) in enumerate(((-60, -30, 18), (20, -40, 14), (70, 10, 20), (-20, 30, 12), (-90, 20, 10))):
                q = clamp(ai * 2 - k * .15)
                if q > 0:
                    r = br * S(out_back(q)) * (1 + .08 * math.sin(I.t * 4 + k))
                    g.circle(bx, by, r); g.fill('#FFFFFF', .85)
                    g.circle(bx, by, r); g.stroke('#1F6FA8', 3, .7)
        cx.restore()
        g.circle(0, 0, R0 - 6); g.stroke('#E8D6BC', 12)
    label(g, 290, 640, 'TINY AIR', ai, 220, BLUE, size=36)
    label(g, CX, 1185, 'HOLE STARTER', I.at('holes', .5), 320, RED, size=36)


def s13(g, u, I):         # modern milking machines keep milk sealed and clean
    counter_top(g, 1160)
    sh = I.at('sealed', .6)
    tank(g, 560, 1160, .95, I.t, shut=sh)
    Rr = random.Random(14)
    for k in range(8):                                               # specks bounce off the closed tank
        ph = (I.t * .4 + k / 8) % 1
        px = 400 + Rr.uniform(0, 380)
        top = 1160 - 330 * .95 - 40
        py = lerp(560, top, min(1, ph * 1.6))
        if ph > .62:
            py = top - (ph - .62) * 300
            px += (ph - .62) * (200 if k % 2 else -200)
        speck(g, px, py, 9, rot=k + I.t, a=.9 * math.sin(ph * math.pi))
    cl = I.at('clean', .6)
    for k in range(4):
        if cl > 0:
            g.sparkle(380 + k * 120, 920 + (k % 2) * 60, 24 * cl, '#FFFFFF', a=cl)
    label(g, 290, 640, 'SEALED', sh, 210, INK, size=36)
    stamp(g, 720, 660, 'CLEAN', cl, rot=-.1, w=260, size=58)


def s14(g, u, I):         # so fewer specks got in, and fewer holes formed
    counter_top(g, 1160)
    fw = I.at('formed', .8)
    wedge(g, 290, 1140, .7, I.t)
    wedge(g, 720, 1140, .7, I.t, n=3, grow=lerp(1, .7, ease(fw)))
    label(g, 280, 1195, 'BEFORE', 1.0, 200, INK, size=34)
    label(g, 720, 1195, 'NOW', 1.0, 160, RED, size=34)
    sp = I.at('specks', .6)
    for k in range(5):
        a = sp * (1 - .8 * clamp(I.at('fewer', .6, ) * 1.0)) if k > 1 else sp
        speck(g, 640 + k * 50, 820 + (k % 2) * 30, 14, rot=k, a=a)
    stamp(g, CX, 660, 'FEWER HOLES', I.at('holes', .5), rot=-.1, w=400, size=52)


def s15(g, u, I):         # add a little hay dust back, and the holes return
    R0 = 200
    hy = I.at('hay', 1.2)
    rt = I.at('return', 1.2)
    ct_ring(g, CX, 880, R0 + 16, I.t)
    with g.at(CX, 880):
        cx = g.ctx
        cx.save(); g.circle(0, 0, R0); cx.clip()
        g.rrect(-R0, -R0, 2 * R0, 2 * R0, 0); g.paint(g.rgrad(0, 0, R0, [(0, CHEESE_L), (1, CHEESE_D)]))
        spots = [(-90, -70, 36), (60, -90, 28), (0, 15, 42), (-105, 80, 26), (100, 70, 32), (35, 140, 18)]
        for k, (sx, sy, r) in enumerate(spots):
            hole(g, sx, sy, r * ease(clamp(rt * 1.6 - k * .1)))
            if hy > 0:
                speck(g, sx, sy - 70 * (1 - ease(clamp(hy * 1.5 - k * .08))), 9, rot=k, a=clamp(hy * 2) * (1 - rt * .6))
        scan = ((I.t * .8) % 1) * 2 * R0 - R0
        g.rrect(-R0, scan - 3, 2 * R0, 6, 3); g.fill('#5CC8FF', .8)
        g.glow(0, scan, 80, '#5CC8FF', .25)
        cx.restore()
    label(g, 250, 640, 'A PINCH OF HAY', hy, 330, ORANGE, size=32)
    label(g, CX, 1185, 'CT SCAN', 1.0 if u > .3 else clamp(u * 3), 200, INK, size=34)
    if rt > 0:
        with g.at(830, 1060, S(out_back(rt))):
            g.circle(0, 0, 70); g.fill(GREEN_OK)
            g.check(0, 0, 1.1, '#FFFFFF')
    label(g, 760, 640, 'HOLES BACK!', rt, 280, GREEN_OK, size=34)


def s16(g, u, I):         # now Emmental makers may add hay flower powder
    counter_top(g, 1160)
    wheel(g, 210, 1160, .8)
    jar(g, 480, 1160, 1.15, I.t)
    sw = I.at('may', .35)
    sw = sw if I.since('may') < .6 else lerp(1, 0, clamp((I.since('may') - .6) * 2))
    gavel(g, 770, 1130, 1.0, swing=sw)
    label(g, 480, 640, 'HAY FLOWER POWDER', I.at('hay', .5), 420, ORANGE, size=34)
    ok = I.at('powder', .6)
    if ok > 0:
        with g.at(790, 840, S(out_back(ok))):
            g.circle(0, 0, 80); g.fill(GREEN_OK)
            g.check(0, 0, 1.3, '#FFFFFF')
    label(g, 210, 900, 'EMMENTAL', I.at('emmental', .5), 220, INK, size=32)


def s17(g, u, I):         # do you like cheese with big holes, or none at all?
    counter_top(g, 1160)
    bh = I.at('big', .5)
    nn = I.at('none', .5)
    with g.at(250, 1160, S(lerp(.8, 1, out_back(bh)))):
        wedge(g, 0, 0, .58, I.t)
    with g.at(760, 1160, S(lerp(.8, 1, out_back(nn)))):
        block(g, 0, 0, .65)
    mascots.draw(g, 'chef', 520, 1130, 190, I.t, 'think')
    label(g, 250, 650, 'BIG HOLES', bh, 240, ORANGE, size=34)
    label(g, 760, 650, 'NO HOLES', nn, 230, RED, size=34)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17])}
