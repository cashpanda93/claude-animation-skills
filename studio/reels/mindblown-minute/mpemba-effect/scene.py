"""Mindblown Minute #16: Can hot water freeze faster than cold? Visual zone y 580-1160 (panel x 90-890), centre x 490."""
import math
import random

import mascots
from core.gfx import ease, out_back, prog, lerp, clamp, shade, mix, rgb

CX = 490
Y = '#FFD700'
BLUE = '#5CE1FF'
GREEN = '#5CFF9D'
RED = '#FF4D6D'
HOT = '#FF6B3D'
COLD = '#4FB8FF'
NAVY = '#0A1A40'
INK = '#14183A'
ICE = '#E8F7FF'
WATER = '#7FD0FF'
CREAM = '#FFF1D0'
CHALK = '#F4F7EE'
BOARD = '#1F5A45'
MARBLE, MARBLE_D = '#F2EEE6', '#C9C1B0'
TAU = math.pi * 2


def sat(g, x=0, y=0, s=1.0, **kw):
    """g.at with the scale kept off zero (a zero scale makes cairo's matrix singular)."""
    return g.at(x, y, s if abs(s) > .002 else .002, **kw)


def label(g, x, y, text, p, w=320, col=Y, tcol=NAVY, size=36):
    if p <= 0:
        return
    with sat(g, x, y, out_back(p)):
        g.pill(0, 0, w, 72, col, text, tcol, size)


def card(g, col='#0F2560'):
    g.card(90, 580, 800, 580, col, 36, border='#4A6AD0')


def clip_in(g, x=92, y=582, w=796, h=576, r=34):
    g.ctx.save(); g.rrect(x, y, w, h, r); g.ctx.clip()


def stamp(g, x, y, text, p, col=RED, w=300, rot=-.18, size=60):
    if p <= 0:
        return
    sc = lerp(1.8, 1.0, ease(p))
    with sat(g, x, y, sc, rot=rot, alpha=clamp(p * 2)):
        g.rrect(-w / 2, -50, w, 100, 18); g.fill('#FFFFFF', .94)
        g.rrect(-w / 2, -50, w, 100, 18); g.stroke(col, 10)
        g.text(0, size * .36, text, size, col)


# ------------------------------------------------------------------ props
def steam(g, x, y, t, s=1.0, a=1.0, n=3, col='#FFFFFF'):
    """Wavy steam wisps rising from (x, y)."""
    if a <= 0:
        return
    for k in range(n):
        ph = (t * .5 + k / n) % 1
        xx = x + (k - (n - 1) / 2) * 40 * s
        h = 150 * s
        g.ctx.move_to(xx, y - ph * 30 * s)
        for j in range(1, 9):
            q = j / 8
            g.ctx.line_to(xx + 14 * s * math.sin(q * 6 + t * 3 + k), y - ph * 30 * s - q * h)
        g.stroke(col, 9 * s, a * .7 * math.sin(math.pi * (.25 + .75 * (1 - ph))))


def frost(g, x0, y0, x1, y1, a, seed=3):
    """Ice crystals and sparkle flecks inside a box."""
    if a <= 0:
        return
    R = random.Random(seed)
    for k in range(9):
        cx, cy = R.uniform(x0 + 15, x1 - 15), R.uniform(y0 + 15, y1 - 15)
        r = R.uniform(10, 20)
        for j in range(3):
            ang = j * math.pi / 3 + R.uniform(0, 1)
            g.ctx.move_to(cx - math.cos(ang) * r, cy - math.sin(ang) * r)
            g.ctx.line_to(cx + math.cos(ang) * r, cy + math.sin(ang) * r)
        g.stroke('#FFFFFF', 3, .8 * a)


def glass(g, x, y, s, t, lvl=.72, col=WATER, ice=0.0, hot=0.0, seed=1, slosh=0.0):
    """A tumbler; (x, y) = bottom centre. ice 0..1 freezes the water; hot adds steam and a warm tint."""
    if s <= 0:
        return
    with sat(g, x, y, s):
        H, TW, BW = 260, 92, 72
        g.shadow(0, 8, 100, 14, .3)
        wc = mix(col, HOT, .35 * hot) if hot > 0 else rgb(col)
        wc = mix(wc, ICE, .8 * ice) if ice > 0 else wc
        top = -H * lvl
        tw = lerp(BW, TW, lvl)
        wav = 6 * math.sin(t * 3 + seed) * (1 - ice) * (1 + slosh)
        g.ctx.move_to(-BW + 6, -8)
        g.ctx.line_to(-tw + 4, top + wav)
        g.ctx.curve_to(-tw / 3, top - wav, tw / 3, top + wav, tw - 4, top - wav)
        g.ctx.line_to(BW - 6, -8)
        g.ctx.close_path()
        g.paint(g.vgrad(top, 0, [(0, shade(wc, .12)), (1, shade(wc, -.12))]))
        if ice > 0:
            frost(g, -tw + 18, top + 16, tw - 18, -20, ice, seed)
            g.ellipse(-tw * .3, top + 30, tw * .35, 10); g.fill('#FFFFFF', .5 * ice)
        # glass body
        g.poly([(-TW, -H), (TW, -H), (BW, 0), (-BW, 0)])
        g.fill('#DFF2FF', .14)
        g.poly([(-TW, -H), (TW, -H), (BW, 0), (-BW, 0)])
        g.stroke('#FFFFFF', 7, .85)
        g.ctx.move_to(-TW + 26, -H + 24); g.ctx.line_to(-BW + 22, -24); g.stroke('#FFFFFF', 8, .4)
    if hot > 0 and ice < .5:
        steam(g, x, y - 270 * s, t, s, hot * (1 - ice * 2))


def thermo(g, x, y, s, lvl, col):
    """Thermometer; (x, y) = bulb centre."""
    with sat(g, x, y, s):
        g.rrect(-22, -230, 44, 240, 22); g.fill('#FFFFFF')
        g.circle(0, 0, 40); g.fill('#FFFFFF')
        g.circle(0, 0, 29); g.fill(col)
        h = 200 * clamp(lvl)
        g.rrect(-11, -h - 10, 22, h + 20, 11); g.fill(col)
        for k in range(5):
            g.ctx.move_to(14, -40 - k * 40); g.ctx.line_to(22, -40 - k * 40)
        g.stroke('#8A9CC8', 3)


def tag(g, x, y, text, col, p=1.0, w=150, size=30, tcol=NAVY):
    if p <= 0:
        return
    with sat(g, x, y, out_back(p)):
        g.pill(0, 0, w, 58, col, text, tcol, size)


def tray(g, x, y, s, t, frozen=0.0, hot=0.0, slosh=0.0, seed=2):
    """A metal ice-cream tray seen from the front-top; (x, y) = centre."""
    with sat(g, x, y, s):
        g.shadow(0, 70, 170, 16, .3)
        g.poly([(-170, -40), (170, -40), (150, 60), (-150, 60)])
        g.paint(g.vgrad(-40, 60, [(0, '#D7DEEA'), (1, '#9AA6BC')]))
        # the mix (top surface)
        wav = 7 * math.sin(t * 4 + seed) * (1 - frozen) * (1 + slosh)
        g.ellipse(0, -40, 160, 30)
        c = mix(CREAM, '#FFFFFF', .5 * frozen)
        g.fill(c)
        g.ctx.move_to(-150, -40 + wav); g.ctx.curve_to(-60, -55 - wav, 60, -25 + wav, 150, -40 - wav)
        g.stroke(shade(CREAM, -.12), 5, 1 - frozen)
        if frozen > 0:
            for k, (sx, sy) in enumerate(((-90, -44), (-20, -50), (60, -40), (110, -48))):
                g.circle(sx, sy, 26 * frozen); g.fill(mix(CREAM, '#FFFFFF', .3))
                g.circle(sx - 8, sy - 8, 8 * frozen); g.fill('#FFFFFF', .8)
            frost(g, -150, 0, 150, 50, frozen, seed)
        g.poly([(-170, -40), (170, -40), (150, 60), (-150, 60)])
        g.stroke('#6E7A92', 6)
        g.rrect(-176, -48, 352, 14, 7); g.fill('#EEF2F8')
    if hot > 0:
        steam(g, x, y - 60 * s, t, s * .9, hot)


def freezer(g, x0, y0, w, h, door=1.0):
    """An open freezer box; door 0..1 swings open to the left."""
    g.shadow(x0 + w / 2, y0 + h + 4, w * .5, 18, .35)
    g.rrect(x0, y0, w, h, 26); g.paint(g.vgrad(y0, y0 + h, [(0, '#F4F8FF'), (1, '#C9D8EE')]))
    g.rrect(x0 + 24, y0 + 24, w - 48, h - 48, 16)
    g.paint(g.vgrad(y0, y0 + h, [(0, '#D9F1FF'), (1, '#9CCBEB')]))
    for k in range(1, 3):
        yy = y0 + 24 + (h - 48) * k / 3
        g.rrect(x0 + 30, yy - 5, w - 60, 10, 5); g.fill('#FFFFFF', .85)
    for k in range(7):
        g.sparkle(x0 + 50 + (k * 97) % (w - 100), y0 + 50 + (k * 61) % (h - 100), 9, '#FFFFFF', .7)
    if door < 1:
        dw = w * (1 - door)
        g.rrect(x0 - dw * .1, y0, dw, h, 22); g.fill('#E4ECF8')
    g.rrect(x0, y0, w, h, 26); g.stroke('#8FA6CC', 6)


def silhouette(g, x, y, h, col='#2A3C7A', a=1.0, arm=0.0):
    """A faceless rounded person silhouette; (x, y) = feet centre. arm raises the right arm to point."""
    s = h / 600
    with sat(g, x, y, s, alpha=a):
        g.shadow(0, 0, 110, 18, .25)
        for side in (-1, 1):
            g.rrect(side * 38 - 26, -270, 52, 272, 26); g.fill(shade(col, -.2))
        g.rrect(-95, -470, 190, 240, 70); g.paint(g.lgrad(-95, 0, 95, 0, [(0, col), (1, shade(col, -.15))]))
        for side in (-1, 1):
            r = side * .18 if side > 0 or arm <= 0 else side * .18
            if side < 0 and arm > 0:
                r = lerp(-.18, 2.2, arm)
            with sat(g, side * 92, -440, 1, rot=r):
                g.rrect(-22, 0, 44, 210, 22); g.fill(shade(col, -.08))
        g.rrect(-22, -500, 44, 50, 10); g.fill(shade(col, -.1))
        g.circle(0, -560, 72); g.fill(col)


def clock(g, x, y, r, hour, col='#FFFFFF'):
    g.circle(x, y, r); g.fill(col)
    g.circle(x, y, r); g.stroke('#06163F', 6)
    for k in range(12):
        a = k * math.pi / 6
        g.ctx.move_to(x + math.cos(a) * r * .78, y + math.sin(a) * r * .78)
        g.ctx.line_to(x + math.cos(a) * r * .9, y + math.sin(a) * r * .9); g.stroke('#06163F', 4)
    ha = (hour % 12) / 12 * TAU - math.pi / 2
    ma = (hour % 1) * TAU - math.pi / 2
    g.ctx.move_to(x, y); g.ctx.line_to(x + math.cos(ha) * r * .5, y + math.sin(ha) * r * .5); g.stroke('#06163F', 8)
    g.ctx.move_to(x, y); g.ctx.line_to(x + math.cos(ma) * r * .75, y + math.sin(ma) * r * .75); g.stroke(RED, 5)
    g.circle(x, y, 7); g.fill('#06163F')


def beaker(g, x, y, s, t, lvl, hot=0.0, bubbles=0.0, loops=0.0, seed=1):
    """A lab beaker; (x, y) = bottom centre; 300 wide x 340 tall at s=1."""
    with sat(g, x, y, s):
        W, H = 150, 340
        g.shadow(0, 8, 170, 16, .3)
        wc = mix(WATER, HOT, .55 * hot)
        top = -H * lvl
        wav = 6 * math.sin(t * 3 + seed)
        g.ctx.move_to(-W + 8, -10); g.ctx.line_to(-W + 8, top + wav)
        g.ctx.curve_to(-50, top - wav, 50, top + wav, W - 8, top - wav)
        g.ctx.line_to(W - 8, -10); g.ctx.close_path()
        g.paint(g.vgrad(top, 0, [(0, shade(wc, .12)), (1, shade(wc, -.15))]))
        g.ctx.save()
        g.rrect(-W + 8, top, 2 * W - 16, -top - 10, 10); g.ctx.clip()
        if loops > 0:
            for side in (-1, 1):
                cx_, cy_ = side * 66, top * .5
                rr = min(56, -top * .32)
                a0 = t * 2.2 * side
                g.ctx.new_sub_path(); g.ctx.arc(cx_, cy_, rr, a0, a0 + 4.6); g.stroke('#FFFFFF', 7, .85 * loops)
                ex, ey = cx_ + math.cos(a0 + 4.6) * rr, cy_ + math.sin(a0 + 4.6) * rr
                tx, ty = -math.sin(a0 + 4.6) * side, math.cos(a0 + 4.6) * side
                g.arrow(ex - tx * 20, ey - ty * 20, ex + tx * 6, ey + ty * 6, '#FFFFFF', 7, 22, .85 * loops)
        if bubbles > 0:
            R = random.Random(seed)
            for k in range(14):
                bx = R.uniform(-W + 30, W - 30)
                ph = (t * R.uniform(.35, .6) + R.random()) % 1
                by = lerp(-20, top + 10, ph)
                g.circle(bx + 6 * math.sin(t * 4 + k), by, R.uniform(6, 13)); g.stroke('#FFFFFF', 4, .9 * bubbles)
        g.ctx.restore()
        # glass
        g.ctx.move_to(-W, -H); g.ctx.line_to(-W, -16); g.ctx.curve_to(-W, 0, -W + 16, 0, -W + 16, 0)
        g.ctx.line_to(W - 16, 0); g.ctx.curve_to(W, 0, W, -16, W, -16); g.ctx.line_to(W, -H)
        g.stroke('#FFFFFF', 7, .9)
        g.ctx.move_to(-W, -H); g.ctx.line_to(-W - 22, -H - 18); g.stroke('#FFFFFF', 7, .9)
        for k in range(1, 5):
            g.ctx.move_to(W - 40, -k * 64); g.ctx.line_to(W - 8, -k * 64)
        g.stroke('#FFFFFF', 4, .7)
        g.ctx.move_to(-W + 26, -H + 30); g.ctx.line_to(-W + 26, -40); g.stroke('#FFFFFF', 8, .3)
    if hot > 0:
        steam(g, x, y - H * lvl * s - 20, t, s, hot)


def column(g, x, y, s):
    """A Greek column; (x, y) = base centre."""
    with sat(g, x, y, s):
        g.rrect(-70, -30, 140, 30, 6); g.fill(MARBLE_D)
        g.rrect(-50, -380, 100, 350, 4); g.paint(g.lgrad(-50, 0, 50, 0, [(0, MARBLE), (.7, MARBLE), (1, MARBLE_D)]))
        for k in range(-2, 3):
            g.ctx.move_to(k * 18, -370); g.ctx.line_to(k * 18, -40)
        g.stroke(MARBLE_D, 4, .8)
        g.rrect(-74, -410, 148, 34, 8); g.fill(MARBLE)
        for side in (-1, 1):
            g.circle(side * 62, -394, 16); g.stroke(MARBLE_D, 5)


def scroll(g, x, y, s, p, t):
    """A papyrus scroll unrolling to the right; p 0..1."""
    with sat(g, x, y, s):
        w = 40 + 380 * ease(p)
        g.rrect(-w / 2, -110, w, 220, 10); g.paint(g.vgrad(-110, 110, [(0, '#F7E7BE'), (1, '#E2C98F')]))
        for k in range(5):
            ll = (w - 80) * (.9 if k % 2 else .7)
            if ll > 10:
                g.ctx.move_to(-w / 2 + 40, -70 + k * 34); g.ctx.line_to(-w / 2 + 40 + ll, -70 + k * 34)
        g.stroke('#A3864A', 5, .7)
        for side in (-1, 1):
            g.rrect(side * w / 2 - 20, -130, 40, 260, 20); g.paint(g.lgrad(side * w / 2 - 20, 0, side * w / 2 + 20, 0, [(0, '#C99A55'), (.5, '#E8C487'), (1, '#A97A3A')]))


def journal(g, x, y, s, t, rot=0.0):
    """A journal page with a small cooling chart."""
    with sat(g, x, y, s, rot=rot):
        g.shadow(0, 230, 200, 18, .35)
        g.rrect(-210, -260, 420, 500, 18); g.fill('#FFFFFF')
        g.rrect(-210, -260, 420, 90, 18); g.fill('#E9EEF9')
        g.text(0, -205, 'PHYSICS EDUCATION', 30, NAVY)
        for k in range(4):
            g.ctx.move_to(-170, -130 + k * 30); g.ctx.line_to(170 if k < 3 else 60, -130 + k * 30)
        g.stroke('#B9C4DC', 8)
        # mini chart: hot vs cold reaching freezing
        ox, oy = -160, 190
        g.ctx.move_to(ox, oy - 170); g.ctx.line_to(ox, oy); g.ctx.line_to(ox + 320, oy); g.stroke(NAVY, 5)
        g.ctx.move_to(ox, oy - 160); g.ctx.curve_to(ox + 60, oy - 40, ox + 120, oy - 20, ox + 200, oy - 14); g.stroke(HOT, 7)
        g.ctx.move_to(ox, oy - 90); g.ctx.curve_to(ox + 100, oy - 40, ox + 200, oy - 30, ox + 310, oy - 16); g.stroke(COLD, 7)
        g.ctx.move_to(ox, oy - 14); g.ctx.line_to(ox + 320, oy - 14); g.stroke('#8A9CC8', 3, .9, dash=[8, 8])


def bead_scene(g, x, y, s, t, jit):
    """A glowing bead held where two laser cones meet; jit = how much it jiggles (its 'temperature')."""
    with sat(g, x, y, s):
        for side in (-1, 1):
            g.poly([(-120, side * 230), (120, side * 230), (0, 0)])
            g.paint(g.vgrad(side * 230, 0, [(0, rgb(GREEN, .08)), (1, rgb(GREEN, .45))]))
        g.glow(0, 0, 120, GREEN, .5)
        R = random.Random(int(t * 30))
        dx, dy = R.uniform(-1, 1) * 40 * jit, R.uniform(-1, 1) * 40 * jit
        col = mix(COLD, HOT, clamp(jit))
        g.glow(dx, dy, 70, col, .6)
        g.circle(dx, dy, 34); g.paint(g.rgrad(dx - 10, dy - 12, 40, [(0, '#FFFFFF'), (.4, col), (1, shade(col, -.3))]))
        for k in range(3):
            a = k * TAU / 3 + t * 2
            g.ctx.new_sub_path(); g.ctx.arc(dx, dy, 52 + 30 * jit, a, a + .7)
        g.stroke('#FFFFFF', 4, .5 * jit)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: the hot glass is frozen solid, the cold one still liquid
    card(g, '#0E2A66')
    clip_in(g)
    g.rrect(92, 582, 796, 576, 34); g.paint(g.vgrad(582, 1158, [(0, '#2E6CC8'), (1, '#0E2A66')]))
    for k in range(18):
        g.sparkle(120 + (k * 173) % 760, 610 + (k * 97) % 520, 8 + (k % 3) * 4, '#FFFFFF', .5)
    g.rrect(120, 1065, 740, 22, 11); g.fill('#FFFFFF', .85)
    g.glow(380, 950, 210, '#BFEFFF', .5)
    glass(g, 380, 1068, 1.08, I.t, lvl=.78, ice=1.0, seed=1)
    glass(g, 640, 1068, 1.08, I.t, lvl=.78, col=COLD, seed=4)
    for k, (sx, sy) in enumerate(((300, 830), (465, 880), (395, 760))):
        g.sparkle(sx, sy, 20 + 6 * math.sin(I.t * 4 + k), '#FFFFFF', .95)
    thermo(g, 210, 1020, .78, .9, HOT)
    thermo(g, 800, 1020, .78, .3, COLD)
    tag(g, 380, 1118, 'HOT', HOT, 1, 130, 32, '#FFFFFF')
    tag(g, 640, 1118, 'COLD', COLD, 1, 140, 32, NAVY)
    g.ctx.restore()
    with sat(g, 625, 650, 1, rot=.04):
        g.pill(0, 0, 400, 80, Y, 'HOT FREEZES FIRST?', NAVY, 36, glow=Y)
    mascots.draw(g, 'spark', 190, 700, 95, I.t, 'wow')


def s1(g, u, I):          # 1963, Tanzania: a student makes ice cream
    card(g)
    silhouette(g, 270, 1150, 470, '#2E4A9A')
    bp = out_back(clamp(I.u * 3))
    cp = max(I.at('ice', .7), clamp(I.u * 1.2 - .4))
    with sat(g, 620, 960, bp):
        g.shadow(0, 120, 170, 16, .35)
        g.ctx.move_to(-170, 0); g.ctx.curve_to(-160, 130, 160, 130, 170, 0); g.ctx.close_path()
        g.paint(g.vgrad(0, 120, [(0, '#FF8FB1'), (1, '#D9547E')]))
        for k, (sx, sy, col) in enumerate(((-80, -20, CREAM), (40, -30, '#FFE3A8'), (-20, -90, CREAM))):
            q = clamp(cp * 3 - k)
            if q > 0:
                g.circle(sx, sy, 72 * out_back(q)); g.paint(g.rgrad(sx - 20, sy - 25, 80, [(0, '#FFFFFF'), (.5, col), (1, shade(col, -.12))]))
        g.ellipse(0, 0, 170, 22); g.stroke('#FFB3CA', 6)
        if cp > .5:
            g.ctx.move_to(70, -60); g.ctx.line_to(150, -180); g.stroke('#C9D4F0', 14)
            g.ellipse(160, -198, 22, 30); g.fill('#C9D4F0')
    label(g, 250, 655, '1963', clamp(I.u * 4), 160, Y, NAVY, 38)
    label(g, 650, 655, 'TANZANIA', clamp(I.u * 3 - .3), 250, '#FFFFFF', NAVY, 34)
    label(g, 620, 1120, 'ICE CREAM', cp, 250, CREAM, NAVY, 32)


def s2(g, u, I):          # still hot, straight into the freezer
    card(g)
    freezer(g, 500, 640, 360, 490, door=ease(clamp(I.u * 2)))
    mp = ease(prog(I.t, I.start + .3, I.start + 2.4))
    tray(g, lerp(250, 680, mp), lerp(1000, 925, mp), lerp(.78, .52, mp), I.t, hot=1 - .5 * mp)
    thermo(g, 170, 1060, .85, .92, HOT)
    label(g, 290, 680, 'STILL HOT', I.at('hot', .5), 250, HOT, '#FFFFFF', 34)


def s3(g, u, I):          # his hot mix froze first; the cooler one is still runny
    card(g)
    fp = ease(prog(I.t, I.start + .2, I.word('before') + .3))
    tray(g, 285, 960, .95, I.t, frozen=fp, hot=max(0, .8 - fp * 2), seed=2)
    tray(g, 700, 960, .95, I.t, frozen=0, slosh=1, seed=5)
    tag(g, 285, 1090, 'STARTED HOT', HOT, clamp(I.u * 3), 250, 28, '#FFFFFF')
    tag(g, 700, 1090, 'COOLER', COLD, clamp(I.u * 3 - .3), 180, 28, NAVY)
    bp = I.at('before', .5)
    if bp > 0:
        g.check(285, 820, 1.5 * out_back(bp), GREEN)
        for k in range(5):
            a = k * TAU / 5 + I.t
            g.sparkle(285 + math.cos(a) * 190, 930 + math.sin(a) * 70, 16 * out_back(bp), '#FFFFFF')
        g.text(700, 838, 'STILL RUNNY', 30, '#FFFFFF', a=bp)
    clock(g, CX, 690, 62, 12 + 1.5 * ease(clamp(I.u / 2.2)))
    label(g, 680, 690, '~1.5 HOURS', clamp(I.u * 2), 220, '#FFFFFF', NAVY, 30)


def s4(g, u, I):          # the teacher: "Mpemba's physics, not universal physics"
    card(g)
    with sat(g, 0, 0, 1):
        g.shadow(385, 1010, 270, 16, .35)
        g.rrect(115, 640, 540, 360, 20); g.fill('#7A5434')
        g.rrect(135, 660, 500, 320, 12); g.paint(g.vgrad(660, 980, [(0, '#2A6E55'), (1, BOARD)]))
    p1 = clamp(I.u * 2.5)
    if p1 > 0:
        g.ctx.save(); g.ctx.rectangle(145, 680, 480 * ease(p1), 120); g.ctx.clip()
        g.text(385, 770, "MPEMBA'S PHYSICS", 42, CHALK, a=.95)
        g.ctx.restore()
    np_ = I.at('universal', .6)
    if np_ > 0:
        g.ctx.save(); g.ctx.rectangle(145, 820, 480 * ease(np_), 120); g.ctx.clip()
        g.text(385, 900, 'NOT UNIVERSAL', 42, '#FFD9A0', a=.95)
        g.ctx.restore()
        g.ctx.move_to(215, 925); g.ctx.line_to(215 + 340 * ease(np_), 925); g.stroke('#FFD9A0', 5, .8)
    silhouette(g, 790, 1150, 480, '#2E4A9A', arm=.55 * ease(clamp(I.u * 2)))
    tray(g, 330, 1085, .55, I.t, frozen=1)
    g.qmark(500, 1080, 70, '#FFFFFF', a=clamp(I.u * 2 - .5))


def s5(g, u, I):          # 1969: published with physicist Denis Osborne
    card(g)
    jp = out_back(clamp(I.u * 3))
    journal(g, 380, 885, .92 * jp + .002, I.t, rot=-.05)
    label(g, 720, 700, '1969', clamp(I.u * 4), 170, Y, NAVY, 40)
    with sat(g, 720, 830, out_back(I.at('physicist', .5))):
        g.pill(0, 0, 250, 110, '#FFFFFF', None)
        g.text(0, -8, 'WITH', 24, NAVY)
        g.text(0, 32, 'DENIS OSBORNE', 28, NAVY)
    stamp(g, 600, 1060, 'PUBLISHED', I.at('published', .5), GREEN, 330, -.12, 50)


def s6(g, u, I):          # Aristotle, over 2,000 years ago
    card(g, '#163A7A')
    clip_in(g)
    g.glow(CX, 700, 380, Y, .25)
    g.ctx.restore()
    cp = ease(clamp(I.u * 2.5))
    for k, x in enumerate((210, 770)):
        column(g, x, 1130, .95 * lerp(.6, 1, cp))
    sp = ease(prog(I.t, I.start + .2, I.start + 2.0))
    scroll(g, CX, 910, .95, sp, I.t)
    ap = max(I.at('aristotle', .5), clamp(I.u * 3))
    label(g, CX, 670, 'ARISTOTLE', ap, 280, '#FFFFFF', NAVY, 36)
    wp = I.at('years', .5)
    label(g, CX, 1100, 'OVER 2,000 YEARS AGO', wp, 430, Y, NAVY, 32)
    for k in range(4):
        a = k * TAU / 4 + I.t * .8
        g.sparkle(CX + math.cos(a) * 250, 910 + math.sin(a) * 120, 14 * ap, Y, .9)


def s7(g, u, I):          # evaporation: the hot one has less left to freeze
    card(g)
    ep = ease(prog(I.t, I.start + .2, I.start + 3.0))
    beaker(g, 290, 1110, .95, I.t, lerp(.8, .6, ep), hot=1, seed=2)
    beaker(g, 690, 1110, .95, I.t, .8, seed=5)
    for k in range(6):
        ph = (I.t * .6 + k / 6) % 1
        g.droplet(230 + (k * 37) % 130, lerp(760, 620, ph), 10, WATER, a=math.sin(ph * math.pi) * ep)
    tag(g, 290, 1135, 'HOT', HOT, clamp(I.u * 3), 120, 28, '#FFFFFF')
    tag(g, 690, 1135, 'COLD', COLD, clamp(I.u * 3), 130, 28, NAVY)
    label(g, 690, 660, 'EVAPORATION', I.at('evaporates', .5), 300, '#FFFFFF', NAVY, 32)
    lp = I.at('less', .5)
    if lp > 0:
        g.arrow(470, 820, 470, 900, Y, 10, 30, lp)
        label(g, 520, 960, 'LESS WATER', lp, 260, Y, NAVY, 30)


def s8(g, u, I):          # gases bubble out, currents stir: maybe
    card(g)
    beaker(g, CX, 1120, 1.25, I.t, .78, hot=.6, bubbles=max(I.at('gases', .5), clamp(I.u * 2)), loops=I.at('currents', .6), seed=3)
    gp = I.at('gases', .5)
    if gp > 0:
        for k in range(4):
            ph = (I.t * .5 + k / 4) % 1
            g.circle(330 + k * 100, lerp(760, 640, ph), 10 + 4 * k % 3); g.stroke('#FFFFFF', 4, gp * (1 - ph))
    label(g, 230, 680, 'GAS', gp, 150, '#FFFFFF', NAVY, 32)
    label(g, 750, 680, 'CURRENTS', I.at('currents', .5), 240, BLUE, NAVY, 32)
    with sat(g, 760, 1100, out_back(I.at('help', .5)), rot=.1):
        g.pill(0, 0, 170, 64, Y, 'MAYBE', NAVY, 32, glow=Y)


TEST = ((22, 1.8, COLD), (57, 2.6, '#FFB347'), (85, 3.0, HOT))   # start temp C, hours to reach 0 C (Burridge & Linden 2016)


def s9(g, u, I):          # the twist: careful tests, hotter took longer
    card(g)
    x0, y0, yh = 200, 1080, 300
    g.ctx.move_to(x0 - 30, y0); g.ctx.line_to(850, y0); g.stroke('#FFFFFF', 6)
    for k, (tc, hrs, col) in enumerate(TEST):
        x = 430 + k * 180
        q = ease(prog(I.t, I.start + .2 + k * .35, I.start + 1.3 + k * .35))
        h = yh * hrs / 3.0 * q
        if h > 2:
            g.rrect(x - 55, y0 - h, 110, h, 16); g.paint(g.vgrad(y0 - h, y0, [(0, shade(col, .15)), (1, shade(col, -.15))]))
            g.text(x, y0 - h - 18, f'{hrs:.1f} H', 32, '#FFFFFF', a=clamp(q * 2 - 1))
        g.text(x, y0 + 46, f'{tc}°C', 32, col)
    label(g, CX, 660, 'TIME TO COOL TO 0°C', clamp(I.u * 3), 420, '#FFFFFF', NAVY, 30)
    stamp(g, 232, 790, 'NO EFFECT', I.at('effect', .5), RED, 250, -.14, 44)


def s10(g, u, I):         # 2016: a thermometer 1 cm off can fake it
    card(g)
    # beaker with warm water on top, cooler at the bottom
    with sat(g, 360, 1120, 1):
        W, H = 180, 420
        g.rrect(-W + 8, -H * .86, 2 * W - 16, H * .86 - 10, 10)
        g.paint(g.vgrad(-H * .86, 0, [(0, '#FFB38A'), (.5, '#9FD7FF'), (1, '#3E8FE0')]))
        g.ctx.move_to(-W, -H); g.ctx.line_to(-W, 0); g.ctx.line_to(W, 0); g.ctx.line_to(W, -H); g.stroke('#FFFFFF', 7, .9)
    sp = ease(prog(I.t, I.word('misplaced') - .1, I.word('misplaced') + .8))
    for k, (px, dy, col) in enumerate(((290, 0, GREEN), (430, 0, Y))):
        yy = 960 + (dy if k == 0 else 38 * sp)
        g.rrect(px - 10, 560 + 120, 20, yy - 680, 10); g.fill('#E8EEF8')
        g.circle(px, yy, 18); g.fill(col)
    g.ctx.move_to(470, 960); g.ctx.line_to(470, 960 + 38 * sp); g.stroke('#FFFFFF', 5, sp)
    for yy in (960, 960 + 38 * sp):
        g.ctx.move_to(458, yy); g.ctx.line_to(482, yy)
    g.stroke('#FFFFFF', 5, sp)
    if sp > 0:
        label(g, 640, 978, '1 CM OFF', sp, 200, Y, NAVY, 32)
    label(g, 680, 680, '2016', clamp(I.u * 4), 160, '#FFFFFF', NAVY, 38)
    stamp(g, 712, 840, 'FAKE WIN', I.at('fake', .5), RED, 280, .12, 52)


def s11(g, u, I):         # 2020: a laser-held bead cooled faster from hot
    card(g, '#0B1E52')
    jit = lerp(1.0, .15, ease(prog(I.t, I.word('cooled') - .2, I.word('cooled') + 1.2)))
    bead_scene(g, 300, 880, 1.0, I.t, jit)
    label(g, 300, 660, '2020', clamp(I.u * 4), 160, Y, NAVY, 38)
    lp = I.at('bead', .5)
    label(g, 300, 1110, 'HELD BY LASERS', max(lp, clamp(I.u * 2 - .6)), 320, GREEN, NAVY, 30)
    # mini chart: hot start drops below cold start
    ox, oy, w, h = 560, 1040, 280, 280
    cp = ease(prog(I.t, I.start + .2, I.word('cooled') + 1.4))
    g.rrect(ox - 30, oy - h - 30, w + 60, h + 70, 20); g.fill('#0A1A48')
    g.ctx.move_to(ox, oy - h); g.ctx.line_to(ox, oy); g.ctx.line_to(ox + w, oy); g.stroke('#FFFFFF', 4)
    n = max(2, int(40 * cp))
    for col, y0_, k_ in ((COLD, .55, 1.2), (HOT, .95, 3.4)):
        g.ctx.move_to(ox, oy - h * y0_)
        for j in range(1, n):
            q = j / 39
            g.ctx.line_to(ox + w * q, oy - h * (.06 + (y0_ - .06) * math.exp(-k_ * q * 1.6)))
        g.stroke(col, 7)
    g.text(ox + 16, oy - h * .95 - 14, 'HOT', 30, HOT, align='l', a=cp)
    g.text(ox + w * .5, oy - 96, 'COLD', 30, COLD, a=cp)
    g.text(ox + w / 2, oy + 36, 'TIME', 26, '#FFFFFF', a=.8)
    with sat(g, 700, 660, out_back(I.at('faster', .5))):
        g.pill(0, 0, 300, 72, Y, 'FASTER FROM HOT', NAVY, 28, glow=Y)


def s12(g, u, I):         # it can happen, but for water scientists still argue
    card(g)
    p1 = out_back(clamp(I.u * 3))
    with sat(g, 270, 870, p1):
        g.rrect(-170, -190, 340, 380, 30); g.fill('#0A1A48')
        g.rrect(-170, -190, 340, 380, 30); g.stroke(GREEN, 6)
        bead_scene(g, 0, -30, .55, I.t, .2)
        g.text(0, 150, 'TINY BEAD', 32, '#FFFFFF')
    g.check(380, 690, 1.3 * p1, GREEN)
    p2 = max(I.at('water', .5), clamp(I.u * 3 - .4))
    with sat(g, 690, 870, out_back(p2)):
        g.rrect(-170, -190, 340, 380, 30); g.fill('#0A1A48')
        g.rrect(-170, -190, 340, 380, 30); g.stroke(Y, 6)
    if p2 > 0:
        glass(g, 690, 975, .62 * out_back(p2), I.t, col=COLD, seed=6)
        g.text(690, 1030, 'WATER', 32, '#FFFFFF', a=p2)
    ap = I.at('argue', .5)
    for k, (bx, by, txt, col) in enumerate(((610, 720, 'YES', GREEN), (770, 720, 'NO', RED))):
        q = clamp(ap * 2 - k * .4)
        if q > 0:
            with sat(g, bx, by + 6 * math.sin(I.t * 3 + k), out_back(q)):
                g.rrect(-62, -40, 124, 80, 24); g.fill('#FFFFFF')
                g.poly([(-10, 36), (10, 36), (-4 if k == 0 else 4, 60)]); g.fill('#FFFFFF')
                g.text(0, 13, txt, 34, col)
    label(g, CX, 1118, 'STILL DEBATED', ap, 320, Y, NAVY, 32)


def s13(g, u, I):         # question: hot cup or cold cup?
    card(g)
    mascots.draw(g, 'spark', CX, 950, 150, I.t, 'think')
    glass(g, 230, 1100, .9, I.t, hot=1, seed=2)
    glass(g, 750, 1100, .9, I.t, col=COLD, seed=7)
    tag(g, 230, 1135, 'HOT?', HOT, max(I.at('hot', .5), clamp(I.u * 3)), 140, 30, '#FFFFFF')
    tag(g, 750, 1135, 'COLD?', COLD, max(I.at('cold', .5), clamp(I.u * 3 - .3)), 150, 30, NAVY)
    with sat(g, CX, 670, out_back(prog(u, .1, .5))):
        g.pill(0, 0, 300, 76, Y, 'YOUR BET?', NAVY, 36)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13])}
