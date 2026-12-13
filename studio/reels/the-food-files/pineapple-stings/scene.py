"""The Food Files #16: why pineapple stings your tongue. Warm kitchen. Visual zone y 520-1180, centre x 490."""
import math
import random

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, mix

CX = 490
INK = '#3A1608'
RED = '#E6392B'
ORANGE = '#FF8A1F'
GOLD = '#F2B84B'
FLESH = '#FFD84A'
FLESH_D = '#F2B227'
CORE = '#FFF1A8'
RIND = '#B5701A'
LEAF = '#3FA34D'
LEAF2 = '#5DBB4C'
PURPLE = '#8E5BD9'
PINK = '#F59AA8'
PINK_D = '#E2727F'
MUCUS = '#8FD3F0'
BLUE = '#3A8CD9'
WOOD = '#C08A52'
WOOD_D = '#7A4A22'
STEEL = '#8E99A6'
GREY = '#8E99A6'
GREEN_OK = '#3FA35A'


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


def zaps(g, x, y, r, p, t, col=RED, n=6):
    """Little jagged sting lines bursting around (x, y)."""
    if p <= 0:
        return
    for k in range(n):
        ang = k * math.tau / n + .3
        rr = r * (1 + .08 * math.sin(t * 9 + k))
        x0, y0 = x + math.cos(ang) * rr * .55, y + math.sin(ang) * rr * .55
        x1, y1 = x + math.cos(ang) * rr, y + math.sin(ang) * rr
        mx, my = (x0 + x1) / 2 + math.cos(ang + 1.57) * 10, (y0 + y1) / 2 + math.sin(ang + 1.57) * 10
        g.ctx.move_to(x0, y0); g.ctx.line_to(mx, my); g.ctx.line_to(x1, y1)
    g.stroke(col, 8, clamp(p * 2))


# ------------------------------------------------------------------ pineapple props
def crown(g, s=1.0):
    for k in range(7):
        with g.at(0, 0, s, rot=(k - 3) * .3):
            L = 150 - abs(k - 3) * 22
            g.ctx.move_to(-20, 0); g.ctx.curve_to(-16, -L * .6, -4, -L, 0, -L)
            g.ctx.curve_to(4, -L, 16, -L * .6, 20, 0); g.ctx.close_path()
            g.paint(g.lgrad(0, 0, 0, -L, [(0, '#2F7A2A'), (1, LEAF2 if k % 2 else LEAF)]))


def pineapple(g, x, y, s, t, cut=0.0):
    """A whole pineapple, centre (x, y). cut>0 shows a wedge-shaped bite of flesh missing on the right."""
    with g.at(x, y + math.sin(t * 2) * 3, s):
        g.shadow(0, 170, 130, 18, .22)
        with g.at(0, -150):
            crown(g, 1.0)
        cx = g.ctx
        cx.save()
        if cut > 0:                                                      # cut a notch out of the body
            cx.rectangle(-200, -220, 400, 440)
            cx.move_to(140, -40 - 80 * cut); cx.line_to(10, 0); cx.line_to(140, 40 + 80 * cut); cx.close_path()
            cx.set_fill_rule(1); cx.clip(); cx.set_fill_rule(0)
        g.ellipse(0, 0, 112, 162); g.paint(g.rgrad(-30, -40, 190, [(0, '#FFD24A'), (.7, '#E89A1E'), (1, '#B8701A')]))
        cx.save(); g.ellipse(0, 0, 110, 160); cx.clip()
        for k in range(-5, 6):
            cx.move_to(-120, k * 42 - 70); cx.line_to(120, k * 42 + 70)
            cx.move_to(120, k * 42 - 70); cx.line_to(-120, k * 42 + 70)
        g.stroke(RIND, 4)
        for i in range(-3, 4):
            for j in range(-4, 5):
                px, py = i * 34 + (j % 2) * 17, j * 36
                g.circle(px, py, 4); g.fill('#7A4A12', .7)
        cx.restore()
        cx.restore()
        if cut > 0:                                                      # juicy cut faces
            e = 80 * cut
            g.poly([(10, 0), (112, -40 - e * .5), (100, -40 - e * .2)]); g.fill(FLESH)
            g.poly([(10, 0), (112, -40 - e * .5), (112, 40 + e * .5), (100, 40 + e * .2)]); g.paint(g.lgrad(10, 0, 112, 0, [(0, CORE), (.3, FLESH), (1, FLESH_D)]))
            g.ctx.move_to(10, 0); g.ctx.line_to(112, -40 - e * .5); g.ctx.move_to(10, 0); g.ctx.line_to(112, 40 + e * .5)
            g.stroke('#E8A21E', 4)


def wedge(g, x, y, s, rot=0.0, juice=0.0, t=0.0):
    """A pineapple wedge: pale core at the left tip, golden flesh, rind on the right."""
    with g.at(x, y, s, rot=rot):
        g.shadow(0, 70, 120, 12, .18)
        cx = g.ctx
        cx.move_to(-130, 0); cx.line_to(110, -90); cx.curve_to(140, -40, 140, 40, 110, 90); cx.close_path()
        g.paint(g.lgrad(-130, 0, 130, 0, [(0, CORE), (.25, '#FFE680'), (.8, FLESH), (1, FLESH_D)]))
        cx.move_to(110, -90); cx.curve_to(140, -40, 140, 40, 110, 90); cx.line_to(132, 96); cx.curve_to(166, 40, 166, -40, 132, -96)
        cx.close_path(); g.paint(g.lgrad(110, 0, 166, 0, [(0, '#8A5A18'), (1, '#5E7A22')]))
        for k in range(5):                                               # fibre lines
            f = (k + 1) / 6
            cx.move_to(-110, 0); cx.line_to(115, lerp(-80, 80, f))
        g.stroke('#F2C230', 3, .7)
        for k in range(4):
            g.circle(95, -54 + k * 36, 5); g.fill('#7A4A12', .8)
        if juice > 0:
            for k in range(3):
                ph = (t * .9 + k / 3) % 1
                g.droplet(-40 + k * 50, 90 + ph * 70, 10, '#FFD84A', a=juice * (1 - ph))


def ring(g, x, y, s, grill=0.0, rot=0.0):
    """A pineapple ring (canned or grilled)."""
    with g.at(x, y, s, rot=rot):
        g.shadow(0, 26, 100, 12, .16)
        g.circle(0, 0, 100); g.paint(g.rgrad(-20, -20, 120, [(0, '#FFEB7A'), (1, FLESH_D)]))
        for k in range(16):
            a = k * math.tau / 16
            g.ctx.move_to(math.cos(a) * 34, math.sin(a) * 34); g.ctx.line_to(math.cos(a) * 92, math.sin(a) * 92)
        g.stroke('#F2C230', 3, .8)
        g.circle(0, 0, 30); g.fill('#FFF3DC')
        g.circle(0, 0, 30); g.stroke('#E8A21E', 4)
        g.circle(0, 0, 100); g.stroke('#E8A21E', 5)
        if grill > 0:
            g.ctx.save(); g.circle(0, 0, 100); g.ctx.clip()
            for k in range(-2, 3):
                g.ctx.move_to(-120, k * 40 - 60); g.ctx.line_to(120, k * 40 + 60)
            g.stroke('#6A3A12', 13, grill * .85)
            g.ctx.restore()
            g.circle(0, 0, 30); g.fill('#FFF3DC')


def can(g, x, y, s, t=0.0):
    """A can of pineapple rings, base centre (x, y)."""
    with g.at(x, y, s):
        g.shadow(0, 0, 150, 16, .22)
        g.rrect(-140, -330, 280, 330, 20); g.paint(g.lgrad(-140, 0, 140, 0, [(0, '#9AA6B2'), (.35, '#E8EDF2'), (.7, '#C5CED6'), (1, '#8894A0')]))
        for yy in (-330, -14):
            g.ellipse(0, yy + 8, 140, 16); g.stroke('#7A8794', 5)
        g.rrect(-142, -270, 284, 200, 10); g.fill(GOLD)
        g.rrect(-142, -270, 284, 200, 10); g.stroke('#C98526', 4)
        ring(g, -40, -170, .62)
        with g.at(70, -200):
            crown(g, .45)
        g.text(40, -94, 'PINEAPPLE', 30, INK)
        for k in range(5):
            g.ctx.move_to(-140, -300 + k * 6); g.ctx.line_to(140, -300 + k * 6)
        g.stroke('#FFFFFF', 2, .35)


# ------------------------------------------------------------------ the enzyme and proteins
def enzyme(g, x, y, s, t, chomp=0.0, a=1.0, sleepy=0.0):
    """Bromelain as a purple chomping blob with scissor jaws facing right."""
    with g.at(x, y, s, alpha=a):
        open_ = .35 + .3 * abs(math.sin(t * 8)) * chomp
        open_ = lerp(open_, .05, sleepy)
        g.glow(0, 0, 120, '#C9A8FF', .35)
        cx = g.ctx
        cx.move_to(0, 0); cx.arc(0, 0, 80, open_, math.tau - open_); cx.close_path()
        g.paint(g.rgrad(-20, -30, 110, [(0, '#C9A8FF'), (1, PURPLE)]))
        cx.move_to(0, 0); cx.arc(0, 0, 80, open_, math.tau - open_); cx.close_path(); g.stroke('#5E3A9E', 5)
        for sd in (-1, 1):                                               # metal blade edges on the jaws
            ang = sd * open_
            cx.move_to(8 * math.cos(ang), 8 * math.sin(ang)); cx.line_to(78 * math.cos(ang), 78 * math.sin(ang))
            g.stroke('#E8EDF2', 7)
        g.circle(-14, -40, 10); g.fill('#FFFFFF')
        if sleepy < .5:
            g.circle(-12, -38, 5); g.fill(INK)
        else:
            cx.move_to(-24, -40); cx.line_to(-4, -40); g.stroke(INK, 4)


BEADS = ['#FF8A1F', '#3FA35A', BLUE, '#E6392B', '#F2B84B', '#8E5BD9', '#FF8A1F', '#3FA35A', BLUE, '#E6392B']


def chain(g, x0, y, n, gap, t, cut=0.0, wobble=1.0, cuts=(2, 5, 8), r=26):
    """A bead chain (protein). cut 0..1 pulls it apart at the given bead indices."""
    pts = []
    seg = 0
    for k in range(n):
        if k in cuts:
            seg += 1
        dx = seg * 34 * ease_out(cut)
        dy = math.sin(k * 1.1 + t * 2) * 18 * wobble + (seg % 2) * 26 * ease_out(cut)
        pts.append((x0 + k * gap + dx, y + dy, seg))
    for k in range(n - 1):
        (xa, ya, sa), (xb, yb, sb) = pts[k], pts[k + 1]
        if sa == sb or cut <= 0:
            g.ctx.move_to(xa, ya); g.ctx.line_to(xb, yb); g.stroke('#5B4A3A', 7)
    for k, (px, py, _) in enumerate(pts):
        g.circle(px, py, r); g.paint(g.rgrad(px - 8, py - 8, r * 1.4, [(0, '#FFFFFF'), (.35, BEADS[k % len(BEADS)]), (1, mix(BEADS[k % len(BEADS)], '#000000', .3))]))
    return pts


def steak(g, x, y, s, t, tender=0.0):
    with g.at(x, y, s):
        g.shadow(0, 70, 260, 20, .22)
        g.rrect(-280, -20, 560, 90, 30); g.paint(g.lgrad(0, -20, 0, 70, [(0, '#D9A56C'), (1, WOOD_D)]))
        g.circle(250, 26, 16); g.fill('#9A6436')
        cx = g.ctx
        with g.at(-20, -40, 1):
            cx.move_to(-180, 0); cx.curve_to(-200, -120, -40, -150, 60, -120); cx.curve_to(190, -90, 200, 10, 130, 30)
            cx.curve_to(40, 50, -150, 40, -180, 0); cx.close_path()
            g.paint(g.rgrad(-20, -60, 220, [(0, '#E0566A'), (1, '#A22A3A')]))
            cx.move_to(-180, 0); cx.curve_to(-200, -120, -40, -150, 60, -120); cx.curve_to(190, -90, 200, 10, 130, 30)
            cx.curve_to(40, 50, -150, 40, -180, 0); cx.close_path(); g.stroke('#FFF1E4', 12)
            for k in range(4):
                cx.move_to(-120 + k * 60, -90); cx.curve_to(-100 + k * 60, -40, -130 + k * 60, -10, -110 + k * 60, 20)
            g.stroke('#F7C4C8', 4, .7 * (1 - tender * .6))


def lining(g, x, y, w, h, t, mucus=1.0, acid=0.0, hurt=0.0, heal=0.0, crystals=0.0, chomp=0.0):
    """A cutaway card of the mouth's lining: pink cells, a blue mucus shield on top."""
    with g.at(x, y):
        g.shadow(0, h / 2 + 10, w * .5, 16, .2)
        g.rrect(-w / 2, -h / 2, w, h, 30); g.fill('#FFFFFF')
        cx = g.ctx
        cx.save(); g.rrect(-w / 2 + 10, -h / 2 + 10, w - 20, h - 20, 24); cx.clip()
        g.rrect(-w / 2, -h / 2, w, h, 0); g.fill('#FFF8EC')
        base = h / 2 - 10
        cols = 7
        cw = (w - 20) / cols
        top = base - 150
        for r_ in range(2):                                              # two rows of cells
            for k in range(cols + 1):
                px = -w / 2 + 10 + k * cw - (r_ * cw / 2)
                py = top + r_ * 75
                hk = clamp(hurt - (abs(k - cols / 2) / cols) * .4) * (1 - heal) * (1 - r_ * .6)
                col = mix(PINK, '#E04050', hk)
                g.rrect(px + 4, py, cw - 8, 70, 22); g.fill(col)
                g.rrect(px + 4, py, cw - 8, 70, 22); g.stroke(PINK_D, 3)
                g.circle(px + cw / 2, py + 35, 9); g.fill(PINK_D, .8)
        mh = 120 * mucus                                                  # the mucus shield
        if mh > 1:
            cx.move_to(-w / 2, top - mh)
            for k in range(13):
                xx = -w / 2 + k * w / 12
                cx.line_to(xx, top - mh + math.sin(k * 1.3 + t * 2) * 6 * mucus)
            cx.line_to(w / 2, top); cx.line_to(-w / 2, top); cx.close_path()
            g.fill(MUCUS, .75)
        if chomp > 0:                                                    # enzymes nibbling the shield
            for k in range(3):
                enzyme(g, -w / 2 + 120 + k * (w - 240) / 2, top - mh - 20, .5, t + k, chomp=1.0, a=clamp(chomp * 2))
        if acid > 0:                                                     # acid drops falling
            for k in range(5):
                ph = (t * .8 + k * .21) % 1
                dx = -w / 2 + 80 + k * (w - 160) / 4
                dy = lerp(-h / 2 + 30, top - mh - 10, ph)
                g.droplet(dx, dy, 14, '#C8E64A', a=acid)
        if crystals > 0:
            for k in range(6):
                q = clamp(crystals * 2 - k * .15)
                px = -w / 2 + 70 + k * (w - 140) / 5
                ang = -.5 + (k % 3) * .4
                with g.at(px, top - 30 - 70 * (1 - q), 1, rot=ang, alpha=q):
                    g.poly([(0, -70), (7, -10), (0, 30), (-7, -10)]); g.fill('#FFFFFF')
                    g.poly([(0, -70), (7, -10), (0, 30), (-7, -10)]); g.stroke('#9FC6DA', 3)
        cx.restore()
        g.rrect(-w / 2 + 10, -h / 2 + 10, w - 20, h - 20, 24); g.stroke('#E8D6BC', 6)
        if hurt > 0 and heal < 1:
            for k in range(3):
                zaps(g, -w / 2 + 140 + k * (w - 280) / 2, top + 20, 70, hurt * (1 - heal), t + k)


def magnifier(g, x, y, s, rot=.6):
    with g.at(x, y, s, rot=rot):
        g.rrect(-16, 90, 32, 160, 14); g.fill(WOOD_D)
        g.circle(0, 0, 100); g.stroke('#3A3F48', 16)
        g.ctx.arc(0, 0, 74, 3.6, 4.4); g.stroke('#FFFFFF', 9, .7)


def grill_pan(g, x, y, s, t, heat=1.0):
    with g.at(x, y, s):
        for k in range(4):
            g.flame(-180 + k * 120, 70, .5 * heat, t + k, a=heat)
        g.shadow(0, 40, 300, 18, .2)
        g.rrect(-280, -30, 560, 60, 24); g.paint(g.lgrad(0, -30, 0, 30, [(0, '#4A4F58'), (1, '#24272D')]))
        for k in range(9):
            g.rrect(-250 + k * 60, -40, 26, 16, 6); g.fill('#3A3F48')
        for sd in (-1, 1):
            g.rrect(sd * 290 - 30, -20, 60, 24, 12); g.fill('#24272D')


def thermometer(g, x, y, s, p, col=RED):
    with g.at(x, y, s):
        g.rrect(-24, -260, 48, 260, 24); g.fill('#FFFFFF')
        g.rrect(-24, -260, 48, 260, 24); g.stroke('#C5CCD6', 5)
        lv = lerp(40, 230, ease(p))
        g.rrect(-12, -lv, 24, lv, 12); g.fill(col)
        g.circle(0, 10, 42); g.fill(col)
        g.circle(0, 10, 42); g.stroke('#C5CCD6', 5)


def jelly_bowl(g, x, y, s, t, set_=1.0, fresh=False):
    """A glass bowl of red gelatin: set_=1 a wobbly dome, set_=0 a runny puddle."""
    with g.at(x, y, s):
        g.shadow(0, 110, 180, 16, .2)
        cx = g.ctx
        wob = math.sin(t * 6) * 6 * set_
        if set_ > .05:
            with g.at(0, -10, 1, sx=1 + wob / 200, sy=1 - wob / 200):
                cx.move_to(-150, 0); cx.curve_to(-150, -170 * set_, 150, -170 * set_, 150, 0); cx.close_path()
                g.paint(g.lgrad(0, -170, 0, 0, [(0, '#FF6A6A'), (1, '#C81E2E')]))
                g.ellipse(-50, -90 * set_, 30, 14); g.fill('#FFFFFF', .45)
        g.ellipse(0, -2, 175, 30); g.fill('#E8F6FF', .5)
        if set_ < .95:                                                   # runny surface
            g.ellipse(0, 6, 160, 24); g.fill('#E0303E', .9 * (1 - set_))
        cx.move_to(-180, -6); cx.curve_to(-170, 120, 170, 120, 180, -6); cx.close_path()
        g.paint(g.lgrad(-180, 0, 180, 0, [(0, '#CFE8F5'), (.4, '#F4FBFF'), (1, '#B9DAEB')]), keep=False)
        cx.move_to(-180, -6); cx.curve_to(-170, 120, 170, 120, 180, -6); g.stroke('#9FC6DA', 5)
        if set_ < .95:
            for k in range(3):
                ph = (t * .7 + k / 3) % 1
                g.droplet(-120 + k * 120, 100 + ph * 40, 9, '#E0303E', a=(1 - set_) * (1 - ph) * .8)
        g.rrect(-70, 96, 140, 24, 10); g.fill('#B9DAEB')
        if fresh:
            wedge(g, 120, -40, .45, rot=-.5)
        else:
            ring(g, 0, -90 * set_ - 20, .45, rot=0)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: pineapple with a wedge cut, sting zaps, OUCH!
    counter_top(g, 1130)
    pineapple(g, 330, 930, 1.12, I.t, cut=1.0)
    wedge(g, 640, 1030, 1.05, rot=-.1, juice=1.0, t=I.t)
    zaps(g, 620, 990, 170, 1.0, I.t)
    stamp(g, 640, 720, 'OUCH!', clamp(.6 + u * 2), rot=-.15, w=300, size=70)
    mascots.draw(g, 'chef', 860, 1110, 85, I.t, 'wow')


def s1(g, u, I):          # the culprit: bromelain, an enzyme in the fruit
    counter_top(g, 1140)
    wedge(g, 330, 1020, 1.25, rot=-.05)
    p = I.at('bromelain', .8)
    if p > 0:
        with g.at(330, 960, S(out_back(p))):
            g.ctx.save(); g.circle(0, 0, 100); g.ctx.clip()
            g.circle(0, 0, 100); g.fill(CORE)
            enzyme(g, -10, 0, .8, I.t, chomp=.5)
            g.ctx.restore()
            magnifier(g, 0, 0, 1.0, rot=.6)
    enzyme(g, 700, 880, 1.4 * S(out_back(I.at('enzyme', .6))), I.t, chomp=.4)
    label(g, 700, 640, 'BROMELAIN', I.at('bromelain', .5), 300, PURPLE)
    label(g, 700, 1060, 'AN ENZYME', I.at('enzyme', .5), 260, INK, size=34)
    stamp(g, 300, 650, 'CULPRIT', I.at('culprit', .5), rot=-.12, w=290, size=50)


def s2(g, u, I):          # breaks down proteins, snipping them into tiny pieces
    counter_top(g, 1140)
    sn = I.at('snipping', 1.4)
    ex = lerp(130, 820, ease(sn))
    pts = chain(g, 160, 900, 10, 72, I.t, cut=sn, wobble=1 - sn * .5)
    enzyme(g, ex, 760, .85, I.t, chomp=1.0 if 0 < sn < 1 else .3)
    label(g, CX, 640, 'PROTEIN', I.at('proteins', .5), 240, BLUE)
    label(g, CX, 1060, 'TINY PIECES', I.at('tiny', .5), 300, ORANGE)


def s3(g, u, I):          # cooks use pineapple to tenderize meat
    counter_top(g, 1150)
    td = I.at('tenderize', .9)
    steak(g, 470, 1080, 1.05, I.t, tender=td)
    for k in range(3):
        q = I.at('pineapple', .5 + k * .2)
        if q > 0:
            with g.at(260 + k * 170, lerp(600, 950 - (k % 2) * 30, ease_out(clamp(q * 1.5))), 1, alpha=S(q)):
                ring(g, 0, 0, .55, rot=k)
    label(g, 250, 640, 'COOKS', I.at('cooks', .5), 210, INK)
    label(g, 680, 640, 'TENDER MEAT', I.at('tenderize', .5), 320, RED)


def s4(g, u, I):          # the lining of your mouth has proteins too
    mascots.draw(g, 'chef', 230, 1140, 110, I.t, 'wow')
    p = I.at('lining', .8)
    with g.at(0, (1 - ease_out(p)) * 40, 1, alpha=S(clamp(p * 2 + .1))):
        lining(g, 610, 900, 520, 400, I.t, mucus=0.0)
    label(g, 610, 640, 'MOUTH LINING', I.at('lining', .5), 330, PINK_D)
    label(g, 610, 1150, 'PROTEINS TOO', I.at('proteins', .5), 320, BLUE, size=34)


def s5(g, u, I):          # bromelain breaks down the mucus that protects it
    m = I.at('mucus', .4)
    br = I.at('breaks', 2.2)
    lining(g, CX, 900, 720, 420, I.t, mucus=lerp(1, .25, ease(br)) if m > 0 or br > 0 else 1, chomp=I.at('bromelain', .4))
    label(g, 300, 640, 'MUCUS SHIELD', I.at('mucus', .5), 340, BLUE, size=34)
    label(g, 720, 640, 'PROTECTS', I.at('protects', .5), 240, GREEN_OK, size=34)


def s6(g, u, I):          # the fruit's acid stings the tender skin underneath
    lining(g, CX, 920, 720, 420, I.t, mucus=.25, acid=I.at('acid', .5), hurt=I.at('stings', .6))
    with g.at(780, 640, 1):
        wedge(g, 0, 0, .55, rot=.35)
    label(g, 320, 640, 'ACID', I.at('acid', .5), 180, '#7FA81E')
    g.text(320, 1185, 'pH about 3 to 4', 40, INK, which='body', a=I.at('tender', .5))


def s7(g, u, I):          # some scientists think tiny needle crystals add a prickle
    lining(g, 360, 960, 480, 380, I.t, mucus=.25, crystals=I.at('needle', 1.0), hurt=I.at('prickle', .5) * .6)
    p = I.at('tiny', .6)
    if p > 0:
        with g.at(720, 880, S(out_back(p))):
            g.ctx.save(); g.circle(0, 0, 110); g.ctx.clip()
            g.circle(0, 0, 110); g.fill(CORE)
            for k in range(5):
                with g.at(-60 + k * 30, -10 + (k % 2) * 30, 1, rot=.6 + k * .15):
                    g.poly([(0, -60), (6, -5), (0, 50), (-6, -5)]); g.fill('#FFFFFF')
                    g.poly([(0, -60), (6, -5), (0, 50), (-6, -5)]); g.stroke('#7FA9C2', 3)
            g.ctx.restore()
            magnifier(g, 0, 0, 1.1, rot=.6)
    label(g, 360, 640, 'SOME THINK', I.at('scientists', .5), 290, GREY)
    label(g, 720, 1110, 'NEEDLE CRYSTALS', I.at('crystals', .5), 360, BLUE, size=30)


def s8(g, u, I):          # in a tiny way, your pineapple is digesting you back!
    counter_top(g, 1140)
    d = I.at('digesting', .6)
    with g.at(330, 0, 1, rot=math.sin(I.t * 5) * .04 * d):
        pineapple(g, 0, 920, 1.15, I.t)
    for sd, ang in ((-1, -.35), (1, .35)):                               # knife and fork ready
        with g.at(330 + sd * 190, 950 - d * 30, S(out_back(clamp(d * 1.3))), rot=ang):
            g.rrect(-9, -40, 18, 190, 9); g.fill('#C5CCD6')
            if sd < 0:
                for k in range(4):
                    g.rrect(-18 + k * 11, -110, 6, 80, 3); g.fill('#C5CCD6')
            else:
                g.ctx.move_to(-12, -40); g.ctx.curve_to(-14, -140, 20, -150, 14, -40); g.ctx.close_path(); g.fill('#E8EDF2')
    mascots.draw(g, 'chef', 730, 1110, 105, I.t, 'wow')
    stamp(g, 720, 700, 'NIBBLE!', d, rot=-.12, w=300, size=58)
    label(g, 330, 640, 'IN A TINY WAY', I.at('tiny', .5), 320, GREY, size=34)


def s9(g, u, I):          # your mouth replaces those cells quickly
    h = I.at('replaces', 1.6)
    lining(g, 420, 920, 600, 400, I.t, mucus=lerp(.25, 1, ease(h)), hurt=.8, heal=h)
    q = I.at('quickly', .5)
    if q > 0:
        with g.at(800, 880, S(out_back(q))):
            g.circle(0, 0, 90); g.fill(GREEN_OK)
            g.check(0, 0, 1.4, '#FFFFFF')
    label(g, 420, 640, "DON'T PANIC", I.at('panic', .5), 300, GREY)
    label(g, 800, 1050, 'QUICK FIX', q, 240, GREEN_OK, size=34)


def s10(g, u, I):         # no sting? add heat
    counter_top(g, 1150)
    ht = I.at('heat', .8)
    grill_pan(g, 420, 1050, 1.0, I.t, heat=S(ht))
    for k in range(3):
        ring(g, 260 + k * 160, 990, .62, grill=ht)
    g.smoke(420, 900, I.t, .8, '#FFFFFF', a=.5 * ht)
    thermometer(g, 820, 1060, 1.0, ht)
    label(g, 420, 640, 'NO STING?', I.at('sting', .5), 260, INK)
    label(g, 800, 680, 'HEAT', ht, 170, RED)


def s11(g, u, I):         # cooking, grilling or canning makes the enzyme unravel
    counter_top(g, 1150)
    un = I.at('unravel', 1.2)
    for k, w in enumerate(('cooking', 'grilling', 'canning')):
        label(g, 210 + k * 280, 640, w.upper(), I.at(w, .5), 250, (RED, ORANGE, BLUE)[k], size=34)
    with g.at(0, 0, 1, alpha=S(1 - un)):
        enzyme(g, CX, 880, 1.3, I.t, chomp=1 - un, sleepy=un)
    if un > 0:                                                           # an unravelled, floppy string
        pts = []
        for k in range(24):
            f = k / 23
            pts.append((lerp(CX - 300, CX + 300, f), 900 + math.sin(f * 9 + I.t * 2) * 50 * un))
        g.smooth(pts); g.stroke(PURPLE, 16, un)
        g.text(CX + 260, 820, 'z', 54, PURPLE, a=un)
        g.text(CX + 300, 770, 'z', 40, PURPLE, a=un)
    label(g, CX, 1080, 'ENZYME OFF', un, 280, INK, size=34)


def s12(g, u, I):         # that's why canned pineapple doesn't sting
    counter_top(g, 1140)
    can(g, 340, 1140, 1.3, I.t)
    q = I.at('sting', .5)
    if q > 0:
        with g.at(720, 880, S(out_back(q))):
            g.circle(0, 0, 120); g.fill(GREEN_OK)
            g.check(0, 0, 1.8, '#FFFFFF')
    label(g, 720, 1060, 'NO STING', q, 240, GREEN_OK)
    label(g, 340, 640, 'CANNED', I.at('canned', .5), 220, BLUE)


def s13(g, u, I):         # bonus: fresh pineapple can stop gelatin from setting
    counter_top(g, 1140)
    st = I.at('setting', 1.0)
    jelly_bowl(g, 470, 990, 1.25, I.t, set_=lerp(1, 0, ease(st)), fresh=True)
    label(g, 260, 640, 'BONUS', I.at('bonus', .5), 200, ORANGE)
    label(g, 650, 640, 'FRESH', I.at('fresh', .5), 200, '#7FA81E')
    stamp(g, 720, 800, "WON'T SET", st, rot=-.12, w=320, size=50)


def s14(g, u, I):         # gelatin is protein too, so bromelain snips it apart
    counter_top(g, 1140)
    sn = I.at('snips', 1.2)
    chain(g, 150, 790, 10, 72, I.t, cut=sn, wobble=.6, r=24)
    enzyme(g, lerp(110, 830, ease(sn)), 790, .6, I.t, chomp=1.0)
    jelly_bowl(g, 270, 1050, .7, I.t, set_=0.0, fresh=True)
    jelly_bowl(g, 710, 1050, .7, I.t, set_=1.0)
    label(g, CX, 640, 'GELATIN = PROTEIN', I.at('protein', .5), 420, RED, size=34)
    tag_p = I.at('apart', .5)
    label(g, 270, 1155, 'FRESH: RUNNY', tag_p, 280, '#7FA81E', size=30)
    label(g, 710, 1155, 'CANNED: SETS', tag_p, 280, BLUE, size=30)


def s15(g, u, I):         # grilled, canned or fresh?
    counter_top(g, 1140)
    gp = I.at('grilled', .5)
    if gp > 0:
        with g.at(200, 980, S(out_back(gp))):
            ring(g, 0, 0, .85, grill=1.0)
    cp = I.at('canned', .5)
    if cp > 0:
        with g.at(CX, 1140, S(out_back(cp))):
            can(g, 0, 0, .75)
    fp = I.at('fresh', .5)
    if fp > 0:
        with g.at(780, 1020, S(out_back(fp))):
            wedge(g, 0, 0, .8, rot=-.2)
    mascots.draw(g, 'chef', CX, 760, 95, I.t, 'think')
    label(g, 200, 1100, 'GRILLED', gp, 200, RED, size=32)
    label(g, 780, 1100, 'FRESH', fp, 170, '#7FA81E', size=32)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15])}
