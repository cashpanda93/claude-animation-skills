"""The Food Files #13: fortune cookies came from Japan. Warm kitchen. Visual zone y 520-1180, centre x 490."""
import math
import random

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, mix

CX = 490
INK = '#3A1608'
RED = '#E6392B'
ORANGE = '#FF8A1F'
GOLD = '#F2B84B'
GOLD_D = '#C98526'
BROWN = '#B0702E'
BROWN_D = '#7A4518'
PAPER = '#FFFDF6'
SIL = '#2B2230'
CREAM = '#FFF6E8'
TORII = '#D9402B'
WOOD = '#B9814A'
SEA = '#7CC6E8'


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


def tag(g, x, y, text, p, col='#E0A400', tcol=INK, w=200, size=44):
    label(g, x, y, text, p, w, col, tcol, size)


# ------------------------------------------------------------------ cookies
def _cookie_path(g, k=1.0):
    """Front view of a folded fortune cookie: a domed top and two wings that curl under to a pinched fold."""
    cx = g.ctx
    cx.move_to(-175 * k, 50 * k)
    cx.curve_to(-180 * k, -60 * k, -80 * k, -120 * k, 0, -115 * k)
    cx.curve_to(80 * k, -120 * k, 180 * k, -60 * k, 175 * k, 50 * k)
    cx.curve_to(150 * k, 75 * k, 100 * k, 72 * k, 70 * k, 45 * k)
    cx.curve_to(50 * k, 22 * k, 25 * k, 12 * k, 0, 18 * k)
    cx.curve_to(-25 * k, 12 * k, -50 * k, 22 * k, -70 * k, 45 * k)
    cx.curve_to(-100 * k, 72 * k, -150 * k, 75 * k, -175 * k, 50 * k)
    cx.close_path()


def _cookie_detail(g, col_d):
    cx = g.ctx
    for side in (-1, 1):                                      # the curled-under underside of each wing
        cx.move_to(side * 175, 50); cx.curve_to(side * 150, 75, side * 100, 72, side * 70, 45)
        cx.curve_to(side * 95, 40, side * 140, 38, side * 175, 50); cx.close_path(); g.fill(col_d, .55)
    cx.move_to(0, -112); cx.curve_to(-14, -60, -10, -15, 0, 16); g.stroke(col_d, 6)   # the crease
    cx.move_to(-130, -40); cx.curve_to(-105, -85, -60, -100, -25, -95); g.stroke('#FFFFFF', 8, .45)


def slip(g, x, y, w, h, rot=0.0, text=None, size=24, a=1.0):
    with g.at(x, y, 1, rot=rot, alpha=a):
        g.rrect(-w / 2, -h / 2, w, h, 4); g.fill(PAPER)
        g.rrect(-w / 2, -h / 2, w, h, 4); g.stroke('#D8CDB8', 3)
        if text:
            g.text(0, size * .36, text, size, RED)


def fortune_cookie(g, x, y, s, rot=0.0, col=GOLD, col_d=GOLD_D, sesame=False, slip_out=0.0, slip_text=None, fold_slip=0.0):
    """A folded fortune cookie, centre (x, y). slip_out pulls a paper slip from the middle; fold_slip tucks one in the bend."""
    with g.at(x, y, s, rot=rot):
        g.shadow(0, 120, 170, 18, .22)
        if slip_out > 0:
            w = 60 + 300 * ease(slip_out)
            slip(g, w / 2 - 40, 10, w, 56, rot=-.08, text=slip_text if slip_out > .6 else None, size=30)
        _cookie_path(g); g.paint(g.rgrad(-40, -60, 220, [(0, mix('#FFF1C8', col, .3)), (.6, col), (1, col_d)]))
        _cookie_path(g); g.stroke(col_d, 6)
        _cookie_detail(g, col_d)
        if sesame:
            R = random.Random(7)
            for k in range(22):
                sx, sy = R.uniform(-140, 140), R.uniform(-70, 70)
                if abs(sx) < 20:
                    continue
                with g.at(sx, sy, 1, rot=R.uniform(0, 3)):
                    g.ellipse(0, 0, 7, 4); g.fill('#FFF3D6' if k % 3 else '#2B1D14')
        if fold_slip > 0:
            with g.at(0, 50, S(fold_slip)):
                g.poly([(-16, -40), (16, -40), (22, 46), (-22, 46)]); g.fill(PAPER)
                g.poly([(-16, -40), (16, -40), (22, 46), (-22, 46)]); g.stroke('#D8CDB8', 3)
                for j in range(3):
                    g.ctx.move_to(-10, -18 + j * 18); g.ctx.line_to(10, -18 + j * 18)
                g.stroke(RED, 3, .8)


def cracked_cookie(g, x, y, s, open_=1.0, text=None, t=0.0):
    """Two cookie halves pulled apart with a slip curling between them."""
    d = 70 * ease(open_)
    with g.at(x, y, s):
        for side in (-1, 1):
            with g.at(side * d, 10 * ease(open_), 1, rot=side * .25 * ease(open_)):
                g.ctx.save()
                g.ctx.rectangle(0 if side > 0 else -200, -200, 200, 400); g.ctx.clip()
                _cookie_path(g); g.paint(g.rgrad(-40, -60, 220, [(0, '#FFF1C8'), (.6, GOLD), (1, GOLD_D)]))
                _cookie_path(g); g.stroke(GOLD_D, 6)
                _cookie_detail(g, GOLD_D)
                g.ctx.restore()
                g.ctx.move_to(0, -112); g.ctx.line_to(side * 10, -70); g.ctx.line_to(-side * 6, -30)
                g.ctx.line_to(side * 10, 0); g.ctx.line_to(0, 18); g.stroke(GOLD_D, 6)
        if open_ > 0:
            w = 80 + 300 * ease(open_)
            slip(g, 0, -60 - 110 * ease(open_), w, 70, rot=-.06 + math.sin(t * 2) * .02,
                 text=text if open_ > .6 else None, size=34)


def takeout_box(g, x, y, s, rot=0.0, cookie=False):
    """White folded takeout box, base centre (x, y)."""
    with g.at(x, y, s, rot=rot):
        g.shadow(0, 0, 150, 16, .22)
        g.poly([(-120, 0), (120, 0), (150, -200), (-150, -200)])
        g.paint(g.lgrad(-150, 0, 150, 0, [(0, '#FFFFFF'), (1, '#E4E8EE')]))
        g.poly([(-150, -200), (150, -200), (110, -260), (-110, -260)]); g.fill('#F4F6F8')
        g.poly([(-150, -200), (-110, -260), (-60, -200)]); g.fill('#DCE1E8')
        g.poly([(150, -200), (110, -260), (60, -200)]); g.fill('#DCE1E8')
        g.poly([(-120, 0), (120, 0), (150, -200), (-150, -200)]); g.stroke('#C5CCD6', 4)
        g.ctx.move_to(-110, -258); g.ctx.curve_to(-80, -380, 80, -380, 110, -258); g.stroke('#8E99A6', 6)
        g.circle(0, -110, 46); g.stroke(RED, 9)
        g.circle(0, -110, 22); g.fill(RED)


def torii(g, x, y, s, a=1.0):
    """A red shrine gate, feet at (x, y)."""
    with g.at(x, y, s, alpha=a):
        g.shadow(0, 0, 200, 14, .2)
        for k in (-1, 1):
            g.rrect(k * 120 - 20, -380, 40, 380, 10); g.fill(TORII)
            g.rrect(k * 120 - 28, -30, 56, 30, 6); g.fill(INK)
        g.rrect(-170, -300, 340, 32, 8); g.fill(TORII)
        g.ctx.move_to(-230, -400); g.ctx.curve_to(-100, -370, 100, -370, 230, -400)
        g.ctx.line_to(220, -360); g.ctx.curve_to(100, -335, -100, -335, -220, -360); g.ctx.close_path(); g.fill(INK)
        g.ctx.move_to(-205, -360); g.ctx.curve_to(-100, -340, 100, -340, 205, -360)
        g.ctx.line_to(200, -330); g.ctx.curve_to(100, -312, -100, -312, -200, -330); g.ctx.close_path(); g.fill(TORII)
        g.rrect(-16, -330, 32, 40, 4); g.fill(INK)


def grill_iron(g, x, y, s, t, rot=0.0, open_=0.0):
    """A hand-held round cookie iron on long handles over glowing coals: plates at (x, y)."""
    with g.at(x, y, s, rot=rot):
        g.rrect(60, -14, 300, 28, 14); g.fill('#3A3F48')
        g.rrect(300, -18, 120, 36, 18); g.fill(WOOD)
        with g.at(0, 0, 1, rot=-.4 * open_):
            g.ellipse(0, -16, 110, 24); g.paint(g.lgrad(0, -40, 0, 10, [(0, '#6B7480'), (1, '#2E3440')]))
        g.ellipse(0, 16, 110, 24); g.paint(g.lgrad(0, 0, 0, 40, [(0, '#6B7480'), (1, '#2E3440')]))
        if open_ > .2:
            g.ellipse(0, 4, 90, 14); g.fill(GOLD, clamp(open_ * 2 - .4))


def coals(g, x, y, w, t):
    g.rrect(x - w / 2, y, w, 60, 18); g.fill('#3A3F48')
    R = random.Random(4)
    for k in range(9):
        cx = x - w / 2 + 40 + k * (w - 80) / 8
        g.blob(cx, y + 4, 26, mix('#FF7A1A', '#B32A12', (k % 3) / 3))
        g.glow(cx, y, 50, '#FF9A3A', .25 + .1 * math.sin(t * 5 + k))


def shopfront(g, x, y, s, t, closed=0.0, noren=True, sign=None):
    """A small bakery front, base centre (x, y)."""
    with g.at(x, y, s):
        g.shadow(0, 0, 260, 16, .2)
        g.rrect(-240, -420, 480, 420, 18); g.paint(g.lgrad(0, -420, 0, 0, [(0, '#F7E3C4'), (1, '#E8C99A')]))
        g.poly([(-280, -400), (280, -400), (230, -480), (-230, -480)]); g.fill(BROWN_D)
        g.rrect(-180, -300, 360, 300, 10); g.fill('#5A3A22')
        g.rrect(-170, -290, 340, 290, 8); g.paint(g.lgrad(0, -290, 0, 0, [(0, '#FFE2A8'), (1, '#E0A25A')]))
        for k in range(3):                                 # trays of cookies inside
            for j in range(4):
                fortune_cookie(g, -105 + j * 70, -220 + k * 80, .17)
        if noren:
            for k in range(4):
                g.rrect(-170 + k * 86, -300, 80, 90, 6); g.fill('#3A5A8C')
                g.ellipse(-130 + k * 86, -260, 16, 16); g.fill('#FFFFFF', .7)
        if closed > 0:
            h = 290 * ease(closed)
            g.rrect(-176, -296, 352, h, 6); g.paint(g.lgrad(0, -296, 0, -296 + h, [(0, '#9AA4AF'), (1, '#6B7480')]))
            for k in range(int(h // 26)):
                g.ctx.move_to(-170, -290 + k * 26); g.ctx.line_to(170, -290 + k * 26)
            g.stroke('#5B6573', 3)
        if sign:
            g.rrect(-150, -470, 300, 60, 12); g.fill(CREAM)
            g.text(0, -428, sign, 36, INK)


# ------------------------------------------------------------------ props for the history
def storybook(g, x, y, s, t, p=1.0):
    """An old open storybook with a block-print style picture: a faceless apprentice at a cookie iron."""
    with g.at(x, y, s):
        g.shadow(0, 190, 330, 22, .25)
        g.rrect(-330, -200, 660, 400, 20); g.fill(BROWN_D)
        for side in (-1, 1):
            g.rrect(side * 160 - 150 + side * 2 - (0 if side > 0 else 0), -185, 300, 370, 8)
            g.paint(g.lgrad(side * 310, 0, 0, 0, [(0, '#F1E2C2'), (1, '#E2CDA0')]))
        g.ctx.move_to(0, -185); g.ctx.line_to(0, 185); g.stroke('#B89A6A', 4)
        for k in range(8):                                  # text lines, right page
            g.ctx.move_to(30, -140 + k * 36); g.ctx.line_to(280 - (k % 3) * 30, -140 + k * 36)
        g.stroke('#8B6B45', 5, .6)
        # left page picture, drawn in ink
        with g.at(-160, 20, .9, alpha=p):
            g.rrect(-130, -150, 260, 290, 6); g.stroke('#5A3A22', 5)
            g.rrect(-110, 70, 220, 40, 8); g.fill('#5A3A22')             # brazier
            for k in range(4):
                g.circle(-75 + k * 50, 70, 12); g.fill('#C0502A')
            g.blob(-40, -70, 32, '#3A2A20', grad=False)                   # head (faceless)
            g.ctx.move_to(-80, 60); g.ctx.curve_to(-90, -20, -70, -40, -40, -40)
            g.ctx.curve_to(-10, -40, 10, -20, 0, 60); g.ctx.close_path(); g.fill('#3A2A20')
            g.ctx.move_to(-20, -10); g.ctx.line_to(60, 40); g.stroke('#3A2A20', 12)  # arm to the iron
            g.ellipse(60, 50, 40, 10); g.fill('#3A2A20')
            g.ctx.move_to(60, 50); g.ctx.line_to(110, 20); g.stroke('#3A2A20', 6)


def magnifier(g, x, y, s, rot=.6):
    with g.at(x, y, s, rot=rot):
        g.rrect(-16, 80, 32, 150, 14); g.fill(BROWN_D)
        g.circle(0, 0, 90); g.fill('#DDF3FF', .35)
        g.circle(0, 0, 90); g.stroke('#3A3F48', 16)
        g.ctx.arc(0, 0, 66, 3.6, 4.4); g.stroke('#FFFFFF', 9, .7)


def ship(g, x, y, s, t):
    with g.at(x, y + math.sin(t * 2) * 6, s, rot=math.sin(t * 1.6) * .04):
        g.ctx.move_to(-200, 0); g.ctx.line_to(200, 0); g.ctx.line_to(150, 80); g.ctx.line_to(-170, 80); g.ctx.close_path()
        g.paint(g.lgrad(0, 0, 0, 80, [(0, '#4A5868'), (1, '#2E3440')]))
        g.rrect(-200, -6, 400, 14, 6); g.fill(RED)
        g.rrect(-100, -90, 180, 90, 10); g.fill(CREAM)
        for k in range(4):
            g.circle(-70 + k * 40, -50, 10); g.fill('#7CC6E8')
        g.rrect(20, -170, 44, 90, 8); g.fill(INK)
        g.rrect(20, -170, 44, 18, 6); g.fill(RED)
    g.smoke(x + 42 * s, y - 180 * s, t, s=.6 * s, col='#FFFFFF', a=.5, n=5)


def waves(g, y, t, col=SEA):
    cx = g.ctx
    cx.move_to(90, y)
    for k in range(41):
        xx = 90 + k * 20
        cx.line_to(xx, y + 10 * math.sin(k * .7 + t * 3))
    cx.line_to(890, y + 140); cx.line_to(90, y + 140); cx.close_path()
    g.paint(g.vgrad(y, y + 140, [(0, col), (1, '#3E8FBF')]))


def bridge(g, x, y, s, a=1.0):
    """A suspension bridge silhouette in warm orange, base at y."""
    with g.at(x, y, s, alpha=a):
        for k in (-1, 1):
            g.rrect(k * 150 - 14, -300, 28, 300, 4); g.fill('#D2582A')
            for j in range(3):
                g.rrect(k * 150 - 22, -280 + j * 90, 44, 12, 3); g.fill('#D2582A')
        g.rrect(-320, -70, 640, 18, 4); g.fill('#D2582A')
        cx = g.ctx
        cx.move_to(-320, -150); cx.curve_to(-250, -120, -180, -210, -150, -290)
        cx.curve_to(-80, -90, 80, -90, 150, -290); cx.curve_to(180, -210, 250, -120, 320, -150)
        g.stroke('#D2582A', 6)


def teacup(g, x, y, s, t):
    with g.at(x, y, s):
        g.ellipse(0, 40, 120, 22); g.fill('#E9EDF1')
        g.ctx.move_to(-90, -40); g.ctx.curve_to(-90, 50, 90, 50, 90, -40); g.ctx.close_path()
        g.paint(g.lgrad(-90, 0, 90, 0, [(0, '#FFFFFF'), (1, '#DCE3EA')]))
        g.ellipse(0, -40, 90, 18); g.fill('#9BBF5A')
        g.ctx.move_to(-60, 0); g.ctx.curve_to(-20, 20, 20, 20, 60, 0); g.stroke('#3A5A8C', 5)
    g.smoke(x, y - 60 * s, t, s=.5 * s, col='#FFFFFF', a=.6, n=4)


def drum_bridge(g, x, y, s):
    with g.at(x, y, s):
        g.ctx.move_to(-260, 0); g.ctx.curve_to(-160, -170, 160, -170, 260, 0); g.stroke(TORII, 26)
        for k in range(7):
            xx = -180 + k * 60
            yy = -170 * (1 - (xx / 260) ** 2) * .78
            g.ctx.move_to(xx, yy); g.ctx.line_to(xx, yy - 60)
        g.stroke(TORII, 10)
        g.ctx.move_to(-200, -100); g.ctx.curve_to(-120, -200, 120, -200, 200, -100); g.stroke(TORII, 10)


def calendar(g, x, y, s, text):
    with g.at(x, y, s):
        g.shadow(0, 120, 120, 14, .2)
        g.rrect(-120, -110, 240, 230, 18); g.fill('#FFFFFF')
        g.rrect(-120, -110, 240, 66, 18); g.fill(RED)
        g.rrect(-120, -66, 240, 22, 0); g.fill(RED)
        for k in (-1, 1):
            g.rrect(k * 60 - 8, -130, 16, 46, 8); g.fill('#5B6573')
        g.text(0, 60, text, 70, INK)


def conveyor(g, x, y, s, t, run=1.0):
    """A cookie machine: a belt with cookies riding along, base centre (x, y)."""
    with g.at(x, y, s):
        g.shadow(0, 40, 360, 16, .2)
        g.rrect(-380, -40, 760, 60, 30); g.fill('#3A3F48')
        for k in range(10):
            g.circle(-340 + k * 76, -10, 18); g.fill('#6B7480')
        g.rrect(-380, -60, 760, 26, 13); g.fill('#5B6573')
        for k in range(6):
            ph = (t * .35 * run + k / 6) % 1
            fortune_cookie(g, -330 + ph * 660, -110, .3)
        g.rrect(-120, -330, 240, 210, 24); g.paint(g.lgrad(-120, 0, 120, 0, [(0, '#F4F6F8'), (1, '#AEB8C2')]))
        g.rrect(-80, -300, 160, 70, 12); g.fill('#2E3440')
        for k in range(3):
            g.circle(-40 + k * 40, -170, 14); g.fill((RED, '#FFC94A', '#4FB06A')[k])
        g.rrect(-40, -130, 80, 30, 6); g.fill('#5B6573')


def coin_ball(g, x, y, r, n, col):
    g.shadow(x, y + r + 6, r * .8, 8, .18)
    g.circle(x, y, r); g.paint(g.rgrad(x - r * .35, y - r * .35, r * 1.3, [(0, '#FFFFFF'), (.35, col), (1, mix(col, '#000000', .3))]))
    g.circle(x, y, r * .55); g.fill('#FFFFFF')
    g.text(x, y + r * .22, str(n), r * .6, INK)


def ticket(g, x, y, s, rot=0.0):
    with g.at(x, y, s, rot=rot):
        g.rrect(-80, -46, 160, 92, 10); g.fill('#FFFFFF')
        g.rrect(-80, -46, 160, 92, 10); g.stroke('#E0A400', 5)
        g.rrect(-80, -46, 36, 92, 10); g.fill('#FFC94A')
        for k in range(3):
            g.ctx.move_to(-28, -20 + k * 20); g.ctx.line_to(60, -20 + k * 20)
        g.stroke('#C5CCD6', 5)
        g.star(-62, 0, 12, '#FFFFFF')


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: a cracked fortune cookie, a takeout box, MADE IN JAPAN?
    counter_top(g, 1110)
    torii(g, 720, 1110, .95, a=.9)
    takeout_box(g, 210, 1110, .8)
    g.qmark(210, 800, 110, RED)
    cracked_cookie(g, 560, 1030, 1.05, 1, 'Not from China', I.t)
    stamp(g, CX, 640, 'MADE IN JAPAN?', clamp(.6 + u * 2), rot=-.12, w=540, size=54)
    mascots.draw(g, 'chef', 880, 1090, 100, I.t, 'wow')


def s1(g, u, I):          # many historians trace them to Japan
    counter_top(g, 1140)
    a = I.at('japan', .6)
    torii(g, 640, 1140, 1.05, a=S(a))
    p = I.at('trace', 1.2)
    x = lerp(220, 640, ease(p))
    y = 940 - 160 * math.sin(math.pi * p)
    fortune_cookie(g, x, y, 1.0, rot=p * 6.28)
    if p > 0:
        g.ctx.move_to(220, 940)
        for k in range(1, 21):
            q = k / 20 * p
            g.ctx.line_to(lerp(220, 640, ease(q)), 940 - 160 * math.sin(math.pi * q))
        g.stroke(RED, 6, .6, dash=[14, 12])
    label(g, 640, 600, 'JAPAN', a, 220, TORII)
    label(g, 240, 640, 'HISTORIANS SAY', I.at('historians', .5), 330, INK, '#FFFFFF', 32)


def s2(g, u, I):          # near Kyoto, bakeries still make folded fortune crackers
    counter_top(g, 1150)
    shopfront(g, 330, 1150, .95, I.t, sign='KYOTO')
    coals(g, 720, 1060, 300, I.t)
    op = clamp(math.sin(I.t * 1.4) * .5 + .5) * I.at('bakeries', 1.0)
    grill_iron(g, 640, 1000, .85, I.t, rot=-.5, open_=op)
    p = I.at('folded', .6)
    if p > 0:
        fortune_cookie(g, 720, 800, .6 * S(out_back(p)), col=BROWN, col_d=BROWN_D, sesame=True)
    label(g, 660, 620, 'FORTUNE CRACKERS', I.at('fortune', .5), 420, TORII, '#FFFFFF', 34)


def s3(g, u, I):          # bigger, browner, sesame and miso
    counter_top(g, 1140)
    b = I.at('bigger', .6)
    fortune_cookie(g, 330, 900, lerp(.6, 1.05, b), col=mix(GOLD, BROWN, I.at('browner', .8)),
                   col_d=mix(GOLD_D, BROWN_D, I.at('browner', .8)), sesame=I.at('sesame', .3) > 0)
    fortune_cookie(g, 770, 960, .5)
    g.text(330, 1100, 'JAPAN', 34, INK)
    g.text(770, 1100, 'USA', 34, INK)
    label(g, 300, 640, 'SESAME', I.at('sesame', .5), 220, '#8B6B45')
    label(g, 640, 640, 'MISO', I.at('miso', .5), 180, '#C0502A')
    if b > 0:
        g.arrow(560, 880, 650, 880, RED, 8, 24, b)


def s4(g, u, I):          # the fortune's tucked into the fold, not inside
    counter_top(g, 1140)
    f = I.at('tucked', .8)
    fortune_cookie(g, 420, 880, 1.25, col=BROWN, col_d=BROWN_D, sesame=True, fold_slip=f)
    magnifier(g, 440, 1000, .9 * S(I.at('fold', .5)), rot=.5)
    label(g, 760, 640, 'IN THE FOLD', I.at('fold', .5), 300, RED, '#FFFFFF', 34)
    n = I.at('inside', .5)
    if n > 0:
        with g.at(760, 820, S(out_back(n))):
            g.card(-130, -50, 260, 100, '#FFFFFF', 26)
            g.text(-20, 14, 'INSIDE', 34, INK)
            g.cross(90, 0, .7, RED)


def s5(g, u, I):          # a storybook drawing from 1878
    counter_top(g, 1140)
    p = I.at('storybook', .8)
    storybook(g, CX, 900, 1.15 * S(lerp(.6, 1, out_back(p))) if p > 0 else .7, I.t, p=clamp(I.at('drawing', .6) + .2))
    tag(g, 720, 640, '1878', I.at('eighteen', .5), w=200)
    if I.at('researcher', .5) > 0:
        magnifier(g, 330, 760, .7 * S(I.at('researcher', .5)), rot=.7)


def s6(g, u, I):          # Japanese immigrants brought them to California
    waves(g, 1000, I.t)
    bridge(g, 700, 1010, .85, a=I.at('california', .6))
    sx = lerp(230, 470, ease(I.at('brought', 2.4)))
    by = 1000 + math.sin(I.t * 2) * 6
    with g.at(sx + 120, by - 40, 1, rot=math.sin(I.t * 1.6) * .04):       # a crate of crackers on deck
        g.rrect(-70, -70, 140, 70, 8); g.fill(WOOD)
        g.rrect(-70, -70, 140, 70, 8); g.stroke(BROWN_D, 5)
        fortune_cookie(g, 0, -100, .32, col=BROWN, col_d=BROWN_D, sesame=True)
    ship(g, sx, 1000, 1.05, I.t)
    label(g, 680, 620, 'CALIFORNIA', I.at('california', .5), 300, ORANGE)


def s7(g, u, I):          # reportedly, a San Francisco tea garden served them, early 1900s
    counter_top(g, 1140)
    drum_bridge(g, 330, 900, .95)
    g.ellipse(330, 905, 280, 26); g.fill(SEA, .7)
    teacup(g, 680, 1060, .9, I.t)
    p = I.at('served', .6)
    for k in range(3):
        q = clamp(p * 2 - k * .3)
        if q > 0:
            fortune_cookie(g, 590 + k * 90, 950 - (k % 2) * 30, .3 * S(out_back(q)))
    tag(g, 690, 640, 'EARLY 1900s', I.at('early', .5), w=300, size=38)
    label(g, 280, 640, 'REPORTEDLY', I.at('reportedly', .5), 300, '#8E99A6', '#FFFFFF', 34)


def s8(g, u, I):          # WWII, Japanese Americans forced into camps
    counter_top(g, 1150)
    calendar(g, 700, 760, 1.1, '1942')
    shopfront(g, 330, 1150, .85, I.t, closed=I.at('forced', 1.4))
    p = I.at('camps', .5)
    if p > 0:
        with g.at(700, 1000, S(out_back(p))):
            g.card(-170, -50, 340, 100, '#FFFFFF', 26)
            g.text(0, 14, 'FORCED OUT', 36, INK)


def s9(g, u, I):          # bakeries closed, Chinese American bakers took over
    counter_top(g, 1150)
    conveyor(g, CX, 1100, 1.0, I.t, run=I.at('bakers', 1.0))
    label(g, 280, 640, 'CLOSED', I.at('closed', .5), 220, '#8E99A6')
    label(g, 680, 640, 'NEW BAKERS', I.at('took', .5), 300, RED)


def s10(g, u, I):         # Chinese restaurants made them famous nationwide
    counter_top(g, 1140)
    p = I.at('restaurants', 1.0)
    for k in range(4):
        q = clamp(p * 2 - k * .3)
        if q > 0:
            takeout_box(g, 190 + k * 200, 1140, .6 * S(out_back(q)))
            fortune_cookie(g, 220 + k * 200, 1080, .25 * S(out_back(q)), rot=-.2)
    f = I.at('famous', .6)
    if f > 0:
        g.arrow(160, 780, lerp(160, 820, f), 780, RED, 12, 36)
        for k in range(5):
            g.sparkle(200 + k * 150, 720 + (k % 2) * 40, 18 * f, '#FFC94A')
    label(g, CX, 640, 'COAST TO COAST', I.at('nationwide', .5), 380, RED)


def s11(g, u, I):         # about three billion every year
    counter_top(g, 1150)
    p = I.at('three', 1.4)
    R = random.Random(9)
    n = int(26 * p)
    for k in range(n):
        row = 0 if k < 9 else 1 if k < 16 else 2 if k < 21 else 3
        off = (0, 9, 16, 21)[row]
        cnt = (9, 7, 5, 5)[row]
        x = CX - (cnt - 1) * 45 + (k - off) * 90
        fortune_cookie(g, x, 1105 - row * 52, .27, rot=R.uniform(-.3, .3))
    g.counter(CX, 790, 0, 3, I.at('three', 1.0), size=170, col=RED)
    g.text(CX, 870, 'BILLION', 64, INK, a=I.at('billion', .4))
    tag(g, CX, 620, 'EVERY YEAR', I.at('year', .5), w=280, size=36)


def s12(g, u, I):         # a maker tried China, they seemed too American
    counter_top(g, 1140)
    with g.at(CX, 900, 1):
        g.shadow(0, 230, 260, 20, .25)
        g.rrect(-260, -200, 520, 400, 24); g.paint(g.lgrad(0, -200, 0, 200, [(0, '#FFE3A8'), (1, '#F2B84B')]))
        g.rrect(-260, -200, 520, 90, 24); g.fill(RED)
        g.text(0, -138, 'FORTUNE COOKIES', 40, '#FFFFFF')
        for k in range(3):
            fortune_cookie(g, -150 + k * 150, 20, .38)
        g.text(0, 160, 'SHIPPING TO CHINA', 30, INK, a=I.at('tried', .5))
    stamp(g, CX, 960, 'TOO AMERICAN', I.at('american', .5), rot=-.15, w=520, size=58)
    tag(g, 230, 640, '1992', I.at('maker', .5), w=170)


def s13(g, u, I):         # plot twist: 2005, cookie numbers hit the lottery
    counter_top(g, 1140)
    p = I.at('twist', .6)
    cracked_cookie(g, 330, 960, .8, open_=I.at('cookie', .8), text='22 · 28 · 32 · 33 · 39', t=I.t)
    tag(g, 330, 640, '2005', p, w=180)
    L = I.at('lottery', 1.0)
    nums = (22, 28, 32, 33, 39)
    for k, nn in enumerate(nums):
        q = clamp(L * 2 - k * .2)
        if q > 0:
            y = lerp(560, 760 + (k % 2) * 150, out_back(q))
            coin_ball(g, 640 + (k % 3) * 110, y + 120 * (k // 3), 52, nn, ('#FFC94A', RED, ORANGE, '#4FB06A', '#3A8CD9')[k])


def s14(g, u, I):         # 110 players won big at once
    counter_top(g, 1150)
    p = I.at('players', 1.3)
    for k in range(9):
        q = clamp(p * 2 - k * .1)
        if q > 0:
            a = -1.0 + k * .25
            ticket(g, CX + math.sin(a) * 340, 1170 - math.cos(a) * 160, .85 * S(out_back(q)), rot=a * .6)
    g.counter(CX, 880, 0, 110, I.at('hundred', 1.4), size=190, col=RED)
    label(g, CX, 650, 'WINNERS', I.at('won', .5), 240, '#E0A400', INK)
    for k in range(6):
        g.sparkle(160 + k * 130, 640 + (k % 2) * 50, 20 * I.at('once', .5), '#FFC94A')


def s15(g, u, I):         # before or after the cookie?
    counter_top(g, 1120)
    cracked_cookie(g, 400, 1000, 1.1, open_=I.at('fortune', 1.0), text='Read me first?', t=I.t)
    mascots.draw(g, 'chef', 790, 950, 130, I.t, 'think')
    label(g, 260, 640, 'BEFORE', I.at('before', .5), 220, '#3A8CD9')
    label(g, 620, 640, 'AFTER', I.at('after', .5), 200, RED)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15])}
