"""The Food Files #9: who invented the sandwich? Visual zone y 520-1180, centre x 490."""
import math
import random

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, mix

CX = 490
INK = '#3A1608'
RED = '#E6392B'
ORANGE = '#FF8A1F'
GOLD = '#F5B82E'
SEPIA = '#7A5230'
TOAST, TOAST_D = '#F2C27A', '#B8732E'
LETTUCE = '#6CC04A'
BEEF, BEEF_D = '#B5584A', '#7E3328'
CHEESE = '#FFD23F'
TOMATO = '#E8402F'
CREAM = '#FFF6E8'
FELT = '#2F7D52'
SIL = '#3A2A20'


def S(v):
    """Keep a scale above zero: cairo cannot draw through a zero-scale matrix."""
    return max(.001, v)


def label(g, x, y, text, p, w=320, col=INK, tcol='#FFFFFF', size=38):
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p))):
        g.pill(0, 0, w, 76, col, text, tcol, size)


def counter_top(g, y=1100):
    g.rrect(90, y, 800, 70, 24); g.paint(g.vgrad(y, y + 70, [(0, '#C98A52'), (1, '#9A6436')]))


def room(g, t, wall='#DCE8D6', glow=.5):
    """An 18th-century room with pale panelled walls, so the dark headline stays readable."""
    g.ctx.rectangle(-200, -200, 1480, 2320)
    g.paint(g.vgrad(0, 1300, [(0, mix(wall, '#FFFFFF', .45)), (1, wall)]))
    for k in range(5):
        x = -60 + k * 230
        g.rrect(x, 560, 180, 330, 18); g.stroke(mix(wall, '#000000', .14), 6, .8)
    g.ctx.rectangle(-200, 940, 1480, 400); g.fill(mix(wall, '#000000', .16))
    g.ctx.rectangle(-200, 940, 1480, 14); g.fill('#C9A35A', .9)
    g.glow(CX, 760, 520, '#FFE6B0', glow * .35)


def candle(g, x, y, s, t):
    with g.at(x, y, s):
        g.rrect(-50, -14, 100, 18, 9); g.fill('#C9A35A')
        g.rrect(-18, -150, 36, 140, 8); g.fill(CREAM)
        g.ctx.move_to(0, -150); g.ctx.line_to(0, -164); g.stroke(INK, 3)
        f = 1 + .1 * math.sin(t * 11)
        g.glow(0, -190, 70, '#FFC860', .5)
        g.ctx.move_to(0, -160); g.ctx.curve_to(-16, -170, -10, -196 * f, 0, -212 * f); g.ctx.curve_to(10, -196 * f, 16, -170, 0, -160)
        g.fill('#FFB43A')


# ------------------------------------------------------------------ the sandwich
def toast(g, w, top=True):
    """A slice of toast seen side-on, centred at (0, 0)."""
    h = 46
    if top:
        g.ctx.move_to(-w / 2, h / 2); g.ctx.curve_to(-w / 2 - 10, -h, w / 2 + 10, -h, w / 2, h / 2); g.ctx.close_path()
    else:
        g.rrect(-w / 2, -h / 2, w, h, 20)
    g.paint(g.lgrad(0, -h, 0, h / 2, [(0, TOAST_D), (.35, TOAST), (1, '#E8A85A')]))
    if top:
        for k in range(5):
            g.circle(-w * .3 + k * w * .15, -h * .18 + (k % 2) * 6, 3); g.fill(TOAST_D, .6)


def layer(g, kind, w, t, k=0):
    if kind == 'lettuce':
        pts = [(-w / 2 - 18 + i * (w + 36) / 12, 10 * math.sin(i * 1.9 + t * 2 + k)) for i in range(13)]
        g.ctx.move_to(-w / 2 - 18, 0)
        for p in pts:
            g.ctx.line_to(p[0], p[1] - 12)
        for p in reversed(pts):
            g.ctx.line_to(p[0], p[1] + 14)
        g.ctx.close_path(); g.fill(LETTUCE)
    elif kind == 'beef':
        g.rrect(-w / 2 + 6, -16, w - 12, 32, 14); g.paint(g.vgrad(-16, 16, [(0, BEEF), (1, BEEF_D)]))
        g.ctx.move_to(-w / 2 + 30, -2); g.ctx.line_to(w / 2 - 30, -2); g.stroke('#E39A8A', 4, .6)
    elif kind == 'cheese':
        g.rrect(-w / 2 - 6, -10, w + 12, 20, 6); g.fill(CHEESE)
        g.poly([(w * .2, 8), (w * .3, 8), (w * .25, 40)]); g.fill(CHEESE)
    elif kind == 'tomato':
        for i in range(3):
            g.ellipse(-w * .3 + i * w * .3, 0, w * .16, 16); g.fill(TOMATO)
            g.ellipse(-w * .3 + i * w * .3, -3, w * .1, 7); g.fill('#FF8A70', .7)


STACK = (('toastb', 46), ('lettuce', 26), ('beef', 32), ('cheese', 20), ('tomato', 30), ('lettuce', 22), ('toast', 46))


def sandwich(g, x, y, s, t, build=1.0, w=380, stack=STACK):
    """Side-on stacked sandwich; (x, y) = bottom centre. build 0..1 drops the layers in."""
    with g.at(x, y, s):
        g.shadow(0, 6, w * .55, 18, .3)
        yy = 0
        n = len(stack)
        for k, (kind, h) in enumerate(stack):
            p = clamp(build * n - k)
            if p <= 0:
                break
            cy = yy - h / 2 - lerp(260, 0, ease_out(p))
            with g.at(0, cy, 1, alpha=clamp(p * 3)):
                if kind == 'toastb':
                    toast(g, w, top=False)
                elif kind == 'toast':
                    toast(g, w, top=True)
                else:
                    layer(g, kind, w, t, k)
            yy -= h - 6


def crown(g, x, y, s, rot=0.0, a=1.0):
    with g.at(x, y, s, rot=rot, alpha=a):
        g.poly([(-90, 40), (-100, -50), (-50, 0), (0, -70), (50, 0), (100, -50), (90, 40)])
        g.paint(g.lgrad(0, -70, 0, 40, [(0, '#FFE27A'), (1, GOLD)]))
        g.rrect(-92, 20, 184, 28, 8); g.fill('#E39E1C')
        for k, c in enumerate((RED, '#3FA9F5', RED)):
            g.circle(-50 + k * 50, 34, 9); g.fill(c)
        for px, py in ((-100, -50), (0, -70), (100, -50)):
            g.circle(px, py, 11); g.fill('#FFE27A')


# ------------------------------------------------------------------ a faceless 1700s figure
def earl(g, x, y, h, t, arm=0.0, seated=False):
    """A dark, faceless 18th-century figure: curled wig with a tied queue, flared frock coat. (x, y) = feet."""
    s = h / 600
    with g.at(x, y, s):
        col = SIL
        if not seated:
            g.shadow(0, 0, 130, 18, .25)
            g.ctx.move_to(-130, 0); g.ctx.curve_to(-125, -180, -100, -360, -72, -430)
            g.ctx.line_to(72, -430); g.ctx.curve_to(100, -360, 125, -180, 130, 0); g.ctx.close_path(); g.fill(col)
        else:
            g.ctx.move_to(-110, -150); g.ctx.curve_to(-110, -300, -100, -380, -72, -430)
            g.ctx.line_to(72, -430); g.ctx.curve_to(100, -380, 110, -300, 110, -150); g.ctx.close_path(); g.fill(col)
        g.poly([(-30, -430), (30, -430), (0, -370)]); g.fill('#F4ECDC')           # cravat
        g.rrect(-24, -470, 48, 50, 12); g.fill(col)
        g.blob(0, -525, 64, col)
        for side in (-1, 1):                                                      # wig curls
            for k in range(2):
                g.circle(side * 62, -510 + k * 34, 24); g.fill(col)
        g.ellipse(0, -565, 70, 36); g.fill(col)
        g.ctx.move_to(-20, -500); g.ctx.curve_to(-60, -470, -50, -430, -40, -400); g.stroke(col, 16)
        g.ctx.move_to(-30, -480); g.ctx.line_to(-62, -470); g.ctx.line_to(-50, -450); g.ctx.close_path(); g.fill('#8A1C1C')
        ang = -.4 - arm * 1.4 + math.sin(t * 5) * .08 * arm
        with g.at(82, -400, 1, rot=ang):
            g.rrect(-22, 0, 44, 200, 22); g.fill(col)
            g.circle(0, 208, 22); g.fill('#F4ECDC')
        with g.at(-82, -400, 1, rot=.25):
            g.rrect(-22, 0, 44, 200, 22); g.fill(col)


# ------------------------------------------------------------------ props
def card_table(g, x, y, s, t, deal=1.0):
    with g.at(x, y, s):
        g.ellipse(0, 0, 360, 90); g.fill('#7A4A26')
        g.ellipse(0, -10, 345, 80); g.fill(FELT)
        for side in (-1, 1):
            g.rrect(side * 260 - 16, 40, 32, 200, 12); g.fill('#6B3E1C')
        R = random.Random(4)
        for k in range(5):
            p = clamp(deal * 5 - k)
            if p <= 0:
                continue
            with g.at(lerp(0, -170 + k * 70, ease_out(p)), lerp(-40, -6 + R.uniform(-8, 8), ease_out(p)), 1, rot=R.uniform(-.4, .4)):
                g.rrect(-28, -38, 56, 76, 8); g.fill('#FFFFFF')
                g.rrect(-28, -38, 56, 76, 8); g.stroke('#CCCCCC', 2)
                if k % 2:
                    g.star(0, 0, 14, RED, n=4, inner=.5)
                else:
                    g.circle(-6, -4, 8); g.circle(6, -4, 8); g.fill(INK); g.poly([(0, 2), (-8, 16), (8, 16)]); g.fill(INK)
        for k in range(4):
            g.ellipse(200 + (k % 2) * 14, -20 - k * 8, 24, 10); g.fill(GOLD)
            g.ellipse(200 + (k % 2) * 14, -22 - k * 8, 24, 10); g.stroke('#C98A1E', 2)


def book(g, x, y, s, rot=0.0, title='LONDRES'):
    with g.at(x, y, s, rot=rot):
        g.shadow(0, 150, 170, 18, .3)
        g.rrect(-150, -190, 300, 380, 16); g.fill('#7E2E2A')
        g.rrect(-150, -190, 34, 380, 10); g.fill('#5E1F1C')
        g.rrect(-90, -130, 210, 110, 10); g.stroke('#E9C88A', 5)
        g.text(15, -60, title, 40, '#E9C88A')
        g.text(15, 60, 'A TOUR', 28, '#E9C88A')
        g.text(15, 96, 'TO LONDON', 28, '#E9C88A')
        for k, c in enumerate(('#2D4FA0', '#FFFFFF', '#D8333A')):
            g.rrect(70 + k * 18, 180, 18, 70, 3); g.fill(c)


def diary(g, x, y, s, t, write=1.0):
    with g.at(x, y, s):
        g.shadow(0, 190, 320, 22, .3)
        g.ctx.move_to(-330, -170); g.ctx.curve_to(-160, -200, -40, -190, 0, -160)
        g.ctx.curve_to(40, -190, 160, -200, 330, -170); g.ctx.line_to(330, 180); g.ctx.curve_to(160, 150, 40, 160, 0, 190)
        g.ctx.curve_to(-40, 160, -160, 150, -330, 180); g.ctx.close_path(); g.fill('#F6E7C8')
        g.ctx.move_to(0, -160); g.ctx.line_to(0, 190); g.stroke('#D8C39A', 4)
        R = random.Random(8)
        for side in (-1, 1):
            for k in range(6):
                yy = -110 + k * 46
                if side == 1 and k == 2:
                    continue
                x0 = side * 40 if side == 1 else -300
                L = R.uniform(170, 250)
                q = clamp(write * 2 - (0 if side < 0 else 1)) if side == 1 else 1
                pts = [(x0 + i * L / 14 * q, yy + 6 * math.sin(i * 2.1 + k)) for i in range(15)]
                g.smooth(pts); g.stroke(SEPIA, 3, .7)
        q = clamp(write * 2 - 1)
        if q > 0:
            with g.at(170, -2, 1, alpha=q):
                g.text(0, 0, 'a Sandwich', 44, INK)
                g.ctx.move_to(-110, 14); g.ctx.line_to(lerp(-110, 110, q), 14); g.stroke(RED, 5)


def quill(g, x, y, s, rot=-.6):
    with g.at(x, y, s, rot=rot):
        g.ctx.move_to(0, 0); g.ctx.curve_to(40, -120, 50, -240, 20, -330); g.ctx.curve_to(-20, -240, -16, -120, 0, 0)
        g.fill('#FFFFFF'); g.ctx.move_to(0, 0); g.ctx.line_to(20, -330); g.stroke('#BBBBBB', 3)
        g.ctx.move_to(0, 0); g.ctx.line_to(-4, 30); g.stroke(INK, 5)


def desk(g, x, y, s, t):
    with g.at(x, y, s):
        g.rrect(-380, -30, 760, 46, 10); g.paint(g.vgrad(-30, 16, [(0, '#A86A35'), (1, '#7A4A26')]))
        g.rrect(-360, 16, 720, 220, 10); g.fill('#6B3E1C')
        for k in range(2):
            g.rrect(-330 + k * 360, 50, 300, 80, 8); g.stroke('#8A5A30', 5)
            g.circle(-180 + k * 360, 90, 8); g.fill(GOLD)


def paper_stack(g, x, y, s, rot=0.0):
    with g.at(x, y, s, rot=rot):
        for k in range(3):
            g.rrect(-90 + k * 4, -14 - k * 8, 180, 120, 6); g.fill('#F6E7C8'); g.rrect(-90 + k * 4, -14 - k * 8, 180, 120, 6); g.stroke('#D8C39A', 2)
        for k in range(4):
            g.ctx.move_to(-60, 20 + k * 18 - 16); g.ctx.line_to(60, 20 + k * 18 - 16); g.stroke(SEPIA, 3, .5)


def stamp(g, x, y, text, p, rot=-.2, w=420):
    if p <= 0:
        return
    with g.at(x, y, S(lerp(1.8, 1, ease_out(p))), rot=rot, alpha=clamp(p * 2)):
        g.rrect(-w / 2, -60, w, 120, 16); g.stroke(RED, 12)
        g.text(0, 22, text, 60, RED)


def matzo(g, w, h=26, burnt=5):
    g.rrect(-w / 2, -h / 2, w, h, 6); g.fill('#F0D9A6')
    g.rrect(-w / 2, -h / 2, w, h, 6); g.stroke('#C9A160', 3)
    for i in range(9):
        g.circle(-w / 2 + 24 + i * (w - 48) / 8, 0, 3.5); g.fill('#B88A4A')
    R = random.Random(burnt)
    for i in range(3):
        g.ellipse(R.uniform(-w * .4, w * .4), R.uniform(-4, 4), 16, 5); g.fill('#C48B45', .7)


def matzo_top(g, w):
    """A square of matzo seen from above, with its dotted rows."""
    g.rrect(-w / 2, -w / 2, w, w, 14); g.fill('#F0D9A6')
    g.rrect(-w / 2, -w / 2, w, w, 14); g.stroke('#C9A160', 4)
    for r in range(6):
        yy = -w / 2 + 30 + r * (w - 60) / 5
        g.ctx.move_to(-w / 2 + 20, yy); g.ctx.line_to(w / 2 - 20, yy); g.stroke('#E2C68C', 6)
        for i in range(9):
            g.circle(-w / 2 + 34 + i * (w - 68) / 8, yy, 4); g.fill('#B88A4A')
    R = random.Random(2)
    for i in range(6):
        g.ellipse(R.uniform(-w * .4, w * .4), R.uniform(-w * .4, w * .4), 22, 9); g.fill('#C48B45', .55)


def herb(g, x, y, s, rot):
    with g.at(x, y, s, rot=rot):
        g.ctx.move_to(0, 30); g.ctx.line_to(0, -30); g.stroke('#3E8A3A', 4)
        for k in range(3):
            for side in (-1, 1):
                with g.at(0, -20 + k * 18, 1, rot=side * .9):
                    g.ellipse(side * 14, 0, 14, 6); g.fill('#4FAE47')


def name_tag(g, x, y, s, text, rot=-.1):
    with g.at(x, y, s, rot=rot):
        g.rrect(-150, -50, 300, 100, 18); g.fill('#FFFFFF')
        g.rrect(-150, -50, 300, 100, 18); g.stroke(INK, 5)
        g.circle(-120, 0, 10); g.fill(INK)
        g.text(14, 16, text, 42, RED)


def sub_roll(g, w):
    g.ctx.move_to(-w / 2, 10); g.ctx.curve_to(-w / 2, -70, w / 2, -70, w / 2, 10); g.ctx.close_path()
    g.paint(g.vgrad(-60, 10, [(0, '#D98A3A'), (1, TOAST)]))
    for k in range(3):
        g.ctx.move_to(-w * .25 + k * w * .25 - 20, -40); g.ctx.line_to(-w * .25 + k * w * .25 + 20, -30); g.stroke('#F6D29A', 5)
    layer(g, 'lettuce', w * .92, 0)
    with g.at(0, 18):
        layer(g, 'tomato', w * .85, 0)
    with g.at(0, 40):
        g.ctx.move_to(-w / 2, -10); g.ctx.curve_to(-w / 2, 30, w / 2, 30, w / 2, -10); g.ctx.close_path(); g.fill(TOAST)


def jam_triangle(g, r):
    g.poly([(-r, r * .7), (r, r * .7), (-r, -r * .9)]); g.fill('#F6DFB0')
    g.poly([(-r, r * .7), (r, r * .7), (-r, -r * .9)]); g.stroke('#C98A42', 10)
    g.poly([(-r * .8, r * .55), (r * .6, r * .55), (-r * .8, -r * .55)]); g.fill('#9B2F6A', .85)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: a stacked sandwich wearing a crown, a big question mark
    counter_top(g, 1110)
    g.glow(560, 900, 360, '#FFE0B0', .6)
    sandwich(g, 560, 1110, 1.3, I.t)
    p = I.at('invent', .6, line=0) if I.line == 0 else 1
    crown(g, 610, 820, 1.1, .22 + .05 * math.sin(I.t * 2))
    with g.at(840, 660 + 8 * math.sin(I.t * 2), S(.85 + .15 * p)):
        g.circle(0, 0, 92); g.fill('#FFFFFF')
        g.qmark(0, 0, 140, RED)
    with g.at(300, 640, 1):
        g.pill(0, 0, 200, 70, SEPIA, '1700s', '#FFFFFF', 38)
    mascots.draw(g, 'chef', 180, 990, 220, I.t, 'wow')


def s1(g, u, I):          # meet the Earl: a faceless 1700s silhouette with a name plaque
    room(g, I.t)
    candle(g, 820, 1000, .9, I.t)
    earl(g, CX - 40, 1150, lerp(560, 600, ease(prog(u, 0, 3))), I.t)
    label(g, CX - 40, 1140, 'EARL OF SANDWICH', I.at('earl', .5), 440, GOLD, INK, 34)
    label(g, 200, 640, '1700s', I.at('seventeen', .5), 200, SEPIA, '#FFFFFF', 38)
    label(g, 200, 740, 'JOHN MONTAGU', I.at('john', .5), 300, CREAM, INK, 30)


def s2(g, u, I):          # the story goes: stuck at the card table
    room(g, I.t, wall='#E4DDF0')
    earl(g, CX - 30, 1020, 500, I.t, arm=.3)
    card_table(g, CX, 1040, 1.0, I.t, deal=ease(prog(I.t, I.word('gambling'), I.word('table') + .3)))
    candle(g, 760, 1020, .55, I.t)
    label(g, 230, 640, 'THE STORY GOES...', I.at('story', .5), 380, CREAM, INK, 32)


def s3(g, u, I):          # beef tucked between two slices of toast
    room(g, I.t, wall='#E4DDF0')
    with g.at(CX, 1100):
        g.ellipse(0, 0, 300, 50); g.fill('#D9DEE4'); g.ellipse(0, -6, 240, 34); g.fill('#EEF1F4')
    b = ease(prog(I.t, I.word('called') - .1, I.word('toast') + .4))
    sandwich(g, CX, 1090, 1.0, I.t, build=b, stack=(('toastb', 46), ('beef', 34), ('beef', 32), ('toast', 46)))
    label(g, 220, 700, 'BEEF', I.at('beef', .5), 180, BEEF_D, '#FFFFFF', 38)
    label(g, 760, 700, 'TOAST', I.at('toast', .5), 200, TOAST_D, '#FFFFFF', 38)


def s4(g, u, I):          # others ordered "the same as Sandwich"
    room(g, I.t, wall='#DCE8D6')
    for k, (x, h, d) in enumerate(((200, 420, .0), (CX, 470, .25), (780, 420, .5))):
        earl(g, x, 1150, h, I.t, arm=.5 if k == 1 else .0)
    p = I.at('others', .5)
    with g.at(CX, 610, S(out_back(I.at('same', .5)))):
        g.rrect(-240, -56, 480, 112, 56); g.fill('#FFFFFF')
        g.poly([(-20, 50), (20, 50), (0, 90)]); g.fill('#FFFFFF')
        g.text(0, 16, 'Same as *Sandwich*!', 40, INK, accent=RED)
    for k, x in enumerate((190, 790)):
        with g.at(x, 720, S(out_back(clamp(p * 1.4 - k * .3)))):
            g.rrect(-100, -40, 200, 80, 40); g.fill(CREAM)
            g.text(0, 13, 'Me too!', 34, INK)


def s5(g, u, I):          # one French travel book
    room(g, I.t, wall='#F1E3CC', glow=.7)
    book(g, CX - 40, 880, 1.05 * S(out_back(prog(u, 0, .5))), -.08)
    with g.at(790, 690, S(out_back(I.at('one', .5)))):
        g.circle(0, 0, 90); g.fill('#FFFFFF')
        g.circle(0, 0, 78); g.fill(RED)
        g.text(0, 40, '1', 110, '#FFFFFF')
    label(g, 760, 830, 'SOURCE', I.at('one', .5), 210, CREAM, INK, 34)
    label(g, CX - 40, 1150, 'FRENCH TRAVEL BOOK', I.at('french', .5), 460, INK, '#FFFFFF', 34)


def s6(g, u, I):          # the word was already in a diary by 1762
    room(g, I.t, wall='#F1E3CC', glow=.7)
    w = ease(prog(I.t, I.word('word') - .1, I.word('diary') + .4))
    diary(g, CX, 880, 1.15, I.t, write=w)
    quill(g, 850, 1120, .9)
    with g.at(780, 620, S(out_back(I.at('seventeen', .5)))):
        g.pill(0, 0, 220, 84, RED, '1762', '#FFFFFF', 50)
    label(g, 230, 620, 'A DIARY', I.at('diary', .5), 230, CREAM, INK, 36)


def s7(g, u, I):          # maybe he ate at his desk, working
    room(g, I.t, wall='#DCE4F0')
    earl(g, CX - 20, 1060, 520, I.t, arm=.2, seated=True)
    desk(g, CX, 1000, 1.0, I.t)
    paper_stack(g, 280, 960, .9, -.05)
    sandwich(g, 690, 975, .38, I.t, stack=(('toastb', 46), ('lettuce', 26), ('beef', 34), ('toast', 46)))
    candle(g, 860, 970, .5, I.t)
    label(g, 220, 620, 'AT HIS DESK?', I.at('desk', .5), 320, CREAM, INK, 34)
    label(g, 760, 640, 'BIOGRAPHER', I.at('biographer', .5), 280, SEPIA, '#FFFFFF', 32)


def s8(g, u, I):          # he certainly didn't invent the idea: the crown falls, a NOT THE FIRST stamp
    counter_top(g, 1110)
    sandwich(g, CX, 1110, 1.0, I.t)
    f = ease(prog(I.t, I.word('didn'), I.word('didn') + .7))
    crown(g, lerp(CX + 30, CX + 330, f), lerp(870, 1060, f * f), .85, .2 + f * 1.6, a=1 - f * .4)
    stamp(g, CX, 700, 'NOT THE FIRST', I.at('invent', .4), -.12, 560)
    mascots.draw(g, 'chef', 160, 1000, 180, I.t, 'think')


def s9(g, u, I):          # a timeline slides back over two thousand years
    counter_top(g, 1110)
    p = ease(prog(I.t, I.word('over'), I.word('ago') + .4))
    g.ctx.move_to(120, 860); g.ctx.line_to(880, 860); g.stroke(INK, 10)
    for x, t in ((860, 'TODAY'), (700, '1762')):
        g.circle(x, 860, 16); g.fill(INK)
        g.text(x, 930, t, 34, INK)
    dx = lerp(860, 170, p)
    g.circle(dx, 860, 30); g.fill(RED)
    g.circle(dx, 860, 14); g.fill('#FFFFFF')
    label(g, 320, 740, '2,000+ YEARS AGO', I.at('thousand', .5), 420, RED, '#FFFFFF', 34)
    with g.at(200, 1040, S(out_back(I.at('rabbi', .5)))):          # an oil lamp for "long ago"
        g.ctx.move_to(-80, 0); g.ctx.curve_to(-70, -50, 60, -50, 90, -20); g.ctx.line_to(120, -30); g.ctx.line_to(96, 0); g.ctx.close_path()
        g.fill('#C27A3A')
        g.glow(118, -50, 40, '#FFC860', .6)
        g.ctx.move_to(116, -34); g.ctx.curve_to(106, -50, 112, -66, 120, -80); g.ctx.curve_to(128, -66, 130, -50, 116, -34); g.fill('#FFB43A')
    label(g, 600, 1040, 'HILLEL', I.at('hillel', .5), 220, CREAM, INK, 36)


def s10(g, u, I):         # lamb and bitter herbs between matzo
    counter_top(g, 1110)
    with g.at(270, 830, S(out_back(prog(u, 0, .5))), rot=-.12):
        matzo_top(g, 300)
    b = ease(prog(I.t, I.word('put') - .1, I.word('matzo') + .4))
    with g.at(650, 1100):
        n = 4
        items = ('m', 'lamb', 'herbs', 'm')
        yy = 0
        for k, it in enumerate(items):
            q = clamp(b * n - k)
            if q <= 0:
                break
            cy = yy - lerp(240, 0, ease_out(q))
            with g.at(0, cy - 13, 1, alpha=clamp(q * 3)):
                if it == 'm':
                    matzo(g, 320, burnt=k)
                elif it == 'lamb':
                    for i in range(3):
                        g.ellipse(-90 + i * 90, 0, 62, 18); g.paint(g.vgrad(-18, 18, [(0, '#A8644A'), (1, '#7A4230')]))
                else:
                    for i in range(5):
                        herb(g, -120 + i * 60, -10, .9, math.pi / 2 + (i % 2) * .4 - .2)
            yy -= 30
    label(g, 650, 760, 'LAMB', I.at('lamb', .5), 170, '#7A4230', '#FFFFFF', 34)
    label(g, 650, 660, 'BITTER HERBS', I.at('bitter', .5), 330, '#3E8A3A', '#FFFFFF', 34)
    label(g, 270, 1060, 'MATZO', I.at('matzo', .5), 190, SEPIA, '#FFFFFF', 34)


def s11(g, u, I):         # the earl gave it a name, not a start
    counter_top(g, 1110)
    sandwich(g, 420, 1110, .95, I.t)
    with g.at(0, 0, 1):
        q = I.at('name', .5)
        if q > 0:
            with g.at(420, 820, S(out_back(q))):
                name_tag(g, 0, 0, 1, 'SANDWICH')
    for k, (word, txt, col, y) in enumerate((('name', 'NAME: YES', '#3FA34D', 760), ('start', 'START: NO', RED, 900))):
        label(g, 760, y, txt, I.at(word, .5), 300, col, '#FFFFFF', 36)


def s12(g, u, I):         # question: your forever sandwich?
    counter_top(g, 1110)
    mascots.draw(g, 'chef', 200, 980, 260, I.t, 'think')
    spots = ((560, 640), (790, 800), (560, 980))
    for k, (x, y) in enumerate(spots):
        with g.at(x, y + 10 * math.sin(I.t * 2 + k), S(out_back(prog(u, .3 + k * .35, .8 + k * .35)))):
            g.circle(0, 0, 112); g.fill('#FFFFFF')
            if k == 0:
                sandwich(g, 0, 50, .42, I.t)
            elif k == 1:
                with g.at(0, 10, .62):
                    sub_roll(g, 260)
            else:
                with g.at(0, 6, .62):
                    jam_triangle(g, 110)
    with g.at(830, 1050, S(out_back(prog(u, 1.4, 1.9)))):
        g.qmark(0, 0, 110, RED)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12])}
