"""Strange But True #16: The Winchester Mystery House (San Jose, California). Visual zone y 560-1180, centre x 490.
Eerie, never graphic: the ghost story is told as a legend that historians doubt; the spirits are soft faceless wisps.
Sarah Winchester, the medium and the historian are faceless silhouettes. The mansion is drawn from parts so it can
grow (she kept building), lose its top in the 1906 quake, and stand wrecked with stairs that end in the air.
Every shot has its main props on screen from its first frame."""
import math
import random

import mascots
from core.gfx import ease, out_back, prog, lerp, clamp, mix

CX = 490
GREEN = '#39FF88'
GLOW = '#9CFFC4'
LILAC = '#B48CFF'
PLATE = '#2A1352'
AMBER = '#FFC85A'
RED = '#FF5C7A'
SIL = '#160A28'
PAPER = '#F4EEDC'
INK = '#3A2A4A'
WOOD, WOOD_D = '#7A5038', '#4A2E22'
BRASS = '#D8B060'
WALL = ('#4A3668', '#2E2046')
ROOF = '#22182E'


def S(v):
    """Keep a scale above zero: cairo cannot draw through a zero-scale matrix."""
    return max(.001, v)


def clip_panel(g, x=90, y=560, w=800, h=620, r=36):
    g.ctx.save(); g.rrect(x, y, w, h, r); g.ctx.clip()


def dur(I):
    st = I.spec['starts']
    return (st[I.k + 1] - st[I.k]) if I.k + 1 < len(st) else 4.0


# ------------------------------------------------------------------ backdrops
def night(g, top='#120830', bot='#2E1A56', stars=18, seed=3):
    """Night panel with stars. Leaves the clip OPEN."""
    g.rrect(90, 560, 800, 620, 36); g.paint(g.vgrad(560, 1180, [(0, top), (1, bot)]))
    clip_panel(g)
    R = random.Random(seed)
    for k in range(stars):
        g.circle(R.uniform(110, 870), R.uniform(580, 820), R.uniform(1, 2.6)); g.fill('#FFFFFF', .5)


def hall(g, t, dim=1.0, floor=1120, wains=1000):
    """Victorian hallway: damask wallpaper, ceiling moulding, wainscot and floorboards. Leaves the clip OPEN."""
    g.rrect(90, 560, 800, 620, 36); g.paint(g.vgrad(560, 1180, [(0, mix('#140826', '#3A1A5E', dim)), (1, mix('#0E0620', '#2A1248', dim))]))
    clip_panel(g)
    for r in range(10):
        for c in range(10):
            x, y = 100 + c * 88 + (r % 2) * 44, 640 + r * 52
            g.poly([(x, y - 16), (x + 11, y), (x, y + 16), (x - 11, y)]); g.fill('#5A3A86', .35 * dim)
            g.circle(x, y, 3); g.fill('#7A5AA6', .35 * dim)
    for c in range(9):
        g.rrect(132 + c * 88, 610, 4, wains - 610, 2); g.fill('#000000', .08)
    g.rrect(90, 560, 800, 50, 0); g.fill('#170A26')
    g.rrect(90, 604, 800, 10, 0); g.fill('#6A4A8A', .6)
    g.rrect(90, wains, 800, floor - wains, 0); g.fill(mix('#1A0C1E', '#3A2030', dim))
    for c in range(6):
        g.rrect(110 + c * 132, wains + 20, 112, floor - wains - 40, 8); g.stroke('#5A3A4A', 3, .6 * dim)
    g.rrect(90, wains - 6, 800, 12, 0); g.fill('#5A3A3A')
    g.rrect(90, floor, 800, 1180 - floor, 0); g.fill(mix('#140A10', '#3A2420', dim))
    for k in range(5):
        g.ctx.move_to(90, floor + 12 + k * 14); g.ctx.line_to(890, floor + 12 + k * 14); g.stroke('#24140F', 2, .6)


def sconce(g, x, y, t, a=1.0):
    g.glow(x, y - 30, 130, AMBER, .28 * a)
    g.rrect(x - 6, y - 4, 12, 40, 4); g.fill(BRASS)
    g.ellipse(x, y - 6, 22, 8); g.fill(BRASS)
    g.flame(x, y - 10, .16, t, a)


# ------------------------------------------------------------------ the mansion
PARTS = [  # dx, width, height, roof
    (0, 220, 170, 'gable'),      # the original farmhouse
    (-200, 180, 230, 'gable'),
    (205, 190, 210, 'gable'),
    (-60, 150, 300, 'gable'),
    (115, 90, 380, 'tower'),
    (-335, 120, 180, 'turret'),
    (335, 120, 260, 'gable'),
    (-185, 96, 330, 'tower'),
    (40, 120, 250, 'gable'),
]
ORDER = sorted(range(len(PARTS)), key=lambda k: -PARTS[k][2])   # tall parts behind
CUT = 230


def roof(g, w, top, kind, rim=LILAC, a=1.0):
    if kind == 'gable':
        g.poly([(-w / 2 - 14, top), (0, top - w * .42), (w / 2 + 14, top)]); g.fill(ROOF, a)
        g.poly([(-w / 2 - 14, top), (0, top - w * .42), (w / 2 + 14, top)], close=False); g.stroke(rim, 3, .45 * a)
        g.circle(0, top - w * .16, 9); g.fill('#FFD89A', .8 * a)
    elif kind == 'tower':
        g.poly([(-w / 2 - 12, top), (0, top - w * 1.25), (w / 2 + 12, top)]); g.fill(ROOF, a)
        g.poly([(-w / 2 - 12, top), (0, top - w * 1.25), (w / 2 + 12, top)], close=False); g.stroke(rim, 3, .45 * a)
        g.ctx.move_to(0, top - w * 1.25); g.ctx.line_to(0, top - w * 1.25 - 26); g.stroke('#8A7AA8', 3, a)
        g.circle(0, top - w * 1.25 - 28, 5); g.fill('#8A7AA8', a)
    else:
        g.smooth([(-w / 2 - 6, top), (-w / 2 + 4, top - 46), (0, top - 78), (w / 2 - 4, top - 46), (w / 2 + 6, top)], close=True); g.fill(ROOF, a)
        g.smooth([(-w / 2 + 4, top - 46), (0, top - 78), (w / 2 - 4, top - 46)]); g.stroke(rim, 3, .45 * a)


def part(g, k, t, p=1.0, lit=1.0, cut=None, hfix=None, origin=False):
    """One block of the house; (0, 0) is the house's ground centre. p grows it up from the ground."""
    dx, w, h, kind = PARTS[k]
    if origin:
        dx = 0
    hh = (h if hfix is None else hfix) * p
    broken = cut is not None and hh > cut
    if broken:
        hh = cut
    with g.at(dx, 0):
        g.rrect(-w / 2, -hh, w, hh, 2); g.paint(g.vgrad(-hh, 0, [(0, WALL[0]), (1, WALL[1])]))
        y = -hh + 14
        while y < 0:
            g.ctx.move_to(-w / 2, y); g.ctx.line_to(w / 2, y); g.stroke('#24183A', 2, .45)
            y += 18
        g.rrect(-w / 2, -hh, 6, hh, 2); g.fill('#6A5A8A', .7)
        g.rrect(w / 2 - 6, -hh, 6, hh, 2); g.fill('#6A5A8A', .7)
        R = random.Random(k * 7 + 1)
        ncol = max(1, int(w // 58))
        y = -hh + 30
        while y < -50:
            for c in range(ncol):
                x = -w / 2 + (c + .5) * w / ncol
                on = lit * (.45 + .55 * (.5 + .5 * math.sin(t * R.uniform(.6, 1.6) + R.uniform(0, 6)))) if R.random() < .7 else .08
                g.rrect(x - 12, y, 24, 36, 3); g.fill(mix('#140A20', '#FFD89A', clamp(on)))
                g.rrect(x - 12, y, 24, 36, 3); g.stroke('#8A7AA8', 2, .5)
            y += 64
        if broken:
            # jagged broken top, boarded over
            pts = [(-w / 2, -hh)]
            for i in range(1, 6):
                pts.append((-w / 2 + i * w / 6, -hh + (10 if i % 2 else -6)))
            pts.append((w / 2, -hh))
            pts += [(w / 2, -hh + 24), (-w / 2, -hh + 24)]
            g.poly(pts); g.fill('#1A0E24')
            for i in range(2):
                with g.at(0, -hh + 10 + i * 14, 1, rot=(.06 if i else -.05)):
                    g.rrect(-w / 2 - 4, -5, w + 8, 10, 3); g.fill(WOOD)
        elif p >= .999:
            roof(g, w, -hh, kind)


def mansion(g, x, y, s, t, n=9, grow=None, lit=1.0, cut=None, skip=()):
    with g.at(x, y, S(s)):
        for k in ORDER:
            if k >= n or k in skip:
                continue
            p = 1.0 if grow is None else grow(k)
            if p <= 0:
                continue
            part(g, k, t, p, lit, cut)
        # front porch on the farmhouse
        g.rrect(-70, -60, 140, 60, 4); g.fill('#2A1A30')
        g.rrect(-80, -72, 160, 14, 4); g.fill(ROOF)
        for px in (-64, 0, 64):
            g.rrect(px - 4, -60, 8, 60, 2); g.fill('#8A7AA8')
        g.rrect(-18, -52, 36, 52, 4); g.fill('#3A2418')


def outline(g, x, y, s, a=1.0, col='#E8F0FF', ks=None, dash=None):
    """Line drawing of the house parts (blueprint / ghost of lost floors)."""
    with g.at(x, y, S(s)):
        for k in (ks if ks is not None else range(len(PARTS))):
            dx, w, h, kind = PARTS[k]
            g.rrect(dx - w / 2, -h, w, h, 2); g.stroke(col, 3, a, dash=dash)
            with g.at(dx, 0):
                if kind == 'gable':
                    g.poly([(-w / 2 - 14, -h), (0, -h - w * .42), (w / 2 + 14, -h)], close=False)
                elif kind == 'tower':
                    g.poly([(-w / 2 - 12, -h), (0, -h - w * 1.25), (w / 2 + 12, -h)], close=False)
                else:
                    g.smooth([(-w / 2 - 6, -h), (-w / 2 + 4, -h - 46), (0, -h - 78), (w / 2 - 4, -h - 46), (w / 2 + 6, -h)])
                g.stroke(col, 3, a, dash=dash)


def lawn(g, y, t):
    g.rrect(90, y, 800, 1180 - y, 0); g.paint(g.vgrad(y, 1180, [(0, '#1E3A2A'), (1, '#10201A')]))
    for k in range(8):
        g.circle(130 + k * 105, y + 6, 34); g.fill('#183024')


def palm(g, x, y, h, t, col='#140A22'):
    g.ctx.move_to(x, y); g.ctx.curve_to(x + 10, y - h * .5, x - 14, y - h * .8, x + 6, y - h); g.stroke(col, 16)
    for k in range(7):
        ang = -math.pi / 2 + (k - 3) * .5 + .05 * math.sin(t * 1.2 + k)
        ex, ey = x + 6 + math.cos(ang) * 110, y - h + math.sin(ang) * 60 + 50
        g.ctx.move_to(x + 6, y - h); g.ctx.curve_to(x + 6 + math.cos(ang) * 50, y - h - 30, ex, ey - 20, ex, ey); g.stroke(col, 12)


# ------------------------------------------------------------------ props
def stairs(g, x, y, n, run, rise, col=WOOD_D, rail=True, glow=0.0, t=0.0):
    """A staircase climbing right from floor point (x, y)."""
    pts = [(x, y)]
    for k in range(n):
        pts += [(x + k * run, y - (k + 1) * rise), (x + (k + 1) * run, y - (k + 1) * rise)]
    pts.append((x + n * run, y))
    g.poly(pts); g.paint(g.lgrad(x, 0, x + n * run, 0, [(0, col), (1, '#2A1810')]))
    for k in range(n):
        g.ctx.move_to(x + k * run, y - (k + 1) * rise); g.ctx.line_to(x + (k + 1) * run, y - (k + 1) * rise)
        g.stroke(GREEN if glow else '#A07A58', 5, .35 + .65 * glow if glow else .8)
    if glow:
        g.ctx.move_to(x, y - rise)
        for k in range(n):
            g.ctx.line_to(x + (k + 1) * run, y - (k + 1) * rise)
        g.stroke(GLOW, 12, .18 * glow * (.8 + .2 * math.sin(t * 3)))
    if rail:
        for k in range(n):
            bx = x + k * run + run * .5
            g.ctx.move_to(bx, y - (k + 1) * rise); g.ctx.line_to(bx, y - (k + 1) * rise - 76); g.stroke('#6A4A34', 5)
        g.ctx.move_to(x + run * .5, y - rise - 76); g.ctx.line_to(x + n * run - run * .5, y - n * rise - 76); g.stroke('#8A5A3A', 10)


def door(g, x, y, w=120, h=220, op=0.0, behind='dark', t=0.0, col='#6A3A28'):
    """A panel door, bottom centre (x, y). op 0..1 swings it open to show what is behind."""
    g.rrect(x - w / 2 - 12, y - h - 12, w + 24, h + 12, 6); g.fill('#2A1810')
    if behind == 'wall':
        g.rrect(x - w / 2, y - h, w, h, 2); g.fill('#B8A890')
        for r in range(int(h // 28)):
            yy = y - h + r * 28
            g.ctx.move_to(x - w / 2, yy); g.ctx.line_to(x + w / 2, yy); g.stroke('#8A7A68', 2, .7)
            for c in range(4):
                xx = x - w / 2 + (c + (r % 2) * .5) * w / 3
                if x - w / 2 < xx < x + w / 2:
                    g.ctx.move_to(xx, yy); g.ctx.line_to(xx, yy + 28); g.stroke('#8A7A68', 2, .7)
    elif behind == 'warm':
        g.rrect(x - w / 2, y - h, w, h, 2); g.paint(g.vgrad(y - h, y, [(0, '#FFD89A'), (1, '#C87A4A')]))
    else:
        g.rrect(x - w / 2, y - h, w, h, 2); g.fill('#0A0414')
    lw = w * (1 - .78 * ease(op))
    sk = 10 * ease(op)
    g.poly([(x - w / 2, y - h), (x - w / 2 + lw, y - h - sk), (x - w / 2 + lw, y + sk * .4), (x - w / 2, y)])
    g.paint(g.lgrad(x - w / 2, 0, x - w / 2 + lw, 0, [(0, col), (1, mix(col, '#000000', .25 * op))]))
    if lw > 30:
        for r in (0, 1):
            g.rrect(x - w / 2 + lw * .18, y - h + 18 + r * h * .48, lw * .64, h * .38, 6); g.stroke('#3A2018', 3, .7)
        g.circle(x - w / 2 + lw * .85, y - h * .48, 6); g.fill(BRASS)


def sarah(g, x, y, h, col=SIL, rim=LILAC, a=1.0, candle=False, t=0.0, face=1):
    """Faceless silhouette of a small woman in a long mourning dress and veil. Feet at (x, y)."""
    s = h / 600
    with g.at(x, y, S(s), sx=S(s) * face, sy=S(s), alpha=a):
        g.smooth([(-40, -540), (-74, -430), (-82, -300), (-60, -250), (60, -250), (82, -300), (74, -430), (40, -540)], close=True)
        g.fill(col, .55)                                                       # veil behind
        g.poly([(-44, -300), (44, -300), (128, -10), (138, 0), (-138, 0), (-128, -10)]); g.fill(col)   # skirt
        g.rrect(-52, -440, 104, 160, 40); g.fill(col)                            # bodice
        for side in (-1, 1):
            with g.at(side * 48, -420, 1, rot=side * -.35):
                g.rrect(-17, 0, 34, 150, 16); g.fill(col)
        g.rrect(-13, -468, 26, 40, 8); g.fill(col)
        g.circle(0, -506, 46); g.fill(col)
        g.circle(0, -556, 22); g.fill(col)                                       # hair bun
        if rim:
            g.ctx.arc(0, -506, 46, math.pi * 1.15, math.pi * 1.85); g.stroke(rim, 5, .55)
            g.ctx.arc(0, -556, 22, math.pi * 1.1, math.pi * 1.9); g.stroke(rim, 4, .45)
        if candle:
            g.rrect(-10, -330, 20, 46, 4); g.fill(PAPER)
            g.ellipse(0, -284, 26, 7); g.fill(BRASS)
            g.flame(0, -332, .2, t)


def figure(g, x, y, h, col=SIL, rim=LILAC, a=1.0, hood=False, face=1):
    """Faceless standing figure; hood=True gives a draped hood (the medium)."""
    s = h / 600
    with g.at(x, y, S(s), sx=S(s) * face, sy=S(s), alpha=a):
        if hood:
            g.poly([(-60, -460), (60, -460), (110, 0), (-110, 0)]); g.fill(col)
        else:
            for side in (-1, 1):
                g.rrect(side * 28 - 22, -240, 44, 240, 20); g.fill(col)
            g.rrect(-84, -460, 168, 250, 56); g.fill(col)
        for side in (-1, 1):
            with g.at(side * 76, -430, 1, rot=side * .18):
                g.rrect(-20, 0, 40, 200, 20); g.fill(col)
        g.rrect(-18, -490, 36, 40, 10); g.fill(col)
        g.circle(0, -540, 60); g.fill(col)
        if hood:
            g.smooth([(-78, -460), (-80, -560), (-40, -622), (40, -622), (80, -560), (78, -460)], close=True); g.fill(col)
            if rim:
                g.smooth([(-80, -560), (-40, -622), (40, -622), (80, -560)]); g.stroke(rim, 5, .55)
        elif rim:
            g.ctx.arc(0, -540, 60, math.pi * 1.1, math.pi * 1.9); g.stroke(rim, 5, .55)


def rifle(g, x, y, s=1.0, a=1.0):
    """A lever-action rifle shown as a museum display piece, lying flat."""
    with g.at(x, y, S(s), alpha=a):
        g.poly([(-200, -6), (-120, -16), (-70, -14), (-70, 12), (-120, 14), (-206, 30), (-214, 10)]); g.fill('#6A3A22')
        g.rrect(-74, -18, 64, 30, 6); g.fill(BRASS)
        g.rrect(-12, -14, 210, 10, 4); g.fill('#3A3440')
        g.rrect(-12, -2, 160, 9, 4); g.fill('#2A2430')
        g.rrect(40, -2, 80, 12, 5); g.fill('#6A3A22')
        g.ctx.move_to(-60, 12); g.ctx.curve_to(-60, 50, -14, 50, -18, 12); g.stroke('#3A3440', 6)


def wisp(g, x, y, s, t, a, seed=0):
    """A soft faceless spirit wisp, drifting."""
    sway = 12 * math.sin(t * 1.3 + seed)
    tail = 10 * math.sin(t * 2.1 + seed)
    with g.at(x + sway, y, S(s), alpha=a):
        g.glow(0, 0, 100, '#C8B8F0', .35)
        g.smooth([(-30, 0), (-26, -40), (0, -62), (26, -40), (30, 0), (22, 46), (8 + tail, 94), (-2, 58), (-16 + tail, 84), (-24, 40)], close=True)
        g.fill('#ECE4FF', .5)


def label(g, x, y, text, p, w=300, col=GREEN, tcol=PLATE, size=34, h=70):
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p))):
        g.pill(0, 0, w, h, col, text, tcol, size)


def stamp(g, x, y, text, p, col=RED, w=300, size=40, rot=-.08):
    if p <= 0:
        return
    with g.at(x, y, S(1.4 - .4 * ease(p)), rot=rot, alpha=clamp(p * 2)):
        g.rrect(-w / 2, -46, w, 92, 14); g.fill('#FFFFFF', .92)
        g.rrect(-w / 2, -46, w, 92, 14); g.stroke(col, 7)
        g.text(0, 14, text, size, col)


def bubble(g, x, y, w, h, text, p, size=44, tcol=INK, col='#FFFFFF', tail=(-1, 1), a=1.0):
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p)), alpha=a):
        g.rrect(-w / 2, -h / 2, w, h, 26); g.fill(col)
        tx, ty = tail
        g.poly([(tx * w * .2 - 18, h / 2 - 4), (tx * w * .2 + 18, h / 2 - 4), (tx * w * .32, h / 2 + 40 * ty)]); g.fill(col)
        g.text(0, size * .36, text, size, tcol)


def hoot(g, x, y, size, t, pose='idle', look=(0, 0)):
    mascots.draw(g, 'hoot', x, y, size, t, pose, look=look)


def first(I, stem, u, d=.4, lead=.05):
    """Pop on a word unless it is the line's first word, then pop on the shot start."""
    return I.at(stem, .5) if I.word(stem) > I.start + lead else prog(u, 0, d)


def dusk(g, seed=1, stars=12):
    night(g, '#160A34', '#5A2E6E', stars, seed)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: a staircase that climbs into the ceiling, a door high on the wall
    hall(g, I.t)
    sconce(g, 850, 800, I.t)
    sconce(g, 590, 690, I.t + 1)
    # a door set high on the wall with nothing below it
    g.glow(170, 700, 120, LILAC, .18)
    door(g, 170, 790, 96, 150, .3, 'dark', I.t)
    g.rrect(110, 790, 120, 10, 3); g.fill('#2A1810')
    # the staircase into the ceiling
    stairs(g, 320, 1120, 9, 54, 56, glow=1.0, t=I.t)
    g.rrect(90, 560, 800, 50, 0); g.fill('#170A26')                          # ceiling swallows the top step
    g.rrect(90, 604, 800, 10, 0); g.fill('#6A4A8A', .6)
    g.rrect(740, 606, 76, 8, 0); g.fill(GREEN, .95)
    g.glow(778, 612, 110, GREEN, .4 + .1 * math.sin(I.t * 3))
    g.ctx.restore()
    g.rrect(306, 1000, 28, 124, 6); g.fill('#5A3A28')                          # newel post
    g.rrect(300, 994, 40, 14, 6); g.fill('#8A5A3A')
    sarah(g, 205, 1140, 290, candle=True, t=I.t)
    hoot(g, 320, 985, 80, I.t, 'wow', look=(.6, -.6))


def s1(g, u, I):          # it's the Winchester Mystery House, in San Jose, California
    dusk(g, 2, 16)
    g.moon(800, 640, 30)
    palm(g, 160, 1080, 330, I.t)
    palm(g, 830, 1080, 300, I.t + 1)
    mansion(g, CX, 1080, .9, I.t)
    lawn(g, 1080, I.t)
    g.ctx.restore()
    label(g, CX, 1130, 'SAN JOSE, CALIFORNIA', I.at('san', .5), 470, GREEN, PLATE, 30, 64)


def s2(g, u, I):          # its owner, Sarah Winchester, was heir to a rifle fortune
    hall(g, I.t)
    sconce(g, 480, 700, I.t)
    # display plaque with a rifle, and a pile of gold coins
    g.rrect(450, 720, 400, 170, 14); g.fill(WOOD_D)
    g.rrect(462, 732, 376, 146, 10); g.fill('#5A3A2A')
    rifle(g, 650, 800, .85)
    g.rrect(580, 846, 140, 26, 5); g.fill(BRASS)
    g.text(650, 866, 'WINCHESTER', 18, '#3A2418')
    rich = I.at('fortune', 1.0)
    n = 4 + int(8 * rich)
    for k in range(n):
        g.ellipse(650 + (k % 2) * 6 - 3, 1090 - k * 16, 70, 18); g.fill('#B8902A')
        g.ellipse(650 + (k % 2) * 6 - 3, 1094 - k * 16 - 6, 70, 18); g.fill('#FFD24A')
    if rich > 0:
        g.sparkle(720, 1080 - n * 16, 16 * rich, '#FFFFFF', rich)
    g.ctx.restore()
    sarah(g, 270, 1140, 430)
    label(g, 270, 650, 'HEIR', I.at('heir', .5), 150, '#FFFFFF', PLATE, 34, 66)
    label(g, 650, 650, 'RIFLE FORTUNE', I.at('rifle', .5), 290, GREEN, PLATE, 30, 64)


def ranch(g, t, seed=4):
    dusk(g, seed, 14)
    g.moon(200, 650, 28)
    g.smooth([(90, 980), (300, 930), (560, 960), (890, 920), (890, 1060), (90, 1060)], close=True); g.fill('#24183E')
    for k in range(9):                                                      # orchard rows
        x = 120 + k * 92
        g.rrect(x - 4, 980, 8, 50, 3); g.fill('#1A1020')
        g.circle(x, 975, 34); g.fill('#1E3A2A')
        g.circle(x - 10, 965, 12); g.fill('#2E5A3A', .7)
    lawn(g, 1060, t)


def s3(g, u, I):          # in 1886 she bought a farmhouse here
    ranch(g, I.t)
    mansion(g, CX, 1070, 1.1, I.t, n=1)
    for k in range(17):                                                     # picket fence
        x = 110 + k * 46
        if abs(x - CX) < 60:
            continue
        g.poly([(x - 9, 1150), (x - 9, 1102), (x, 1090), (x + 9, 1102), (x + 9, 1150)]); g.fill('#D8D0E8', .8)
    g.rrect(90, 1116, 800, 8, 2); g.fill('#D8D0E8', .6)
    g.ctx.restore()
    with g.at(CX, 690, S(out_back(prog(u, 0, .45)))):
        g.text(0, 34, '1886', 96, LILAC, shadow=5)
    label(g, 230, 1000, '8 ROOMS', I.at('bought', .5), 200, '#FFFFFF', PLATE, 30, 62)
    label(g, 750, 1000, 'FARMHOUSE', I.at('farmhouse', .5), 250, GREEN, PLATE, 30, 62)


def s4(g, u, I):          # then she kept building, and building, and building
    ranch(g, I.t)
    D = dur(I)
    t0 = I.word('building') - .3
    step = max(.25, (I.start + D - .5 - t0) / 8)

    def grow(k):
        return 1.0 if k == 0 else ease(prog(I.t, t0 + (k - 1) * step, t0 + (k - 1) * step + .45))
    mansion(g, CX, 1070, .9, I.t, grow=grow)
    g.ctx.restore()
    # sparkles where the newest part is rising
    for k in range(1, 9):
        p = grow(k)
        if 0 < p < 1:
            dx, w, h, _ = PARTS[k]
            for j in range(3):
                g.sparkle(CX + dx * .9 + (j - 1) * 30, 1070 - h * p * .9 - 10, 14 * math.sin(p * math.pi), AMBER, 1)
    built = sum(1 for k in range(9) if grow(k) > .5)
    with g.at(780, 650, S(out_back(prog(u, 0, .4)))):
        g.pill(0, 0, 190, 64, PLATE, None)
        g.text(0, 12, 'ROOMS +' if built < 9 else 'ROOMS ++', 28, GREEN)
    label(g, 230, 650, 'AND BUILDING', I.at('building', .5), 260, '#FFFFFF', PLATE, 28, 60)


def s5(g, u, I):          # one report says a tower was torn down and rebuilt sixteen times
    night(g, '#120830', '#2A1650', 18, 6)
    mansion(g, 340, 1100, .7, I.t, n=4)
    # the tower: storeys stack up, then come down, again and again
    tx, base = 298, 1100 - 300 * .7
    ph = ((I.t - I.start) * .85) % 1
    for k in range(7):
        if ph < .7:
            on = clamp(ph / .7 * 7.5 - k)
            if on <= 0:
                continue
            yy = base - (k + 1) * 40
            with g.at(tx, yy + 40, S(out_back(on))):
                g.rrect(-42, -40, 84, 40, 3); g.paint(g.vgrad(-40, 0, [(0, WALL[0]), (1, WALL[1])]))
                g.rrect(-12, -32, 24, 26, 3); g.fill('#FFD89A', .8)
            if k == 6 and on >= 1:
                with g.at(tx, yy):
                    roof(g, 84, 0, 'tower')
        else:
            fp = (ph - .7) / .3
            yy = base - (k + 1) * 40 + fp * fp * (k + 1) * 40
            with g.at(tx + (k - 3) * 10 * fp, yy + 40, 1, rot=(k - 3) * .08 * fp, alpha=1 - fp):
                g.rrect(-42, -40, 84, 40, 3); g.fill(WALL[1])
    g.ctx.restore()
    # tally card
    g.card(640, 700, 220, 360, PLATE, 24, border=LILAC)
    g.text(750, 750, 'REBUILT', 28, '#FFFFFF')
    cnt = int(16 * clamp(prog(I.t, I.start + .2, I.word('sixteen'))))
    for k in range(cnt):
        grp, i = divmod(k, 5)
        gx, gy = 680 + (grp % 2) * 90, 790 + (grp // 2) * 110
        if i < 4:
            g.ctx.move_to(gx + i * 16, gy); g.ctx.line_to(gx + i * 16, gy + 70); g.stroke(GREEN, 6)
        else:
            g.ctx.move_to(gx - 8, gy + 60); g.ctx.line_to(gx + 56, gy + 10); g.stroke(GREEN, 6)
    label(g, 750, 1100, '16 TIMES?', I.at('sixteen', .5), 220, GREEN, PLATE, 32, 64)
    label(g, 300, 650, 'ONE REPORT', first(I, 'one', u), 250, '#FFFFFF', PLATE, 28, 60)


def s6(g, u, I):          # by the end: about 160 rooms and 10,000 windows
    night(g, '#100628', '#2E1A56', 22, 8)
    g.moon(180, 640, 28)
    tw = I.at('windows', .8)
    mansion(g, CX, 1050, .95, I.t * (1 + 2 * tw), lit=1.0)
    lawn(g, 1050, I.t)
    g.ctx.restore()
    label(g, 790, 660, '1922', prog(u, 0, .4), 150, LILAC, PLATE, 32, 62)
    label(g, 280, 1125, '~160 ROOMS', I.at('hundred', .5), 290, GREEN, PLATE, 32, 64)
    label(g, 690, 1125, '~10,000 WINDOWS', I.at('windows', .5), 330, '#FFFFFF', PLATE, 28, 64)


def s7(g, u, I):          # there are doors that open onto walls
    hall(g, I.t)
    sconce(g, 360, 700, I.t); sconce(g, 620, 700, I.t + 2)
    op = ease(prog(u, .1, 1.3))
    door(g, 200, 1110, 130, 260, 0)
    door(g, CX, 1110, 200, 380, op, 'wall', I.t)
    door(g, 780, 1110, 130, 260, ease(I.at('walls', 1.0)), 'wall', I.t)
    g.ctx.restore()
    stamp(g, CX, 670, 'JUST A WALL', I.at('walls', .5), RED, 340, 40)


def s8(g, u, I):          # and a second floor door that opens onto thin air
    night(g, '#100628', '#2A1650', 20, 10)
    g.moon(160, 650, 30)
    # side wall of the house
    g.rrect(260, 600, 630, 520, 0); g.paint(g.vgrad(600, 1120, [(0, WALL[0]), (1, WALL[1])]))
    for k in range(29):
        g.ctx.move_to(260, 610 + k * 18); g.ctx.line_to(890, 610 + k * 18); g.stroke('#24183A', 2, .45)
    g.poly([(240, 610), (890, 590), (890, 600), (240, 620)]); g.fill(ROOF)
    for wx in (380, 780):
        g.rrect(wx - 24, 980, 48, 70, 4); g.fill('#FFD89A', .8)
    g.rrect(756, 700, 48, 70, 4); g.fill('#FFD89A', .7)
    op = ease(prog(u, .1, 1.2))
    g.glow(560, 730, 140, AMBER, .2 * op)
    door(g, 560, 830, 120, 190, op, 'warm', I.t)
    g.rrect(490, 830, 140, 10, 3); g.fill('#2A1810')
    lawn(g, 1110, I.t)
    for k in range(6):
        g.circle(300 + k * 110, 1112, 40); g.fill('#183024')
    g.ctx.restore()
    g.ctx.move_to(660, 846); g.ctx.line_to(660, 1096); g.stroke('#FFFFFF', 4, .7, dash=[14, 12])
    g.arrow(660, 980, 660, 1100, '#FFFFFF', 4, 22, .7)
    label(g, 360, 760, '2ND FLOOR', first(I, 'second', u), 230, '#FFFFFF', PLATE, 28, 60)
    stamp(g, 560, 960, 'THIN AIR', I.at('air', .5), LILAC, 260, 40, rot=-.05)


def s9(g, u, I):          # the legend: a medium told her to build for spirits
    g.card(110, 590, 760, 560, '#3A2266', 36, border=LILAC)
    clip_panel(g, 110, 590, 760, 560, 36)
    g.glow(CX, 950, 260, LILAC, .18)
    g.glow(215, 900, 200, '#C8B8F0', .25); g.glow(765, 900, 200, '#C8B8F0', .25)
    sarah(g, 215, 1150, 380, face=1)
    figure(g, 765, 1150, 400, hood=True, face=-1)
    # round table with a cloth, a crystal ball and two candles
    g.ellipse(CX, 1010, 230, 46); g.fill('#3A1A4A')
    g.poly([(CX - 230, 1010), (CX + 230, 1010), (CX + 250, 1150), (CX - 250, 1150)]); g.fill('#3A1A4A')
    g.ellipse(CX, 1010, 230, 46); g.stroke('#6A4A8A', 3)
    for cx2 in (CX - 140, CX + 140):
        g.rrect(cx2 - 9, 960, 18, 46, 4); g.fill(PAPER)
        g.flame(cx2, 960, .14, I.t + cx2)
    g.glow(CX, 950, 120, LILAC, .45 + .15 * math.sin(I.t * 2.4))
    g.circle(CX, 950, 52); g.paint(g.rgrad(CX - 14, 934, 60, [(0, '#FFFFFF'), (.35, '#D8C8FF'), (1, '#6A4AB0')]))
    g.ellipse(CX, 1004, 40, 10); g.fill(BRASS)
    g.ctx.restore()
    stamp(g, 290, 670, 'THE LEGEND', first(I, 'legend', u), LILAC, 300, 38, rot=-.04)
    bubble(g, 680, 700, 330, 90, 'KEEP BUILDING', I.at('build', .5), 36, PLATE, '#FFFFFF', (1, 1))


def s10(g, u, I):         # the spirits of people lost to Winchester rifles
    hall(g, I.t, dim=.7)
    g.rrect(250, 760, 480, 190, 14); g.fill(WOOD_D)
    g.rrect(264, 774, 452, 162, 10); g.fill('#4A2E22')
    rifle(g, CX, 845, 1.05)
    g.rrect(420, 896, 140, 26, 5); g.fill(BRASS)
    g.text(CX, 916, 'WINCHESTER', 18, '#3A2418')
    rise = clamp(.35 + .65 * I.at('spirits', 1.2))
    for k in range(7):
        ph = ((I.t * .12) + k / 7) % 1
        wx = 150 + k * 115
        wy = 1100 - ph * 420
        wisp(g, wx, wy, .7 + .2 * (k % 3), I.t, rise * math.sin(ph * math.pi), seed=k)
    g.ctx.restore()
    label(g, 260, 650, 'THE LEGEND', prog(u, 0, .4), 240, LILAC, PLATE, 28, 60)
    label(g, CX, 1110, 'RESTLESS SPIRITS?', I.at('spirits', .5), 360, '#FFFFFF', PLATE, 28, 62)


def s11(g, u, I):         # stop building, the story goes, and she would die
    g.card(110, 590, 760, 560, '#100624', 36, border=LILAC)
    clip_panel(g, 110, 590, 760, 560, 36)
    # a plank and a hammer that never stops tapping
    g.rrect(140, 1050, 400, 40, 6); g.fill(WOOD)
    g.rrect(140, 1050, 400, 40, 6); g.stroke(WOOD_D, 3)
    g.rrect(326, 1010, 8, 42, 2); g.fill('#B8B8C8')
    g.ellipse(330, 1010, 14, 5); g.fill('#D8D8E8')
    sw = abs(math.sin((I.t - I.start) * 4.2))
    with g.at(430, 980, 1, rot=-.9 * sw):
        g.rrect(-12, -10, 170, 22, 9); g.fill(WOOD)
        g.rrect(-110, -26, 60, 54, 8); g.fill('#5A5A6A')
        g.rrect(-110, -26, 60, 54, 8); g.stroke('#8A8A9A', 3)
    if sw < .15:
        g.sparkle(330, 1006, 16, AMBER, 1)
    g.ctx.restore()
    # the stop sign
    with g.at(680, 800, 1):
        pts = [(math.cos(math.pi / 8 + k * math.pi / 4) * 110, math.sin(math.pi / 8 + k * math.pi / 4) * 110) for k in range(8)]
        g.poly(pts); g.fill(RED)
        g.poly(pts); g.stroke('#FFFFFF', 6)
        g.text(0, 20, 'STOP?', 54, '#FFFFFF')
    g.rrect(674, 910, 12, 150, 4); g.fill('#8A8A9A')
    label(g, 330, 650, 'THE STORY GOES', I.at('story', .5), 320, LILAC, PLATE, 28, 60)
    stamp(g, 680, 990, 'NEVER STOP', I.at('die', .5), LILAC, 300, 38, rot=-.05)


def s12(g, u, I):         # but historians doubt it; no record of that medium has been found
    g.card(110, 590, 760, 560, '#3A2266', 36, border=LILAC)
    clip_panel(g, 110, 590, 760, 560, 36)
    g.glow(210, 920, 220, '#C8B8F0', .25)
    figure(g, 210, 1150, 360)
    g.rrect(300, 1010, 560, 26, 6); g.fill(WOOD)
    g.rrect(330, 1036, 20, 120, 4); g.fill(WOOD_D); g.rrect(810, 1036, 20, 120, 4); g.fill(WOOD_D)
    # open ledger of mediums
    g.rrect(340, 780, 480, 230, 12); g.fill('#5A2A3A')
    for side in (0, 1):
        g.rrect(355 + side * 230, 792, 220, 208, 6); g.fill(PAPER)
    g.text(465, 830, 'MEDIUMS', 24, INK)
    g.text(695, 830, '1880s', 24, INK)
    for k in range(6):
        for side in (0, 1):
            g.rrect(372 + side * 230, 852 + k * 24, 180 - (k * 37) % 70, 8, 4); g.fill('#B8A88A', .75)
    sweep = (I.t - I.start) * 1.1
    mx = 580 + 150 * math.sin(sweep)
    my = 900 + 40 * math.sin(sweep * 1.7)
    g.circle(mx, my, 64); g.fill('#E8F0FF', .2)
    g.circle(mx, my, 64); g.stroke(BRASS, 10)
    with g.at(mx + 45, my + 45, 1, rot=-.8):
        g.rrect(-12, 0, 24, 100, 10); g.fill(WOOD)
    g.ctx.restore()
    label(g, 220, 660, 'HISTORIANS', first(I, 'but', u), 250, '#FFFFFF', PLATE, 28, 60)
    stamp(g, 600, 680, 'NO RECORD', I.at('record', .5), RED, 300, 42)


def s13(g, u, I):         # many dead end stairs likely came from the 1906 earthquake
    night(g, '#100628', '#2E1A56', 18, 12)
    q = I.word('nineteen') + .3
    shake = clamp(prog(I.t, q - .25, q + .1)) * (1 - clamp(prog(I.t, q + 1.2, q + 1.8)))
    sx = 10 * shake * math.sin(I.t * 55)
    sy = 5 * shake * math.sin(I.t * 43 + 1)
    fall = clamp(prog(I.t, q + .2, q + 1.4))
    X, Y, SC = CX + sx, 1050 + sy, .85
    if fall <= 0:
        mansion(g, X, Y, SC, I.t)
    else:
        mansion(g, X, Y, SC, I.t, cut=CUT)
        for k in range(9):
            dx, w, h, kind = PARTS[k]
            if h <= CUT:
                continue
            drop = fall * fall * 300
            with g.at(X + dx * SC + (dx / 6) * fall, Y - CUT * SC + drop, S(SC), rot=(.4 if dx > 0 else -.4) * fall, alpha=1 - fall):
                part(g, k, I.t, 1.0, 1.0, hfix=h - CUT, origin=True)
                roof(g, w, -(h - CUT), kind)
        for k in range(5):
            g.smoke(X - 300 + k * 150, Y - 40, I.t, .5, '#B8A8D0', .35 * clamp(fall * 2), 4, k)
    lawn(g, 1050, I.t)
    g.ctx.restore()
    # seismograph strip
    g.rrect(130, 1090, 720, 70, 16); g.fill(PLATE, .9)
    amp = 3 + 26 * shake
    g.ctx.move_to(150, 1125)
    for i in range(1, 69):
        x = 150 + i * 10
        g.ctx.line_to(x, 1125 + amp * math.sin(i * 1.7 + I.t * 18) * (.5 + .5 * math.sin(i * .37)))
    g.stroke(GREEN, 3)
    with g.at(790, 690, S(out_back(I.at('nineteen', .5)))):
        g.text(0, 30, '1906', 84, AMBER, shadow=5)
    label(g, 250, 660, 'DEAD ENDS', first(I, 'many', u), 230, '#FFFFFF', PLATE, 28, 60)


def s14(g, u, I):         # it wrecked the top floors, and she never rebuilt them
    night(g, '#100628', '#2E1A56', 18, 14)
    X, Y, SC = CX, 1070, .9
    ghost = ease(prog(u, 0, 1.0))
    with g.at(X, Y, S(SC)):
        for k in range(9):
            dx, w, h, kind = PARTS[k]
            if h > CUT:
                with g.at(dx, 0):
                    g.rrect(-w / 2, -h, w, h - CUT, 2); g.stroke(LILAC, 3, .45 * ghost, dash=[10, 10])
                    if kind == 'gable':
                        g.poly([(-w / 2 - 14, -h), (0, -h - w * .42), (w / 2 + 14, -h)], close=False)
                    elif kind == 'tower':
                        g.poly([(-w / 2 - 12, -h), (0, -h - w * 1.25), (w / 2 + 12, -h)], close=False)
                    g.stroke(LILAC, 3, .45 * ghost, dash=[10, 10])
    mansion(g, X, Y, SC, I.t, cut=CUT)
    # a staircase left climbing out of the broken top, into the air
    with g.at(X - 60 * SC, Y - CUT * SC, S(SC)):
        stairs(g, -70, 0, 4, 30, 30, rail=False, glow=1.0, t=I.t)
    lawn(g, Y, I.t)
    g.ctx.restore()
    label(g, 250, 650, 'TOP FLOORS GONE', I.at('top', .5), 310, '#FFFFFF', PLATE, 26, 60)
    label(g, 700, 650, 'NEVER REBUILT', I.at('rebuilt', .5), 290, GREEN, PLATE, 28, 60)
    label(g, CX, 1130, 'STAIRS TO NOWHERE', prog(u, .3, .8), 360, LILAC, PLATE, 28, 60)


def s15(g, u, I):         # so what built it: ghosts, or one woman's endless experiment?
    g.rrect(90, 560, 800, 620, 36); g.paint(g.vgrad(560, 1180, [(0, '#140826'), (1, '#2A1248')]))
    clip_panel(g)
    # left: ghosts
    for k in range(4):
        ph = ((I.t * .15) + k / 4) % 1
        wisp(g, 170 + k * 80, 1080 - ph * 360, .75, I.t, .9 * math.sin(ph * math.pi), seed=k)
    # right: blueprint with the house drawn in white and a pencil sketching
    g.rrect(CX, 560, 400, 620, 0); g.fill('#1A3A7A')
    for k in range(14):
        g.ctx.move_to(CX + k * 30, 560); g.ctx.line_to(CX + k * 30, 1180); g.stroke('#5A8AD8', 1.5, .35)
    for k in range(21):
        g.ctx.move_to(CX, 560 + k * 30); g.ctx.line_to(890, 560 + k * 30); g.stroke('#5A8AD8', 1.5, .35)
    outline(g, 690, 1030, .45, .9)
    pt = (I.t - I.start) * 1.4
    px, py = 690 + 120 * math.sin(pt), 900 + 50 * math.sin(pt * 1.9)
    with g.at(px, py, 1, rot=.6):
        g.rrect(-8, -110, 16, 100, 4); g.fill(AMBER)
        g.poly([(-8, -10), (8, -10), (0, 8)]); g.fill('#E8D0B0')
    g.ctx.move_to(CX, 560); g.ctx.line_to(CX, 1180); g.stroke(LILAC, 4, .6)
    g.ctx.restore()
    label(g, 290, 660, 'GHOSTS?', I.at('ghosts', .5), 210, LILAC, PLATE, 32, 64)
    label(g, 690, 660, 'EXPERIMENT?', I.at('experiment', .5), 270, GREEN, PLATE, 30, 64)
    hoot(g, CX, 1090, 110, I.t, 'think', look=(.5, -.4))


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15])}
