"""The Food Files #19: vanilla is pollinated by hand (Edmond Albius, 1841). Warm kitchen. Visual zone y 520-1180, centre x 490."""
import math
import random

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, mix

CX = 490
INK = '#3A1608'
RED = '#E6392B'
ORANGE = '#FF8A1F'
GOLD = '#F2B84B'
GREEN_OK = '#3FA35A'
LEAF = '#4E9A3A'
LEAF_D = '#2F6B24'
LEAF_L = '#86C866'
PET = '#EEF0A8'
PET_D = '#B9BF58'
LIP = '#FAF5C0'
THROAT = '#F2C94C'
POD_G = '#6FAE3F'
POD_B = '#3B2414'
SIL = '#2B2230'
SHIRT = '#F4E6CF'
PANTS = '#8A6A4A'
WOOD = '#B07A45'
WOOD_D = '#7A4A22'
BAMBOO = '#D9B46A'
SKY = '#DDF1FB'
SEA = '#8FD0EA'
GREY = '#8E99A6'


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


def tag(g, x, y, text, p, w=200, col=RED, size=44):
    """A year tag: a small rounded card with a hole and string."""
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p)), rot=-.06):
        g.shadow(0, 50, w * .45, 10, .2)
        g.rrect(-w / 2, -42, w, 84, 18); g.fill(col)
        g.circle(-w / 2 + 22, 0, 8); g.fill('#FFFFFF')
        g.text(10, 16, text, size, '#FFFFFF')


def counter_top(g, y=1100):
    g.rrect(90, y, 800, 70, 24); g.paint(g.vgrad(y, y + 70, [(0, '#C98A52'), (1, '#9A6436')]))


# ------------------------------------------------------------------ plants
def leaf(g, x, y, L, rot, col=LEAF):
    """A fleshy oblong vanilla leaf, attached at (x, y), pointing along rot."""
    w = L * .32
    with g.at(x, y, 1, rot=rot):
        g.ctx.move_to(0, 0); g.ctx.curve_to(L * .2, -w, L * .8, -w * 1.05, L, 0)
        g.ctx.curve_to(L * .8, w * 1.05, L * .2, w, 0, 0)
        g.paint(g.lgrad(0, -w, 0, w, [(0, mix(col, '#FFFFFF', .25)), (1, col)]))
        g.ctx.move_to(0, 0); g.ctx.curve_to(L * .2, -w, L * .8, -w * 1.05, L, 0)
        g.ctx.curve_to(L * .8, w * 1.05, L * .2, w, 0, 0); g.stroke(LEAF_D, 3)
        g.ctx.move_to(L * .06, 0); g.ctx.curve_to(L * .4, -2, L * .7, -2, L * .92, 0); g.stroke(LEAF_D, 2.5, .6)


def stem(g, pts, w=16):
    g.smooth(pts); g.stroke(LEAF_D, w + 6)
    g.smooth(pts); g.stroke(LEAF, w)
    g.smooth(pts); g.stroke(LEAF_L, max(2, w * .25), .6)


def orchid(g, x, y, s, t=0.0, open_=1.0, rot=0.0, a=1.0, wilt=0.0):
    """Vanilla orchid flower seen from the front: five narrow pale tepals and a rolled lip around the column."""
    if open_ <= 0 or a <= 0:
        return
    o = clamp(open_)
    col = mix(PET, '#C9B27A', wilt)
    with g.at(x, y, S(s), rot=rot + math.sin(t * 1.3) * .03, alpha=a):
        for ang in (-math.pi / 2, -.25, math.pi + .25, .95, math.pi - .95):
            L = lerp(40, 150, o) * (1 - .25 * wilt)
            w = lerp(14, 28, o)
            with g.at(0, 0, 1, rot=ang + wilt * .5):
                g.ctx.move_to(0, 0); g.ctx.curve_to(L * .3, -w, L * .75, -w * .8, L, 0)
                g.ctx.curve_to(L * .75, w * .8, L * .3, w, 0, 0)
                g.paint(g.lgrad(0, -w, L, w, [(0, mix(col, '#FFFFFF', .3)), (1, col)]))
                g.ctx.move_to(0, 0); g.ctx.curve_to(L * .3, -w, L * .75, -w * .8, L, 0)
                g.ctx.curve_to(L * .75, w * .8, L * .3, w, 0, 0); g.stroke(PET_D, 3)
                g.ctx.move_to(L * .1, 0); g.ctx.line_to(L * .85, 0); g.stroke(PET_D, 2, .5)
        r = lerp(30, 70, o) * (1 - .2 * wilt)
        # ruffled lip (trumpet), seen end-on
        pts = []
        for k in range(24):
            ang = k * math.tau / 24
            rr = r * (1 + .07 * math.sin(k * 3 + t * .5))
            pts.append((math.cos(ang) * rr, 14 + math.sin(ang) * rr * .92))
        g.smooth(pts, close=True); g.paint(g.rgrad(0, 14, r * 1.1, [(0, THROAT), (.45, '#F8E27A'), (1, mix(LIP, '#C9B27A', wilt))]))
        g.smooth(pts, close=True); g.stroke(PET_D, 3)
        for k in range(7):
            ang = math.pi * .25 + k * math.pi * .5 / 6
            g.ctx.move_to(math.cos(ang) * r * .2, 14 + math.sin(ang) * r * .2)
            g.ctx.line_to(math.cos(ang) * r * .7, 14 + math.sin(ang) * r * .65)
        g.stroke('#E0A93A', 2.5, .7)
        # column at the top of the throat
        g.ellipse(0, 14 - r * .35, r * .22, r * .3); g.paint(g.lgrad(0, -r * .6, 0, 0, [(0, '#FFFFFF'), (1, '#E6EBC4')]))
        g.ellipse(0, 14 - r * .35, r * .22, r * .3); g.stroke(PET_D, 2)


def pod(g, x, y, L, rot=math.pi / 2, cured=False, w=None, a=1.0):
    """A vanilla pod hanging from (x, y) along rot. Green when fresh, dark and wrinkled when cured."""
    w = w or L * .09
    with g.at(x, y, 1, rot=rot, alpha=a):
        cx = g.ctx
        cx.move_to(0, 0); cx.curve_to(L * .3, w * .25, L * .7, w * .25, L, 0)
        g.stroke(POD_B if cured else '#3F7A22', w + 4)
        cx.move_to(0, 0); cx.curve_to(L * .3, w * .25, L * .7, w * .25, L, 0)
        g.stroke('#5A3620' if cured else POD_G, w)
        cx.move_to(L * .08, -w * .18); cx.curve_to(L * .35, 0, L * .65, 0, L * .9, -w * .18)
        g.stroke('#8A5A38' if cured else '#B6E07A', max(2, w * .22), .7)
        if cured:
            for k in range(6):
                px = L * (.15 + k * .13)
                cx.move_to(px, -w * .4); cx.line_to(px + 8, w * .3)
            g.stroke('#24140A', 2, .6)


def bean_bundle(g, x, y, s, t=0.0):
    """Cured vanilla beans lying in a bundle tied with string, centre (x, y)."""
    with g.at(x, y, s):
        g.shadow(0, 20, 200, 14, .25)
        for k in range(6):
            pod(g, -190, -26 + k * 10, 380 + (k % 3) * 12, rot=(k - 2.5) * .025, cured=True, w=20)
        g.rrect(-18, -44, 36, 90, 10); g.fill('#E8D6BC')
        g.rrect(-18, -44, 36, 90, 10); g.stroke('#B89A70', 3)


def column_window(g, x, y, R, t, lift=0.0, press=0.0, bounce=False, stick=0.0, thumb=0.0):
    """A round close-up of the flower's column: pollen cap on top, the flap (rostellum), the sticky stigma below."""
    with g.at(x, y):
        g.shadow(0, R + 12, R * .85, 16, .2)
        g.circle(0, 0, R); g.fill('#FFFFFF')
        cx = g.ctx
        cx.save(); g.circle(0, 0, R - 12); cx.clip()
        g.circle(0, 0, R); g.paint(g.rgrad(0, 40, R * 1.2, [(0, '#FFF9D8'), (1, '#F3E79A')]))
        # lip petal backdrop
        for k in range(5):
            g.ctx.move_to(-R + k * 30, R); g.ctx.curve_to(-R * .6 + k * 40, R * .2, -R * .3 + k * 40, -R * .2, -R * .5 + k * 60, -R)
        g.stroke('#EBD77A', 4, .5)
        # column body
        g.rrect(-70, -20, 140, R + 40, 60); g.paint(g.lgrad(-70, 0, 70, 0, [(0, '#E6EDC6'), (.45, '#FFFFFF'), (1, '#CFDCA6')]))
        g.rrect(-70, -20, 140, R + 40, 60); g.stroke(PET_D, 4)
        # stigma: sticky shiny pad
        g.ellipse(0, 40, 56, 30); g.paint(g.rgrad(-15, 30, 60, [(0, '#F7FFD8'), (.5, '#C8E07A'), (1, '#9CC04A')]))
        g.ellipse(0, 40, 56, 30); g.stroke('#7FA23A', 4)
        g.ellipse(-18, 30, 16, 7); g.fill('#FFFFFF', .8)
        # anther cap on top holding the pollen
        g.ctx.move_to(-80, -70); g.ctx.curve_to(-80, -150, 80, -150, 80, -70); g.ctx.close_path()
        g.paint(g.lgrad(0, -150, 0, -70, [(0, '#F7E08A'), (1, '#E3B23C')]))
        g.ctx.move_to(-80, -70); g.ctx.curve_to(-80, -150, 80, -150, 80, -70); g.ctx.close_path(); g.stroke('#B8862A', 4)
        # pollen ball: tries to drop (bounce) or gets pressed onto the stigma
        py = lerp(-58, 28, ease(press))
        if bounce:
            py += abs(math.sin(t * 5)) * -14
        pr = 26 * (1 - .25 * ease(press))
        g.circle(0, py, pr); g.paint(g.rgrad(-8, py - 8, pr * 1.4, [(0, '#FFF2A0'), (1, '#F2A81E')]))
        g.circle(0, py, pr); g.stroke('#B8762A', 3)
        # the flap, hinged on the left, between pollen and stigma
        with g.at(-78, -14, 1, rot=-1.25 * ease(lift)):
            g.ctx.move_to(0, -8); g.ctx.curve_to(50, -22, 110, -20, 156, -6); g.ctx.line_to(156, 10)
            g.ctx.curve_to(110, 0, 50, 4, 0, 10); g.ctx.close_path()
            g.paint(g.lgrad(0, -20, 0, 10, [(0, '#FFFFFF'), (1, '#E9E2C4')]))
            g.ctx.move_to(0, -8); g.ctx.curve_to(50, -22, 110, -20, 156, -6); g.ctx.line_to(156, 10)
            g.ctx.curve_to(110, 0, 50, 4, 0, 10); g.ctx.close_path(); g.stroke('#B9A77A', 3)
        if stick > 0:                                                    # a thin bamboo stick slides in from the right
            tip_x = lerp(R + 40, 70, ease(stick))
            ang = -1.25 * ease(lift)
            tx = -78 + math.cos(ang) * 120
            ty = -14 + math.sin(ang) * 120 + 14
            tip_x = max(tip_x, tx) if lift > 0 else tip_x
            tip_y = ty if lift > 0 else 6
            g.ctx.move_to(tip_x, tip_y); g.ctx.line_to(tip_x + 420, tip_y + 240); g.stroke('#A88440', 16)
            g.ctx.move_to(tip_x, tip_y); g.ctx.line_to(tip_x + 420, tip_y + 240); g.stroke(BAMBOO, 10)
        if thumb > 0:                                                    # a thumb comes down from the top right
            k = ease(thumb)
            ty = lerp(-R - 260, py - pr - 4, k)
            with g.at(lerp(140, 6, k), ty, 1, rot=.12):
                g.rrect(-60, -260, 120, 280, 60); g.fill(SIL)
                g.rrect(-42, -10, 84, 18, 9); g.fill('#4A3F52')
                g.ctx.move_to(-40, -60); g.ctx.curve_to(-40, -10, 40, -10, 40, -60); g.stroke('#4A3F52', 4)
        cx.restore()
        g.circle(0, 0, R - 6); g.stroke('#E8D6BC', 12)


# ------------------------------------------------------------------ people (faceless silhouettes)
def boy(g, x, y, h, t, arm=0.0, stick=False, a=1.0, sleeves=True):
    """A faceless silhouette of a boy in a loose shirt and rolled trousers. (x, y) = feet. arm raises the right arm."""
    s = h / 600
    with g.at(x, y, s, alpha=a):
        g.shadow(0, 0, 120, 18, .25)
        for lx in (-36, 36):
            g.rrect(lx - 22, -190, 44, 190, 20); g.fill(SIL)
            g.ellipse(lx + (8 if lx > 0 else -8), -6, 34, 14); g.fill(SIL)
        g.rrect(-74, -300, 148, 170, 30); g.fill(PANTS)
        g.rrect(-74, -300, 148, 170, 30); g.stroke(mix(PANTS, '#000000', .3), 4)
        g.ctx.move_to(0, -250); g.ctx.line_to(0, -140); g.stroke(mix(PANTS, '#000000', .3), 4)
        # shirt
        g.ctx.move_to(-90, -280); g.ctx.curve_to(-100, -380, -90, -440, -60, -470)
        g.ctx.line_to(60, -470); g.ctx.curve_to(90, -440, 100, -380, 90, -280); g.ctx.close_path()
        g.paint(g.lgrad(-100, 0, 100, 0, [(0, '#FFFFFF'), (1, SHIRT)]))
        g.ctx.move_to(-90, -280); g.ctx.curve_to(-100, -380, -90, -440, -60, -470)
        g.ctx.line_to(60, -470); g.ctx.curve_to(90, -440, 100, -380, 90, -280); g.ctx.close_path(); g.stroke('#C9B48E', 4)
        g.poly([(-26, -470), (26, -470), (0, -430)]); g.fill(SIL)
        g.rrect(-22, -505, 44, 44, 12); g.fill(SIL)
        g.blob(0, -560, 72, SIL)
        # left arm down
        with g.at(-78, -450, 1, rot=.12):
            g.rrect(-22, 0, 44, 90, 20); g.fill(SHIRT)
            g.rrect(-22, 0, 44, 90, 20); g.stroke('#C9B48E', 3)
            g.rrect(-17, 80, 34, 100, 17); g.fill(SIL)
            g.circle(0, 186, 22); g.fill(SIL)
        # right arm: raises
        ang = -.12 - arm * 1.9 + math.sin(t * 3) * .04 * arm
        with g.at(78, -450, 1, rot=ang):
            g.rrect(-22, 0, 44, 90, 20); g.fill(SHIRT)
            g.rrect(-22, 0, 44, 90, 20); g.stroke('#C9B48E', 3)
            g.rrect(-17, 80, 34, 100, 17); g.fill(SIL)
            g.circle(0, 186, 22); g.fill(SIL)
            if stick:
                g.ctx.move_to(0, 186); g.ctx.line_to(0, 330); g.stroke('#A88440', 10)
                g.ctx.move_to(0, 186); g.ctx.line_to(0, 330); g.stroke(BAMBOO, 6)


def hand_stick(g, x, y, s, rot=0.0):
    """A silhouette hand holding a thin bamboo stick pointing up-left; (x, y) = stick tip."""
    with g.at(x, y, s, rot=rot):
        g.ctx.move_to(0, 0); g.ctx.line_to(110, 110); g.stroke('#A88440', 11)
        g.ctx.move_to(0, 0); g.ctx.line_to(110, 110); g.stroke(BAMBOO, 7)
        with g.at(130, 130, 1, rot=-.8):
            g.rrect(-34, -26, 68, 120, 30); g.fill(SIL)
            g.rrect(-50, -10, 30, 60, 15); g.fill(SIL)
            g.rrect(-28, 80, 56, 110, 20); g.fill(SHIRT)


# ------------------------------------------------------------------ places and props
def window_card(g, x0, y0, x1, y1, sky=SKY, ground=None, gy=None, sea=False):
    g.shadow((x0 + x1) / 2, y1 + 8, (x1 - x0) * .45, 18, .2)
    g.rrect(x0, y0, x1 - x0, y1 - y0, 36); g.fill('#FFFFFF')
    g.ctx.save(); g.rrect(x0 + 10, y0 + 10, x1 - x0 - 20, y1 - y0 - 20, 28); g.ctx.clip()
    g.rrect(x0, y0, x1 - x0, y1 - y0, 0); g.paint(g.vgrad(y0, y1, [(0, sky), (1, mix(sky, '#FFFFFF', .5))]))
    if sea:
        g.rrect(x0, gy, x1 - x0, y1 - gy, 0); g.paint(g.vgrad(gy, y1, [(0, SEA), (1, '#5DB5D8')]))
    elif ground:
        g.rrect(x0, gy, x1 - x0, y1 - gy, 0); g.fill(ground)


def window_end(g, x0, y0, x1, y1):
    g.ctx.restore()
    g.rrect(x0 + 5, y0 + 5, x1 - x0 - 10, y1 - y0 - 10, 32); g.stroke('#E8D6BC', 10)


def island(g, x, y, s, t, plants=0.0):
    """Green volcanic island sitting in the sea at (x, y)."""
    with g.at(x, y, s):
        g.ctx.move_to(-260, 0); g.ctx.curve_to(-200, -80, -110, -120, -60, -210); g.ctx.line_to(-20, -230)
        g.ctx.line_to(20, -228); g.ctx.curve_to(70, -150, 190, -90, 260, 0); g.ctx.close_path()
        g.paint(g.vgrad(-230, 0, [(0, '#7FB05A'), (1, '#4E8A3A')]))
        g.ctx.move_to(-60, -210); g.ctx.line_to(-20, -230); g.ctx.line_to(20, -228); g.ctx.line_to(0, -200); g.ctx.close_path()
        g.fill('#8A6A4A')
        g.ellipse(0, 0, 270, 18); g.fill('#F3DFA2')
        for k, px in enumerate((-140, -70, 60, 140)):
            q = clamp(plants * 1.8 - k * .2)
            if q <= 0:
                continue
            with g.at(px, -70 + abs(px) * .25, S(out_back(q))):
                g.rrect(-4, -60, 8, 60, 4); g.fill(WOOD_D)
                stem(g, [(0, 0), (-10, -30), (8, -50), (-4, -70)], 6)
                leaf(g, -4, -40, 34, -2.6)
                leaf(g, 4, -55, 34, -.5)


def ship(g, x, y, s, t):
    """A small sailing ship, waterline centre (x, y)."""
    with g.at(x, y + math.sin(t * 2) * 5, s, rot=math.sin(t * 1.6) * .04):
        g.ctx.move_to(-150, -40); g.ctx.line_to(150, -40); g.ctx.line_to(110, 20); g.ctx.line_to(-120, 20); g.ctx.close_path()
        g.paint(g.vgrad(-40, 20, [(0, '#9A6436'), (1, '#6A4020')]))
        g.ctx.move_to(-150, -40); g.ctx.line_to(150, -40); g.stroke('#4A2A12', 6)
        for mx, hgt in ((-40, 220), (60, 180)):
            g.rrect(mx - 5, -40 - hgt, 10, hgt, 4); g.fill('#5A3A1A')
            g.ctx.move_to(mx + 8, -30 - hgt); g.ctx.curve_to(mx + 90, -20 - hgt * .7, mx + 90, -70 - hgt * .3, mx + 8, -60)
            g.ctx.close_path(); g.fill('#FFF8E6')
            g.ctx.move_to(mx + 8, -30 - hgt); g.ctx.curve_to(mx + 90, -20 - hgt * .7, mx + 90, -70 - hgt * .3, mx + 8, -60)
            g.ctx.close_path(); g.stroke('#C9B48E', 3)


def trellis_vine(g, x, y, h, t, flowers=(), pods=(), drop=0.0, seed=1):
    """A wooden post with a vanilla vine climbing it; base (x, y). flowers/pods: lists of (fraction up, side)."""
    Rr = random.Random(seed)
    g.shadow(x, y, 60, 10, .2)
    g.rrect(x - 12, y - h, 24, h, 8); g.paint(g.lgrad(x - 12, 0, x + 12, 0, [(0, WOOD), (1, WOOD_D)]))
    pts = [(x + 26 * math.sin(k * 1.3 + seed), y - h * k / 6) for k in range(7)]
    stem(g, pts, 10)
    for k in range(1, 6):
        side = 1 if k % 2 else -1
        leaf(g, pts[k][0], pts[k][1], 70 + Rr.uniform(-8, 8), (-.4 if side > 0 else math.pi + .4) + math.sin(t + k) * .04)
    for (f, side) in pods:
        px, py = x + side * 30, y - h * f
        for j in range(3):
            pod(g, px + j * 10 * side, py, 130, rot=math.pi / 2 - side * .1 + j * .05, w=11)
    for k, (f, side) in enumerate(flowers):
        px, py = x + side * 50, y - h * f
        d = clamp(drop * 1.6 - k * .15)
        if d > 0:                                                      # the unpollinated flower wilts and falls
            orchid(g, px + side * 20 * d, py + 260 * ease(d) ** 1.4, .42, t, 1, rot=d * 2 * side, a=1 - clamp((d - .6) * 2.5), wilt=d)
        else:
            orchid(g, px, py, .42, t, 1)


def scroll(g, x, y, s, p, lines):
    """A paper scroll unrolling downward with lines of text."""
    if p <= 0:
        return
    with g.at(x, y, s):
        h = 360 * ease(p)
        g.shadow(0, h + 40, 170, 14, .2)
        g.rrect(-170, 0, 340, h, 10); g.paint(g.vgrad(0, max(1, h), [(0, '#FFF6E0'), (1, '#F3E2BC')]))
        g.ctx.save(); g.rrect(-170, 0, 340, h, 10); g.ctx.clip()
        for k, (txt, sz, col) in enumerate(lines):
            g.text(0, 90 + k * 100, txt, sz, col)
        g.ctx.restore()
        for yy in (0, h):
            g.rrect(-190, yy - 20, 380, 40, 20); g.paint(g.vgrad(yy - 20, yy + 20, [(0, '#E8C890'), (1, '#B88A50')]))


def purse(g, x, y, s):
    """An empty, open cloth coin purse, base centre (x, y)."""
    with g.at(x, y, s):
        g.shadow(0, 0, 120, 12, .2)
        g.ctx.move_to(-110, -120); g.ctx.curve_to(-150, -40, -110, 0, 0, 0); g.ctx.curve_to(110, 0, 150, -40, 110, -120)
        g.ctx.close_path(); g.paint(g.vgrad(-120, 0, [(0, '#C9A27A'), (1, '#9A7650')]))
        g.ctx.move_to(-110, -120); g.ctx.curve_to(-150, -40, -110, 0, 0, 0); g.ctx.curve_to(110, 0, 150, -40, 110, -120)
        g.ctx.close_path(); g.stroke('#6A4A2A', 4)
        g.ellipse(0, -120, 110, 26); g.fill('#5A3A20')
        g.ellipse(0, -120, 110, 26); g.stroke('#6A4A2A', 4)
        for sd in (-1, 1):
            g.ctx.move_to(sd * 100, -128); g.ctx.curve_to(sd * 130, -200, sd * 40, -220, sd * 10, -170); g.stroke('#8A5A2A', 5)


def trophy(g, x, y, s, t):
    with g.at(x, y, s):
        g.shadow(0, 0, 120, 14, .25)
        g.rrect(-90, -50, 180, 50, 10); g.fill(WOOD_D)
        g.rrect(-24, -120, 48, 74, 10); g.fill('#D99A2B')
        g.ctx.move_to(-110, -330); g.ctx.line_to(110, -330); g.ctx.curve_to(110, -180, 60, -120, 0, -120)
        g.ctx.curve_to(-60, -120, -110, -180, -110, -330); g.ctx.close_path()
        g.paint(g.lgrad(-110, 0, 110, 0, [(0, '#F7D36A'), (.45, '#FFF1B0'), (1, '#D99A2B')]))
        for sd in (-1, 1):
            g.ctx.arc(sd * 120, -270, 50, -math.pi / 2 if sd > 0 else math.pi / 2, math.pi / 2 if sd > 0 else 3 * math.pi / 2)
            g.stroke('#D99A2B', 14)
        g.text(0, -195, '#1', 80, '#FFFFFF')
        g.sparkle(70, -300, 22 + 6 * math.sin(t * 4), '#FFFFFF', .9)


def hourglass(g, x, y, s, t, p):
    with g.at(x, y, S(s * out_back(p)), rot=math.sin(t * 1.5) * .08):
        g.rrect(-60, -100, 120, 16, 6); g.fill(WOOD_D)
        g.rrect(-60, 84, 120, 16, 6); g.fill(WOOD_D)
        g.poly([(-46, -84), (46, -84), (6, 0), (46, 84), (-46, 84), (-6, 0)]); g.fill('#E8F6FF', .9)
        k = (t * .3) % 1
        g.poly([(-40 * (1 - k), -78 + 70 * k), (40 * (1 - k), -78 + 70 * k), (0, -4)]); g.fill(GOLD)
        g.poly([(-40, 80), (40, 80), (40 * (1 - k), 80 - 60 * k), (-40 * (1 - k), 80 - 60 * k)]); g.fill(GOLD)
        g.poly([(-46, -84), (46, -84), (6, 0), (46, 84), (-46, 84), (-6, 0)]); g.stroke('#9FC6DA', 4)


def ice_cream(g, x, y, s, t):
    """A vanilla ice cream cone with bean specks, cone tip at (x, y)."""
    with g.at(x, y, s):
        g.shadow(0, 0, 60, 10, .2)
        g.poly([(0, 0), (-80, -230), (80, -230)]); g.paint(g.lgrad(-80, 0, 80, 0, [(0, '#E8B062'), (1, '#C98A3A')]))
        for k in range(-3, 4):
            g.ctx.move_to(k * 24 - 40, -230); g.ctx.line_to(k * 24 + 30, -40)
            g.ctx.move_to(k * 24 + 40, -230); g.ctx.line_to(k * 24 - 30, -40)
        g.ctx.save(); g.poly([(0, 0), (-80, -230), (80, -230)]); g.ctx.clip(); g.stroke('#A86A2A', 3, .6); g.ctx.restore()
        g.circle(0, -290, 100); g.paint(g.rgrad(-30, -320, 130, [(0, '#FFFFFF'), (1, '#FFF0C8')]))
        for k in range(5):
            g.circle(-80 + k * 40, -220 + (k % 2) * 8, 26); g.fill('#FFF0C8')
        Rr = random.Random(4)
        for k in range(22):
            ang, rr = Rr.uniform(0, math.tau), Rr.uniform(0, 80)
            g.circle(math.cos(ang) * rr, -290 + math.sin(ang) * rr, 3); g.fill('#2A1A10', .7)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: big orchid on a vine, stick lifting its centre, cured beans, BY HAND!
    counter_top(g, 1150)
    stem(g, [(110, 600), (300, 660), (520, 690), (760, 650), (900, 600)], 16)
    for (lx, ly, L, r) in ((230, 640, 110, -2.4), (380, 676, 120, .5), (650, 680, 110, -2.9), (820, 626, 100, .6)):
        leaf(g, lx, ly, L, r + math.sin(I.t + lx) * .03)
    for j in range(3):
        pod(g, 760 + j * 16, 652, 230 - j * 20, rot=math.pi / 2 - .1 + j * .06, w=18)
    g.ctx.move_to(520, 690); g.ctx.curve_to(520, 740, 500, 760, 470, 790); g.stroke(LEAF_D, 10)
    g.glow(470, 860, 260, '#FFF6C0', .5)
    orchid(g, 470, 860, 1.45, I.t)
    bean_bundle(g, 300, 1110, .85, I.t)
    # bamboo stick and silhouette hand reaching into the flower's centre
    hand_stick(g, 488, 832, 1.25, rot=0)
    stamp(g, 255, 715, 'BY HAND!', clamp(.6 + u * 2), rot=-.12, w=300, size=54)


def s1(g, u, I):          # vanilla beans are the fruit of an orchid
    counter_top(g, 1160)
    b = I.at('beans', .5)
    with g.at(690, 1120, S(out_back(b))):
        bean_bundle(g, 0, 0, .55, I.t)
    fr = I.at('fruit', .6)
    stem(g, [(560, 560), (640, 590), (760, 600), (880, 580)], 12)
    leaf(g, 820, 592, 80, -.3)
    for j in range(3):
        pod(g, 650 + j * 18, 592, 300 * S(ease(fr)), rot=math.pi / 2 - .08 + j * .05, w=18)
    o = I.at('orchid', .8)
    g.glow(280, 830, 200, '#FFF6C0', .5 * o)
    orchid(g, 280, 830, 1.15 * S(out_back(o)), I.t, open_=o)
    if o > 0:
        g.arrow(420, 820, 600, 820, ORANGE, 12, 36, a=clamp(I.since('orchid') * 2 - .4))
    label(g, 280, 1060, 'ORCHID', o, 220, LEAF_D, size=38)
    label(g, 830, 760, 'FRUIT', fr, 180, ORANGE, size=38)
    label(g, 690, 1040, 'VANILLA BEAN', b, 300, INK, size=34)


def s2(g, u, I):          # each flower opens for only about a day
    ph = clamp(u / max(.5, I.spec['durs'][I.k]))
    ang = math.pi + ph * math.pi
    sx, sy = CX + math.cos(ang) * 330, 950 + math.sin(ang) * 330
    g.ctx.arc(CX, 950, 330, math.pi, 0); g.stroke('#E8C890', 6, .6, dash=[14, 18])
    if ph < .82:
        g.sun(sx, sy, 50, I.t)
    else:
        g.moon(sx, sy, 50)
    op = clamp(ph * 3) * (1 - clamp((ph - .7) * 3.5))
    orchid(g, CX, 960, 1.35, I.t, open_=max(.05, op))
    g.ctx.move_to(CX, 1180); g.ctx.curve_to(CX, 1100, CX - 10, 1060, CX, 1010); g.stroke(LEAF_D, 12)
    leaf(g, CX, 1120, 100, -2.7)
    l = I.at('about', .5)
    label(g, 770, 700, '~1 DAY', l, 220, RED, size=42)
    label(g, 200, 700, 'OPENS', I.at('opens', .5), 190, LEAF_D, size=36)


def s3(g, u, I):          # and a tiny flap blocks its own pollen
    column_window(g, 400, 880, 250, I.t, bounce=I.since('blocks') > 0)
    f = I.at('flap', .5)
    label(g, 790, 720, 'POLLEN', I.at('pollen', .5), 210, ORANGE, size=36)
    label(g, 790, 880, 'FLAP', f, 170, RED, size=40)
    label(g, 790, 1040, 'STIGMA', I.at('tiny', .5), 210, '#7FA23A', size=36)
    if f > 0:
        g.arrow(690, 880, 510, 870, RED, 10, 30, a=f)
    if I.since('blocks') > 0:
        with g.at(400, 840, S(out_back(I.at('blocks', .4)))):
            g.circle(0, 0, 46); g.fill(RED)
            g.cross(0, 0, .8, '#FFFFFF')


def s4(g, u, I):          # even in Mexico, its home, few flowers get pollinated naturally
    x0, y0, x1, y1 = 130, 590, 850, 1170
    window_card(g, x0, y0, x1, y1, sky='#E4F4DA', ground='#B7D98E', gy=1080)
    for (tx, th) in ((230, 420), (760, 380)):
        g.rrect(tx - 30, 1080 - th, 60, th, 20); g.fill('#9A7650')
        g.circle(tx, 1080 - th, 110); g.fill('#7FB05A', .7)
    stem(g, [(200, 1000), (330, 860), (490, 820), (650, 860), (800, 760)], 10)
    for (lx, ly, r) in ((300, 895, -2.3), (430, 826, .9), (600, 848, -2.6), (720, 820, .7)):
        leaf(g, lx, ly, 70, r + math.sin(I.t + lx) * .03)
    fw = I.at('few', 2.0)
    spots = [(270, 920), (400, 830), (540, 830), (660, 860), (760, 790)]
    for k, (fx, fy) in enumerate(spots):
        if k == 2:
            pz = I.at('pollinated', .8)
            if pz > 0:
                g.glow(fx, fy + 90, 90, '#FFF6C0', .6 * pz)
                pod(g, fx, fy, 170 * S(ease(pz)), rot=math.pi / 2, w=18)
                label(g, fx + 110, fy + 120, '1 POD', pz, 150, ORANGE, size=32)
            orchid(g, fx, fy, .4, I.t, 1, a=1 - pz)
            continue
        d = clamp(fw * 1.5 - k * .12)
        orchid(g, fx + 20 * d, fy + 230 * ease(d) ** 1.4, .4, I.t, 1, rot=d * 2, a=1 - clamp((d - .6) * 2.5), wilt=d)
    # a bee drifts by with a question mark
    bx, by = 330 + math.sin(I.t * .9) * 160, 700 + math.sin(I.t * 2.1) * 30
    with g.at(bx, by):
        g.ellipse(0, 0, 30, 20); g.fill('#F2C94C')
        for k in (-8, 8):
            g.rrect(k - 4, -19, 8, 38, 4); g.fill(INK)
        for sd in (-1, 1):
            g.ellipse(sd * 6, -22, 14, 22 + 4 * math.sin(I.t * 30)); g.fill('#FFFFFF', .7)
    g.qmark(bx + 50, by - 30, 70, INK, a=.8)
    window_end(g, x0, y0, x1, y1)
    label(g, 640, 650, 'MEXICO', I.at('mexico', .5), 220, '#2E8A57', size=38)
    label(g, CX, 1130, 'FEW BY NATURE', I.at('few', .5), 340, RED, size=36)


def s5(g, u, I):          # French colonists grew vanilla on Réunion island
    x0, y0, x1, y1 = 120, 600, 860, 1160
    window_card(g, x0, y0, x1, y1, sea=True, gy=1000)
    g.cloud(300, 700, .6, '#FFFFFF', .9)
    island(g, 650, 1004, .9, I.t, plants=I.at('grew', 1.0))
    sx = lerp(220, 380, ease(clamp(u / 2.5)))
    ship(g, sx, 1010, .8, I.t)
    window_end(g, x0, y0, x1, y1)
    label(g, 650, 700, 'RÉUNION', I.at('island', .5), 240, ORANGE, size=38)
    label(g, 300, 1090, 'FRENCH COLONY', I.at('french', .5), 300, LEAF_D, size=32)


def s6(g, u, I):          # but the vines made no beans
    counter_top(g, 1170)
    dr = I.at('vines', 2.0)
    for k, vx in enumerate((210, 490, 770)):
        trellis_vine(g, vx, 1170, 520, I.t, flowers=[(.75, 1), (.5, -1), (.3, 1)], drop=clamp(dr - k * .1), seed=k + 2)
    stamp(g, CX, 690, 'NO BEANS', I.at('beans', .5), rot=-.1, w=380, size=60)


def s7(g, u, I):          # in 1841, an enslaved boy named Edmond
    counter_top(g, 1170)
    trellis_vine(g, 740, 1170, 520, I.t, flowers=[(.8, -1), (.55, 1), (.35, -1)], seed=5)
    tag(g, 210, 770, '1841', I.at('eighteen', .5), 200, RED, size=48)
    b = I.at('boy', .8)
    if b > 0:
        g.glow(430, 900, 260, '#FFE6A8', .5 * b)
        boy(g, 430, 1170, 480 * lerp(.9, 1, ease(b)), I.t, a=b)
    label(g, 430, 1185 - 560, 'EDMOND', I.at('edmond', .6), 240, ORANGE, size=40)


def s8(g, u, I):          # just twelve years old, cracked the puzzle
    counter_top(g, 1170)
    boy(g, 330, 1170, 480, I.t)
    tw = I.at('twelve', .5)
    if tw > 0:
        with g.at(490, 610, S(out_back(tw))):
            g.circle(0, 0, 80); g.fill(RED)
            g.text(0, 22, '12', 70, '#FFFFFF')
            g.text(0, 112, 'YEARS OLD', 28, INK)
    cr = I.at('cracked', .6)
    with g.at(690, 860):
        g.circle(0, 0, 150); g.fill('#FFFFFF')
        g.circle(0, 0, 150); g.stroke('#E8D6BC', 10)
        orchid(g, 0, 10, .55, I.t)
        if cr < 1:
            g.qmark(-60, -30, 150, INK, a=1 - cr)
        if cr > 0:
            with g.at(80, 90, S(out_back(cr))):
                g.circle(0, 0, 56); g.fill(GREEN_OK)
                g.check(0, 0, .95, '#FFFFFF')
        for k in range(6):
            if cr > 0:
                ang = k * math.tau / 6 + I.t * .5
                g.sparkle(math.cos(ang) * 175, math.sin(ang) * 175, 16 * cr, '#FFD24A', cr)
    label(g, 690, 1100, 'SOLVED!', cr, 220, GREEN_OK, size=38)


def s9(g, u, I):          # with a thin stick, he lifted the flap
    st = I.at('stick', .9)
    lf = I.at('lifted', .8)
    column_window(g, 400, 880, 250, I.t, lift=lf, stick=max(st, .001) if st > 0 else 0)
    label(g, 790, 700, 'THIN STICK', st, 250, '#A88440', size=34)
    label(g, 790, 880, 'LIFT!', lf, 160, RED, size=40)


def s10(g, u, I):         # and pressed the pollen on with his thumb
    pr = I.at('pressed', 1.0)
    th = I.at('pressed', .6)
    column_window(g, 400, 880, 250, I.t, lift=1, press=pr, thumb=th if u < 3 else max(0, 1 - (u - 3) * 2))
    label(g, 790, 720, 'POLLEN', I.at('pollen', .5), 210, ORANGE, size=36)
    if pr > .5:
        g.arrow(790, 770, 790, 980, ORANGE, 10, 30, a=clamp((pr - .5) * 2))
    label(g, 790, 1040, 'STIGMA', I.at('pollen', .5), 210, '#7FA23A', size=36)
    label(g, 400, 1180, 'THUMB', I.at('thumb', .5), 200, INK, size=36)


def s11(g, u, I):         # Beans grew! His trick spread
    counter_top(g, 1170)
    bg_ = I.at('beans', 1.0)
    trellis_vine(g, 230, 1170, 540, I.t, flowers=[] if bg_ > .3 else [(.7, 1), (.45, -1)],
                 pods=[(.7, 1), (.45, -1)] if bg_ > .3 else [], seed=7)
    if bg_ > 0:
        g.glow(250, 850, 200, '#FFF2A8', .5 * (1 - bg_ * .5))
    sp = I.at('spread', 1.2)
    for k in range(4):
        q = clamp(sp * 2 - k * .3)
        if q <= 0:
            continue
        vx = 470 + k * 125
        with g.at(vx, 1170, S(out_back(q) * .75)):
            trellis_vine(g, 0, 0, 400, I.t, pods=[(.6, 1)], seed=k + 11)
    label(g, 250, 650, 'BEANS!', bg_, 200, GREEN_OK, size=40)
    label(g, 670, 650, 'IT SPREAD', sp, 240, ORANGE, size=36)


def s12(g, u, I):         # and Réunion became the world's top vanilla grower for a while
    counter_top(g, 1170)
    tp = I.at('top', .7)
    with g.at(500, 1170, S(lerp(.6, 1, out_back(tp)) if tp > 0 else .6)):
        trophy(g, 0, 0, 1.0, I.t)
    x0, y0, x1, y1 = 100, 720, 290, 900
    window_card(g, x0, y0, x1, y1, sea=True, gy=840)
    island(g, 195, 844, .3, I.t, plants=1)
    window_end(g, x0, y0, x1, y1)
    bean_bundle(g, 200, 1120, .4, I.t)
    w = I.at('grower', .6)
    hourglass(g, 790, 960, 1.0, I.t, w)
    label(g, 500, 650, "WORLD'S TOP GROWER", tp, 440, ORANGE, size=36)
    label(g, 790, 1150, 'FOR A WHILE', w, 260, INK, size=32)


def s13(g, u, I):         # Edmond was freed in 1848, when France ended slavery
    fr = I.at('freed', 1.2)
    g.glow(640, 820, 330, '#FFD98A', .35 + .4 * fr)
    for k in range(10):
        ang = -math.pi + k * math.pi / 9
        g.ctx.move_to(640 + math.cos(ang) * 200, 1170 + math.sin(ang) * 200 - 300)
        g.ctx.line_to(640 + math.cos(ang) * (300 + 60 * fr), 1170 + math.sin(ang) * (300 + 60 * fr) - 300)
    g.stroke('#FFC94A', 8, .5 * fr)
    counter_top(g, 1170)
    boy(g, 640, 1170, 540, I.t, arm=.25 * fr)
    scroll(g, 260, 640, .95, I.at('eighteen', .9), [('1848', 70, RED), ('SLAVERY', 40, INK), ('ENDED', 40, INK)])
    label(g, 640, 1185 - 620, 'FREE', fr, 170, GREEN_OK, size=40)


def s14(g, u, I):         # but got no reward and died poor
    counter_top(g, 1170)
    rw = I.at('reward', .6)
    # an empty pedestal: the reward that never came
    g.rrect(160, 1000, 260, 170, 14); g.paint(g.vgrad(1000, 1170, [(0, '#E8E2D8'), (1, '#C9C0B2')]))
    g.rrect(140, 980, 300, 30, 10); g.fill('#D9D2C6')
    g.circle(290, 860, 90); g.stroke(GREY, 6, .8, dash=[16, 14])
    g.qmark(290, 860, 110, GREY, a=.8)
    label(g, 290, 680, 'NO REWARD', rw, 280, GREY, size=36)
    po = I.at('poor', .6)
    if po > 0:
        with g.at(690, 1170, S(out_back(po))):
            purse(g, 0, 0, 1.1)
    tag(g, 690, 760, '1880', I.at('died', .5), 190, GREY, size=44)


def s15(g, u, I):         # workers still use his method today, flower by flower
    counter_top(g, 1170)
    stem(g, [(110, 860), (260, 830), (420, 860), (580, 830), (740, 860), (880, 830)], 12)
    spots = [(190, 845), (340, 845), (500, 845), (660, 845), (810, 845)]
    for k in range(5):
        leaf(g, 150 + k * 160, 850, 70, 2.6 if k % 2 else .5)
    ff = I.at('flower', 2.2)
    cur = ff * 5
    for k, (fx, fy) in enumerate(spots):
        orchid(g, fx, fy - 40, .46, I.t)
        done = clamp(cur - k - .6)
        if done > 0:
            with g.at(fx + 40, fy - 110, S(out_back(done))):
                g.circle(0, 0, 26); g.fill(GREEN_OK)
                g.check(0, 0, .45, '#FFFFFF')
    hx = lerp(spots[0][0], spots[-1][0], clamp(ease(ff))) if ff > 0 else spots[0][0] - 40
    hand_stick(g, hx + 6, 812 + math.sin(I.t * 8) * 5 * (ff > 0), .9)
    label(g, CX, 650, 'STILL BY HAND', I.at('today', .5), 320, GREEN_OK, size=38)
    label(g, CX, 1100, 'FLOWER BY FLOWER', ff, 380, ORANGE, size=34)


def s16(g, u, I):         # next time you taste vanilla, will you think of Edmond Albius?
    counter_top(g, 1170)
    ic = I.at('taste', .6)
    with g.at(230, 1160, S(lerp(.7, 1, out_back(ic)) if ic > 0 else .7)):
        ice_cream(g, 0, 0, .95, I.t)
    g.glow(490, 900, 180, '#FFF6C0', .5)
    orchid(g, 490, 880, .9, I.t)
    bean_bundle(g, 490, 1130, .5, I.t)
    mascots.draw(g, 'chef', 760, 1140, 200, I.t, 'think')
    label(g, 490, 650, 'EDMOND ALBIUS', I.at('edmond', .5), 360, ORANGE, size=36)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16])}
