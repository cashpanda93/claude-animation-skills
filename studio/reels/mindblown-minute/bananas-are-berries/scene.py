"""Mindblown Minute #4: Bananas are berries, strawberries aren't. Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, out_back, prog, lerp, clamp, shade

CX = 490
Y = '#FFD700'
BLUE = '#5CE1FF'
GREEN = '#5CFF9D'
RED = '#FF4D6D'
LEAF = '#3CC47A'


def sat(g, x=0, y=0, s=1.0, **kw):
    """g.at with the scale kept off zero (a zero scale makes cairo's matrix singular)."""
    return g.at(x, y, s if abs(s) > .002 else .002, **kw)


# ------------------------------------------------------------------ fruit and plant drawings
def face(g, x, y, s, mood='smile', ink='#3A2A00'):
    for side in (-1, 1):
        g.circle(x + side * 18 * s, y, 7 * s); g.fill(ink)
        g.circle(x + side * 18 * s + 2 * s, y - 2 * s, 2.4 * s); g.fill('#FFFFFF')
    g.ctx.new_sub_path()
    if mood == 'sad':
        g.ctx.arc(x, y + 30 * s, 12 * s, 1.15 * math.pi, 1.85 * math.pi)
    elif mood == 'wow':
        g.ellipse(x, y + 22 * s, 7 * s, 9 * s); g.fill(ink); return
    else:
        g.ctx.arc(x, y + 10 * s, 12 * s, .15 * math.pi, .85 * math.pi)
    g.stroke(ink, 4 * s)


def banana(g, x, y, s, rot=0.0, peel=0.0, mood='smile'):
    if s < .01:
        return
    with sat(g, x, y, s, rot=rot):
        cx = g.ctx
        if peel > 0:
            cx.move_to(-130, -40); cx.curve_to(-80, 60, 80, 60, 140, -50)
            cx.curve_to(90, 10, -80, 10, -130, -40); cx.close_path()
            g.fill('#FFF3C4')
        cx.move_to(-160, -50)
        cx.curve_to(-120, 125, 120, 125, 170, -60)
        cx.curve_to(110, 15, -100, 15, -160, -50)
        cx.close_path()
        if peel > 0:
            cx.save(); cx.rectangle(-200 + 360 * peel, -120, 400, 260); cx.clip()
        g.paint(g.lgrad(0, -10, 0, 80, [(0, '#FFE866'), (.6, '#FFD21F'), (1, '#E0A800')]), keep=True)
        g.stroke('#B88600', 6)
        cx.move_to(-120, 10); cx.curve_to(-60, 70, 60, 70, 130, 0); g.stroke('#E6B800', 4)
        if peel > 0:
            cx.restore()
            for k in range(3):
                bx = -200 + 360 * peel
                with sat(g, bx, 20 + (k - 1) * 30, 1, rot=(k - 1) * .5 + .3):
                    cx.move_to(0, 0); cx.curve_to(40, -20, 80, 0, 110, 40); cx.curve_to(70, 20, 30, 20, 0, 18); cx.close_path()
                    g.fill('#FFD21F'); cx.move_to(0, 0); cx.curve_to(40, -20, 80, 0, 110, 40); g.stroke('#B88600', 4)
        g.ellipse(-160, -50, 12, 10); g.fill('#5A3A10')
        g.rrect(165, -82, 16, 30, 6); g.fill('#6B8E23')
        if mood:
            face(g, 0, 30, 1.2, mood)


def strawberry(g, x, y, s, mood='smile', dots=1.0, t=0.0):
    if s < .01:
        return
    with sat(g, x, y, s):
        cx = g.ctx
        cx.move_to(0, -95)
        cx.curve_to(70, -115, 130, -70, 118, 0)
        cx.curve_to(105, 70, 45, 120, 0, 140)
        cx.curve_to(-45, 120, -105, 70, -118, 0)
        cx.curve_to(-130, -70, -70, -115, 0, -95)
        cx.close_path()
        g.paint(g.rgrad(-30, -40, 190, [(0, '#FF8A8A'), (.5, '#F0263F'), (1, '#A8102A')]), keep=True)
        g.stroke('#8A0A20', 6)
        if dots > 0:
            for r in range(6):
                for c in range(-3, 4):
                    dx, dy = c * 32 + (r % 2) * 16, -55 + r * 32
                    if (dx / 120) ** 2 + ((dy + 10) / 130) ** 2 < .75:
                        g.ellipse(dx, dy, 4.5, 7); g.fill('#FFE066', dots)
        for k in range(6):
            ang = -math.pi / 2 + (k - 2.5) * .55
            with sat(g, 0, -98, 1, rot=ang + math.pi / 2):
                cx.move_to(0, 0); cx.curve_to(18, -10, 30, -40, 0, -70); cx.curve_to(-30, -40, -18, -10, 0, 0); g.fill(LEAF)
        g.rrect(-5, -150, 10, 50, 5); g.fill('#2E8B57')
        g.ellipse(-50, -40, 18, 26); g.fill('#FFFFFF', .3)
        if mood:
            face(g, 0, 10, 1.2, mood, '#3A0008')


def flower(g, x, y, s, t, centre='#FFE066', petals='#FFFFFF', ovary=0.0, many=0.0):
    if s < .01:
        return
    with sat(g, x, y, s):
        g.ctx.move_to(0, 40); g.ctx.curve_to(10, 150, -10, 250, 0, 330); g.stroke('#2E8B57', 16)
        with sat(g, 30, 200, 1, rot=-.6):
            g.ellipse(40, 0, 50, 20); g.fill(LEAF)
        for k in range(5):
            ang = k * math.tau / 5 + .1 * math.sin(t)
            with sat(g, math.cos(ang) * 70, math.sin(ang) * 70, 1, rot=ang + math.pi / 2):
                g.ellipse(0, 0, 50, 72); g.fill(petals)
                g.ellipse(0, 0, 50, 72); g.stroke('#E0E6F5', 3)
        g.blob(0, 0, 46, centre)
        if ovary > 0:
            g.glow(0, 0, 110, GREEN, .6 * ovary)
            g.blob(0, 0, 30 * ovary, '#6BE38A', outline='#2E8B57', ow=4)
        if many > 0:
            for k in range(14):
                ang = k * 2.4
                rr = 8 + 3.2 * math.sqrt(k) * 9 * .35
                g.blob(math.cos(ang) * rr, math.sin(ang) * rr, 9 * many, '#6BE38A', outline='#2E8B57', ow=2)


def grapes(g, x, y, s):
    if s < .01:
        return
    with sat(g, x, y, s):
        for r, n in enumerate((4, 3, 2, 1)):
            for c in range(n):
                g.blob((c - (n - 1) / 2) * 44, r * 40, 26, '#8E5CE0', outline='#5A2EA0', ow=3)
        g.rrect(-4, -50, 8, 40, 4); g.fill('#6B8E23')
        g.ellipse(26, -36, 28, 14); g.fill(LEAF)


def tomato(g, x, y, s):
    if s < .01:
        return
    with sat(g, x, y, s):
        g.ellipse(0, 0, 80, 68); g.paint(g.rgrad(-25, -25, 110, [(0, '#FF8A6A'), (.6, '#E8341C'), (1, '#A01E0A')]))
        for k in range(5):
            ang = -math.pi / 2 + k * math.tau / 5
            g.poly([(0, -60), (math.cos(ang) * 40, -60 + math.sin(ang) * 18 - 4), (math.cos(ang + .3) * 14, -60)]); g.fill(LEAF)
        g.ellipse(-30, -25, 14, 10); g.fill('#FFFFFF', .4)


def watermelon(g, x, y, s):
    if s < .01:
        return
    with sat(g, x, y, s):
        g.ctx.move_to(-110, 0); g.ctx.arc_negative(0, 0, 110, math.pi, 0); g.ctx.close_path()
        g.ctx.new_path()
        g.ctx.move_to(-110, -20); g.ctx.arc(0, -20, 110, 0, math.pi); g.ctx.close_path(); g.fill('#2E8B57')
        g.ctx.move_to(-96, -20); g.ctx.arc(0, -20, 96, 0, math.pi); g.ctx.close_path(); g.fill('#F5FFF0')
        g.ctx.move_to(-86, -20); g.ctx.arc(0, -20, 86, 0, math.pi); g.ctx.close_path(); g.fill('#FF4D6D')
        for k in range(6):
            g.ellipse(-55 + k * 22, 10 + (k % 2) * 18, 4, 7); g.fill('#1B1B1B')


def bumpy(g, x, y, s, col, dark):
    if s < .01:
        return
    with sat(g, x, y, s):
        for r in range(5):
            n = (3, 4, 4, 3, 2)[r]
            for c in range(n):
                g.blob((c - (n - 1) / 2) * 34, -50 + r * 30, 20, col, outline=dark, ow=3)
        for k in range(4):
            with sat(g, 0, -72, 1, rot=(k - 1.5) * .6):
                g.ellipse(0, -16, 10, 22); g.fill(LEAF)


def magnifier(g, x, y, r, a=1.0):
    g.circle(x, y, r); g.fill('#BFEFFF', .18 * a)
    g.circle(x, y, r); g.stroke('#E0E6F5', 14, a)
    ang = .8
    g.ctx.move_to(x + math.cos(ang) * r, y + math.sin(ang) * r)
    g.ctx.line_to(x + math.cos(ang) * (r + 120), y + math.sin(ang) * (r + 120))
    g.stroke('#B07040', 26, a)


def badge(g, x, y, ok, s=1.0):
    if s < .01:
        return
    with sat(g, x, y, s):
        g.circle(0, 0, 44); g.fill(GREEN if ok else RED)
        g.circle(0, 0, 44); g.stroke('#FFFFFF', 6)
        (g.check if ok else g.cross)(0, 0, 1.0, '#FFFFFF')


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: banana with a BERRY badge, strawberry with a cross, Spark
    banana(g, 400, 760, 1.35, rot=-.18, mood='smile')
    with sat(g, 330, 610, 1):
        g.pill(0, 0, 250, 76, GREEN, 'BERRY', '#06163F', 44, glow=GREEN)
    strawberry(g, 690, 1010, .95, mood='sad')
    badge(g, 810, 880, False, .9)
    mascots.draw(g, 'spark', 230, 1050, 190, I.t, 'wow')


def s1(g, u, I):          # blame the botanists: magnifier over a flower, clipboard
    flower(g, 380, 800, .9, I.t)
    magnifier(g, 400 + 30 * math.sin(I.t), 790, 140)
    with sat(g, 760, 860, out_back(prog(u, .1, .5))):
        g.rrect(-110, -150, 220, 300, 20); g.fill('#C99A6B')
        g.rrect(-90, -120, 180, 250, 10); g.fill('#FFFFFF')
        g.rrect(-40, -165, 80, 40, 10); g.fill('#8A93A6')
        for k in range(4):
            g.ctx.move_to(-60, -70 + k * 50); g.ctx.line_to(60, -70 + k * 50); g.stroke('#C9D4F2', 6)
            g.check(-70, -76 + k * 50, .45, GREEN)


def s2(g, u, I):          # a true berry starts as one flower
    p = out_back(prog(u, 0, .7))
    flower(g, CX, 760, 1.15 * p, I.t)
    with sat(g, CX, 1120, out_back(I.at('one', .4))):
        g.pill(0, 0, 260, 80, Y, '1 FLOWER', '#0A1A40', 44)


def s3(g, u, I):          # with just one ovary inside
    flower(g, CX, 760, 1.2, I.t, ovary=I.at('ovary', .6))
    q = I.at('ovary', .4)
    if q > 0:
        g.ctx.move_to(CX + 30, 760); g.ctx.line_to(760, 620); g.stroke(GREEN, 6, q)
        with sat(g, 760, 600, out_back(q)):
            g.pill(0, 0, 250, 76, GREEN, '1 OVARY', '#06163F', 42)


def s4(g, u, I):          # the ovary swells into fleshy fruit with seeds
    p = ease(prog(u, 0, 2.0))
    r = lerp(40, 200, p)
    g.glow(CX, 850, r * 1.6, '#8E5CE0', .3)
    g.circle(CX, 850, r); g.paint(g.rgrad(CX - r * .3, 850 - r * .4, r * 1.5, [(0, '#D6BCFF'), (.6, '#8E5CE0'), (1, '#4A1E90')]))
    g.circle(CX, 850, r * .82); g.fill('#C8F0B0', .55 * p)
    g.circle(CX, 850, r * .5); g.fill('#E8FFD8', .6 * p)
    sd = I.at('seeds', .5)
    for k in range(4):
        ang = k * math.tau / 4 + .4
        with sat(g, CX + math.cos(ang) * r * .3, 850 + math.sin(ang) * r * .3, sd, rot=ang):
            g.ellipse(0, 0, 18, 10); g.fill('#8A5A20')
    if sd > 0:
        with sat(g, CX, 1130, out_back(sd)):
            g.pill(0, 0, 260, 76, Y, 'SEEDS', '#0A1A40', 42)


def s5(g, u, I):          # a banana ticks every box
    banana(g, 360, 700, 1.05, rot=-.1, mood='smile')
    items = ('1 flower', '1 ovary', 'fleshy + seeds')
    for k, lab in enumerate(items):
        y = 880 + k * 90
        g.rrect(150, y - 34, 60, 60, 14); g.fill('#FFFFFF')
        g.text(240, y + 12, lab, 50, '#FFFFFF', align='l')
        p = clamp((u - .3 - k * .35) * 4)
        if p > 0:
            g.check(180, y - 4, 1.0 * out_back(p), '#1FAF5A')
    bx = I.at('box', .4)
    if bx > 0:
        with sat(g, 740, 1000, out_back(bx)):
            g.pill(0, 0, 250, 90, GREEN, 'BERRY', '#06163F', 50, glow=GREEN)


def s6(g, u, I):          # even the peel counts: a slice shows skin around the flesh
    banana(g, 330, 820, 1.05, rot=-.25, mood=None)
    p = out_back(prog(u, .2, .7))
    with sat(g, 720, 860, p):
        g.circle(0, 0, 150); g.fill('#FFD21F')
        g.circle(0, 0, 150); g.stroke('#B88600', 8)
        g.circle(0, 0, 122); g.fill('#FFF3C4')
        for k in range(3):
            ang = k * math.tau / 3 - math.pi / 2
            g.circle(math.cos(ang) * 24, math.sin(ang) * 24, 7); g.fill('#8A5A20')
        g.circle(0, 0, 50); g.stroke('#E8D9A0', 4)
    q = I.at('skin', .4)
    if q > 0:
        g.glow(720, 860, 200, Y, .35 * q)
        g.ctx.move_to(800, 740); g.ctx.line_to(760, 640); g.stroke(Y, 6, q)
        with sat(g, 720, 610, out_back(q)):
            g.pill(0, 0, 300, 76, Y, 'OUTER SKIN', '#0A1A40', 40)


def s7(g, u, I):          # now look at a strawberry
    p = out_back(prog(u, 0, .6))
    strawberry(g, CX, 870, 1.5 * p, mood='wow')
    magnifier(g, CX + 210, 690, 90, clamp(u))
    for k in range(5):
        g.sparkle(CX - 260 + k * 130, 620 + (k % 2) * 50, 14, Y, .5 + .5 * math.sin(I.t * 4 + k))


def s8(g, u, I):          # its flower has many ovaries
    flower(g, CX, 760, 1.25, I.t, centre='#FFE066', many=I.at('many', .6))
    q = I.at('ovaries', .4)
    if q > 0:
        with sat(g, 760, 600, out_back(q)):
            g.pill(0, 0, 300, 76, GREEN, 'MANY OVARIES', '#06163F', 36)


def s9(g, u, I):          # the juicy red part grows from the base
    p = I.at('base', 1.2)
    with sat(g, 0, 0, 1, alpha=1 - p):
        flower(g, CX, 760, 1.0, I.t, many=1)
    with sat(g, 0, 0, 1, alpha=p):
        strawberry(g, CX, 840, lerp(.6, 1.35, ease(p)), mood=None)
    q = I.at('juicy', .4)
    if q > 0:
        with sat(g, 780, 620, out_back(q)):
            g.pill(0, 0, 230, 76, RED, 'THE BASE', '#FFFFFF', 40)


def s10(g, u, I):         # dots on the outside aren't just seeds: zoomed surface
    with g.clip_rect(130, 560, 720, 620, 60):
        g.ctx.rectangle(130, 560, 720, 620); g.paint(g.rgrad(400, 700, 700, [(0, '#FF6A7A'), (.7, '#E0203A'), (1, '#9A0A22')]))
        for r in range(8):
            for c in range(7):
                x, y = 170 + c * 110 + (r % 2) * 55, 600 + r * 80
                g.ellipse(x, y + 4, 22, 30); g.fill('#B8102A')
                g.ellipse(x, y, 14, 22); g.fill('#FFE066')
    g.rrect(130, 560, 720, 620, 60); g.stroke('#FFFFFF', 8, .8)
    q = I.at('seeds', .4)
    if q > 0:
        with sat(g, CX, 870, out_back(q)):
            g.pill(0, 0, 360, 90, '#FFFFFF', 'NOT JUST SEEDS', '#06163F', 42)


def s11(g, u, I):         # each dot is a tiny fruit with a seed inside
    p = out_back(prog(u, 0, .6))
    with sat(g, CX, 850, p):
        g.glow(0, 0, 300, Y, .3)
        g.ellipse(0, 0, 160, 240); g.paint(g.rgrad(-40, -60, 280, [(0, '#FFF3A0'), (.7, '#FFD21F'), (1, '#C99A00')]))
        g.ellipse(0, 0, 160, 240); g.stroke('#A07800', 8)
        sd = I.at('seed', .5)
        g.ellipse(0, 20, 70 * sd, 120 * sd); g.fill('#8A5A20')
        g.ellipse(-20, -10, 18 * sd, 36 * sd); g.fill('#FFFFFF', .3)
    q = I.at('fruit', .4)
    if q > 0:
        with sat(g, 760, 640, out_back(q)):
            g.pill(0, 0, 250, 76, Y, 'TINY FRUIT', '#0A1A40', 38)
    strawberry(g, 210, 1080, .45, mood=None)


def club(g, t, sign=1.0):
    g.rrect(300, 560, 380, 90, 24); g.fill('#8E5CE0', sign)
    g.text(490, 622, 'BERRY CLUB', 54, Y, a=sign)
    for x in (180, 800):
        g.rrect(x - 12, 900, 24, 220, 10); g.fill('#E0C060')
        g.circle(x, 900, 26); g.fill(Y)
    g.ctx.move_to(190, 930); g.ctx.curve_to(400, 1040, 580, 1040, 790, 930); g.stroke('#D0203A', 22)


def s12(g, u, I):         # the berry club gets weird
    club(g, I.t, out_back(prog(u, 0, .5)))
    for k in range(4):
        g.sparkle(330 + k * 110, 700 + (k % 2) * 30, 16, Y, .5 + .5 * math.sin(I.t * 5 + k))
    mascots.draw(g, 'spark', CX, 880, 160, I.t, 'wow')


def s13(g, u, I):         # grapes, tomatoes, watermelons are in
    club(g, I.t)
    for k, (stem, fn, x) in enumerate((('grapes', grapes, 230), ('tomatoes', tomato, 490), ('watermelons', watermelon, 750))):
        p = I.at(stem, .45)
        if p > 0:
            fn(g, x, 790, .95 * out_back(p))
            badge(g, x + 70, 700, True, .6 * out_back(p))


def s14(g, u, I):         # raspberries and blackberries are out
    club(g, I.t)
    out = I.at('out', .8)
    for k, (stem, col, dark, x) in enumerate((('rasp', '#FF5C8A', '#B0204A', 330), ('black', '#4A2A6A', '#1E0A30', 650))):
        p = I.at(stem, .45)
        if p > 0:
            dx = (-1 if k == 0 else 1) * 300 * ease(out)
            bumpy(g, x + dx, 1120 - 300 * out_back(p), 1.3, col, dark)
            badge(g, x + dx + 80, 1020 - 300 * out_back(p) + 60, False, .6 * out_back(p))


def s15(g, u, I):         # bananas in, strawberries out (echo of the hook)
    banana(g, 300, 800, .85, rot=-.15, mood='smile')
    badge(g, 300, 1000, True, out_back(I.at('bananas', .4)))
    strawberry(g, 700, 830, .8, mood='sad')
    badge(g, 700, 1050, False, out_back(I.at('straw', .4)))


def s16(g, u, I):         # question: which fruit is secretly a berry?
    shapes = ('pear', 'round', 'long')
    for k, x in enumerate((210, 490, 770)):
        p = out_back(prog(u, .1 + k * .15, .5 + k * .15))
        with sat(g, x, 760, p):
            g.card(-125, -150, 250, 300, '#0A2A6E', 36, border='#2F6BFF')
            if shapes[k] == 'pear':
                g.circle(0, 10, 60); g.circle(0, -50, 38); g.fill('#5C8DFF')
            elif shapes[k] == 'round':
                g.circle(0, -10, 72); g.fill('#5C8DFF')
            else:
                g.ellipse(0, -10, 44, 90); g.fill('#5C8DFF')
            g.text(0, 30, '?', 110, Y, outline='#03123A', ow=8)
    mascots.draw(g, 'spark', CX, 1100, 170, I.t, 'think')


SHOTS = {i: f for i, f in enumerate((s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16))}
