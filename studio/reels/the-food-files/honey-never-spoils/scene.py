"""The Food Files #3: why honey never spoils. Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, mix

CX = 490
INK = '#3A1608'
RED = '#E6392B'
HONEY, HONEY2, HONEYL = '#F5A524', '#C46A0A', '#FFD66B'
WATER, GERM, SAND = '#5CC8FF', '#7BC86C', '#E9C88A'


def hexcol(a, b, x):
    r = mix(a, b, clamp(x))
    return '#%02X%02X%02X' % tuple(int(v * 255) for v in r[:3])


# ------------------------------------------------------------------ props
def shelf(g, y=1110, x=150, w=680):
    g.shadow(x + w / 2, y + 60, w * .5, 18, .25)
    g.rrect(x, y, w, 46, 16); g.paint(g.lgrad(0, y, 0, y + 46, [(0, '#D9A066'), (1, '#A86A35')]))


def jar(g, x, y, s, t, level=1.0, lid=1.0, cloudy=0.0, face=None, label=True, glow=0.0):
    """Honey jar, base centre (x, y). lid 1 = on, 0 = off (lifted away)."""
    with g.at(x, y, s):
        if glow:
            g.glow(0, -170, 300, HONEYL, .5 * glow)
        g.shadow(0, 6, 170, 20, .3)
        cx = g.ctx
        def body():
            cx.move_to(-110, -300); cx.line_to(110, -300)
            cx.curve_to(170, -280, 170, -230, 165, -180)
            cx.line_to(165, -40); cx.curve_to(165, 0, 130, 0, 100, 0)
            cx.line_to(-100, 0); cx.curve_to(-130, 0, -165, 0, -165, -40)
            cx.line_to(-165, -180); cx.curve_to(-170, -230, -170, -280, -110, -300); cx.close_path()
        body(); g.fill('#FFFFFF', .35)
        with g.clip_rect(-170, -300 + 280 * (1 - level) + 20, 340, 300, 0):
            body()
            g.paint(g.lgrad(-165, 0, 165, 0, [(0, HONEY2), (.35, HONEY), (.6, HONEYL), (1, HONEY2)]))
            for k in range(int(30 * cloudy)):
                g.circle(math.sin(k * 2.7) * 120, -40 - (k * 37) % 220, 6 + k % 3 * 3); g.fill('#FFF3C9', .8 * cloudy)
        body(); g.stroke('#FFFFFF', 6, a=.9)
        g.ctx.move_to(-130, -240); g.ctx.curve_to(-140, -170, -140, -110, -128, -50); g.stroke('#FFFFFF', 12, a=.55)
        if label:
            g.rrect(-120, -200, 240, 110, 18); g.fill('#FFF8E8')
            g.rrect(-120, -200, 240, 110, 18); g.stroke(HONEY2, 5)
            hexagon(g, -70, -145, 30, HONEY)
            g.text(25, -130, 'HONEY', 40, INK)
        if face:
            for k in (-1, 1):
                g.circle(k * 50, -40, 13); g.fill('#FFFFFF'); g.circle(k * 50 + 2, -38, 7); g.fill(INK)
            if face == 'happy':
                cx.arc(0, -30, 18, .15 * math.pi, .85 * math.pi)
            else:
                cx.arc(0, -10, 18, 1.15 * math.pi, 1.85 * math.pi)
            g.stroke(INK, 6)
        # lid
        ly = lerp(-120, 0, lid)
        lx = lerp(260, 0, lid)
        with g.at(lx, ly, 1, rot=(1 - lid) * .5):
            g.rrect(-125, -350, 250, 60, 18); g.paint(g.lgrad(0, -350, 0, -290, [(0, '#F2C94C'), (1, '#C9932A')]))
            for k in range(7):
                g.ctx.move_to(-100 + k * 33, -345); g.ctx.line_to(-100 + k * 33, -295)
            g.stroke('#B07D1C', 4)


def hexagon(g, x, y, r, col, stroke=None, a=1.0):
    pts = [(x + math.cos(i * math.pi / 3 + math.pi / 6) * r, y + math.sin(i * math.pi / 3 + math.pi / 6) * r) for i in range(6)]
    g.poly(pts); g.fill(col, a)
    if stroke:
        g.poly(pts); g.stroke(stroke, 5, a)


def comb(g, x, y, cols, rows, r, t, fill=1.0):
    for i in range(cols):
        for j in range(rows):
            hx = x + i * r * 1.732 + (j % 2) * r * .866
            hy = y + j * r * 1.5
            full = ((i * 7 + j * 3) % 10) / 10 < fill
            hexagon(g, hx, hy, r - 3, HONEY if full else '#FBE3A8', '#C9932A')
            if full:
                g.circle(hx - r * .25, hy - r * .25, r * .18); g.fill('#FFFFFF', .5)


def bee(g, x, y, s, t, fan=False, look=1):
    with g.at(x, y + math.sin(t * 5) * 8 * s, s):
        flap = math.sin(t * (60 if fan else 35))
        for k in (-1, 1):
            with g.at(-5 + k * 20, -40, 1, rot=k * (.3 + .35 * flap)):
                g.ellipse(0, -35, 30, 50); g.fill('#E8F6FF', .75)
                g.ellipse(0, -35, 30, 50); g.stroke('#9ED5F5', 3)
        g.ellipse(0, 0, 70, 52); g.paint(g.rgrad(-20, -20, 90, [(0, '#FFE066'), (1, '#F2B705')]))
        for k in range(2):
            g.ctx.move_to(-20 + k * 34, -48); g.ctx.curve_to(-10 + k * 34, 0, -10 + k * 34, 10, -20 + k * 34, 50)
        g.stroke(INK, 14)
        g.poly([(-70, -8), (-96, 0), (-70, 8)]); g.fill(INK)
        g.circle(look * 58, -12, 34); g.fill('#3A2A20')
        g.circle(look * 66, -20, 9); g.fill('#FFFFFF'); g.circle(look * 67, -19, 5); g.fill(INK)
        g.ctx.arc(look * 62, -2, 10, .1 * math.pi, .9 * math.pi); g.stroke('#FFFFFF', 3)
        for k in (-1, 1):
            g.ctx.move_to(look * 60 + k * 10, -40); g.ctx.line_to(look * 75 + k * 18, -75); g.stroke(INK, 4)
            g.circle(look * 75 + k * 18, -78, 6); g.fill(INK)
        if fan:
            for k in range(3):
                g.ctx.arc(-5, -60, 80 + k * 22, -2.4, -.8); g.stroke('#FFFFFF', 4, a=.5 + .3 * math.sin(t * 20 + k))


def pot(g, x, y, s, t, shine=0.0):
    """Ancient clay pot, base centre (x, y)."""
    with g.at(x, y, s):
        g.shadow(0, 4, 150, 18, .35)
        cx = g.ctx
        cx.move_to(-60, -330); cx.line_to(60, -330); cx.curve_to(60, -290, 40, -280, 60, -260)
        cx.curve_to(190, -220, 170, -40, 70, 0); cx.line_to(-70, 0)
        cx.curve_to(-170, -40, -190, -220, -60, -260); cx.curve_to(-40, -280, -60, -290, -60, -330); cx.close_path()
        g.paint(g.rgrad(-50, -180, 230, [(0, '#D98C55'), (1, '#8A4A22')]))
        g.rrect(-80, -345, 160, 30, 12); g.fill('#A65A2C')
        for k in range(2):
            g.ctx.move_to(-150, -170 + k * 40); g.ctx.curve_to(-50, -150 + k * 40, 50, -150 + k * 40, 150, -170 + k * 40)
        g.stroke('#5C2E12', 6, a=.6)
        for k in range(5):
            g.poly([(-110 + k * 55, -95), (-95 + k * 55, -120), (-80 + k * 55, -95)]); g.fill('#5C2E12', .5)
        if shine:
            g.ellipse(0, -330, 50, 12); g.fill(HONEY, shine)
            g.glow(0, -340, 160, HONEYL, .6 * shine)
            g.sparkle(40, -370, 26 * shine, '#FFFFFF', shine)


def microbe(g, x, y, r, t, col=GERM, shrink=0.0, ph=0.0, a=1.0):
    rr = r * (1 - .55 * shrink)
    pts = []
    for i in range(12):
        ang = i * math.tau / 12
        w = 1 + .12 * math.sin(ang * 3 + t * 5 + ph) - shrink * .25 * abs(math.sin(ang * 2 + ph))
        pts.append((x + math.cos(ang) * rr * w, y + math.sin(ang) * rr * w))
    col2 = hexcol(col, '#9A8F7A', shrink)
    g.smooth(pts, close=True); g.fill(col2, a)
    for i in range(6):
        ang = i * math.tau / 6 + t
        g.ctx.move_to(x + math.cos(ang) * rr, y + math.sin(ang) * rr)
        g.ctx.line_to(x + math.cos(ang) * rr * 1.35, y + math.sin(ang) * rr * 1.35)
    g.stroke(col2, 4, a)
    if shrink < .5:
        for k in (-1, 1):
            g.circle(x + k * rr * .3, y - rr * .15, rr * .16); g.fill('#FFFFFF', a); g.circle(x + k * rr * .3, y - rr * .12, rr * .08); g.fill(INK, a)
    else:
        for k in (-1, 1):
            g.cross(x + k * rr * .3, y - rr * .15, rr * .009, INK)


def drip(g, x, y, ln, t, a=1.0):
    ph = .5 + .5 * math.sin(t * 2)
    h = ln * (.6 + .4 * ph)
    g.rrect(x - 12, y, 24, h, 12); g.fill(HONEY, a)
    g.droplet(x, y + h + 18, 18, HONEY, a)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: glowing jar, dipper, bee, amazed chef
    shelf(g, 1120)
    jar(g, 560, 1120, 1.15, I.t, glow=1.0)
    with g.at(720, 700, 1, rot=.5):
        g.rrect(-12, -40, 24, 260, 12); g.fill('#B57B45')
        for k in range(4):
            g.ellipse(0, -60 - k * 22, 46 - abs(k - 1.5) * 8, 12); g.fill('#C98B50')
        g.ellipse(0, -90, 40, 55); g.fill(HONEY, .85)
    bee(g, 820, 600, .8, I.t, look=-1)
    mascots.draw(g, 'chef', 230, 880, 290, I.t, 'wow')


def s1(g, u, I):          # inside a tomb: torchlight, wall symbols, the pot
    g.rrect(120, 540, 740, 600, 40); g.paint(g.lgrad(0, 540, 0, 1140, [(0, '#6B4A2C'), (1, '#3E2715')]))
    with g.clip_rect(120, 540, 740, 600, 40):
        for k in range(5):
            g.rrect(140 + k * 145, 580, 120, 120, 10); g.fill(SAND, .25)
            yy = 640
            if k % 3 == 0:
                g.circle(200 + k * 145, yy, 22); g.stroke(SAND, 6)
                g.ctx.move_to(200 + k * 145, yy + 22); g.ctx.line_to(200 + k * 145, yy + 50); g.stroke(SAND, 6)
            elif k % 3 == 1:
                g.poly([(170 + k * 145, yy + 40), (200 + k * 145, yy - 30), (230 + k * 145, yy + 40)]); g.stroke(SAND, 6)
            else:
                g.ctx.move_to(165 + k * 145, yy); g.ctx.curve_to(185 + k * 145, yy - 30, 215 + k * 145, yy + 30, 235 + k * 145, yy); g.stroke(SAND, 6)
        g.glow(220, 760, 360, '#FFB04A', .55)
        g.ctx.rectangle(120, 1060, 740, 80); g.fill('#2E1C0E')
    g.rrect(200, 760, 26, 120, 8); g.fill('#5C3A1E')
    g.flame(213, 760, .55, I.t)
    p = ease_out(prog(u, .3, 1.2))
    pot(g, 560, 1080, .9, I.t, shine=I.at('honey', .6))
    with g.at(780, 980, 1, rot=-.6, alpha=p):
        g.rrect(-10, -90, 20, 120, 8); g.fill('#B57B45')
        g.rrect(-35, -150, 70, 70, 14); g.fill('#E9C88A')


def s2(g, u, I):          # thousands of years: hourglass + calendar pages + pot glowing
    p = I.at('thousands', .6)
    pot(g, 330, 1080, .8, I.t, shine=1.0)
    with g.at(720, 900, .9, rot=math.sin(I.t * 1.2) * .05):
        g.rrect(-110, -200, 220, 24, 10); g.fill('#8A5A2C')
        g.rrect(-110, 176, 220, 24, 10); g.fill('#8A5A2C')
        g.ctx.move_to(-85, -176); g.ctx.line_to(85, -176); g.ctx.line_to(10, 0); g.ctx.line_to(85, 176); g.ctx.line_to(-85, 176); g.ctx.line_to(-10, 0); g.ctx.close_path()
        g.fill('#E8F6FF', .6)
        sand = (u * .3) % 1
        g.poly([(-70 * (1 - sand), -160 + 150 * sand), (70 * (1 - sand), -160 + 150 * sand), (0, -5)]); g.fill(SAND)
        g.poly([(-80, 176), (80, 176), (0, 176 - 140 * sand - 20)]); g.fill(SAND)
        g.ctx.move_to(0, -5); g.ctx.line_to(0, 170); g.stroke(SAND, 4)
    with g.at(CX, 620, out_back(p)):
        g.pill(0, 0, 520, 84, HONEY2, 'THOUSANDS OF YEARS', '#FFFFFF', 40)
    with g.at(330, 640, out_back(I.at('unspoiled', .5))):
        g.check(0, 0, 1.6, '#2FA84F')


def s3(g, u, I):          # three secrets badges
    for k in range(3):
        p = out_back(prog(u, .2 + k * .25, .6 + k * .25))
        with g.at(220 + k * 270, 720, p):
            hexagon(g, 0, 0, 110, [HONEY, '#5CC8FF', '#7BC86C'][k], '#FFFFFF')
            g.text(0, 40, str(k + 1), 120, '#FFFFFF')
    mascots.draw(g, 'chef', CX, 1040, 260, I.t, 'think')


def s4(g, u, I):          # mostly sugar, little water: a jar cut-away bar
    jar(g, 300, 1120, .85, I.t, label=False)
    x0, y0, w, h = 560, 600, 210, 480
    p = ease(prog(u, .3, 1.4))
    g.rrect(x0, y0, w, h, 30); g.fill('#FFFFFF')
    wh = h * .14
    g.rrect(x0, y0 + h - h * p, w, h * p, 30); g.fill(HONEY)
    g.rrect(x0, y0, w, wh * p + 1, 30); g.fill(WATER)
    g.text(x0 + w / 2, y0 + h * .6, 'SUGAR', 44, '#FFFFFF', a=p)
    with g.at(x0 + w / 2, y0 - 40, out_back(I.at('water', .5))):
        g.pill(0, 0, 260, 64, WATER, 'TINY WATER', INK, 30)


def s5(g, u, I):          # microbes land on honey and wither
    g.rrect(130, 860, 720, 300, 40)
    g.paint(g.lgrad(0, 860, 0, 1160, [(0, HONEYL), (1, HONEY2)]))
    g.ctx.move_to(130, 900)
    for k in range(10):
        g.ctx.curve_to(150 + k * 72, 880 + 10 * math.sin(I.t * 2 + k), 170 + k * 72, 920, 202 + k * 72, 900)
    g.stroke('#FFFFFF', 5, a=.5)
    for k in range(4):
        land = clamp((u - .2 - k * .3) / .9)
        yy = lerp(560, 870, ease(land))
        shrink = prog(u, 1.2 + k * .3, 2.2 + k * .3)
        microbe(g, 230 + k * 170, yy, 46, I.t, shrink=shrink, ph=k, a=1 - .5 * shrink)


def s6(g, u, I):          # acidic: pH strip and a gauge
    g.card(150, 580, 680, 500, '#FFFFFF', 46)
    p = ease(prog(u, .3, 1.5))
    for k in range(10):
        col = hexcol('#E6392B', '#3B82F6', k / 9)
        g.rrect(190 + k * 60, 640, 52, 90, 10); g.fill(col)
    mark = lerp(190 + 9 * 60, 190 + 1.2 * 60, p)
    g.poly([(mark + 26, 750), (mark + 6, 790), (mark + 46, 790)]); g.fill(INK)
    g.text(220, 830, 'ACID', 34, RED, which='head')
    g.text(760, 830, 'BASE', 34, '#3B82F6')
    jar(g, CX, 1060, .5, I.t, label=False, face='happy' if p > .5 else None)
    with g.at(CX, 1150, out_back(I.at('acidic', .5))):
        g.pill(0, 0, 300, 64, RED, 'pH 3 TO 4.5', '#FFFFFF', 32)


def s7(g, u, I):          # germs bounce off a honey shield
    jar(g, CX, 1120, .85, I.t, face='happy')
    ring = prog(u, .2, .8)
    g.circle(CX, 920, 330); g.stroke(HONEY, 14, a=ring * (.6 + .3 * math.sin(I.t * 4)))
    for k in range(3):
        ph = clamp((u - .4 - k * .35) / 1.4)
        ang = -2.6 + k * .9
        d = 520 - 380 * math.sin(ph * math.pi) * .5 if ph < .5 else lerp(330, 560, (ph - .5) * 2)
        d = lerp(560, 340, ph * 2) if ph < .5 else lerp(340, 600, (ph - .5) * 2)
        microbe(g, CX + math.cos(ang) * d, 920 + math.sin(ang) * d * .9, 40, I.t, ph=k, a=1 - clamp((ph - .7) / .3))


def s8(g, u, I):          # a bee with its secret ingredient
    comb(g, 140, 960, 7, 3, 60, I.t)
    bx = lerp(250, CX, ease(prog(u, 0, 1.0)))
    bee(g, bx, 720, 1.2, I.t)
    p = I.at('secret', .5)
    with g.at(bx + 160, 640, out_back(p)):
        g.rrect(-35, -60, 70, 110, 20); g.fill('#B8E986', .8)
        g.rrect(-35, -60, 70, 110, 20); g.stroke('#FFFFFF', 5)
        g.rrect(-22, -82, 44, 26, 8); g.fill('#8A5A2C')
        g.sparkle(40, -70, 24, '#FFFFFF', p)


def s9(g, u, I):          # hydrogen peroxide molecule with bubbles
    g.card(150, 570, 680, 520, '#FFFFFF', 46)
    p = ease_out(prog(u, .2, 1.0))
    atoms = [(-170, 40, 'H', '#E8EEF4', 52), (-70, -20, 'O', RED, 70), (70, 20, 'O', RED, 70), (170, -40, 'H', '#E8EEF4', 52)]
    with g.at(CX, 800, max(p, .001), rot=math.sin(I.t) * .08):
        for (a, b) in ((0, 1), (1, 2), (2, 3)):
            g.ctx.move_to(atoms[a][0], atoms[a][1]); g.ctx.line_to(atoms[b][0], atoms[b][1])
        g.stroke('#9AA3AD', 16)
        for (x, y, lab, col, r) in atoms:
            g.blob(x, y, r, col)
            g.text(x, y + r * .35, lab, r, INK if lab == 'H' else '#FFFFFF')
    for k in range(7):
        ph = (u * .5 + k / 7) % 1
        g.circle(200 + k * 90, 1050 - ph * 160, 10 + k % 3 * 5); g.stroke('#9ED5F5', 4, a=math.sin(ph * math.pi))
    with g.at(CX, 1150, out_back(I.at('peroxide', .5))):
        g.pill(0, 0, 220, 64, '#3B82F6', 'H2O2', '#FFFFFF', 34)


def s10(g, u, I):         # bees fan the nectar dry
    comb(g, 160, 920, 6, 3, 66, I.t, fill=ease(prog(u, .3, 2.5)))
    for k in range(3):
        bee(g, 260 + k * 230, 690 + (k % 2) * 60, .75, I.t + k * .3, fan=True, look=1 if k < 2 else -1)
    for k in range(5):
        ph = (u * .7 + k / 5) % 1
        g.droplet(220 + k * 140, 900 - ph * 200, 10, WATER, a=1 - ph)


def s11(g, u, I):         # nectar: up to 80% water gauge
    with g.at(330, 860, 1):
        for k in range(6):
            with g.at(0, 0, 1, rot=k * math.pi / 3):
                g.ellipse(0, -110, 55, 100); g.fill('#FF8FB1')
        g.blob(0, 0, 70, '#FFD24A')
        g.droplet(0, 10, 34, WATER)
    x0, y0, w, h = 620, 600, 200, 500
    p = ease(prog(u, .3, 1.6))
    g.rrect(x0, y0, w, h, 36); g.fill('#FFFFFF')
    g.rrect(x0, y0 + h * (1 - .8 * p), w, h * .8 * p, 36); g.fill(WATER)
    g.counter(x0 + w / 2, y0 + h * .62, 0, 80, p, '{:.0f}%', 70, '#FFFFFF')
    g.text(x0 + w / 2, y0 + h + 60, 'WATER', 36, '#3B82F6')


def s12(g, u, I):         # the catch: a big water drop with a warning sign
    p = out_back(prog(u, 0, .6))
    g.droplet(380, 880, 150 * p, WATER)
    with g.at(700, 840, out_back(I.at('catch', .5))):
        g.poly([(0, -130), (130, 100), (-130, 100)]); g.fill('#F2C94C')
        g.poly([(0, -130), (130, 100), (-130, 100)]); g.stroke(INK, 10)
        g.rrect(-12, -50, 24, 90, 10); g.fill(INK); g.circle(0, 70, 14); g.fill(INK)


def s13(g, u, I):         # lid off, water drips in, then the lid snaps back on
    off = ease(prog(u, .2, .8))
    on = ease(I.at('spoil', .5))
    lid = clamp(1 - off + on)
    jar(g, CX, 1120, .95, I.t, lid=lid, face='sad' if on < .5 else 'happy')
    for k in range(3):
        ph = clamp((u - .8 - k * .3) / .8)
        if 0 < ph < 1 and on < .3:
            g.droplet(CX - 60 + k * 60, lerp(560, 840, ph), 20, WATER)
    with g.at(CX, 620, out_back(on)):
        g.pill(0, 0, 340, 74, '#2FA84F', 'KEEP IT SEALED', '#FFFFFF', 34)


def s14(g, u, I):         # crystallised honey is still fine
    jar(g, 360, 1120, .85, I.t, cloudy=1.0, face='happy')
    with g.at(720, 850, out_back(prog(u, .3, .8))):
        g.circle(0, 0, 130); g.fill('#FFFFFF')
        g.check(0, 0, 2.6, '#2FA84F')
    with g.at(720, 1060, out_back(I.at('spoiled', .5))):
        g.pill(0, 0, 300, 70, '#2FA84F', 'STILL GOOD', '#FFFFFF', 36)


def s15(g, u, I):         # echo: sealed jar, chef, case closed
    shelf(g, 1120)
    jar(g, 360, 1120, .9, I.t, glow=.8, face='happy')
    mascots.draw(g, 'chef', 730, 930, 300, I.t, 'idle')
    bee(g, 640, 640, .6, I.t, look=-1)
    with g.at(CX, 1180, out_back(I.at('lid', .5))):
        g.pill(0, 0, 300, 70, RED, 'LID ON', '#FFFFFF', 38)


def s16(g, u, I):         # pantry shelves, question
    for k in range(2):
        shelf(g, 800 + k * 300, 140, 700)
    items = [(220, 800, 'tin'), (390, 800, 'jar'), (580, 800, 'box'), (260, 1100, 'jar'), (470, 1100, 'tin')]
    for i, (x, y, kind) in enumerate(items):
        p = out_back(prog(u, .1 + i * .12, .5 + i * .12))
        with g.at(x, y, p):
            if kind == 'jar':
                jar(g, 0, 0, .4, I.t, label=False)
            elif kind == 'tin':
                g.rrect(-55, -150, 110, 150, 14); g.fill('#9AA3AD'); g.rrect(-55, -110, 110, 60, 6); g.fill(RED)
            else:
                g.rrect(-65, -200, 130, 200, 10); g.fill('#F2C94C'); g.rrect(-45, -150, 90, 50, 8); g.fill('#FFFFFF')
    mascots.draw(g, 'chef', 760, 1000, 240, I.t, 'think')
    g.qmark(760, 760, 110, RED, a=prog(u, .4, .8))


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16])}
