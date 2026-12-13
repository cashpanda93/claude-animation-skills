"""Little Big Facts #14: bees dance directions (the waggle dance). Honeycomb and meadow scenes. Visual zone y 520-1180, centre x 490."""
import math
import random

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, mix

CX = 490
NAVY = '#0B2A55'
YELLOW = '#FFD93D'
MINT = '#7FE0C2'
PINK = '#FF7FA8'
HONEY = '#FFB627'
BEE_Y, BEE_L, BEE_D = '#FFCC33', '#FFE680', '#E89A10'
STRIPE = '#3A2A20'
TAU = math.pi * 2


def S(v):
    """Keep a scale above zero: cairo cannot draw through a zero-scale matrix."""
    return max(.001, v)


def label(g, x, y, text, p, w=340, col=YELLOW, size=40, tcol=NAVY):
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p))):
        g.pill(0, 0, w, 80, col, text, tcol, size)


def bubble(g, x, y, w, h, text, p, size=46, tail=(-1, 1)):
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p))):
        g.ctx.move_to(tail[0] * w * .18, h * .3); g.ctx.line_to(tail[0] * w * .42, h * .5 + 40 * tail[1]); g.ctx.line_to(tail[0] * w * .02, h * .38)
        g.ctx.close_path(); g.fill('#FFFFFF')
        g.rrect(-w / 2, -h / 2, w, h, h * .45); g.fill('#FFFFFF')
        g.text(0, size * .36, text, size, NAVY)


# ------------------------------------------------------------------ settings
def hexagon(g, x, y, r):
    g.poly([(x + r * math.cos(k * TAU / 6 + math.pi / 6), y + r * math.sin(k * TAU / 6 + math.pi / 6)) for k in range(6)])


def comb(g, t, dark=0.0, r=74, seed=14):
    """Soft golden honeycomb wall filling the frame; dark 0..1 dims it like the inside of a hive."""
    g.ctx.rectangle(-200, -200, 1480, 2320)
    g.paint(g.vgrad(0, 1900, [(0, '#F2B04A'), (1, '#E39A2E')]))
    R = random.Random(seed)
    w = r * math.sqrt(3)
    row = 0
    y = -120
    while y < 2100:
        x = -140 + (w / 2 if row % 2 else 0)
        while x < 1260:
            kind = R.random()
            hexagon(g, x, y, r - 5)
            if kind < .1:
                g.paint(g.rgrad(x - r * .2, y - r * .25, r, [(0, '#FCE3A2'), (1, '#F6C66A')]))
            elif kind < .7:
                g.paint(g.rgrad(x - r * .25, y - r * .3, r, [(0, '#FBC85A'), (1, '#EC9F2C')]))
                g.ellipse(x - r * .25, y - r * .32, r * .18, r * .07); g.fill('#FFFFFF', .25)
            else:
                g.paint(g.rgrad(x, y, r, [(0, '#E08A22'), (1, '#F0AA44')]))
            hexagon(g, x, y, r - 5); g.stroke('#D08A2A', 8)
            x += w
        y += r * 1.5
        row += 1
    g.glow(490, 880, 620, '#FFF6D8', .22)
    if dark > 0:
        g.ctx.rectangle(-200, -200, 1480, 2320); g.fill('#2A1A40', .6 * dark)


def daisy(g, x, y, s, col, t=0.0, stem=60):
    with g.at(x, y, s):
        g.ctx.move_to(0, 0); g.ctx.line_to(0, -stem); g.stroke('#3E9A45', 8)
        for k in range(6):
            a = k * TAU / 6 + .2 * math.sin(t)
            g.ellipse(math.cos(a) * 22, -stem + math.sin(a) * 22, 16, 16)
        g.fill(col)
        g.circle(0, -stem, 12); g.fill('#FFB43A')


def meadow(g, t, top='#8FD3FF', bot='#E6F7FF', ground=1100, flowers=True):
    g.ctx.rectangle(-200, -200, 1480, 2320)
    g.paint(g.vgrad(0, ground, [(0, top), (1, bot)]))
    for k in range(3):
        g.cloud((140 + k * 330 + t * 12) % 1220 - 110, 600 + (k % 2) * 60, .7, '#FFFFFF', .85)
    g.ctx.move_to(-200, ground - 30)
    for x in range(-200, 1301, 40):
        g.ctx.line_to(x, ground - 80 - 40 * math.sin(x * .005 + .4))
    g.ctx.line_to(1300, 2200); g.ctx.line_to(-200, 2200); g.ctx.close_path(); g.fill('#A8DC8A')
    g.ctx.rectangle(-200, ground, 1480, 1200)
    g.paint(g.vgrad(ground, 1600, [(0, '#8FD47A'), (1, '#5DAE52')]))
    if flowers:
        R = random.Random(4)
        for k in range(9):
            x = 40 + k * 110 + R.uniform(-20, 20)
            daisy(g, x, ground + 40 + R.uniform(0, 50), .5, (PINK, YELLOW, '#FFFFFF', '#B58CFF')[k % 4], t + k)


def hive_box(g, x, y, s, t, glow=0.0):
    """A wooden beehive (stacked boxes, roof, entrance slot); (x, y) = bottom centre."""
    with g.at(x, y, s):
        g.ellipse(0, 6, 190, 22); g.fill('#0B2A55', .2)
        g.rrect(-150, -40, 300, 40, 8); g.fill('#8A5A2E')
        for k, col in enumerate(('#F2C46A', '#EBB75A', '#F2C46A')):
            yy = -40 - (k + 1) * 105
            g.rrect(-140, yy, 280, 102, 10); g.paint(g.lgrad(-140, 0, 140, 0, [(0, mix(col, '#FFFFFF', .2)), (1, mix(col, '#000000', .1))]))
            g.rrect(-140, yy, 280, 102, 10); g.stroke('#A8742E', 6)
            g.rrect(-50, yy + 30, 100, 22, 11); g.fill('#A8742E', .6)
        g.poly([(-170, -355), (0, -430), (170, -355), (170, -350), (-170, -350)]); g.fill('#D9534F')
        g.rrect(-175, -360, 350, 26, 10); g.fill('#B8403C')
        g.rrect(-80, -62, 160, 20, 10); g.fill('#3A2410')
        if glow > 0:
            g.glow(0, -200, 220, '#FFE680', .5 * glow)


def bee_path(g, pts, p=1.0, col='#FFFFFF', w=7, a=.9):
    n = max(2, int(len(pts) * clamp(p)))
    g.ctx.move_to(*pts[0])
    for q in pts[1:n]:
        g.ctx.line_to(*q)
    g.stroke(col, w, a, dash=[2, 16])


# ------------------------------------------------------------------ the bee
def bee(g, x, y, s, t, rot=0.0, face=1, wag=0.0, flap=1.0, mood='smile', seed=0.0, a=1.0):
    """A round cartoon honey bee, side view, heading along rot (0 = right).
    face=-1 mirrors it (heading left with the face upright). wag 0..1 wiggles the body side to side."""
    rr = rot + wag * .32 * math.sin(t * TAU * 4.5)
    with g.at(x, y, 1, rot=rr, alpha=a):
        with g.at(0, 0, s, sx=s * face):
            # wings (behind the body top)
            ph = .55 + .45 * math.sin(t * 40 + seed) * flap if flap > 0 else 1
            for dx, rw in ((-40, -.75), (-8, -.4)):
                with g.at(dx, -52, 1, rot=rw):
                    with g.at(0, 0, 1, sy=S(ph)):
                        g.ellipse(0, -48, 34, 56); g.fill('#E8F7FF', .8)
                        g.ellipse(0, -48, 34, 56); g.stroke('#9CC9E8', 4, .9)
            # legs
            for lx in (-40, -10, 20):
                g.ctx.move_to(lx, 50); g.ctx.line_to(lx - 8, 76 + 4 * math.sin(t * 9 + lx)); g.stroke(STRIPE, 8)
            # stinger tip, small and soft
            g.poly([(-110, -6), (-138, 2), (-110, 10)]); g.fill(STRIPE)
            # body with stripes
            g.ellipse(-20, 0, 96, 66)
            g.paint(g.rgrad(-40, -24, 110, [(0, BEE_L), (.55, BEE_Y), (1, BEE_D)]))
            g.ctx.save()
            g.ellipse(-20, 0, 96, 66); g.ctx.clip()
            for sx_ in (-78, -40, -2):
                g.ctx.move_to(sx_ - 4, -80); g.ctx.curve_to(sx_ + 10, -30, sx_ + 10, 30, sx_ - 4, 80)
                g.ctx.line_to(sx_ + 18, 80); g.ctx.curve_to(sx_ + 32, 30, sx_ + 32, -30, sx_ + 18, -80); g.ctx.close_path()
                g.fill(STRIPE)
            g.ellipse(-30, -34, 40, 14); g.fill('#FFFFFF', .35)
            g.ctx.restore()
            g.ellipse(-20, 0, 96, 66); g.stroke(STRIPE, 6)
            # antennae
            for ax, tip in ((70, (98, -118)), (88, (132, -100))):
                g.ctx.move_to(ax, -40); g.ctx.curve_to(ax + 6, -80, tip[0] - 16, tip[1] + 10, tip[0], tip[1]); g.stroke(STRIPE, 6)
                g.circle(tip[0], tip[1], 9); g.fill(STRIPE)
            # head
            g.circle(86, -4, 48); g.paint(g.rgrad(74, -20, 56, [(0, BEE_L), (1, BEE_Y)]))
            g.circle(86, -4, 48); g.stroke(STRIPE, 6)
            blink = (t * .8 + seed) % 3.3 < .12
            if mood == 'happy' or blink:
                g.ctx.new_sub_path(); g.ctx.arc(100, -12, 12, math.pi * 1.1, math.pi * 1.9); g.stroke(STRIPE, 6)
            else:
                g.ellipse(100, -14, 12, 15); g.fill(STRIPE)
                g.circle(104, -19, 5); g.fill('#FFFFFF')
            g.ellipse(112, 12, 11, 7); g.fill(PINK, .6)
            g.ctx.new_sub_path(); g.ctx.arc(98, 6, 14, .15 * math.pi, .75 * math.pi); g.stroke(STRIPE, 5)


def motion_marks(g, x, y, rot, s, t, a=1.0):
    """Little curved 'wiggle' marks on both sides of a waggling bee."""
    ca, sa = math.cos(rot), math.sin(rot)
    nx, ny = -sa, ca
    for side in (-1, 1):
        for k in range(2):
            d = (95 + k * 30) * s
            cx, cy = x + nx * d * side, y + ny * d * side
            g.ctx.new_sub_path()
            g.ctx.arc(cx, cy, (24 + k * 10) * s, rot - .6 + (0 if side > 0 else math.pi), rot + .6 + (0 if side > 0 else math.pi))
            g.stroke('#FFFFFF', 7 * s, a * (.9 - .3 * k) * (.6 + .4 * math.sin(t * 20 + k)))


# ------------------------------------------------------------------ figure-8 dance path
def eight(cx, cy, L, W, th=-math.pi / 2, n=200):
    """Points of a waggle-dance figure 8: run along heading th, loop right, run again, loop left."""
    pts = []
    for i in range(n + 1):
        ph = 4 * i / n
        pts.append(eight_pos(cx, cy, L, W, th, ph)[:2])
    return pts


def eight_pos(cx, cy, L, W, th, ph):
    """Position and heading on the figure 8 at phase ph (0-4): 0-1 run, 1-2 right loop, 2-3 run, 3-4 left loop."""
    ph = ph % 4
    seg = int(ph)
    f = ph - seg
    if seg in (0, 2):
        lx, ly, hx, hy = 0, L / 2 - L * f, 0, -1
    else:
        side = 1 if seg == 1 else -1
        lx = side * W * math.sin(math.pi * f)
        ly = -L / 2 * math.cos(math.pi * f)
        hx = side * W * math.pi * math.cos(math.pi * f)
        hy = L / 2 * math.pi * math.sin(math.pi * f)
    # rotate local (heading -y) to world heading th
    rot = th + math.pi / 2
    c, s_ = math.cos(rot), math.sin(rot)
    wx, wy = cx + lx * c - ly * s_, cy + lx * s_ + ly * c
    hwx, hwy = hx * c - hy * s_, hx * s_ + hy * c
    return wx, wy, math.atan2(hwy, hwx), seg in (0, 2)


def dancer(g, cx, cy, L, W, ph, s, t, th=-math.pi / 2, marks=True):
    x, y, h, run = eight_pos(cx, cy, L, W, th, ph)
    face = 1
    rot = h
    if math.cos(h) < -.2:      # heading left: mirror so the face stays upright
        face, rot = -1, h - math.pi
    bee(g, x, y, s, t, rot=rot, face=face, wag=1.0 if run else 0.0, flap=.2)
    if run and marks:
        motion_marks(g, x, y, h, s, t)
    return x, y


def sun_badge(g, x, y, r, t, p=1.0):
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p))):
        g.circle(0, 0, r); g.paint(g.vgrad(-r, r, [(0, '#8FD3FF'), (1, '#D8F2FF')]))
        g.circle(0, 0, r); g.stroke('#FFFFFF', 10)
        g.sun(0, 0, r * .42, t, '#FFD24A')


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: a bee mid-waggle on a dotted figure 8, an arrow straight up to the sun
    comb(g, I.t)
    k = I.at('dance', .8, line=0) if I.line == 0 else 1
    glow = math.sin(math.pi * k)
    cx, cy, L, W = 500, 930, 300, 170
    g.glow(cx, cy, 300, '#FFF6C8', .35 + .25 * glow)
    bee_path(g, eight(cx, cy, L, W), 1, '#FFFFFF', 9, .95)
    g.arrow(cx, cy - L / 2 - 30, cx, 690, '#FFFFFF', 12, 34, 1)
    g.glow(cx, 590, 150, '#FFF3B0', .4 + .3 * glow)
    sun_badge(g, cx, 590, 92 * (1 + .04 * glow), I.t)
    ph = .45 + .02 * math.sin(I.t * 2)
    x, y, h, run = eight_pos(cx, cy, L, W, -math.pi / 2, ph)
    bee(g, x, y, .95, I.t, rot=h, wag=1, flap=.3, seed=.3)
    motion_marks(g, x, y, h, .95, I.t)
    bee(g, 820, 990, .55, I.t, face=-1, rot=.25, flap=.3, seed=1.7)
    bee(g, 820, 760, .5, I.t, face=-1, rot=-.15, flap=.3, seed=2.9)
    mascots.draw(g, 'pip', 160, 1070, 230, I.t, 'wave')


def s1(g, u, I):          # Pip says hi next to a beehive; bees buzz around it
    meadow(g, I.t)
    hive_box(g, 680, 1110, .95, I.t, glow=I.at('peek', .6))
    for k in range(3):
        a = I.t * (1.4 + .3 * k) + k * 2.1
        bx, by = 680 + math.cos(a) * (230 + 30 * k), 820 + math.sin(a) * (110 + 20 * k)
        bee(g, bx, by, .32, I.t, face=1 if -math.sin(a) > 0 else -1, seed=k)
    mascots.draw(g, 'pip', 230, 1010, 300, I.t, 'wave')
    label(g, 680, 600, 'BEEHIVE', I.at('beehive', .5), 270, YELLOW, 44)


def s2(g, u, I):          # a bee finds yummy flowers, then flies home with the news
    meadow(g, I.t, flowers=False)
    hive_box(g, 180, 1120, .62, I.t)
    for k, (fx, fy, col) in enumerate(((700, 1130, PINK), (800, 1150, '#B58CFF'), (880, 1120, YELLOW), (620, 1160, '#FFFFFF'), (760, 1090, PINK))):
        daisy(g, fx, fy, 1.15, col, I.t + k, stem=110)
    f = ease(prog(I.t, I.word('flies'), I.word('flies') + 1.6))
    x0, y0, x1, y1 = 760, 900, 210, 930
    x = lerp(x0, x1, f)
    y = lerp(y0, y1, f) - math.sin(math.pi * f) * 220
    if f > 0:
        pts = [(lerp(x0, x1, q / 40 * f), lerp(y0, y1, q / 40 * f) - math.sin(math.pi * q / 40 * f) * 220) for q in range(41)]
        bee_path(g, pts, 1, '#FFFFFF', 7, .8)
    bee(g, x, y + 8 * math.sin(I.t * 3), .62, I.t, face=-1 if f > 0 else 1, rot=0, seed=.5)
    label(g, 760, 640, 'YUMMY!', I.at('yummy', .5), 240, PINK, 44, '#FFFFFF')
    bubble(g, 290, 680, 260, 90, 'NEWS!', I.at('news', .5), 44, tail=(-1, 1))


def s3(g, u, I):          # the hive is dark, so friends follow close behind her
    d = I.at('dark', .8)
    comb(g, I.t, dark=.25 + .75 * d)
    cx, cy = 470, 900
    g.glow(cx, cy, 330, '#FFE680', .35)
    ph = (I.t * .35) % 4
    x, y = dancer(g, cx, cy, 240, 150, ph, .75, I.t)
    fp = I.at('follow', .6)
    for k, (fx, fy, ff, fr) in enumerate(((200, 820, 1, .2), (760, 820, -1, -.2), (250, 1080, 1, -.3), (720, 1090, -1, .3))):
        pk = clamp(fp * 1.6 - k * .2)
        if pk <= 0:
            continue
        tx, ty = lerp(fx - ff * 140, fx, ease_out(pk)), fy
        bee(g, tx, ty, .48, I.t, face=ff, rot=fr, flap=.2, seed=k + 3, a=pk)
    if d > 0:
        g.moon(820, 600, 56 * S(out_back(d)), '#F4F1DE')
        for k, (sx, sy) in enumerate(((700, 560), (900, 690), (640, 650))):
            g.sparkle(sx, sy, 12 * d * (.7 + .3 * math.sin(I.t * 3 + k)), '#FFFFFF')
    label(g, 260, 600, "IT'S DARK!", d, 300, '#FFFFFF', 42)
    label(g, CX, 1190, 'FOLLOW ME!', I.at('close', .5), 320, MINT, 42)


def s4(g, u, I):          # she runs straight and wiggles her body: the waggle
    comb(g, I.t)
    f = ease(prog(u, .2, 3.4))
    y = lerp(1130, 760, f)
    g.ctx.move_to(CX, 1160); g.ctx.line_to(CX, y + 70); g.stroke('#FFFFFF', 9, .9, dash=[2, 18])
    w = max(I.at('wiggles', .4), I.at('waggle', .4))
    bee(g, CX, y, 1.2, I.t, rot=-math.pi / 2, wag=.3 + .7 * w, flap=.3)
    motion_marks(g, CX, y, -math.pi / 2, 1.2, I.t, .3 + .7 * w)
    label(g, 230, 640, 'STRAIGHT', I.at('straight', .5), 260, '#FFFFFF', 42)
    label(g, 760, 640, 'WAGGLE!', I.at('waggle', .5), 270, YELLOW, 46)


def s5(g, u, I):          # loops around and waggles again, like a number eight
    comb(g, I.t, seed=5)
    cx, cy, L, W = 460, 900, 300, 190
    pts = eight(cx, cy, L, W)
    p = prog(u, 0, 3.2)
    ph = 4 * p + .2 if p < 1 else 4.2 + (u - 3.2) * .8
    bee_path(g, pts, min(1, ph / 4), '#FFFFFF', 9, .95)
    dancer(g, cx, cy, L, W, ph, .62, I.t)
    e = I.at('eight', .6)
    if e > 0:
        with g.at(800, 640, S(out_back(e))):
            g.circle(0, 0, 90); g.fill('#FFFFFF')
            g.text(0, 42, '8', 130, NAVY)
    label(g, 220, 620, 'LOOP!', I.at('loops', .5), 200, MINT, 44)


def s6(g, u, I):          # waggling straight up means: fly toward the sun
    comb(g, I.t, seed=7)
    # right panel: outdoors
    with g.at(0, 0, 1):
        g.rrect(510, 520, 420, 660, 40); g.paint(g.vgrad(520, 1180, [(0, '#8FD3FF'), (.7, '#E6F7FF'), (.7, '#8FD47A'), (1, '#5DAE52')]))
        g.ctx.save(); g.rrect(510, 520, 420, 660, 40); g.ctx.clip()
        sp = I.at('sun', .6)
        g.sun(720, 640, 60 * (.7 + .3 * S(out_back(max(sp, .001)))), I.t, '#FFD24A')
        for k, col in enumerate((PINK, YELLOW, '#B58CFF')):
            daisy(g, 670 + k * 50, 1000, .5, col, I.t + k)
        hive_box(g, 720, 1170, .3, I.t)
        fl = ease(prog(I.t, I.word('fly'), I.word('fly') + 1.6))
        by = lerp(1060, 880, fl)
        g.ctx.move_to(720, 1070); g.ctx.line_to(720, by + 40); g.stroke('#FFFFFF', 7, .9 * min(1, fl * 4), dash=[2, 14])
        bee(g, 720, by, .38, I.t, rot=-math.pi / 2, seed=2)
        g.ctx.restore()
        g.rrect(510, 520, 420, 660, 40); g.stroke('#FFFFFF', 12)
    # left: the dancer on the comb, waggling straight up
    up = I.at('up', .6)
    g.rrect(50, 520, 420, 660, 40); g.fill('#FFFFFF', .18)
    y = 1000 - 40 * math.sin(I.t * 2)
    bee(g, 260, y, .8, I.t, rot=-math.pi / 2, wag=1, flap=.2)
    motion_marks(g, 260, y, -math.pi / 2, .8, I.t)
    g.arrow(260, 860, 260, 650, '#FFFFFF', 14, 40, up)
    label(g, 260, 600, 'UP', up, 140, YELLOW, 46)
    label(g, 720, 760, 'SUN!', I.at('sun', .5), 180, YELLOW, 46)


def s7(g, u, I):          # a longer waggle means the flowers are farther away
    meadow(g, I.t, flowers=False)
    hive_box(g, 110, 1130, .4, I.t)
    daisy(g, 330, 1120, 1.5, PINK, I.t, stem=90)
    fp = I.at('farther', .6)
    g.glow(830, 985, 160, '#FFF3B0', .6 * fp)
    daisy(g, 830, 1120, 1.5, '#B58CFF', I.t + 1, stem=90)
    lp = I.at('longer', .8)
    for k, (cx, w, ln, col, show) in enumerate(((290, 300, 90, PINK, 1.0), (690, 380, 260, '#B58CFF', lp))):
        if show <= 0:
            continue
        with g.at(cx, 680, S(out_back(show))):
            g.rrect(-w / 2, -80, w, 160, 34); g.fill('#F7B53C')
            g.ctx.save(); g.rrect(-w / 2, -80, w, 160, 34); g.ctx.clip()
            for i in range(-3, 4):
                hexagon(g, i * 54, -40 + (i % 2) * 46, 28); g.stroke('#C97A12', 5, .6)
            g.ctx.restore()
            g.rrect(-w / 2, -80, w, 160, 34); g.stroke('#FFFFFF', 8)
            g.arrow(-ln / 2, 10, ln / 2, 10, NAVY, 14, 34, 1)
            g.text(0, 66, 'SHORT' if k == 0 else 'LONG', 30, NAVY)
    g.ctx.move_to(290, 770); g.ctx.line_to(330, 950); g.stroke('#FFFFFF', 6, .9, dash=[2, 14])
    if lp > 0:
        g.ctx.move_to(690, 770); g.ctx.line_to(830, 940); g.stroke('#FFFFFF', 6, .9 * lp, dash=[2, 14])
    fl = ease(prog(I.t, I.word('longer'), I.word('longer') + 2.4))
    bx = lerp(150, 800, fl)
    bee(g, bx, 880 - math.sin(math.pi * fl) * 60, .45, I.t, seed=1)
    label(g, 330, 1190, 'NEAR', 1 if u > .2 else u * 5, 170, '#FFFFFF', 40)
    label(g, 800, 1190, 'FAR!', fp, 170, YELLOW, 44)


def s8(g, u, I):          # she smells like the flowers, and shares a taste of nectar
    comb(g, I.t, seed=9)
    x, y = 330, 920
    sm = I.at('smells', .6)
    for k in range(5):
        ph = (I.t * .5 + k / 5) % 1
        sx = x - 40 + k * 30 + 40 * math.sin(I.t * 2 + k)
        sy = y - 100 - ph * 300
        g.ctx.move_to(sx, sy + 60); g.ctx.curve_to(sx - 30, sy + 40, sx + 30, sy + 20, sx, sy); g.stroke('#FFFFFF', 7, sm * (1 - ph) * .9)
        if k % 2 == 0:
            g.ellipse(sx, sy - 10, 12, 8); g.fill(PINK, sm * (1 - ph))
    bee(g, x, y, 1.15, I.t, flap=.3, mood='happy', seed=.2)
    bee(g, 770, 950, .9, I.t, face=-1, flap=.3, seed=1.1)
    ta = I.at('taste', .6)
    if ta > 0:
        g.glow(590, 950, 80, '#FFE680', .6 * ta)
        g.droplet(590, 950, 34 * S(out_back(ta)), '#FFB627')
        for k in range(3):
            a = I.t * 2 + k * TAU / 3
            g.sparkle(590 + math.cos(a) * 70, 940 + math.sin(a) * 70, 12 * ta, '#FFFFFF')
    label(g, 300, 620, 'FLOWER SMELL', sm, 330, PINK, 40, '#FFFFFF')
    label(g, 740, 700, 'NECTAR!', I.at('nectar', .5), 250, YELLOW, 44)


def s9(g, u, I):          # her friends zoom off to find the flowers too
    meadow(g, I.t, flowers=False)
    hive_box(g, 160, 1130, .55, I.t)
    for k, (fx, fy, col) in enumerate(((720, 1140, PINK), (820, 1160, '#B58CFF'), (900, 1130, YELLOW), (650, 1170, '#FFFFFF'), (780, 1100, PINK))):
        daisy(g, fx, fy, 1.05, col, I.t + k, stem=100)
    z = I.word('zoom')
    t0 = z if z is not None else I.t
    for k in range(5):
        f = ease(prog(I.t, t0 + k * .3, t0 + k * .3 + 1.6))
        x0, y0 = 170, 1000
        x1, y1 = 660 + k * 50, 920 + (k % 3) * 40
        hop = 160 + 50 * k
        x = lerp(x0, x1, f)
        y = lerp(y0, y1, f) - math.sin(math.pi * f) * hop
        if f <= 0:
            continue
        pts = [(lerp(x0, x1, q / 30 * f), lerp(y0, y1, q / 30 * f) - math.sin(math.pi * q / 30 * f) * hop) for q in range(31)]
        bee_path(g, pts, 1, '#FFFFFF', 5, .6)
        bee(g, x, y, .34, I.t, seed=k * 1.3, mood='happy' if f >= 1 else 'smile')
    label(g, CX, 620, 'OFF THEY GO!', I.at('off', .5), 360, MINT, 44)


def s10(g, u, I):         # question: if you could dance a secret map, where would it lead?
    meadow(g, I.t)
    mascots.draw(g, 'pip', 220, 1030, 290, I.t, 'think')
    for k, (cx, cy, r) in enumerate(((390, 870, 16), (430, 820, 22))):
        g.circle(cx, cy, r); g.fill('#FFFFFF')
    m = I.at('secret', .6)
    if m > 0:
        with g.at(660, 740, S(out_back(m))):
            for dx, dy, r in ((-150, 20, 90), (-60, -70, 100), (70, -70, 100), (160, 10, 90), (60, 80, 100), (-70, 80, 100)):
                g.circle(dx, dy, r)
            g.fill('#FFFFFF')
            g.rrect(-170, -110, 340, 220, 20); g.fill('#FFF1C8')
            g.rrect(-170, -110, 340, 220, 20); g.stroke('#C99A58', 6)
            pts = eight(-60, 0, 120, 70, th=-math.pi / 2, n=120)
            bee_path(g, pts, 1, '#C96E0C', 5, .9)
            g.ctx.move_to(-60, -60)
            g.ctx.curve_to(0, -100, 60, 40, 110, -40); g.stroke('#C96E0C', 6, .9, dash=[2, 12])
            g.star(115, -48, 30, '#FFB627')
            x, y, h, run = eight_pos(-60, 0, 120, 70, -math.pi / 2, (I.t * .5) % 4)
            bee(g, x, y, .18, I.t, rot=h if math.cos(h) >= -.2 else h - math.pi, face=1 if math.cos(h) >= -.2 else -1, flap=.2)
    g.qmark(150, 650, 130 * S(out_back(I.at('where', .5))), '#FFFFFF')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10])}
