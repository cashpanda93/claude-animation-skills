"""Strange But True #14: The Radium Girls (dial painters, 1917 to 1939). Visual zone y 560-1180, centre x 490.
Respectful and non-graphic: no injury or illness is ever drawn. The workers appear only as faceless 1920s silhouettes;
the focus is the glowing paint, "lip, dip, paint", and how their fight changed worker safety."""
import math
import random

import mascots
from core.gfx import ease, out_back, prog, lerp, clamp, shade, mix

CX = 490
GREEN = '#39FF88'
GLOW = '#9CFFC4'
LILAC = '#B48CFF'
PLATE = '#2A1352'
AMBER = '#FFC85A'
RED = '#FF5C7A'
FIG = '#120618'
SIL = '#160A28'
PAPER = '#F4EEDC'
INK = '#3A2A4A'
WOOD, WOOD_D = '#7A5038', '#4A2E22'
BRASS = '#D8B060'


def S(v):
    """Keep a scale above zero: cairo cannot draw through a zero-scale matrix."""
    return max(.001, v)


def clip_panel(g, x=90, y=560, w=800, h=620, r=36):
    g.ctx.save(); g.rrect(x, y, w, h, r); g.ctx.clip()


# ------------------------------------------------------------------ helpers
def room(g, t=0.0, x=90, y=560, w=800, h=620, window=True, lamp=True):
    """Dim 1920s studio: plum wall, a tall factory window with the moon, hanging lamp. Leaves the clip OPEN."""
    g.rrect(x, y, w, h, 36); g.paint(g.vgrad(y, y + h, [(0, '#1E0C3A'), (.7, '#2E1652'), (1, '#24103E')]))
    clip_panel(g, x, y, w, h)
    for k in range(9):                                   # faint wall panels
        g.rrect(x + 10 + k * 92, y + 40, 4, h, 2); g.fill('#3A2060', .35)
    if window:
        wx, wy = x + w - 250, y + 50
        g.rrect(wx, wy, 190, 230, 12); g.fill('#0E0626')
        g.moon(wx + 130, wy + 70, 28)
        R = random.Random(4)
        for k in range(8):
            g.circle(wx + R.uniform(10, 180), wy + R.uniform(10, 220), R.uniform(1, 2.4)); g.fill('#FFFFFF', .6)
        for k in range(1, 3):
            g.rrect(wx + k * 63 - 3, wy, 6, 230, 2); g.fill('#4A2E6A')
        for k in range(1, 3):
            g.rrect(wx, wy + k * 76 - 3, 190, 6, 2); g.fill('#4A2E6A')
        g.rrect(wx, wy, 190, 230, 12); g.stroke('#4A2E6A', 8)
    if lamp:
        lx = x + 250
        g.ctx.move_to(lx, y); g.ctx.line_to(lx, y + 90); g.stroke('#4A3A5A', 4)
        g.glow(lx, y + 120, 140, AMBER, .18)
        g.poly([(lx - 50, y + 130), (lx - 18, y + 88), (lx + 18, y + 88), (lx + 50, y + 130)]); g.fill('#3A6A4A')
        g.ellipse(lx, y + 132, 22, 8); g.fill('#FFE8A0', .9)


def bench(g, y, x0=90, x1=890, bottom=1180):
    """Long wooden workbench top at y."""
    g.rrect(x0, y, x1 - x0, 26, 6); g.paint(g.vgrad(y, y + 26, [(0, shade(WOOD, .15)), (1, WOOD)]))
    g.rrect(x0, y + 26, x1 - x0, bottom - y - 26, 0); g.paint(g.vgrad(y + 26, bottom, [(0, WOOD_D), (1, '#2A1814')]))


def dust(g, x, y, w, h, t, n=26, a=1.0, seed=1):
    """Tiny glowing green specks drifting over an area (radium dust)."""
    if a <= 0:
        return
    R = random.Random(seed)
    for k in range(n):
        px = x + R.uniform(-w / 2, w / 2) + 6 * math.sin(t * 1.3 + k)
        py = y + R.uniform(-h / 2, h / 2) + 5 * math.cos(t * 1.1 + k * .7)
        tw = .55 + .45 * math.sin(t * 4 + k * 2.1)
        g.circle(px, py, R.uniform(2, 4.5)); g.fill(GLOW, a * tw)


def worker(g, x, y, h, col=FIG, a=1.0, glow=0.0, rim=None, arm=0.0, face=1, t=0.0, seed=1, sit=False, coat=None):
    """Faceless 1920s young woman, feet (or seat) at (x, y): bobbed hair, drop-waist dress, rounded arms.
    glow 0..1 sprinkles green radium dust over hair and dress. arm lifts the front arm (rad). coat = lab-coat colour."""
    s = h / 600
    hair = '#06020C' if col != FIG else '#2A1840'
    with g.at(x, y, S(s), sx=S(s) * face, sy=S(s), alpha=a):
        if glow > 0:
            g.glow(0, -380, 230, GREEN, .10 * glow)
        if not sit:
            for side in (-1, 1):
                g.rrect(side * 30 - 20, -200, 40, 200, 20); g.fill(col)
        hem = -150 if not sit else -230
        g.poly([(-78, -430), (78, -430), (108, hem), (-108, hem)]); g.fill(col)
        g.rrect(-80, -445, 160, 120, 50); g.fill(col)
        g.rrect(-92, -300, 184, 16, 8); g.fill(shade(col, .18))                 # drop-waist sash
        if coat:
            g.poly([(-84, -440), (84, -440), (112, hem - 10), (-112, hem - 10)]); g.fill(coat)
            g.ctx.move_to(0, -430); g.ctx.line_to(0, hem - 10); g.stroke(shade(coat, -.2), 4)
        with g.at(-78, -420, 1, rot=.18):
            g.rrect(-20, 0, 40, 180, 20); g.fill(coat or col)
            if coat:
                g.circle(0, 185, 26); g.fill(AMBER)
        with g.at(78, -420, 1, rot=-.18 - arm):
            g.rrect(-20, 0, 40, 180, 20); g.fill(coat or col)
            if coat:
                g.circle(0, 185, 26); g.fill(AMBER)
        g.rrect(-18, -480, 36, 50, 12); g.fill(col)                           # neck
        g.circle(0, -535, 60); g.fill(col)                                     # head
        bob = [(-74, -486), (-82, -556), (-56, -606), (0, -622), (56, -606), (82, -556), (74, -486), (52, -478), (48, -520), (0, -548), (-48, -520), (-52, -478)]
        g.smooth(bob, close=True); g.fill(hair)
        if rim:
            g.smooth(bob[:7], close=False); g.stroke(rim, 6, .6)
            g.ctx.move_to(-80, -440); g.ctx.curve_to(-60, -455, -30, -460, -18, -460); g.stroke(rim, 5, .45)
            g.ctx.move_to(80, -440); g.ctx.curve_to(60, -455, 30, -460, 18, -460); g.stroke(rim, 5, .45)
        if glow > 0:
            dust(g, 0, -570, 160, 80, t, 16, glow, seed)
            dust(g, 0, -320, 200, 240, t, 22, glow * .85, seed + 7)


def boss(g, x, y, h, col='#0A0414', a=1.0, arm=0.0, rim=None):
    """Faceless supervisor silhouette in a suit and hat, feet at (x, y)."""
    s = h / 600
    with g.at(x, y, S(s), alpha=a):
        for side in (-1, 1):
            g.rrect(side * 34 - 24, -250, 48, 250, 22); g.fill(col)
        g.rrect(-92, -480, 184, 250, 60); g.fill(col)
        g.poly([(-20, -470), (0, -400), (20, -470)]); g.fill('#3A2A4A')
        with g.at(-90, -450, 1, rot=.2):
            g.rrect(-22, 0, 44, 200, 22); g.fill(col)
        with g.at(90, -450, 1, rot=-.2 - arm):
            g.rrect(-22, 0, 44, 200, 22); g.fill(col)
        g.circle(0, -545, 70); g.fill(col)
        g.ellipse(0, -588, 112, 18); g.fill(col)
        g.rrect(-62, -668, 124, 84, 26); g.fill(col)
        if rim:
            g.circle(0, -545, 70); g.stroke(rim, 5, .5)


def dial(g, x, y, r, painted=12.0, t=0.0, a=1.0, hands=True, glow=1.0, rim=BRASS):
    """Watch dial: cream face, brass bezel, numbers 1-12; `painted` numbers glow green (fractional = fading in)."""
    with g.at(x, y, 1, alpha=a):
        g.circle(0, 0, r * 1.1); g.paint(g.rgrad(0, 0, r * 1.1, [(0, shade(rim, .2)), (1, shade(rim, -.3))]))
        g.circle(0, 0, r); g.paint(g.rgrad(0, -r * .3, r, [(0, '#2A2238'), (1, '#16101F')]))
        if glow > 0 and painted > 0:
            g.glow(0, 0, r * 1.25, GREEN, .16 * glow * clamp(painted / 12))
        for k in range(60):
            ang = k / 60 * math.tau
            l = .1 if k % 5 == 0 else .05
            g.ctx.move_to(math.sin(ang) * r * .92, -math.cos(ang) * r * .92)
            g.ctx.line_to(math.sin(ang) * r * (.92 - l), -math.cos(ang) * r * (.92 - l)); g.stroke('#6A5A80', 3 if k % 5 == 0 else 1.5)
        for n in range(1, 13):
            ang = n / 12 * math.tau
            px, py = math.sin(ang) * r * .7, -math.cos(ang) * r * .7
            p = clamp(painted - (n - 1))
            g.text(px, py + r * .085, str(n), r * .2, '#4A3E5C')
            if p > 0:
                g.text(px, py + r * .085, str(n), r * .2, mix('#4A3E5C', GREEN, p) if glow > 0 else GREEN, a=p, shadow=0)
                if glow > 0:
                    g.glow(px, py, r * .14, GREEN, .35 * p * glow)
        if hands:
            for ln, rate, wdt in ((.5, .05, 8), (.72, .6, 5)):
                ang = t * rate + 1.1
                g.ctx.move_to(0, 0); g.ctx.line_to(math.sin(ang) * r * ln, -math.cos(ang) * r * ln); g.stroke(GREEN if painted >= 12 else '#8A7AA0', wdt)
            g.circle(0, 0, r * .05); g.fill(BRASS)


def brush(g, x, y, s=1.0, rot=0.0, point=1.0, wet=0.0, a=1.0):
    """Fine camel-hair brush, tip at (x, y), handle going up-right. point 0 = splayed, 1 = sharp. wet = green paint on tip."""
    with g.at(x, y, S(s), rot=rot, alpha=a):
        g.rrect(-9, -360, 18, 250, 9); g.paint(g.lgrad(-9, 0, 9, 0, [(0, '#C08A5A'), (1, '#7A4A2A')]))
        g.rrect(-11, -120, 22, 50, 5); g.paint(g.lgrad(-11, 0, 11, 0, [(0, '#E8E0F0'), (1, '#8A8AA0')]))
        spread = lerp(26, 4, point)
        g.smooth([(-11, -72), (-11 - spread * .4, -40), (-spread, -10), (0, 0), (spread, -10), (11 + spread * .4, -40), (11, -72)], close=True)
        g.fill('#D8B890')
        if wet > 0:
            g.smooth([(-spread * .8, -22), (0, 0), (spread * .8, -22), (0, -30)], close=True); g.fill(GREEN, wet)
            g.glow(0, -10, 40, GREEN, .5 * wet)


def jar(g, x, y, s=1.0, t=0.0, a=1.0, label_text='RADIUM'):
    """Small glass jar of glowing green paint standing on (x, y)."""
    with g.at(x, y, S(s), alpha=a):
        g.glow(0, -70, 130, GREEN, .25 + .05 * math.sin(t * 3))
        g.rrect(-70, -150, 140, 150, 22); g.fill('#E8F0FF', .18)
        g.rrect(-62, -90, 124, 84, 16); g.paint(g.vgrad(-90, -6, [(0, GLOW), (1, GREEN)]))
        g.ellipse(0, -90, 62, 10); g.fill('#E8FFF0', .8)
        g.rrect(-70, -150, 140, 150, 22); g.stroke('#E8F0FF', 4, .5)
        g.rrect(-56, -66, 112, 40, 8); g.fill(PAPER)
        g.text(0, -38, label_text, 22, INK)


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


def bubble(g, x, y, w, h, text, p, size=44, tcol=INK, col='#FFFFFF', tail=(-1, 1)):
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p))):
        g.rrect(-w / 2, -h / 2, w, h, 26); g.fill(col)
        tx, ty = tail
        g.poly([(tx * w * .2 - 18, h / 2 - 4), (tx * w * .2 + 18, h / 2 - 4), (tx * w * .32, h / 2 + 40 * ty)]); g.fill(col)
        g.text(0, size * .36, text, size, tcol)


def hoot(g, x, y, size, t, pose='idle', look=(0, 0)):
    mascots.draw(g, 'hoot', x, y, size, t, pose, look=look)


def first(I, stem, u, d=.4, lead=.05):
    """Pop on a word unless it is the line's first word, then pop on the shot start."""
    return I.at(stem, .5) if I.word(stem) > I.start + lead else prog(u, 0, d)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: dark dial-painting studio, glowing workers, a huge glowing dial and brush
    room(g, I.t)
    for k, x in enumerate((230, 410)):
        worker(g, x, 1090, 400 - k * 20, SIL, a=1, glow=1, rim=LILAC, t=I.t, seed=k + 2, arm=.6 + .1 * math.sin(I.t * 2 + k), sit=True)
    bench(g, 1060)
    for k, x in enumerate((180, 330, 470)):
        dial(g, x, 1100, 30, 12, I.t + k, hands=False)
    dust(g, 330, 820, 460, 320, I.t, 30, .7, 9)
    g.ctx.restore()
    dial(g, 690, 880, 160, 12, I.t)
    brush(g, 800, 890, .95, rot=.55, point=1, wet=1)
    jar(g, 560, 1170, .7, I.t)
    with g.at(130, 640, 1):
        g.rrect(-40, 0, 130, 14, 5); g.fill(WOOD)
    hoot(g, 165, 622, 80, I.t, 'wow', look=(1, .3))


def s1(g, u, I):          # around 1917 they were hired to paint watch dials: a lit factory, workers walking in
    g.rrect(90, 560, 800, 620, 36); g.paint(g.vgrad(560, 1180, [(0, '#140830'), (.65, '#3A1A62'), (1, '#4A2A6A')]))
    clip_panel(g)
    g.moon(800, 650, 34)
    # factory: brick block with tall lit windows and a sawtooth roof
    g.rrect(140, 790, 520, 330, 8); g.paint(g.vgrad(790, 1120, [(0, '#5A2A3A'), (1, '#3A1A2A')]))
    for k in range(4):
        g.poly([(140 + k * 130, 790), (140 + k * 130, 740), (270 + k * 130, 790)]); g.fill('#4A2232')
    on = ease(prog(u, .1, 1.6))
    for r in range(2):
        for c in range(5):
            lit = clamp(on * 10 - (r * 5 + c))
            wx, wy = 170 + c * 98, 830 + r * 130
            g.rrect(wx, wy, 70, 96, 8); g.fill(mix('#1A0E24', '#FFD89A', lit * .85))
            g.rrect(wx + 33, wy, 4, 96, 1); g.fill('#3A1A2A')
    g.rrect(710, 1020, 40, 100, 4); g.fill('#3A1A2A')                     # chimney stub
    g.rrect(90, 1120, 800, 60, 0); g.fill('#20102E')
    walk = ease(prog(u, 0, 3.2))
    for k in range(4):
        worker(g, lerp(820, 470, walk) + k * 70, 1170, 120, face=-1, a=.95)
    g.ctx.restore()
    with g.at(300, 690, S(out_back(prog(u, 0, .45)))):
        g.text(0, 40, '1917', 100, LILAC, shadow=5)
    label(g, 560, 690, 'WATCH DIALS', I.at('dials', .5), 280, GREEN, PLATE, 30, 62)
    for k in range(3):
        dp = clamp(I.at('dials', .6) * 1.5 - k * .25)
        if dp > 0:
            with g.at(640 + k * 80, 770, S(out_back(dp))):
                dial(g, 0, 0, 30, 12, I.t, hands=False)


def s2(g, u, I):          # the numbers glowed, because the paint held radium
    g.card(110, 590, 760, 560, '#100624', 36, border=LILAC)
    paint = 12 * ease(prog(I.t, I.start + .1, I.word('radium') + .2))
    dial(g, 390, 880, 215, paint, I.t)
    # brush tracing the newest number
    n = min(12, int(paint) + 1)
    ang = n / 12 * math.tau
    bx, by = 390 + math.sin(ang) * 215 * .7, 880 - math.cos(ang) * 215 * .7
    brush(g, bx + 10, by + 6, .7, rot=.5, point=1, wet=1, a=1 - clamp((paint - 11.6) * 3))
    jar(g, 745, 1110, .9, I.t, label_text='UNDARK')
    label(g, 745, 900, 'RADIUM', I.at('radium', .5), 200, GREEN, PLATE, 34)
    label(g, 745, 660, 'GLOWS', I.at('glowed', .5), 170, '#FFFFFF', PLATE, 30, 62)


def ad_item(g, kind, x, y, p, t):
    """1920s product icons: toothpaste tube or a water crock, with a soft green glow."""
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p))):
        g.glow(0, 0, 130, GREEN, .25)
        if kind == 'paste':
            with g.at(0, 0, 1, rot=-.25):
                g.smooth([(-110, -40), (90, -46), (110, -30), (110, 30), (90, 46), (-110, 40)], close=True); g.fill('#F4F0FF')
                g.rrect(110, -22, 40, 44, 8); g.fill(RED)
                g.rrect(-80, -24, 150, 48, 10); g.fill(GREEN, .9)
                g.text(-5, 12, 'RADIUM', 26, PLATE)
        else:
            g.rrect(-80, -110, 160, 200, 40); g.paint(g.vgrad(-110, 90, [(0, '#E8DCC8'), (1, '#B8A88A')]))
            g.rrect(-34, -140, 68, 40, 12); g.fill('#B8A88A')
            g.rrect(-70, -40, 140, 70, 10); g.fill(PAPER)
            g.text(0, -10, 'RADIUM', 24, INK)
            g.text(0, 20, 'WATER', 24, '#1E7A4A')


def s3(g, u, I):          # radium was even sold as healthy, in toothpaste and water: a vintage ad board
    g.card(110, 590, 760, 560, '#3A2A1E', 36, border=AMBER)
    g.rrect(140, 620, 700, 500, 22); g.paint(g.vgrad(620, 1120, [(0, '#F2E2BE'), (1, '#D8C098')]))
    g.text(CX, 700, 'FOR YOUR HEALTH!', 54, '#7A2A2A', which='head', a=clamp(prog(u, .05, .5) * 2))
    g.ctx.move_to(200, 730); g.ctx.line_to(780, 730); g.stroke('#7A2A2A', 3, .5)
    ad_item(g, 'paste', 330, 880, I.at('toothpaste', .5), I.t)
    ad_item(g, 'crock', 650, 900, I.at('water', .5), I.t)
    for k in range(5):
        g.sparkle(250 + k * 120, 1050 + 12 * math.sin(I.t * 2 + k), 12 * (.6 + .4 * math.sin(I.t * 4 + k)), AMBER, .8)
    label(g, CX, 1070, 'HEALTHY?', I.at('healthy', .5), 230, RED, '#FFFFFF', 34)


def s4(g, u, I):          # to get a sharp tip they were taught: lip, dip, paint
    g.card(110, 590, 760, 560, '#100624', 36, border=LILAC)
    sharp = ease(prog(I.t, I.word('sharp') - .2, I.word('tip') + .4))
    brush(g, 260, 1000, 1.05, rot=.0, point=sharp, wet=0)
    label(g, 260, 1080, 'SHARP TIP', I.at('tip', .5), 220, '#FFFFFF', PLATE, 28, 58)
    for k, (st, txt, col) in enumerate((('lip', 'LIP', LILAC), ('dip', 'DIP', GREEN), ('paint', 'PAINT', AMBER))):
        p = I.at(st, .45)
        if p > 0:
            with g.at(610, 700 + k * 150, S(out_back(p))):
                g.rrect(-170, -56, 340, 112, 30); g.fill(col)
                g.circle(-120, 0, 34); g.fill(PLATE)
                g.text(-120, 13, str(k + 1), 38, col)
                g.text(40, 20, txt, 62, PLATE)
            if k < 2 and I.at(('dip', 'paint')[k], .3) > 0:
                g.arrow(610, 760 + k * 150, 610, 790 + k * 150, '#FFFFFF', 6, 16, a=.7)


def s5(g, u, I):          # lips shape the brush, dip in radium, paint the number: a loop diagram
    g.card(110, 590, 760, 560, '#100624', 36, border=LILAC)
    cx, cy, R = CX, 880, 200
    g.ctx.arc(cx, cy, R, 0, math.tau); g.stroke(LILAC, 4, .35, dash=[14, 12])
    stops = (('lips', -math.pi / 2, 'LIPS', LILAC), ('dip', math.pi / 6, 'RADIUM', GREEN), ('paint', 5 * math.pi / 6, 'NUMBER', AMBER))
    for k, (st, ang, txt, col) in enumerate(stops):
        p = I.at(st, .45) if k else first(I, st, u)
        px, py = cx + math.cos(ang) * R, cy + math.sin(ang) * R
        with g.at(px, py, S(out_back(p))):
            g.circle(0, 0, 74); g.fill(PLATE)
            g.circle(0, 0, 74); g.stroke(col, 6)
            if k == 0:              # simple lips icon (an emblem, no face)
                g.smooth([(-40, 0), (-20, -18), (0, -10), (20, -18), (40, 0), (20, 20), (-20, 20)], close=True); g.fill('#E87A9A')
                g.ctx.move_to(-38, 0); g.ctx.curve_to(-15, 6, 15, 6, 38, 0); g.stroke('#8A2A4A', 3)
            elif k == 1:
                jar(g, 0, 40, .5, I.t, label_text='')
            else:
                dial(g, 0, 0, 52, 12, I.t, hands=False)
        label(g, px, py + 105 if k == 0 else py + 100, txt, p, 200, col, PLATE, 26, 52)
    # the brush travels round the loop, again and again
    lp = (I.t - I.start) * .45
    ang = -math.pi / 2 + lp * math.tau
    bx, by = cx + math.cos(ang) * R * .55, cy + math.sin(ang) * R * .55
    brush(g, bx, by, .45, rot=ang + math.pi / 2 + .4, point=1, wet=clamp(.5 + .5 * math.sin(ang - .5)))
    g.arrow(cx + R * .25, cy - R * .25, cx + R * .32, cy - R * .12, GREEN, 5, 14, a=.6)
    label(g, cx, cy, 'REPEAT', prog(u, 1.2, 1.6), 170, '#FFFFFF', PLATE, 26, 52)


def s6(g, u, I):          # workers asked if it was safe; the bosses said yes
    room(g, I.t, lamp=False)
    bench(g, 1110)
    g.ctx.restore()
    worker(g, 270, 1150, 400, SIL, rim=LILAC, face=1, arm=.3 * ease(prog(I.t, I.word('asked') - .2, I.word('asked') + .3)))
    boss(g, 680, 1150, 380, rim=LILAC, arm=.4 * I.at('bosses', .5))
    bubble(g, 250, 645, 200, 96, 'SAFE?', I.at('asked', .5), 46, INK, '#FFFFFF', (1, 1))
    bubble(g, 640, 645, 400, 96, 'PERFECTLY SAFE!', I.at('yes', .4), 40, PLATE, GREEN, (1, 1))


def s7(g, u, I):          # radium dust made their hair and clothes glow: walking home at night
    g.rrect(90, 560, 800, 620, 36); g.paint(g.vgrad(560, 1180, [(0, '#140830'), (1, '#341A58')]))
    clip_panel(g)
    R = random.Random(7)
    for k in range(20):
        g.circle(R.uniform(110, 870), R.uniform(580, 800), R.uniform(1, 2.6)); g.fill('#FFFFFF', .5)
    # dark houses and a street lamp
    for k, (hx, hw, hh) in enumerate(((100, 180, 220), (290, 150, 180), (650, 230, 250))):
        g.rrect(hx, 1100 - hh, hw, hh, 6); g.fill('#170A2A')
        g.poly([(hx - 10, 1100 - hh), (hx + hw / 2, 1100 - hh - 70), (hx + hw + 10, 1100 - hh)]); g.fill('#170A2A')
    g.rrect(90, 1100, 800, 80, 0); g.fill('#1E0E30')
    g.rrect(560, 820, 10, 280, 4); g.fill('#3A2A4A')
    g.glow(565, 820, 90, AMBER, .25)
    gl = ease(prog(I.t, I.word('dust') - .2, I.word('glow') + .3))
    walk = (I.t - I.start) * 40
    for k in range(3):
        worker(g, 260 + k * 170 + walk, 1150, 300 - k * 12, SIL, glow=.4 + .6 * gl, rim=LILAC, t=I.t, seed=k * 5 + 1, face=1)
    g.ctx.restore()
    label(g, CX, 650, 'GHOST GIRLS', I.at('glow', .5), 300, GREEN, PLATE, 34)


def s8(g, u, I):          # some even painted their nails and teeth, for fun
    g.card(110, 590, 760, 560, '#100624', 36, border=LILAC)
    # a hand silhouette (back of the hand, fingers up) with glowing fingernails
    nails = I.at('nails', .6)
    with g.at(330, 1110, 1):
        g.rrect(-110, -250, 220, 250, 70); g.fill('#2A1A40')
        for k, (fx, fl, fr) in enumerate(((-82, 180, -.12), (-28, 230, -.03), (28, 220, .03), (82, 170, .12))):
            with g.at(fx, -230, 1, rot=fr):
                g.rrect(-24, -fl, 48, fl + 20, 24); g.fill('#2A1A40')
                p = clamp(nails * 1.6 - k * .2)
                g.rrect(-15, -fl + 6, 30, 40, 13); g.fill(mix('#4A3A5A', GREEN, p))
                if p > 0:
                    g.glow(0, -fl + 26, 40, GREEN, .5 * p)
        with g.at(-120, -150, 1, rot=-.9):
            g.rrect(-24, -140, 48, 150, 24); g.fill('#2A1A40')
    jar(g, 680, 1110, .8, I.t, label_text='')
    brush(g, 600, 1000, .55, rot=-.4, point=1, wet=1)
    label(g, 650, 760, 'NAILS + TEETH', I.at('teeth', .5), 300, '#FFFFFF', PLATE, 28, 60)
    label(g, 650, 670, 'FOR FUN', I.at('fun', .5), 210, GREEN, PLATE, 32)


def bone(g, x, y, s=1.0, a=1.0, col='#E8E0F0'):
    """A simple cartoon bone (diagram icon)."""
    with g.at(x, y, S(s), alpha=a):
        g.rrect(-150, -22, 300, 44, 20); g.fill(col)
        for sx in (-1, 1):
            for sy in (-1, 1):
                g.circle(sx * 150, sy * 26, 36); g.fill(col)


def s9(g, u, I):          # radium settles in bones; years later many got very sick (named, never shown)
    g.card(110, 590, 760, 560, '#100624', 36, border=LILAC)
    bp = prog(u, 0, .4)
    bone(g, CX, 760, S(out_back(bp)))
    settle = ease(prog(I.t, I.word('settles') - .2, I.word('bones') + .5))
    R = random.Random(3)
    for k in range(18):
        sx, sy = R.uniform(-200, 200), R.uniform(-160, -80)
        tx, ty = R.uniform(-150, 150), R.uniform(-14, 14)
        px, py = CX + lerp(sx, tx, settle), 760 + lerp(sy, ty, settle)
        g.circle(px, py, 6); g.fill(GREEN, .9)
        g.glow(px, py, 16, GREEN, .4)
    label(g, CX, 880, 'STORED LIKE CALCIUM', I.at('bones', .5), 400, '#FFFFFF', PLATE, 26, 56)
    # years later: calendar pages flipping, then a quiet amber note
    yl = I.at('years', .5)
    if yl > 0:
        with g.at(330, 1040, S(out_back(yl))):
            g.rrect(-90, -80, 180, 160, 16); g.fill('#FFFFFF')
            g.rrect(-90, -80, 180, 44, 16); g.fill(LILAC)
            yr = 1918 + int(9 * ease(prog(I.t, I.word('years'), I.word('sick'))))
            g.text(0, 40, str(yr), 44, PLATE)
            g.text(0, -48, 'YEARS LATER', 20, '#FFFFFF')
    label(g, 650, 1040, 'MANY FELL ILL', I.at('sick', .5), 300, AMBER, PLATE, 28, 60)


def courthouse(g, x, y, s=1.0, a=1.0):
    with g.at(x, y, S(s), alpha=a):
        g.poly([(-240, -300), (0, -400), (240, -300)]); g.fill('#D8D0E8')
        g.rrect(-250, -300, 500, 30, 4); g.fill('#B8B0D0')
        for k in range(6):
            g.rrect(-215 + k * 80, -270, 36, 240, 8); g.fill('#E8E0F4')
        g.rrect(-260, -30, 520, 30, 4); g.fill('#B8B0D0')
        g.circle(0, -335, 22); g.fill(AMBER)


def s10(g, u, I):         # in New Jersey, five of them sued the company
    g.rrect(90, 560, 800, 620, 36); g.paint(g.vgrad(560, 1180, [(0, '#140830'), (1, '#3A1A62')]))
    clip_panel(g)
    courthouse(g, CX, 1020, 1.0, a=clamp(prog(u, 0, .5) * 2))
    g.rrect(90, 1020, 800, 160, 0); g.fill('#24123E')
    five = ease(prog(I.t, I.word('five') - .1, I.word('sued') + .2))
    for k in range(5):
        p = clamp(five * 5 - k)
        if p > 0:
            worker(g, 210 + k * 140, 1170, 190 * out_back(p) + .001, rim=GREEN, a=p)
    g.ctx.restore()
    label(g, 260, 650, 'NEW JERSEY', first(I, 'new', u), 250, '#FFFFFF', PLATE, 28, 60)
    stamp(g, 660, 660, 'LAWSUIT', I.at('sued', .5), AMBER, 250, 40)


def s11(g, u, I):         # the company stalled, but in 1928 it paid them
    g.card(110, 590, 760, 560, '#100624', 36, border=LILAC)
    st = 1 - I.at('nineteen', .4)
    # hourglass for the delays
    with g.at(270, 860, S(.9), rot=I.at('stalled', 1.0) * math.pi * (1 - st) * 0, alpha=.3 + .7 * st):
        g.poly([(-80, -140), (80, -140), (10, 0), (80, 140), (-80, 140), (-10, 0)]); g.fill('#E8F0FF', .2)
        g.poly([(-80, -140), (80, -140), (10, 0), (80, 140), (-80, 140), (-10, 0)]); g.stroke('#E8F0FF', 4, .7)
        sand = clamp((I.t - I.start) / 3)
        g.poly([(-70 * (1 - sand), -130 + 120 * sand), (70 * (1 - sand), -130 + 120 * sand), (0, -6)]); g.fill(AMBER)
        g.poly([(-70 * sand, 130 - 50 * sand), (70 * sand, 130 - 50 * sand), (80 * sand, 130), (-80 * sand, 130)]); g.fill(AMBER)
        g.rrect(-100, -160, 200, 22, 8); g.fill(WOOD)
        g.rrect(-100, 140, 200, 22, 8); g.fill(WOOD)
    label(g, 270, 1080, 'DELAYS', I.at('stalled', .5), 190, '#FFFFFF', PLATE, 28, 58)
    pd = I.at('nineteen', .5)
    if pd > 0:
        with g.at(640, 700, S(out_back(pd))):
            g.text(0, 30, '1928', 90, LILAC, shadow=4)
    pp = I.at('paid', .5)
    label(g, 640, 840, '$10,000 EACH', pp, 320, GREEN, PLATE, 34)
    label(g, 640, 940, '+ $600 A YEAR', clamp(pp * 1.3 - .3), 320, AMBER, PLATE, 30, 64)
    label(g, 640, 1035, '+ MEDICAL BILLS', clamp(pp * 1.3 - .5), 320, '#FFFFFF', PLATE, 26, 58)


def gavel(g, px, py, s=1.0, rot=0.0):
    """Gavel pivoting at the handle end (px, py); handle points left to the head. rot < 0 raises the head."""
    with g.at(px, py, S(s), rot=rot):
        g.rrect(-200, -10, 200, 20, 10); g.fill(WOOD)
        g.rrect(-250, -40, 90, 80, 20); g.paint(g.lgrad(-250, 0, -160, 0, [(0, shade(WOOD, .2)), (1, WOOD_D)]))
        g.rrect(-252, -40, 20, 80, 8); g.fill(BRASS)
        g.rrect(-178, -40, 20, 80, 8); g.fill(BRASS)


def s12(g, u, I):         # in Illinois, more workers won their case
    g.card(110, 590, 760, 560, '#2A1650', 36, border=LILAC)
    label(g, 300, 660, 'ILLINOIS', first(I, 'illinois', u), 230, '#FFFFFF', PLATE, 30, 62)
    label(g, 640, 660, '1938', prog(u, .3, .7), 160, LILAC, PLATE, 32, 62)
    w = I.at('won', .5)
    for k in range(5):
        worker(g, 170 + k * 92, 1150, 240, SIL, rim=GREEN if w > .5 else LILAC, a=clamp(prog(u, k * .1, k * .1 + .4)))
    hit = prog(I.t, I.word('won') - .35, I.word('won'))
    g.rrect(620, 1110, 170, 40, 12); g.fill(WOOD_D)
    gavel(g, 860, 1060, .95, rot=-.55 * (1 - ease(hit)) + .02 * math.sin(I.t * 2) * (1 - hit))
    if w > 0:
        for k in range(6):
            a2 = math.pi + k / 5 * math.pi
            g.ctx.move_to(680 + math.cos(a2) * 80, 1100 + math.sin(a2) * 30)
            g.ctx.line_to(680 + math.cos(a2) * (80 + 50 * w), 1100 + math.sin(a2) * (30 + 30 * w)); g.stroke(AMBER, 5, 1 - w)
        with g.at(690, 860, S(out_back(w))):
            g.circle(0, 0, 60); g.fill(GREEN)
            g.check(0, 0, .85, PLATE)
    stamp(g, 340, 800, 'CASE WON', I.at('case', .5), GREEN, 260, 40, rot=-.05)


def scales(g, x, y, s=1.0, tilt=0.0, t=0.0):
    with g.at(x, y, S(s)):
        g.rrect(-10, -300, 20, 300, 8); g.fill(BRASS)
        g.rrect(-90, -10, 180, 24, 10); g.fill(BRASS)
        with g.at(0, -290, 1, rot=tilt):
            g.rrect(-230, -8, 460, 16, 8); g.fill(BRASS)
            for sx in (-1, 1):
                px = sx * 220
                dy = 0
                g.ctx.move_to(px, 0); g.ctx.line_to(px - 60, 150); g.stroke(BRASS, 3)
                g.ctx.move_to(px, 0); g.ctx.line_to(px + 60, 150); g.stroke(BRASS, 3)
        g.circle(0, -300, 18); g.fill(AMBER)


def s13(g, u, I):         # their fight helped workers win the right to sue employers: balance of justice
    g.card(110, 590, 760, 560, '#100624', 36, border=LILAC)
    tilt = -.18 * ease(prog(I.t, I.word('right') - .3, I.word('sue') + .3))
    cx, cy = CX, 1130
    scales(g, cx, cy, 1.0, tilt, I.t)
    # pans hang level: place them at the beam ends after tilt
    for sx in (-1, 1):
        bx = cx + sx * 220 * math.cos(tilt)
        by = cy - 290 + sx * 220 * math.sin(tilt)
        g.ellipse(bx, by + 150, 80, 16); g.fill(BRASS)
        if sx < 0:
            worker(g, bx, by + 140, 130, rim=GREEN)
        else:
            with g.at(bx, by + 140, 1):
                g.rrect(-60, -90, 120, 90, 6); g.fill('#5A2A3A')
                for k in range(3):
                    g.rrect(-46 + k * 34, -76, 22, 26, 3); g.fill('#FFD89A', .6)
    label(g, 280, 660, 'WORKERS', first(I, 'their', u), 210, GREEN, PLATE, 28, 58)
    label(g, 700, 660, 'EMPLOYERS', I.at('employers', .5), 230, '#FFFFFF', PLATE, 28, 58)
    stamp(g, CX, 760, 'RIGHT TO SUE', I.at('sue', .5), GREEN, 360, 40, rot=-.04)


def s14(g, u, I):         # brush licking was banned, and protective gear came in
    g.card(110, 590, 760, 560, '#100624', 36, border=LILAC)
    with g.at(280, 880, 1):
        brush(g, -40, 60, .8, rot=.5, point=1, wet=1)
        b = I.at('banned', .5)
        if b > 0:
            with g.at(0, 0, S(out_back(b))):
                g.ctx.arc(0, 0, 150, 0, math.tau); g.stroke(RED, 18)
                g.ctx.move_to(-106, -106); g.ctx.line_to(106, 106); g.stroke(RED, 18)
    label(g, 280, 1080, 'BANNED', I.at('banned', .5), 200, RED, '#FFFFFF', 30, 60)
    gp = I.at('protective', .6)
    if gp > 0:
        worker(g, 660, 1150, 470, SIL, a=gp, rim=LILAC, coat='#E8E8F4')
    label(g, 660, 680, 'SAFETY GEAR', I.at('gear', .5), 260, GREEN, PLATE, 28, 60)


def atom(g, x, y, r, t, a=1.0):
    with g.at(x, y, 1, alpha=a):
        g.glow(0, 0, r * 1.3, GREEN, .2)
        for k in range(3):
            with g.at(0, 0, 1, rot=k * math.pi / 3):
                g.ellipse(0, 0, r, r * .36); g.stroke(LILAC, 5)
                ang = t * 2.2 + k * 2
                g.circle(math.cos(ang) * r, math.sin(ang) * r * .36, 9); g.fill(GREEN)
        g.circle(0, 0, r * .16); g.fill(AMBER)


def s15(g, u, I):         # atomic scientists later built safety rules on their cases
    g.card(110, 590, 760, 560, '#100624', 36, border=LILAC)
    ap = prog(u, 0, .45)
    if ap > 0:
        atom(g, 280, 820, 140 * out_back(ap) + .001, I.t)
    label(g, 280, 1010, '1940s', prog(u, .2, .6), 160, LILAC, PLATE, 30, 60)
    # clipboard with safety rules ticking on
    cp = I.at('safety', .5)
    with g.at(650, 880, S(out_back(clamp(cp * 1.5 + prog(u, .4, .9) * .6)))):
        g.rrect(-150, -200, 300, 400, 20); g.fill(PAPER)
        g.rrect(-50, -220, 100, 40, 10); g.fill(BRASS)
        g.text(0, -130, 'SAFETY RULES', 30, PLATE)
        for k in range(4):
            rp = clamp(prog(I.t, I.word('safety') + k * .35, I.word('safety') + k * .35 + .3))
            g.rrect(-100, -70 + k * 70, 150, 14, 7); g.fill('#B8A88A')
            if rp > 0:
                g.check(-122, -63 + k * 70, .35 * rp + .001, '#1E9A5A')
    label(g, 650, 1130, 'BUILT ON THEIR CASES', I.at('cases', .5), 400, GREEN, PLATE, 26, 56)


def s16(g, u, I):         # would you have trusted your boss about that glowing paint?
    room(g, I.t, window=False, lamp=False)
    bench(g, 1100)
    g.ctx.restore()
    jar(g, 330, 1110, 1.5, I.t, label_text='SAFE?')
    dust(g, 330, 900, 300, 200, I.t, 20, .8, 4)
    with g.at(620, 830, S(out_back(prog(u, .2, .7)))):
        g.qmark(0, 0, 180, AMBER)
    label(g, 620, 660, 'WOULD YOU TRUST IT?', prog(u, .4, .8), 400, '#FFFFFF', PLATE, 28, 60)
    hoot(g, 760, 1090, 110, I.t, 'think', look=(-.6, -.3))


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16])}
