"""Mindblown Minute #12: Wombats poop cubes. Visual zone y 560-1180 (panel x 90-890), centre x 490."""
import math
import random

import cairo

import mascots
from core.gfx import ease, out_back, prog, lerp, clamp, shade, mix

CX = 490
Y = '#FFD700'
BLUE = '#5CE1FF'
GREEN = '#5CFF9D'
RED = '#FF4D6D'
NAVY = '#0A1A40'
POO, POO_L, POO_D, POO_T = '#8A5A34', '#A8744A', '#5E3A1E', '#BE8A5C'
FUR, FUR_D, FUR_L = '#9A7A5E', '#6A513E', '#B89A7E'
NOSE = '#2A1E18'
GUT, GUT_D, GUT_L = '#F4A0B4', '#C8607E', '#FFD0DC'
STIFF, STIFF_D = '#F2A23A', '#B86A10'
GRASS, GRASS_D = '#7FB85A', '#4A8A36'
ROCK, ROCK_D = '#A8A8B8', '#6E6E82'
LOG, LOG_D = '#9A6A42', '#6A4428'


def sat(g, x=0, y=0, s=1.0, **kw):
    """g.at with the scale kept off zero (a zero scale makes cairo's matrix singular)."""
    return g.at(x, y, s if abs(s) > .002 else .002, **kw)


def label(g, x, y, text, p, w=320, col=Y, tcol=NAVY, size=36):
    if p <= 0:
        return
    with sat(g, x, y, out_back(p)):
        g.pill(0, 0, w, 72, col, text, tcol, size)


def panel_clip(g):
    g.ctx.save(); g.rrect(90, 560, 800, 620, 36); g.ctx.clip()


# ------------------------------------------------------------------ props
def cube(g, x, y, s=1.0, a=1.0, seed=0):
    """A friendly poop cube in oblique view; (x, y) is the centre of the front face (80 px at s=1)."""
    if s <= 0:
        return
    dx, dy = 26, -20
    with sat(g, x, y, s, alpha=a):
        g.ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        g.poly([(36, -36), (36 + dx, -36 + dy), (36 + dx, 36 + dy), (36, 36)]); g.fill(POO_D, keep=True); g.stroke(POO_D, 10)
        g.poly([(-36, -36), (-36 + dx, -36 + dy), (36 + dx, -36 + dy), (36, -36)]); g.fill(POO_T, keep=True); g.stroke(POO_T, 10)
        g.rrect(-41, -41, 82, 82, 14); g.paint(g.lgrad(0, -41, 0, 41, [(0, POO_L), (1, POO)]))
        R = random.Random(seed)
        for _ in range(4):
            px, py = R.uniform(-26, 22), R.uniform(-24, 26)
            g.ctx.move_to(px, py); g.ctx.line_to(px + R.uniform(6, 12), py + R.uniform(-3, 3)); g.stroke(POO_T, 3, .7)
        g.ellipse(-18, -24, 14, 6); g.fill('#FFFFFF', .18)


def stack(g, x, base_y, rows, s=1.0, p=1.0, seed=1):
    """Rows of cubes (bottom row first); p pops them in one by one."""
    step = 84 * s
    k, total = 0, sum(rows)
    for r, n in enumerate(rows):
        for i in range(n):
            q = clamp(p * total - k) if p < 1 else 1
            cx = x + (i - (n - 1) / 2) * step
            cy = base_y - 41 * s - r * 82 * s
            if q > 0:
                cube(g, cx, cy, s * out_back(q), seed=seed + k)
            k += 1


def wombat(g, x, y, s, t, d=1, sniff=0.0):
    """A chubby cartoon wombat in side view facing right (d=1); (x, y) is the ground under its body."""
    bob = math.sin(t * 2.2) * 3
    nod = math.sin(t * 9) * 4 * sniff
    with sat(g, x, y, 1, sx=s * d, sy=s):
        g.shadow(20, 0, 170, 16, .3)
        for lx in (-110, -62, 70, 118):
            g.rrect(lx - 22, -56, 44, 58, 18); g.fill(FUR_D)
            for c in (-10, 0, 10):
                g.ctx.move_to(lx + c, -2); g.ctx.line_to(lx + c + 3, 4); g.stroke('#E8DCCB', 4)
        with sat(g, 0, bob):
            g.smooth([(-160, -46), (-150, -120), (-80, -178), (40, -182), (140, -150), (180, -90), (160, -40),
                      (60, -24), (-60, -24), (-140, -30)], close=True)
            g.paint(g.vgrad(-182, -24, [(0, FUR_L), (.45, FUR), (1, FUR_D)]))
            g.ellipse(-40, -150, 90, 18); g.fill('#FFFFFF', .12)
            g.ellipse(-166, -80, 12, 10); g.fill(FUR_D)
        with sat(g, 0, bob + nod):
            for ex in (128, 168):
                g.ellipse(ex, -170, 17, 26); g.fill(FUR_D)
                g.ellipse(ex, -166, 8, 15); g.fill('#E8A8A8')
            g.ellipse(170, -110, 82, 70); g.paint(g.vgrad(-180, -40, [(0, FUR_L), (1, FUR)]))
            g.rrect(222, -130, 52, 44, 20); g.fill(NOSE)
            g.ellipse(240, -120, 10, 5); g.fill('#FFFFFF', .35)
            g.circle(196, -128, 10); g.fill(NAVY)
            g.circle(199, -131, 3.5); g.fill('#FFFFFF')
            g.ellipse(206, -88, 15, 9); g.fill('#FF9AA2', .55)
            g.ctx.move_to(228, -78); g.ctx.curve_to(236, -70, 248, -72, 252, -80); g.stroke(NOSE, 4)
        if sniff > 0:
            for k in range(3):
                f = (t * 1.2 + k / 3) % 1
                g.ctx.move_to(290 + f * 60, -110 - k * 14)
                g.ctx.curve_to(300 + f * 60, -124 - k * 14, 310 + f * 60, -96 - k * 14, 322 + f * 60, -110 - k * 14)
                g.stroke('#FFFFFF', 4, sniff * (1 - f) * .9)


def rock(g, x, y, w, h):
    """A flat-topped boulder; (x, y) is its bottom centre."""
    g.shadow(x, y, w * .55, 14, .3)
    g.smooth([(x - w / 2, y), (x - w / 2 + 10, y - h * .7), (x - w * .3, y - h), (x + w * .3, y - h), (x + w / 2 - 8, y - h * .6),
              (x + w / 2, y)], close=True)
    g.paint(g.vgrad(y - h, y, [(0, ROCK), (1, ROCK_D)]))
    g.ellipse(x - w * .1, y - h + 12, w * .28, 7); g.fill('#FFFFFF', .25)


def log(g, x, y, w, r=44):
    """A lying log; (x, y) is its bottom centre."""
    g.shadow(x, y, w * .55, 12, .3)
    g.rrect(x - w / 2, y - 2 * r, w, 2 * r, r); g.paint(g.vgrad(y - 2 * r, y, [(0, LOG), (1, LOG_D)]))
    for k in range(3):
        g.ctx.move_to(x - w / 2 + 40 + k * 60, y - r - 16 + k * 10); g.ctx.line_to(x - w / 2 + 120 + k * 60, y - r - 16 + k * 10)
        g.stroke(LOG_D, 4, .6)
    g.ellipse(x + w / 2 - r * .3, y - r, r * .55, r); g.fill('#D8B080')
    g.ellipse(x + w / 2 - r * .3, y - r, r * .3, r * .55); g.stroke('#A87A4A', 4)


def bush_scene(g, t, ground=1040, dusk=True):
    """Sky, distant hills and grass, clipped to the panel by the caller."""
    sky = [(0, '#FFB877'), (1, '#FFE6B8')] if dusk else [(0, '#8ADCF0'), (1, '#E0F6FA')]
    g.rrect(90, 560, 800, 620, 0); g.paint(g.vgrad(560, ground, sky))
    g.ctx.move_to(90, ground - 90); g.ctx.curve_to(300, ground - 170, 520, ground - 60, 890, ground - 140)
    g.ctx.line_to(890, ground); g.ctx.line_to(90, ground); g.ctx.close_path(); g.fill('#C89A6A', .55)
    g.rrect(90, ground, 800, 1180 - ground, 0); g.paint(g.vgrad(ground, 1180, [(0, GRASS), (1, GRASS_D)]))
    R = random.Random(8)
    for k in range(26):
        gx = R.uniform(100, 880); gy = ground + R.uniform(8, 120)
        g.ctx.move_to(gx, gy); g.ctx.curve_to(gx - 3, gy - 10, gx + 2 + 2 * math.sin(t + k), gy - 16, gx + 4, gy - 20)
        g.stroke(GRASS_D, 4, .8)


def sq_r(th, n):
    c, s = abs(math.cos(th)), abs(math.sin(th))
    return 1 / max(1e-6, (c ** n + s ** n)) ** (1 / n)


def ring(g, cx, cy, R, band, m=0.0, show=1.0, pulse=0.0, fill=True, t=0.0):
    """Gut cross-section: 4 quarter regions (stiff at the 45 and 225 degree centres, soft between).
    m morphs the lumen from a circle (0) to a rounded square (1) with its corners at the region centres."""
    n = lerp(2, 7.5, m)
    k_in = lerp(1, .86, m)

    def pt(th, rr):
        r = rr * sq_r(th, n)
        return cx + r * math.cos(th), cy + r * math.sin(th)
    for q in range(4):
        stiff = q % 2 == 0
        th0, th1 = q * math.pi / 2, (q + 1) * math.pi / 2
        N = 40
        outer = [pt(lerp(th0, th1, i / N), (R + band) * k_in) for i in range(N + 1)]
        inner = [pt(lerp(th1, th0, i / N), R * k_in * (1 - pulse * (.12 if stiff else .04))) for i in range(N + 1)]
        g.poly(outer + inner)
        if show < 1:
            col = GUT
        else:
            col = STIFF if stiff else GUT
        g.fill(mix(GUT, col, show) if show < 1 else col)
        g.poly(outer + inner); g.stroke(GUT_D, 4)
        if show > 0:
            mid = (th0 + th1) / 2
            for j in range(-2, 3):
                th = mid + j * .22
                if stiff:
                    a, b = pt(th, R * k_in + 8), pt(th, (R + band) * k_in - 8)
                    g.ctx.move_to(*a); g.ctx.line_to(*b); g.stroke(STIFF_D, 6, .7 * show)
                else:
                    rr = (R + band / 2) * k_in
                    p0 = pt(th - .08, rr); p1 = pt(th + .08, rr)
                    g.ctx.move_to(*p0); g.ctx.curve_to(p0[0], p0[1] - 10, p1[0], p1[1] + 10, *p1); g.stroke('#FFFFFF', 4, .7 * show)
    if fill:
        lum = [pt(i * math.tau / 160, R * k_in * .97) for i in range(160)]
        g.poly(lum); g.paint(g.rgrad(cx - R * .3, cy - R * .3, R * 1.3, [(0, POO_L), (1, POO_D)]))
        g.ellipse(cx - R * .35, cy - R * .4, R * .3, R * .12); g.fill('#FFFFFF', .15)


def tube(g, x0, x1, y, h, pinch=None, t=0.0):
    """Side view of a straight gut segment; pinch(x) in 0..1 narrows it there."""
    N = 90
    xs = [lerp(x0, x1, i / N) for i in range(N + 1)]
    hw = [h / 2 * (1 - .32 * (pinch(x) if pinch else 0)) for x in xs]
    top = [(x, y - w) for x, w in zip(xs, hw)]
    bot = [(x, y + w) for x, w in zip(xs, hw)]
    g.poly(top + bot[::-1]); g.paint(g.vgrad(y - h / 2, y + h / 2, [(0, GUT_L), (.5, GUT), (1, GUT_D)]))
    g.poly(top + bot[::-1]); g.stroke(GUT_D, 5)
    inner_t = [(x, y - w + 22) for x, w in zip(xs, hw)]
    inner_b = [(x, y + w - 22) for x, w in zip(xs, hw)]
    g.poly(inner_t + inner_b[::-1]); g.fill('#7A2A44', .55)


def blob(g, x, y, rx, ry, m, col=POO, dry=1.0):
    """Side view of poop moving through the gut: ellipse (m=0) to rounded box (m=1)."""
    n = lerp(2, 6, m)
    pts = []
    for i in range(80):
        th = i * math.tau / 80
        c, s = math.cos(th), math.sin(th)
        r = sq_r(th, n)
        pts.append((x + rx * r * c / sq_r(0, n), y + ry * r * s / sq_r(0, n)))
    g.poly(pts); g.paint(g.vgrad(y - ry, y + ry, [(0, mix('#C8A050', POO_L, dry)), (1, mix('#8A6A30', POO_D, dry))]))
    g.ellipse(x - rx * .3, y - ry * .5, rx * .35, ry * .15); g.fill('#FFFFFF', .35 * (1 - dry) + .12)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: a wombat beside a rock topped with a neat stack of poop cubes
    panel_clip(g)
    bush_scene(g, I.t, 1060)
    rock(g, 680, 1080, 290, 120)
    stack(g, 670, 960, (3, 2, 1), .78, 1, seed=3)
    wombat(g, 235, 1100, .95, I.t)
    g.ctx.restore()
    with sat(g, 660, 650, 1, rot=-.05):
        g.pill(0, 0, 230, 80, Y, 'CUBES!', NAVY, 42, glow=Y)
    mascots.draw(g, 'spark', 200, 660, 120, I.t, 'wow')


def s1(g, u, I):          # real cubes with flat sides, about an inch wide
    g.card(90, 580, 800, 580, '#0F2560', 36, border='#4A6AD0')
    bob = math.sin(I.t * 2) * 6
    g.shadow(CX + 20, 1010, 150, 18, .35)
    cube(g, CX - 20, 860 + bob, 2.4 * out_back(clamp(I.u * 3 + .4)), seed=5)
    # ruler under the front face (front face is 197 px wide at s 2.4)
    p = I.at('inch', .5)
    if p > 0:
        w = 197
        x0 = CX - 20 - w / 2
        with sat(g, CX - 20, 1060, 1, alpha=p):
            g.rrect(-w / 2 - 30, -26, w + 60, 52, 10); g.fill(Y)
            for k in range(9):
                xx = -w / 2 + k * w / 8
                g.ctx.move_to(xx, -26); g.ctx.line_to(xx, -26 + (22 if k % 4 == 0 else 12)); g.stroke(NAVY, 4)
        del x0
    label(g, CX - 20, 1120, '~1 INCH', p, 220)
    with sat(g, 740, 680, out_back(I.at('flat', .5)), rot=.05):
        g.pill(0, 0, 250, 70, '#FFFFFF', 'FLAT SIDES', NAVY, 32)
    if I.at('flat', .5) > 0:
        a = I.at('flat', .5)
        g.arrow(660, 720, 590, 800, '#FFFFFF', 8, 24, a)


def s2(g, u, I):          # 80 to 100 cubes a day
    g.card(90, 580, 800, 580, '#0F2560', 36, border='#4A6AD0')
    cols, rows = 10, 9
    n = cols * rows
    p = ease(prog(I.t, I.start + .1, I.word('day') + .2))
    shown = int(p * n + .999)
    for r in range(rows - 1, -1, -1):
        for c in range(cols):
            k = r * cols + c
            q = clamp(p * n - k)
            if q > 0:
                cube(g, 205 + c * 56, 720 + r * 46, .42 * out_back(q), seed=k)
    label(g, CX, 640, '80 TO 100 A DAY', I.at('eighty', .5), 380, Y, NAVY, 36)
    with sat(g, 800, 1120, out_back(clamp(I.u * 4))):
        g.pill(0, 0, 130, 56, '#FFFFFF', str(shown), NAVY, 32)


def gut_path(g, rows, x0, x1, r):
    """A winding gut as a list of points (left-right rows joined by U-turns)."""
    pts = []
    for i, yy in enumerate(rows):
        a, b = (x0, x1) if i % 2 == 0 else (x1, x0)
        for j in range(21):
            pts.append((lerp(a, b, j / 20), yy))
        if i < len(rows) - 1:
            ny = rows[i + 1]
            side = 1 if i % 2 == 0 else -1
            ccx, ccy = b, (yy + ny) / 2
            for j in range(1, 16):
                th = -math.pi / 2 + j * math.pi / 16
                pts.append((ccx + side * (ny - yy) / 2 * math.cos(th), ccy + (ny - yy) / 2 * math.sin(th)))
    return pts


def s3(g, u, I):          # not made at the exit: made deep inside the gut
    g.card(90, 580, 800, 580, '#0F2560', 36, border='#4A6AD0')
    rows = (650, 770, 890, 1010)
    pts = gut_path(g, rows, 240, 790, 60)
    g.ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    g.poly(pts, close=False); g.stroke(GUT_D, 62)
    g.poly(pts, close=False); g.stroke(GUT, 48)
    g.poly(pts, close=False); g.stroke(GUT_L, 10, .6)
    # exit at the end of the last row (left side)
    ex, ey = 236, 1010
    g.circle(ex, ey, 22); g.fill('#7A2A44')
    hp = I.at('deep', .6)
    if hp > 0:
        seg = [(lerp(560, 290, j / 20 * hp), 1010) for j in range(21)]
        g.poly(seg, close=False); g.stroke(Y, 60, .55)
        g.poly(seg, close=False); g.stroke(GUT, 46)
        cube(g, 420, 1012, .42 * out_back(I.at('inside', .5)), seed=2)
    xp = I.at('exit', .5)
    with sat(g, 215, 1110, out_back(xp), rot=-.08):
        g.rrect(-110, -36, 220, 72, 14); g.fill('#FFFFFF')
        g.rrect(-110, -36, 220, 72, 14); g.stroke(RED, 6)
        g.text(0, 12, 'NOT HERE', 32, RED)
    label(g, 650, 1110, 'INSIDE: LAST 17%', I.at('deep', .5), 330, Y, NAVY, 30)


def s4(g, u, I):          # food crawls through for days and the poop dries out
    g.card(90, 580, 800, 580, '#0F2560', 36, border='#4A6AD0')
    tube(g, 110, 870, 880, 220)
    g.ctx.save(); g.rrect(110, 790, 760, 180, 0); g.ctx.clip()
    for k in range(4):
        f = (I.t * .06 + k / 4) % 1
        x = lerp(130, 850, f)
        blob(g, x, 880, 56, 42, 0, dry=f)
    g.ctx.restore()
    dp = I.at('dries', .6)
    R = random.Random(2)
    for k in range(9):
        f = (I.t * .5 + R.random()) % 1
        dx = R.uniform(380, 820)
        g.droplet(dx, lerp(760, 650, f), 12, BLUE, a=dp * (1 - f))
    label(g, 260, 660, 'FOR DAYS', I.at('days', .5), 230, '#FFFFFF')
    label(g, 640, 1080, 'DRIES OUT', dp, 250, Y)
    with sat(g, 230, 1080, out_back(I.at('crawls', .5))):
        g.pill(0, 0, 200, 60, '#4A6AD0', 'WET', '#FFFFFF', 30)
        g.arrow(110, 0, 160, 0, '#FFFFFF', 6, 18)
    del R


def s5(g, u, I):          # the trick: the gut wall isn't the same all the way around
    g.card(90, 580, 800, 580, '#0F2560', 36, border='#4A6AD0')
    tube(g, 120, 520, 1060, 120)
    g.ctx.move_to(430, 1000); g.ctx.line_to(470, 930); g.stroke('#FFFFFF', 4, .6, dash=[10, 8])
    cx, cy = 500, 800
    g.circle(cx, cy, 196); g.fill('#E6EDF7')
    g.circle(cx, cy, 184); g.fill('#16306E')
    sh = I.at('same', .8)
    ring(g, cx, cy, 90, 50, 0, show=.55 * sh * (.5 + .5 * math.sin(I.t * 6)), t=I.t)
    g.circle(cx, cy, 196); g.stroke('#3A4A7A', 14)
    g.ctx.move_to(cx + 140, cy + 140); g.ctx.line_to(cx + 200, cy + 200); g.stroke('#3A4A7A', 26)
    if sh > 0:
        with sat(g, 300, 650, out_back(sh)):
            g.qmark(0, 0, 90, Y)
    mascots.draw(g, 'spark', 790, 1060, 120, I.t, 'think')


def s6(g, u, I):          # two strips are stiff, two are stretchy
    g.card(90, 580, 800, 580, '#0F2560', 36, border='#4A6AD0')
    ps, pf = I.at('stiff', .5), I.at('stretchy', .5)
    ring(g, CX, 870, 150, 66, 0, show=max(ps, .001), pulse=.0, t=I.t)
    if pf > 0:
        for th in (3 * math.pi / 4, 7 * math.pi / 4):
            r = 216 + 10 * math.sin(I.t * 8)
            g.glow(CX + r * math.cos(th) * .8, 870 + r * math.sin(th) * .8, 60, '#FFFFFF', .25 * pf)
    label(g, 230, 680, 'STIFF', ps, 180, STIFF, NAVY, 34)
    label(g, 750, 1070, 'STIFF', ps, 180, STIFF, NAVY, 34)
    label(g, 740, 680, 'STRETCHY', pf, 240, GUT, NAVY, 34)
    label(g, 250, 1070, 'STRETCHY', pf, 240, GUT, NAVY, 34)


def s7(g, u, I):          # stiff parts squeeze faster and carve corners
    g.card(90, 580, 800, 580, '#0F2560', 36, border='#4A6AD0')
    m = ease(prog(I.t, I.word('squeezes') - .1, I.word('corners') + .2))
    pulse = .5 + .5 * math.sin(I.t * 7)
    cy = 860
    ring(g, CX, cy, 140, 60, m, show=1, pulse=pulse * (1 - m), t=I.t)
    fa = I.at('stiff', .4)
    for th, big in ((math.pi / 4, True), (5 * math.pi / 4, True), (3 * math.pi / 4, False), (7 * math.pi / 4, False)):
        r0 = 290 - (34 if big else 12) * pulse
        L = 70 if big else 40
        x0, y0 = CX + r0 * math.cos(th), cy + r0 * math.sin(th)
        x1, y1 = CX + (r0 - L) * math.cos(th), cy + (r0 - L) * math.sin(th)
        g.arrow(x0, y0, x1, y1, STIFF if big else GUT, 12 if big else 8, 28 if big else 20, a=fa)
    cp = I.at('corners', .5)
    if cp > 0:
        k = lerp(1, .86, m) * 140 * sq_r(math.pi / 4, lerp(2, 7.5, m)) * .97
        for th in (math.pi / 4, 3 * math.pi / 4, 5 * math.pi / 4, 7 * math.pi / 4):
            g.sparkle(CX + k * math.cos(th), cy + k * math.sin(th), 26 * out_back(cp), '#FFFFFF')
    label(g, 300, 650, 'FASTER', fa, 200, STIFF, NAVY, 34)
    label(g, 700, 1110, 'CORNERS!', cp, 240, Y)


def s8(g, u, I):          # squeeze after squeeze, a soft blob turns into a cube
    g.card(90, 580, 800, 580, '#0F2560', 36, border='#4A6AD0')
    p = ease(prog(I.t, I.start, I.word('cube') + .1))
    bx = lerp(200, 760, p)
    waves = [((I.t * .9 + k / 3) % 1) for k in range(3)]

    def pinch(x):
        v = 0
        for f in waves:
            wx = lerp(110, 870, f)
            v = max(v, math.exp(-((x - wx) / 40) ** 2))
        return v
    tube(g, 110, 870, 860, 230, pinch)
    g.ctx.save(); g.rrect(110, 770, 760, 180, 0); g.ctx.clip()
    blob(g, bx, 862, lerp(66, 58, p), lerp(40, 50, p), p, dry=.6 + .4 * p)
    g.ctx.restore()
    for k, f in enumerate(waves):
        wx = lerp(110, 870, f)
        a = math.sin(f * math.pi)
        g.text(wx, 730, 'squeeze', 26, '#FFFFFF', which='body', a=.55 * a)
    with sat(g, 240, 1080, out_back(clamp(I.u * 4))):
        g.pill(0, 0, 210, 64, '#FFFFFF', 'SOFT BLOB', NAVY, 28)
    ap = I.at('slowly', .8)
    if ap > 0:
        g.arrow(370, 1080, lerp(370, 640, ap), 1080, '#FFFFFF', 8, 24)
    cp = I.at('cube', .5)
    if cp > 0:
        g.glow(760, 1070, 110, Y, .5 * cp)
        cube(g, 755, 1090, .95 * out_back(cp), seed=4)
        for k, (sx, sy) in enumerate(((690, 1020), (830, 1030), (840, 1110))):
            g.sparkle(sx, sy, 18 * out_back(clamp(cp * 2 - k * .3)), '#FFFFFF')


def s9(g, u, I):          # poop on rocks and logs sends messages
    panel_clip(g)
    bush_scene(g, I.t, 1020, dusk=False)
    rp = I.at('rocks', .5)
    if rp > 0:
        with sat(g, 250, 1050, out_back(rp)):
            rock(g, 0, 0, 220, 110)
            stack(g, 0, -110, (2, 1), .62, 1, seed=7)
    lp = I.at('logs', .5)
    if lp > 0:
        with sat(g, 720, 1060, out_back(lp)):
            log(g, 0, 0, 250, 42)
            stack(g, -10, -84, (2,), .62, 1, seed=9)
    wombat(g, 440, 1150, .7, I.t, d=-1, sniff=I.at('send', .5))
    mp = I.at('messages', .5)
    if mp > 0:
        with sat(g, 300, 700, out_back(mp)):
            g.rrect(-120, -50, 240, 100, 30); g.fill('#FFFFFF')
            g.poly([(-30, 46), (0, 46), (-34, 86)]); g.fill('#FFFFFF')
            g.text(0, 13, 'MY SPOT!', 34, NAVY)
    label(g, 700, 660, 'MESSAGE', mp, 230, Y)
    g.ctx.restore()


def slope(g, x0, y0, x1, y1, h=60):
    g.poly([(x0, y0), (x1, y1), (x1, y1 + h + (y0 - y1)), (x0, y0 + h)]); g.paint(g.vgrad(min(y0, y1), y0 + h, [(0, ROCK), (1, ROCK_D)]))


def s10(g, u, I):         # flat sides may stop the piles rolling away
    g.card(90, 580, 395, 580, '#0F2560', 30, border='#4A6AD0')
    g.card(495, 580, 395, 580, '#0F2560', 30, border='#4A6AD0')
    ang = math.atan2(60, 300)
    # left: a round pellet rolls off
    slope(g, 120, 900, 460, 960, 80)
    f = (I.t * .45) % 1
    rx = lerp(150, 520, f); ry = lerp(900, 960, f) - 34 + (max(0, rx - 460) / 60) ** 2 * 18
    g.ctx.save(); g.rrect(90, 580, 395, 580, 30); g.ctx.clip()
    with sat(g, rx, ry, 1, rot=f * 9):
        g.circle(0, 0, 34); g.paint(g.rgrad(-10, -10, 40, [(0, POO_L), (1, POO_D)]))
        g.ctx.move_to(-20, 0); g.ctx.line_to(20, 0); g.stroke(POO_D, 4)
    g.ctx.restore()
    # right: cubes sit still on the same slope
    slope(g, 525, 900, 865, 960, 80)
    with sat(g, 690, 930, 1, rot=ang):
        stack(g, 0, -2, (2, 1), .6, 1, seed=11)
    sp = I.at('rolling', .5)
    with sat(g, 287, 690, out_back(I.at('flat', .5))):
        g.pill(0, 0, 230, 64, '#FFFFFF', 'BALLS ROLL', RED, 30)
    with sat(g, 692, 690, out_back(I.at('stop', .5))):
        g.pill(0, 0, 230, 64, Y, 'CUBES STAY', NAVY, 30)
    if sp > 0:
        g.cross(287, 1080, 1.1 * out_back(sp), RED)
        g.check(692, 1080, 1.1 * out_back(sp), GREEN)


def s11(g, u, I):         # an Ig Nobel Prize in physics
    g.card(90, 580, 800, 580, '#0F2560', 36, border='#4A6AD0')
    R = random.Random(12)
    cf = I.at('won', .6)
    for k in range(30):
        f = (I.t * R.uniform(.2, .4) + R.random()) % 1
        x = R.uniform(120, 860); yy = lerp(600, 1150, f)
        with sat(g, x, yy, 1, rot=I.t * 3 + k, alpha=cf * .9):
            g.rrect(-8, -4, 16, 8, 2); g.fill(R.choice([Y, BLUE, GREEN, '#FF9AD5', '#FFFFFF']))
    # podium with a cube wearing a medal
    g.rrect(330, 1010, 220, 140, 14); g.paint(g.vgrad(1010, 1150, [(0, '#FFFFFF'), (1, '#C8D4EA')]))
    g.text(440, 1100, '1', 70, NAVY)
    cube(g, 430, 940, 1.6 * out_back(clamp(I.u * 3 + .3)), seed=6)
    mp = I.at('prize', .5)
    if mp > 0:
        with sat(g, 430, 900, out_back(mp)):
            g.ctx.move_to(-40, -60); g.ctx.line_to(0, 10); g.ctx.line_to(40, -60); g.stroke(RED, 10)
            g.circle(0, 30, 36); g.paint(g.rgrad(-8, 20, 40, [(0, '#FFF2A0'), (1, '#E0A800')]))
            g.star(0, 30, 20, '#FFFFFF', .8)
    label(g, 440, 650, 'IG NOBEL PRIZE', I.at('ig', .5), 340, Y)
    label(g, 440, 740, 'PHYSICS · 2019', I.at('physics', .5), 300, '#FFFFFF', NAVY, 32)
    mascots.draw(g, 'spark', 780, 1040, 120, I.t, 'wow')


def shape(g, kind, x, y, s, t, seed):
    with sat(g, x, y + 8 * math.sin(t * 2 + seed), s, rot=.15 * math.sin(t * 1.3 + seed)):
        grad = g.rgrad(-14, -14, 60, [(0, POO_T), (1, POO_D)])
        if kind == 'cube':
            cube(g, 0, 0, .7, seed=seed)
            return
        if kind == 'star':
            g.star(0, 0, 50, POO)
        elif kind == 'heart':
            g.ctx.move_to(0, 40); g.ctx.curve_to(-70, -10, -40, -60, 0, -26); g.ctx.curve_to(40, -60, 70, -10, 0, 40); g.paint(grad)
        elif kind == 'tri':
            g.poly([(0, -46), (46, 36), (-46, 36)]); g.paint(grad)
        else:
            g.circle(0, 0, 40); g.paint(grad)
        g.ellipse(-12, -16, 12, 5); g.fill('#FFFFFF', .25)


def s12(g, u, I):         # question: what shape would you pick?
    g.card(90, 580, 800, 580, '#0F2560', 36, border='#4A6AD0')
    items = (('cube', 230, 720), ('star', 750, 760), ('heart', 220, 1000), ('tri', 760, 1020), ('ball', 490, 1110))
    for k, (kind, x, y) in enumerate(items):
        shape(g, kind, x, y, out_back(clamp(I.u * 5 - k * .3)), I.t, k)
    mascots.draw(g, 'spark', CX, 900, 150, I.t, 'think')
    with sat(g, CX, 650, out_back(prog(u, .3, .8))):
        g.pill(0, 0, 300, 76, Y, 'YOUR PICK?', NAVY, 36)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12])}
