"""Strange But True #12: Phineas Gage and the iron rod (1848). Visual zone y 560-1180, centre x 490.
A real historical person: shown only as a faceless silhouette. The injury is never drawn: the rod's path is a
clean dashed line on a plain profile diagram, with no wound and no blood."""
import math
import random

import mascots
from core.gfx import ease, out_back, prog, lerp, clamp, shade, mix

CX = 490
GREEN = '#39FF88'
LILAC = '#B48CFF'
PLATE = '#2A1352'
NIGHT = '#1A0B34'
ROCK, ROCK_D = '#6A5A86', '#3A2E58'
IRON, IRON_D = '#C9CCD8', '#7A7E92'
AMBER = '#FFC85A'
RED = '#FF5C7A'
FIG = '#120618'
PAPER = '#F4EEDC'
INK = '#3A2A4A'


def S(v):
    """Keep a scale above zero: cairo cannot draw through a zero-scale matrix."""
    return max(.001, v)


def clip_panel(g, x=90, y=560, w=800, h=620, r=36):
    g.ctx.save(); g.rrect(x, y, w, h, r); g.ctx.clip()


# ------------------------------------------------------------------ helpers
def night(g, t=0.0, x=90, y=560, w=800, h=620, moon=True, hills=True):
    """Moonlit Vermont: night sky, stars, soft rolling hills (inside the panel clip)."""
    g.rrect(x, y, w, h, 36); g.paint(g.vgrad(y, y + h, [(0, '#140830'), (.6, '#3A1A62'), (1, '#4A2A6A')]))
    clip_panel(g, x, y, w, h)
    R = random.Random(12)
    for k in range(26):
        g.circle(x + R.uniform(20, w - 20), y + R.uniform(15, h * .45), R.uniform(1.3, 3)); g.fill('#FFFFFF', R.uniform(.3, .8) * (.75 + .25 * math.sin(t * 2 + k)))
    if moon:
        g.moon(x + w - 140, y + 110, 40)
    if hills:
        g.ctx.move_to(x, y + h * .58)
        g.ctx.curve_to(x + 180, y + h * .42, x + 330, y + h * .5, x + 470, y + h * .47)
        g.ctx.curve_to(x + 600, y + h * .44, x + 720, y + h * .52, x + w, y + h * .48)
        g.ctx.line_to(x + w, y + h); g.ctx.line_to(x, y + h); g.ctx.close_path()
        g.paint(g.vgrad(y + h * .42, y + h, [(0, '#2E1650'), (1, '#1A0A30')]))
        # pine tips along the ridge
        for k in range(14):
            px = x + 30 + k * 58
            py = y + h * .5 + 12 * math.sin(k * 1.7) + 10
            g.poly([(px - 16, py + 26), (px, py - 22), (px + 16, py + 26)]); g.fill('#22103E')
    g.ctx.restore()


def ground(g, y, x0=90, x1=890, bottom=1180, col='#3A2458', col2='#1E1036'):
    g.rrect(x0, y, x1 - x0, bottom - y, 0); g.paint(g.vgrad(y, bottom, [(0, col), (1, col2)]))


def tracks(g, y, x0=90, x1=890, a=1.0):
    """Side-on railroad: wooden ties and two rail lines."""
    for k in range(int((x1 - x0) / 46) + 1):
        g.rrect(x0 + k * 46, y - 6, 30, 20, 4); g.fill('#5A3A2A', a)
    g.rrect(x0, y - 12, x1 - x0, 8, 3); g.fill('#B8BCD0', a)


def silhouette(g, x, y, h, col=FIG, a=1.0, hat=None, sit=False, arm=0.0, rim=None):
    """Faceless rounded figure, feet (or seat) at (x, y). hat: None / 'cap' / 'top'. arm: right-arm raise (rad)."""
    s = h / 600
    with g.at(x, y, S(s), alpha=a):
        if sit:
            g.rrect(-60, -60, 170, 52, 26); g.fill(col)                       # thighs forward
            g.rrect(70, -60, 48, 120, 24); g.fill(col)                         # shins down
            top = -60
        else:
            for side in (-1, 1):
                g.rrect(side * 36 - 26, -270, 52, 270, 26); g.fill(col)
            top = -230
        g.rrect(-95, top - 240, 190, 250, 70); g.fill(col)
        with g.at(-92, top - 210, 1, rot=.2):
            g.rrect(-22, 0, 44, 200, 22); g.fill(col)
        with g.at(92, top - 210, 1, rot=-.2 - arm):
            g.rrect(-22, 0, 44, 200, 22); g.fill(col)
        g.circle(0, top - 330, 74); g.fill(col)
        if hat == 'cap':
            g.ctx.arc(0, top - 345, 78, math.pi, 2 * math.pi); g.ctx.close_path(); g.fill(col)
            g.rrect(-10, top - 352, 120, 18, 9); g.fill(col)
        elif hat == 'top':
            g.rrect(-62, top - 520, 124, 150, 10); g.fill(col)
            g.rrect(-100, top - 384, 200, 22, 11); g.fill(col)
        if rim:
            g.circle(0, top - 330, 74); g.stroke(rim, 5, .55)


def bar(g, x, y, length, rot=0.0, w=22, glow=0.0, a=1.0):
    """The tamping iron, centred at (x, y): round blunt end on the left, tapering to a point on the right."""
    with g.at(x, y, 1, rot=rot, alpha=a):
        if glow > 0:
            for k in range(3):
                g.rrect(-length / 2 - 10, -w * (1.2 + k * .6), length + 20, w * (2.4 + k * 1.2), w * (1.2 + k * .6))
                g.fill(GREEN, .10 * glow)
        L = length
        taper = L * .28
        g.ctx.move_to(-L / 2 + w / 2, -w / 2)
        g.ctx.line_to(L / 2 - taper, -w / 2)
        g.ctx.line_to(L / 2, -w * .1)
        g.ctx.line_to(L / 2, w * .1)
        g.ctx.line_to(L / 2 - taper, w / 2)
        g.ctx.line_to(-L / 2 + w / 2, w / 2)
        g.ctx.arc(-L / 2 + w / 2, 0, w / 2, math.pi / 2, 3 * math.pi / 2)
        g.ctx.close_path()
        g.paint(g.lgrad(0, -w / 2, 0, w / 2, [(0, '#F0F2FA'), (.45, IRON), (1, IRON_D)]))
        g.ctx.move_to(-L / 2 + w, -w * .22); g.ctx.line_to(L / 2 - taper, -w * .22); g.stroke('#FFFFFF', 3, .55)


def rock_section(g, x=90, y=760, w=800, h=420, hole_x=490, hole_w=56, hole_d=300, powder=1.0, t=0.0):
    """Cut-away of a rock ledge with a drilled hole; powder (0..1) fills the bottom of the hole."""
    g.rrect(x, y, w, h, 0); g.paint(g.vgrad(y, y + h, [(0, ROCK), (1, ROCK_D)]))
    R = random.Random(4)
    for k in range(16):
        cx, cy = x + R.uniform(30, w - 30), y + R.uniform(40, h - 20)
        if abs(cx - hole_x) < hole_w + 40:
            continue
        g.ctx.move_to(cx - 30, cy); g.ctx.line_to(cx + R.uniform(-10, 10), cy - R.uniform(10, 24)); g.ctx.line_to(cx + 34, cy + 4)
        g.stroke('#8A7AA8', 3, .5)
    g.rrect(x, y - 6, w, 12, 6); g.fill('#9A8AB8')
    g.rrect(hole_x - hole_w / 2, y - 2, hole_w, hole_d, hole_w / 2); g.fill('#140A22')
    if powder > 0:
        ph = 120 * powder
        g.rrect(hole_x - hole_w / 2 + 6, y + hole_d - ph - 8, hole_w - 12, ph, 14); g.fill('#2A2A3A')
        R2 = random.Random(9)
        for k in range(int(26 * powder)):
            g.circle(hole_x + R2.uniform(-hole_w / 2 + 12, hole_w / 2 - 12), y + hole_d - 14 - R2.uniform(0, ph - 12), 3.5)
            g.fill('#8A8AA0', .8)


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


def sparks(g, x, y, p, t, n=14, r=160, seed=2):
    """A burst of little green-gold sparks expanding with p."""
    if p <= 0:
        return
    R = random.Random(seed)
    g.glow(x, y, r * 1.2, AMBER, .5 * (1 - p * .6))
    for k in range(n):
        a = R.uniform(0, math.tau)
        d = r * ease(p) * R.uniform(.5, 1)
        g.sparkle(x + math.cos(a) * d, y + math.sin(a) * d, R.uniform(8, 16) * (1 - .5 * p), GREEN if k % 2 else AMBER, 1 - .6 * p)


def profile(g, x, y, s=1.0, col='#2A1A48', edge=LILAC, a=1.0):
    """A plain side-view head and neck facing right, no features: a diagram outline. (x, y) = head centre."""
    pts = [(-90, 300), (-85, 170), (-140, 60), (-160, -50), (-120, -150), (-30, -195), (70, -175), (130, -115),
           (150, -40), (186, 12), (152, 38), (160, 72), (142, 118), (70, 140), (42, 196), (52, 300)]
    with g.at(x, y, S(s), alpha=a):
        g.smooth(pts, close=True); g.fill(col)
        g.smooth(pts, close=True); g.stroke(edge, 5, .8)


def brain(g, x, y, s=1.0, front=0.0, t=0.0):
    """A friendly stylised brain, side view facing right; front (0..1) lights the frontal lobe green."""
    with g.at(x, y, S(s)):
        g.smooth([(-190, 40), (-200, -40), (-150, -110), (-60, -150), (40, -150), (130, -120), (190, -50), (200, 30),
                  (150, 90), (40, 110), (-60, 120), (-150, 100)], close=True)
        g.paint(g.lgrad(-200, 0, 200, 0, [(0, '#C8A8F0'), (1, '#9C78D8')]))
        if front > 0:
            g.ctx.save()
            g.smooth([(-190, 40), (-200, -40), (-150, -110), (-60, -150), (40, -150), (130, -120), (190, -50), (200, 30),
                      (150, 90), (40, 110), (-60, 120), (-150, 100)], close=True)
            g.ctx.clip()
            g.circle(170, -40, 40 + 80 * ease(front)); g.fill(GREEN, .75 * front)
            g.ctx.restore()
        # folds: wavy grooves, not arcs (arcs read as a face)
        for (x0, y0, x1, y1, ph) in ((-170, -30, -20, -110, 0), (-150, 50, 60, -20, 1), (-60, 90, 170, 20, 2), (20, -130, 120, -60, 3),
                                     (-120, -90, -40, 20, 4)):
            n = 24
            for i in range(n + 1):
                f = i / n
                px, py = lerp(x0, x1, f), lerp(y0, y1, f)
                dx, dy = x1 - x0, y1 - y0
                L = math.hypot(dx, dy)
                o = 12 * math.sin(f * math.pi * 4 + ph)
                (g.ctx.move_to if i == 0 else g.ctx.line_to)(px - dy / L * o, py + dx / L * o)
            g.stroke('#6A4AA8', 6, .6)
        g.ctx.move_to(-10, -150); g.ctx.curve_to(10, -60, -40, 0, 20, 100); g.stroke('#6A4AA8', 7, .7)
        # brain stem / cerebellum
        g.smooth([(-150, 100), (-120, 150), (-60, 150), (-40, 110)], close=True); g.fill('#8A68C8')
        g.rrect(-70, 120, 36, 90, 18); g.fill('#8A68C8')


def skull(g, x, y, s=1.0, a=1.0):
    """A plain, pale museum skull, front view, kept simple (no wound drawn)."""
    with g.at(x, y, S(s), alpha=a):
        g.smooth([(-80, 10), (-86, -60), (-50, -110), (0, -122), (50, -110), (86, -60), (80, 10), (56, 40), (44, 80),
                  (-44, 80), (-56, 40)], close=True)
        g.paint(g.vgrad(-122, 80, [(0, '#F6F0E0'), (1, '#CFC6B0')]))
        for side in (-1, 1):
            g.ellipse(side * 34, -10, 24, 20); g.fill('#3A2A3A')
        g.poly([(-8, 22), (8, 22), (0, 6)]); g.fill('#3A2A3A')
        for k in range(5):
            g.rrect(-32 + k * 14, 56, 10, 18, 3); g.fill('#BDB49E')


def ox_cart(g, x, y, s=1.0, t=0.0, roll=0.0):
    """Side view: an ox pulling a two-wheel cart to the right; (x, y) = ground under the wheel."""
    with g.at(x, y, S(s)):
        # cart
        g.rrect(-150, -150, 230, 70, 10); g.fill('#7A4E36')
        for k in range(4):
            g.rrect(-150 + k * 60, -150, 6, 70, 3); g.fill('#5A3422')
        g.ctx.move_to(70, -110); g.ctx.line_to(200, -100); g.stroke('#5A3422', 10)
        # wheel
        g.circle(-40, -50, 52); g.stroke('#4A2A1A', 12)
        for k in range(6):
            a = roll + k * math.pi / 3
            g.ctx.move_to(-40, -50); g.ctx.line_to(-40 + math.cos(a) * 48, -50 + math.sin(a) * 48); g.stroke('#4A2A1A', 6)
        g.circle(-40, -50, 10); g.fill('#4A2A1A')
        # ox
        step = math.sin(t * 5) * 8
        with g.at(300, 0, 1):
            for k, lx in enumerate((-80, -50, 50, 80)):
                g.rrect(lx - 12, -90 + (step if k % 2 else -step) * .3, 24, 90, 10); g.fill('#3A2030')
            g.smooth([(-110, -150), (-100, -200), (60, -210), (110, -170), (110, -100), (-100, -90)], close=True); g.fill('#4A2A3A')
            g.smooth([(100, -190), (160, -200), (175, -150), (150, -125), (110, -130)], close=True); g.fill('#4A2A3A')
            g.ctx.move_to(130, -200); g.ctx.curve_to(120, -235, 150, -240, 165, -230); g.stroke('#E8DCC0', 6)
            g.ctx.move_to(-108, -180); g.ctx.curve_to(-130, -150, -125, -120, -120, -110); g.stroke('#3A2030', 6)


def stagecoach(g, x, y, s=1.0, t=0.0):
    """A stagecoach pulled by two horses to the right; (x, y) = ground under the coach."""
    with g.at(x, y, S(s)):
        roll = t * 6
        for wx, r in ((-120, 46), (40, 56)):
            g.circle(wx, -r, r); g.stroke('#2A1420', 10)
            for k in range(6):
                a = roll + k * math.pi / 3
                g.ctx.move_to(wx, -r); g.ctx.line_to(wx + math.cos(a) * r, -r + math.sin(a) * r); g.stroke('#2A1420', 5)
        g.smooth([(-180, -80), (-190, -200), (-150, -250), (90, -250), (120, -200), (110, -80)], close=True)
        g.paint(g.vgrad(-250, -80, [(0, '#B8402A'), (1, '#7A2418')]))
        g.rrect(-130, -225, 90, 70, 10); g.fill('#F4D27A', .85)
        g.rrect(-20, -225, 90, 70, 10); g.fill('#F4D27A', .85)
        g.rrect(-200, -265, 330, 18, 8); g.fill('#5A1A10')
        # driver: faceless silhouette on the box seat, reins out front
        with g.at(150, -150, 1):
            g.rrect(-20, -100, 60, 90, 24); g.fill(FIG)
            g.circle(10, -130, 28); g.fill(FIG)
            g.rrect(-24, -162, 70, 12, 6); g.fill(FIG)
            g.ctx.move_to(40, -70); g.ctx.line_to(150, -50); g.stroke('#2A1420', 4)
        # horses
        for hx, ph in ((300, 0), (420, 1.6)):
            with g.at(hx, 0, 1):
                gal = math.sin(t * 9 + ph)
                for k, lx in enumerate((-50, -30, 40, 60)):
                    with g.at(lx, -110, 1, rot=(gal if k % 2 else -gal) * .35):
                        g.rrect(-8, 0, 16, 110, 8); g.fill('#3A1E14')
                g.smooth([(-70, -110), (-60, -170), (50, -175), (80, -140), (70, -105), (-60, -100)], close=True); g.fill('#4A2A1A')
                g.poly([(55, -160), (100, -230), (130, -220), (90, -150)]); g.fill('#4A2A1A')
                g.ellipse(125, -215, 26, 14); g.fill('#4A2A1A')
                g.ctx.move_to(-68, -150); g.ctx.line_to(-100, -110 + 10 * gal); g.stroke('#2A1408', 8)


def hoot(g, x, y, size, t, pose='idle', look=(0, 0)):
    mascots.draw(g, 'hoot', x, y, size, t, pose, look=look)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: moonlit rock cut, faceless foreman, glowing iron bar streaking up into the sky
    night(g, I.t)
    clip_panel(g)
    ground(g, 1010)
    g.rrect(90, 930, 330, 90, 0); g.paint(g.vgrad(930, 1020, [(0, ROCK), (1, ROCK_D)]))
    g.poly([(90, 930), (240, 900), (420, 930)]); g.fill(ROCK)
    tracks(g, 1060)
    # dashed flight path and the bar rising through it
    path = [(330, 930), (430, 800), (560, 690), (700, 620)]
    g.ctx.move_to(*path[0])
    for p in path[1:]:
        g.ctx.line_to(*p)
    g.stroke(GREEN, 4, .55, dash=[16, 12])
    fl = .5 + .5 * ease(prog(u, 0, 1.2))
    bx, by = lerp(430, 640, fl), lerp(800, 650, fl)
    bar(g, bx, by, 300, rot=-.72, w=20, glow=1)
    for k in range(8):
        f = k / 8
        g.sparkle(bx - 180 * f + 10 * math.sin(I.t * 4 + k), by + 130 * f, 14 * (1 - f), GREEN if k % 2 else AMBER, .9 * (1 - f))
    sparks(g, 330, 930, .35 + .15 * math.sin(I.t * 3), I.t, 10, 110, 5)
    g.ctx.restore()
    silhouette(g, 250, 1020, 220, hat='cap', rim=LILAC)
    hoot(g, 780, 990, 120, I.t, 'wow', look=(-1, -.4))


def s1(g, u, I):          # Vermont, 1848: a railroad crew, Gage as foreman
    night(g, I.t)
    clip_panel(g)
    ground(g, 1000)
    lay = ease(prog(u, 0, 2.6))
    tracks(g, 1060, 90, lerp(200, 890, lay))
    g.ctx.restore()
    for k, (x, h) in enumerate(((480, 170), (600, 160), (720, 175))):
        silhouette(g, x, 1040, h, '#1A0A26', clamp(prog(u, .2 + k * .15, .6 + k * .15)), hat='cap')
    silhouette(g, 250, 1040, 240, hat='cap', rim=LILAC, arm=.8 * ease(prog(I.t, I.word('led'), I.word('crew'))))
    with g.at(CX, 690, S(out_back(prog(u, 0, .4)) * (1 - .35 * ease(prog(I.t, I.word('phineas') - .2, I.word('phineas') + .3))))):
        g.text(0, 40, '1848', 120, LILAC, shadow=5)
    label(g, 760, 640, 'VERMONT', prog(u, .05, .4), 230, '#FFFFFF', PLATE, 32)
    label(g, 250, 1120, 'FOREMAN', I.at('led', .5), 220, GREEN, PLATE, 32)


def s2(g, u, I):          # packing blasting powder into the rock with an iron bar
    night(g, I.t, hills=False)
    clip_panel(g)
    pw = ease(prog(I.t, I.word('blasting') - .2, I.word('rock')))
    rock_section(g, powder=pw)
    # bar tamps up and down in the hole
    tap = ease(prog(I.t, I.word('iron') - .5, I.word('bar') + .2))
    bob = abs(math.sin(I.t * 4)) * 60 * tap
    by = lerp(560, 760, tap) + bob
    bar(g, 490, by, 380, rot=math.pi / 2, w=26)
    g.ctx.restore()
    label(g, 250, 650, 'BLASTING POWDER', I.at('blasting', .5), 330, AMBER, PLATE, 28)
    label(g, 700, 650, 'IRON BAR', I.at('iron', .5), 220, '#FFFFFF', PLATE, 30)
    with g.at(640, 1000, S(out_back(prog(I.t, I.word('blasting') + .1, I.word('blasting') + .6)))):
        g.arrow(0, 0, -100, 30, AMBER, 8, 24)


def s3(g, u, I):          # over three and a half feet of iron, thirteen pounds
    g.card(110, 590, 760, 560, PLATE, 36, border=LILAC)
    sl = ease(prog(u, 0, .5))
    bar(g, lerp(-200, CX, sl), 760, 640, 0, w=30)
    # ruler under the bar
    m = ease(prog(I.t, I.word('three') - .2, I.word('feet') + .2))
    x0, x1 = 170, 810
    g.ctx.move_to(x0, 830); g.ctx.line_to(lerp(x0, x1, m), 830); g.stroke(AMBER, 5)
    for k in range(int(43 * m) + 1):
        xx = x0 + k * (x1 - x0) / 43
        g.ctx.move_to(xx, 830); g.ctx.line_to(xx, 830 + (22 if k % 12 == 0 else 10)); g.stroke(AMBER, 3)
    if m > .98:
        g.text(CX, 900, '3 FT 7 IN', 44, AMBER)
    # hanging weight tag
    w = I.at('thirteen', .6)
    with g.at(CX, 1060, S(out_back(w)), rot=.06 * math.sin(I.t * 3)):
        g.rrect(-150, -55, 300, 110, 22); g.fill('#FFFFFF')
        g.circle(-110, 0, 14); g.fill(PLATE)
        g.text(30, 22, '13 LB', 64, PLATE)


def s4(g, u, I):          # a spark set the powder off too early
    night(g, I.t, hills=False)
    clip_panel(g)
    rock_section(g, powder=1)
    bar(g, 490, 760, 380, rot=math.pi / 2, w=26)
    sp = prog(I.t, I.word('spark') - .1, I.word('spark') + .5)
    if 0 < sp < 1:
        g.sparkle(470, 1030, 30 * math.sin(math.pi * sp), AMBER, 1)
    boom = prog(I.t, I.word('powder') - .1, I.word('early') + .4)
    if boom > 0:
        g.glow(490, 1000, 300 * ease(boom), AMBER, .7 * (1 - .4 * boom))
        sparks(g, 490, 980, boom, I.t, 18, 260, 7)
    g.ctx.restore()
    label(g, 260, 650, 'SPARK', I.at('spark', .4), 180, AMBER, PLATE, 32)
    stamp(g, 690, 660, 'TOO EARLY', I.at('early', .5), RED, 300, 40)


def s5(g, u, I):          # the bar's path: up through the cheek and out the top of the head (diagram only)
    g.card(110, 590, 760, 560, '#0E0828', 36, border=LILAC)
    for k in range(9):
        g.ctx.move_to(110 + k * 95, 590); g.ctx.line_to(110 + k * 95, 1150); g.stroke(LILAC, 1.5, .08)
    hx, hy, s = 440, 905, 1.0
    clip_panel(g, 110, 590, 760, 560)
    profile(g, hx, hy, s)
    # a straight path from below the cheek to above the crown (head-local entry (100, 70), exit (0, -200))
    a = (hx + s * 150, hy + s * 205)
    b = (hx - s * 50, hy - s * 335)
    f = ease(prog(I.t, I.word('shot') - .1, I.word('head') + .3))
    g.ctx.move_to(*a); g.ctx.line_to(lerp(a[0], b[0], f), lerp(a[1], b[1], f)); g.stroke(GREEN, 6, .95, dash=[18, 12])
    ang = math.atan2(b[1] - a[1], b[0] - a[0])
    bx, by = lerp(a[0], b[0], f), lerp(a[1], b[1], f)
    with g.at(bx, by, 1, rot=ang):
        g.poly([(0, 0), (-30, -16), (-30, 16)]); g.fill(GREEN)
    g.circle(hx + s * 100, hy + s * 70, 10); g.fill(GREEN, clamp(f * 4 - 1))
    g.ctx.restore()
    label(g, 750, 990, 'CHEEK', I.at('cheek', .5), 180, GREEN, PLATE, 30)
    label(g, 730, 650, 'OUT THE TOP', I.at('top', .5), 260, '#FFFFFF', PLATE, 30)


def s6(g, u, I):          # it landed about 80 feet away
    night(g, I.t)
    clip_panel(g)
    ground(g, 1010)
    land = ease(prog(I.t, I.start, I.word('landed') + .1))
    x = lerp(220, 760, land)
    y = 1010 - 380 * math.sin(math.pi * land) - 40 * (1 - land)
    if land < 1:
        bar(g, x, y, 150, rot=-math.pi / 2 + land * math.pi * 1.3, w=12, glow=.6)
    else:
        bar(g, 770, 960, 150, rot=-1.25, w=12, glow=.4)
        sparks(g, 790, 1010, prog(I.t, I.word('landed') + .1, I.word('landed') + .8), I.t, 10, 90, 3)
    g.ctx.restore()
    silhouette(g, 200, 1030, 160, hat='cap')
    d = ease(prog(I.t, I.word('eighty') - .3, I.word('away') + .2))
    if d > 0:
        y0 = 1110
        g.ctx.move_to(200, y0); g.ctx.line_to(lerp(200, 770, d), y0); g.stroke(AMBER, 5, .95, dash=[14, 10])
        g.ctx.move_to(200, y0 - 18); g.ctx.line_to(200, y0 + 18); g.stroke(AMBER, 5)
        if d > .98:
            g.ctx.move_to(770, y0 - 18); g.ctx.line_to(770, y0 + 18); g.stroke(AMBER, 5)
    label(g, 490, 700, '~80 FEET', I.at('eighty', .5), 260, AMBER, PLATE, 40, 84)


def s7(g, u, I):          # within minutes he was talking, then rode an ox cart to town, sitting up
    night(g, I.t)
    clip_panel(g)
    ground(g, 1060, col='#3A2458')
    g.rrect(90, 1060, 800, 30, 0); g.fill('#5A4070')
    cart = ease(prog(I.t, I.word('ox') - .5, I.word('sitting') + .6))
    if cart > 0:
        for k in range(3):
            hx = 760 + k * 70 - 0 * cart
            g.rrect(hx, 960, 56, 100, 6); g.fill('#2A1640', cart)
            g.poly([(hx - 6, 962), (hx + 28, 920), (hx + 62, 962)]); g.fill('#2A1640', cart)
            g.rrect(hx + 18, 990, 18, 22, 3); g.fill(AMBER, .9 * cart)
    g.ctx.restore()
    talk = 1 - ease(prog(I.t, I.word('ox') - .6, I.word('ox') - .1))
    if talk > 0:
        # sitting up, talking: a speech bubble with dots, and a small clock
        silhouette(g, 330, 1060, 200, a=talk, sit=True, rim=LILAC)
        with g.at(560, 740, S(out_back(I.at('talking', .5)) * talk)):
            g.rrect(-130, -70, 260, 140, 40); g.fill('#FFFFFF')
            g.poly([(-90, 60), (-130, 120), (-40, 66)]); g.fill('#FFFFFF')
            for k in range(3):
                g.circle(-60 + k * 60, 0, 14 + 4 * math.sin(I.t * 6 + k)); g.fill(PLATE)
        with g.at(220, 690, S(out_back(prog(u, 0, .35)) * talk)):
            g.circle(0, 0, 70); g.fill('#FFFFFF')
            g.circle(0, 0, 70); g.stroke(LILAC, 6)
            a = -math.pi / 2 + ease(prog(u, 0, 1.4)) * math.pi * .7
            g.ctx.move_to(0, 0); g.ctx.line_to(math.cos(a) * 52, math.sin(a) * 52); g.stroke(PLATE, 7)
            g.circle(0, 0, 8); g.fill(PLATE)
        label(g, 220, 800, 'MINUTES', prog(u, .1, .45) * talk, 190, GREEN, PLATE, 28, 60)
    if cart > 0:
        with g.at(lerp(-250, 230, cart), 1060, 1):
            ox_cart(g, 0, 0, .9, I.t, roll=I.t * 3)
            silhouette(g, -40, -130, 120, sit=True, rim=LILAC)
        label(g, 300, 660, 'SITTING UP', I.at('sitting', .5), 250, '#FFFFFF', PLATE, 30)


def s8(g, u, I):          # "Here is business enough for you."
    night(g, I.t, hills=False)
    clip_panel(g)
    ground(g, 1080)
    g.ctx.restore()
    silhouette(g, 230, 1110, 190, sit=True, rim=LILAC)
    silhouette(g, 750, 1110, 290, '#1E0E2E', hat='top')
    with g.at(820, 1060, 1):
        g.rrect(-60, -50, 120, 70, 14); g.fill('#3A1A1A')
        g.rrect(-25, -66, 50, 20, 8); g.stroke('#3A1A1A', 6)
    label(g, 750, 1150, 'DOCTOR', I.at('doctor', .5), 190, '#FFFFFF', PLATE, 28, 56)
    q = I.at('here', .5)
    if q > 0:
        with g.at(CX, 780, S(out_back(q))):
            g.rrect(-330, -150, 660, 300, 30); g.fill(PAPER)
            g.rrect(-330, -150, 660, 300, 30); g.stroke(AMBER, 5)
            g.text(-290, -50, '“', 110, AMBER, which='body', align='l')
            ws = ['Here is', 'business enough', 'for you.']
            stems = ['here', 'business', 'for']
            for k, (w, st) in enumerate(zip(ws, stems)):
                a = I.at(st, .35)
                g.text(0, -40 + k * 70, w, 52, INK, which='body', a=a)


def s9(g, u, I):          # friends noticed a change: he was no longer Gage
    g.card(110, 590, 760, 560, PLATE, 36, border=LILAC)
    ch = ease(prog(I.t, I.word('change') - .2, I.word('change') + .5))
    g.rrect(488, 620, 4, 500, 2); g.fill('#FFFFFF', .2 * ch)
    silhouette(g, lerp(CX, 300, ch), 1080, 330, '#120618', hat='cap', rim=GREEN)
    if ch > 0:
        silhouette(g, 680, 1080, 330, '#120618', ch, hat='cap', rim=RED)
        # a jagged scribble over the new temper
        with g.at(800, 720, S(ch * .8)):
            pts = [(-60, 0), (-35, -30), (-10, 10), (15, -30), (40, 10), (65, -25)]
            g.ctx.move_to(*pts[0])
            for p in pts[1:]:
                g.ctx.line_to(*p)
            g.stroke(RED, 7)
    label(g, 300, 650, 'BEFORE', prog(u, .1, .4), 180, GREEN, PLATE, 30, 60)
    label(g, 680, 650, 'AFTER', I.at('change', .5), 170, RED, '#FFFFFF', 30, 60)
    stamp(g, CX, 1080, 'NO LONGER GAGE', I.at('longer', .5), RED, 470, 44)


def s10(g, u, I):         # his doctor called him impatient, rude and foul-mouthed: a notebook page
    g.card(110, 590, 760, 560, '#16103A', 36, border=LILAC)
    with g.at(CX, 870, S(out_back(prog(u, 0, .4))), rot=-.03):
        g.shadow(0, 250, 300, 22, .4)
        g.rrect(-300, -240, 600, 480, 18); g.fill(PAPER)
        for k in range(8):
            g.ctx.move_to(-260, -170 + k * 56); g.ctx.line_to(260, -170 + k * 56); g.stroke('#A8C8E8', 2, .7)
        g.rrect(-230, -240, 4, 480, 2); g.fill(RED, .5)
        g.text(-200, -190, "Doctor's notes", 30, '#7A6A8A', which='body', align='l')
        rows = (('impatient', 'impatient'), ('rude', 'rude'), ('foul', 'foul-mouthed  #@!'))
        for k, (st, txt) in enumerate(rows):
            a = I.at(st, .4)
            if a > 0:
                g.text(-200, -90 + k * 110, txt, 56, INK, which='body', align='l', a=a)
                g.ctx.move_to(-200, -70 + k * 110); g.ctx.line_to(lerp(-200, 220 if k == 2 else 80, a), -70 + k * 110)
                g.stroke(RED, 4, .6 * a)


def s11(g, u, I):         # an early clue that the brain shapes personality
    g.card(110, 590, 760, 560, '#0E0828', 36, border=LILAC)
    br = I.at('brain', .6)
    brain(g, 530, 870, 1.15, br, I.t)
    label(g, 680, 660, 'FRONT OF THE BRAIN', br, 360, GREEN, PLATE, 28, 62)
    with g.at(CX, 1100, S(out_back(I.at('personality', .5)))):
        g.pill(0, 0, 340, 76, AMBER, 'PERSONALITY', PLATE, 36)
    with g.at(205, 690, S(.8 * out_back(I.at('clue', .5)))):
        g.circle(0, 0, 48); g.stroke('#FFFFFF', 9)
        g.ctx.move_to(34, 34); g.ctx.line_to(76, 76); g.stroke('#FFFFFF', 14)
        g.circle(0, 0, 48); g.fill(LILAC, .25)


def s12(g, u, I):         # yet he later drove stagecoaches in Chile for years
    g.rrect(90, 560, 800, 620, 36); g.paint(g.vgrad(560, 1180, [(0, '#4A2A7A'), (.7, '#C8708A'), (1, '#E8A070')]))
    clip_panel(g)
    g.sun(720, 870, 70, I.t, '#FFD27A')
    g.poly([(90, 1000), (230, 780), (330, 900), (470, 720), (610, 880), (720, 790), (890, 960), (890, 1180), (90, 1180)])
    g.paint(g.vgrad(720, 1180, [(0, '#5A3A7A'), (1, '#2A1A48')]))
    for (px, py) in ((470, 720), (230, 780), (720, 790)):
        g.poly([(px - 40, py + 60), (px, py), (px + 40, py + 60)]); g.fill('#FFFFFF', .85)
    g.rrect(90, 1100, 800, 80, 0); g.fill('#7A5A6A')
    drive = ease(prog(u, 0, 3.2))
    stagecoach(g, lerp(-200, 260, drive), 1110, .75, I.t)
    g.ctx.restore()
    label(g, 240, 650, 'CHILE', I.at('chile', .5), 170, GREEN, PLATE, 34)
    label(g, 700, 650, 'FOR YEARS', I.at('years', .5), 220, '#FFFFFF', PLATE, 30)


def s13(g, u, I):         # he kept the bar until he died, about twelve years later: a timeline
    g.card(110, 590, 760, 560, PLATE, 36, border=LILAC)
    y = 920
    x0, x1 = 170, 810
    g.ctx.move_to(x0, y); g.ctx.line_to(x1, y); g.stroke('#5A4A8A', 8)
    p = ease(prog(I.t, I.word('kept'), I.word('later') + .2))
    g.ctx.move_to(x0, y); g.ctx.line_to(lerp(x0, x1, p), y); g.stroke(GREEN, 8)
    for k in range(13):
        xx = lerp(x0, x1, k / 12)
        on = k / 12 <= p + 1e-6
        g.circle(xx, y, 11 if k in (0, 12) else 7); g.fill(GREEN if on else '#5A4A8A')
    g.text(x0, y + 70, '1848', 38, '#FFFFFF')
    g.text(x1, y + 70, '1860', 38, '#FFFFFF', a=clamp(p * 3 - 2))
    bar(g, lerp(x0 + 110, x1 - 110, p), y - 90, 220, rot=-.12, w=18, glow=.5)
    with g.at(CX, 700, S(out_back(I.at('twelve', .5)))):
        g.pill(0, 0, 330, 84, AMBER, '~12 YEARS', PLATE, 44)
    label(g, CX, 1090, 'ALWAYS WITH HIM', prog(u, .1, .45), 340, '#FFFFFF', PLATE, 28, 62)


def s14(g, u, I):         # today the skull and the rod sit side by side at Harvard: a museum case
    g.rrect(90, 560, 800, 620, 36); g.paint(g.vgrad(560, 1180, [(0, '#1A0B34'), (1, '#2E1A50')]))
    clip_panel(g)
    for sx in (300, 680):
        g.poly([(sx - 40, 560), (sx + 40, 560), (sx + 170, 1020), (sx - 170, 1020)]); g.fill('#FFF4D0', .07)
    g.rrect(90, 1060, 800, 120, 0); g.fill('#140826')
    g.ctx.restore()
    op = ease(prog(u, 0, .6))
    # plinth and glass case
    g.rrect(170, 1000, 640, 70, 10); g.paint(g.vgrad(1000, 1070, [(0, '#5A4A7A'), (1, '#3A2A5A')]))
    g.rrect(190, 660, 600, 340, 14); g.fill('#B8D8FF', .08)
    g.rrect(190, 660, 600, 340, 14); g.stroke('#D8E8FF', 4, .5)
    g.ctx.move_to(230, 690); g.ctx.line_to(300, 690); g.stroke('#FFFFFF', 4, .4)
    sk = I.at('skull', .6)
    skull(g, 340, 900, 1.0 * S(sk), sk)
    rd = I.at('rod', .6)
    with g.at(600, 820 + 40 * (1 - rd), 1, alpha=rd):
        bar(g, 0, 0, 300, rot=-1.2, w=18)
        g.rrect(-50, 150, 100, 20, 6); g.fill('#5A4A7A')
    label(g, CX, 1120, 'HARVARD MUSEUM', I.at('harvard', .5) if I.word('harvard') > I.start else op, 340, GREEN, PLATE, 30)


def s15(g, u, I):         # question: if an injury changed your personality, would you still be you?
    night(g, I.t, hills=False)
    clip_panel(g)
    g.glow(CX, 860, 300, LILAC, .2 + .08 * math.sin(I.t * 2))
    g.ctx.restore()
    sp = ease(prog(u, 0, .8))
    silhouette(g, lerp(CX, 320, sp), 1110, 330, rim=GREEN)
    silhouette(g, lerp(CX, 660, sp), 1110, 330, rim=RED, a=sp)
    with g.at(CX, 860, S(out_back(I.at('still', .5) if I.word('still') > I.start else prog(u, .3, .7)))):
        g.qmark(0, 0, 200, AMBER)
    label(g, 320, 650, 'YOU', prog(u, .2, .5), 150, GREEN, PLATE, 32)
    label(g, 660, 650, 'STILL YOU?', I.at('still', .5), 240, '#FFFFFF', PLATE, 30)
    hoot(g, CX, 1120, 100, I.t, 'think', look=(0, -.3))


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15])}
