"""Mindblown Minute #2: Why your stomach growls. Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, out_back, prog, lerp, clamp, shade

CX = 490
Y = '#FFD700'
BLUE = '#5CE1FF'
PINK = '#FF8FA3'
PINK_D = '#C2456A'
SKIN = '#2E5BC4'
BODY = '#1C3F94'


# ------------------------------------------------------------------ helpers
def resample(pts, n):
    seg = [math.dist(a, b) for a, b in zip(pts, pts[1:])]
    tot = sum(seg) or 1
    out, i, acc = [], 0, 0.0
    for k in range(n):
        d = tot * k / (n - 1)
        while i < len(seg) - 1 and acc + seg[i] < d:
            acc += seg[i]; i += 1
        f = (d - acc) / (seg[i] or 1)
        a, b = pts[i], pts[i + 1]
        out.append((lerp(a[0], b[0], clamp(f)), lerp(a[1], b[1], clamp(f))))
    return out


def tube(g, pts, r, sq=0.0, phase=0.0, upto=1.0, n=140, col=PINK, dark=PINK_D, waves=3, glow=None):
    """A soft gut tube along pts; squeeze bands travel with phase."""
    P = resample(pts, n)
    m = max(2, int(n * clamp(upto)))
    rad = []
    for i in range(m):
        w = .5 + .5 * math.cos(math.tau * (i / n * waves - phase))
        rad.append(r * (1 - sq * w ** 8))
    if glow:
        for i in range(0, m, 8):
            g.glow(P[i][0], P[i][1], r * 2.4, glow, .18)
    for (x, y), rr in zip(P[:m], rad):
        g.circle(x, y, rr + 7)
    g.fill(dark)
    for (x, y), rr in zip(P[:m], rad):
        g.circle(x, y, rr)
    g.fill(col)
    for (x, y), rr in zip(P[:m], rad):
        g.circle(x - rr * .1, y - rr * .35, rr * .32)
    g.fill('#FFFFFF', .28)
    return P, rad


def stomach(g, x, y, s, t, face='smile', full=1.0, glow=0.0):
    """Friendly cartoon stomach, centre (x, y)."""
    pts = [(-40, -120), (30, -128), (98, -82), (112, 10), (72, 92), (-10, 122), (-100, 112), (-142, 70),
           (-120, 38), (-62, 56), (-12, 30), (-2, -22), (-32, -72)]
    with g.at(x, y, s):
        if glow:
            g.glow(0, 0, 240, Y, .45 * glow)
        g.ctx.move_to(-48, -110); g.ctx.line_to(-62, -220); g.stroke(PINK_D, 58)
        g.ctx.move_to(-48, -110); g.ctx.line_to(-62, -220); g.stroke(PINK, 42)
        g.smooth(pts, close=True)
        g.paint(g.rgrad(10, -40, 200, [(0, '#FFC9D3'), (.6, PINK), (1, '#E0607E')]), keep=True)
        g.stroke(PINK_D, 9)
        if full < 1:
            g.smooth([(p[0] * .7, p[1] * .7 + 10) for p in pts], close=True)
            g.fill('#FFFFFF', .12 * (1 - full))
        g.ellipse(50, -70, 28, 16); g.fill('#FFFFFF', .5)
        if face:
            for side in (-1, 1):
                if face == 'sleep':
                    g.ctx.arc(30 + side * 26, -10, 10, .15 * math.pi, .85 * math.pi); g.stroke('#5A1830', 5)
                else:
                    g.circle(30 + side * 26, -14, 9); g.fill('#3A0F22')
                    g.circle(33 + side * 26, -17, 3); g.fill('#FFFFFF')
            if face == 'wow':
                g.ellipse(30, 22, 12, 15); g.fill('#5A1830')
            elif face == 'growl':
                g.rrect(8, 12, 46, 20, 9); g.fill('#5A1830')
                for k in range(4):
                    g.poly([(12 + k * 11, 12), (17 + k * 11, 20), (22 + k * 11, 12)]); g.fill('#FFFFFF')
            else:
                g.ctx.arc(30, 10, 16, .15 * math.pi, .85 * math.pi); g.stroke('#5A1830', 5)
            for side in (-1, 1):
                g.ellipse(30 + side * 48, 6, 10, 6); g.fill('#FF5C7A', .5)


def waves_out(g, x, y, t, r0=90, n=3, col=Y, a=1.0, spread=1.0, speed=1.0):
    for k in range(n):
        ph = (t * .9 * speed + k / n) % 1
        rr = r0 + ph * 170 * spread
        for side in (-1, 1):
            g.ctx.new_sub_path()
            g.ctx.arc(x, y, rr, (-.35 if side > 0 else math.pi - .35), (.35 if side > 0 else math.pi + .35))
            g.stroke(col, 9, a * (1 - ph))


def torso(g, x, y, s=1.0, a=.95):
    """Soft blue silhouette bust: shoulders to hips. (x, y) = centre of belly."""
    with g.at(x, y, s, alpha=a):
        g.blob(0, -400, 78, SKIN)
        g.rrect(-34, -340, 68, 60, 20); g.fill(SKIN)
        g.ctx.move_to(-190, -170)
        g.ctx.curve_to(-190, -300, -120, -300, 0, -300)
        g.ctx.curve_to(120, -300, 190, -300, 190, -170)
        g.ctx.curve_to(190, -40, 160, 120, 140, 250)
        g.ctx.line_to(-140, 250)
        g.ctx.curve_to(-160, 120, -190, -40, -190, -170)
        g.ctx.close_path()
        g.paint(g.lgrad(-190, 0, 190, 0, [(0, shade(BODY, .15)), (1, shade(BODY, -.2))]))


def intestine_pts(x, y, s):
    pts = [(-150, -40), (150, -40), (150, 10), (-150, 10), (-150, 60), (150, 60), (150, 110), (-150, 110), (-150, 160), (120, 160)]
    return [(x + px * s, y + py * s) for px, py in pts]


def clock(g, x, y, r, hours, col='#FFFFFF'):
    g.circle(x, y, r + 10); g.fill('#0A2A6E')
    g.blob(x, y, r, col)
    for k in range(12):
        ang = k * math.tau / 12
        g.ctx.move_to(x + math.cos(ang) * r * .78, y + math.sin(ang) * r * .78)
        g.ctx.line_to(x + math.cos(ang) * r * .9, y + math.sin(ang) * r * .9)
    g.stroke('#06163F', max(2, r * .04))
    ha = -math.pi / 2 + hours * math.tau / 12
    ma = -math.pi / 2 + hours * math.tau
    g.ctx.move_to(x, y); g.ctx.line_to(x + math.cos(ha) * r * .5, y + math.sin(ha) * r * .5); g.stroke('#06163F', r * .08)
    g.ctx.move_to(x, y); g.ctx.line_to(x + math.cos(ma) * r * .75, y + math.sin(ma) * r * .75); g.stroke('#FF6B4A', r * .05)
    g.circle(x, y, r * .06); g.fill('#06163F')


def plate(g, x, y, s=1.0, crumbs=True):
    with g.at(x, y, s):
        g.shadow(0, 30, 190, 30, .3)
        g.ellipse(0, 0, 190, 64); g.fill('#E8EEFF')
        g.ellipse(0, -4, 140, 44); g.fill('#FFFFFF')
        g.ellipse(0, -4, 140, 44); g.stroke('#C9D4F2', 4)
        if crumbs:
            for k, (dx, dy) in enumerate(((-40, -8), (20, 4), (60, -14), (-10, 14), (35, -20))):
                g.circle(dx, dy, 6 + k % 3 * 2); g.fill('#E0A050')
        g.rrect(-235, -70, 14, 140, 7); g.fill('#C9D4F2')
        for k in range(3):
            g.rrect(-240 + k * 8, -110, 5, 44, 2); g.fill('#C9D4F2')
        g.rrect(222, -100, 18, 170, 9); g.fill('#C9D4F2')


def broom(g, x, y, s, rot=0.0):
    if s <= .01:
        return
    with g.at(x, y, s, rot=rot):
        g.rrect(-8, -200, 16, 200, 8); g.fill('#B07040')
        g.poly([(-50, 0), (50, 0), (70, 90), (-70, 90)]); g.fill('#FFD24A')
        for k in range(7):
            g.ctx.move_to(-55 + k * 18, 10); g.ctx.line_to(-62 + k * 21, 86)
        g.stroke('#C99A20', 4)
        g.rrect(-54, -6, 108, 18, 8); g.fill('#E0603A')


def bits(g, P, frac_list, kinds):
    for f, kind in zip(frac_list, kinds):
        i = int(clamp(f % 1, 0, .999) * (len(P) - 1))
        x, y = P[i]
        if kind == 'food':
            g.blob(x, y, 22, '#FFB347', outline='#B8651B', ow=4)
        elif kind == 'gas':
            g.circle(x, y, 26); g.fill('#FFFFFF', .55); g.circle(x - 8, y - 8, 8); g.fill('#FFFFFF', .9)
        else:
            g.droplet(x, y + 6, 18, BLUE)


def zoom_bg(g, t):
    """Close-up window behind the gut-tube shots, with a tiny stomach badge for context."""
    g.card(105, 730, 770, 300, '#0A2A6E', 60, border='#2F6BFF')
    g.glow(490, 880, 420, '#FF8FA3', .12)
    g.circle(820, 745, 62); g.fill('#03123A')
    g.circle(820, 745, 62); g.stroke('#2F6BFF', 6)
    stomach(g, 828, 760, .3, t, None)


H_PATH = [(225, 880), (400, 880), (580, 880), (755, 880)]


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: full plate + growling stomach + Spark
    torso(g, 620, 960, 1.0)
    stomach(g, 640, 900, .95, I.t, 'growl')
    waves_out(g, 640, 900, I.t + .5, r0=150, spread=.8)
    plate(g, 290, 1110, .7)
    g.text(290, 1040, 'FULL', 54, '#5CFF9D', outline='#03123A', ow=8)
    mascots.draw(g, 'spark', 230, 780, 200, I.t, 'wow')


def s1(g, u, I):          # not asking for food: speech bubble crossed out
    stomach(g, 330, 930, 1.25, I.t, 'smile')
    p = out_back(prog(u, .05, .45))
    with g.at(680, 700, p):
        g.rrect(-180, -110, 360, 200, 60); g.fill('#FFFFFF')
        g.poly([(-90, 80), (-150, 160), (-30, 86)]); g.fill('#FFFFFF')
        g.ellipse(0, -40, 90, 40); g.fill('#E8A33D')
        g.rrect(-95, -20, 190, 22, 10); g.fill('#5BBF4A')
        g.rrect(-90, 2, 180, 26, 12); g.fill('#7A3B1E')
        g.ellipse(0, 40, 90, 22); g.fill('#E8A33D')
    c = I.at('food', .4)
    if c > 0:
        with g.at(680, 690, out_back(c)):
            g.cross(0, 0, 3.2, '#FF4D6D')


def s2(g, u, I):          # one long muscular tube, drawn in
    pts = [(160, 600), (820, 600), (820, 760), (160, 760), (160, 920), (820, 920), (820, 1080), (240, 1080)]
    p = ease(prog(u, 0, 2.2))
    P, _ = tube(g, pts, 44, upto=p, glow=PINK)
    x, y = P[max(0, int(p * (len(P) - 1)) - 1)]
    g.glow(x, y, 120, Y, .5)
    m = I.at('muscular', .5)
    if m > 0:
        with g.at(490, 680, out_back(m)):
            g.pill(0, 0, 330, 80, Y, 'MUSCLE', '#0A1A40', 44)


def s3(g, u, I):          # squeezing waves travel along the tube
    zoom_bg(g, I.t)
    tube(g, H_PATH, 112, sq=.55 * ease(prog(u, 0, .6)), phase=u * .55, waves=1.6)
    for k in range(2):
        x = 200 + ((u * .55 / 1.6 + k / 1.6) % 1) * 600
        if 180 < x < 760:
            g.arrow(x - 70, 1060, x + 50, 1060, Y, 10, 30)
    w = I.at('waves', .4)
    if w > 0:
        with g.at(490, 640, out_back(w)):
            g.pill(0, 0, 320, 80, BLUE, 'SQUEEZE', '#06163F', 42)


def s4(g, u, I):          # food, liquid and gas pushed along
    zoom_bg(g, I.t)
    P, _ = tube(g, H_PATH, 112, sq=.4, phase=u * .55, waves=1.6)
    kinds = ['food', 'liquid', 'gas', 'food', 'gas', 'liquid']
    bits(g, P, [(u * .12 + k / 6) for k in range(6)], kinds)
    for stem, lab, col, x in (('food', 'FOOD', '#FFB347', 220), ('liquid', 'LIQUID', BLUE, 490), ('gas', 'GAS', '#FFFFFF', 760)):
        p = I.at(stem, .4)
        if p > 0:
            with g.at(x, 650, out_back(p)):
                g.pill(0, 0, 230, 76, col, lab, '#06163F', 40)


def s5(g, u, I):          # a squeezed gas bubble gurgles
    zoom_bg(g, I.t)
    sq = I.at('squeeze', .6)
    gp = I.at('gurgl', .3)
    tube(g, H_PATH, 118)
    r = lerp(100, 70, sq) * (1 - .6 * gp)
    g.circle(490, 880, r); g.fill('#FFFFFF', .6)
    g.circle(470, 850, r * .3); g.fill('#FFFFFF', .9)
    for side in (-1, 1):
        g.arrow(490 + side * 300, 720, 490 + side * lerp(200, 110, sq), 820, Y, 12, 34, a=.9)
    if gp > 0:
        for k in range(5):
            ang = -math.pi / 2 + (k - 2) * .42
            d = 150 + gp * 140
            g.circle(490 + math.cos(ang) * d, 880 + math.sin(ang) * d, 18 * (1 - gp * .5)); g.fill('#FFFFFF', .7 * (1 - gp * .6))
        with g.at(490, 640, out_back(gp)):
            g.text(0, 0, 'GLUG!', 120, Y, outline='#03123A', ow=12, shadow=6)


def s6(g, u, I):          # why louder when hungry? empty plate, Spark thinks
    plate(g, 640, 1100, .85, crumbs=False)
    stomach(g, 650, 800, .9, I.t, 'wow', full=0)
    waves_out(g, 650, 800, I.t, r0=130, spread=.6)
    mascots.draw(g, 'spark', 210, 960, 190, I.t, 'think')
    g.qmark(300, 660, 120, Y, a=.6 + .4 * math.sin(I.t * 4))


def s7(g, u, I):          # two hours with an empty stomach: clock spins
    p = I.at('two', 1.6)
    clock(g, 320, 840, 190, 12 + 2 * ease(p))
    stomach(g, 740, 860, lerp(.85, .62, I.at('empty', .8)), I.t, 'sleep', full=0)
    with g.at(320, 1110, out_back(I.at('hours', .4))):
        g.pill(0, 0, 260, 80, Y, '~2 hours', '#0A1A40', 42)


def s8(g, u, I):          # the cleanup wave sweeps through
    zoom_bg(g, I.t)
    tube(g, H_PATH, 112)
    c = I.at('cleanup', .3)
    x = lerp(200, 780, (u * .35) % 1)
    with g.clip_rect(0, 720, 1080, 320):
        g.glow(x, 880, 220, Y, .7 * c)
        g.ctx.rectangle(x - 40, 760, 80, 240); g.fill(Y, .35 * c)
    broom(g, x + 10, 920, .9 * c, rot=-.5 + .15 * math.sin(I.t * 8))
    for k in range(4):
        g.sparkle(x + 60 + k * 30, 800 + (k % 2) * 40, 14, '#FFFFFF', c * (.5 + .5 * math.sin(I.t * 6 + k)))
    with g.at(490, 640, out_back(I.at('wave', .4))):
        g.pill(0, 0, 380, 80, Y, 'CLEANUP WAVE', '#0A1A40', 40)


def s9(g, u, I):          # leftover bits pushed along and out
    zoom_bg(g, I.t)
    P, _ = tube(g, H_PATH, 112, sq=.35, phase=u * .55, waves=1.6)
    for k in range(7):
        f = (u * .16 + k / 7) % 1
        x, y = P[int(f * (len(P) - 1))]
        g.blob(x, y + 20 * math.sin(k * 2), 14 + k % 3 * 4, '#E0A050', outline='#8A5A20', ow=3)
    bx = lerp(260, 760, (u * .16) % 1) - 60
    broom(g, bx, 900, .75, rot=-.45 + .12 * math.sin(I.t * 8))
    with g.at(490, 650, out_back(I.at('leftover', .4))):
        g.pill(0, 0, 320, 80, '#E0A050', 'LEFTOVERS', '#06163F', 42)


def s10(g, u, I):         # no food to muffle: hollow stomach, sound bounces
    stomach(g, CX, 880, 1.45, I.t, 'wow', full=0)
    with g.at(CX, 880, 1.45):
        for k in range(3):
            ph = (I.t * .8 + k / 3) % 1
            g.circle(-20, 60, 20 + ph * 60); g.stroke(Y, 6, a=(1 - ph) * .9)
    with g.at(760, 1110, out_back(I.at('food', .4))):
        g.pill(0, 0, 300, 80, '#FF4D6D', 'NO FOOD', '#FFFFFF', 42)


def s11(g, u, I):         # rings out like a drum
    hit = I.at('drum', .25)
    x, y = CX, 900
    g.ellipse(x, y + 150, 250, 70); g.fill(PINK_D)
    g.rrect(x - 250, y, 500, 150, 10); g.paint(g.lgrad(x - 250, 0, x + 250, 0, [(0, '#E0607E'), (.5, PINK), (1, '#B03A5E')]))
    for k in range(6):
        g.ctx.move_to(x - 250 + k * 100, y + 10); g.ctx.line_to(x - 200 + k * 100, y + 140)
    g.stroke('#FFD700', 6)
    g.ellipse(x, y, 250, 70); g.fill('#FFE3E9')
    g.ellipse(x, y, 250, 70); g.stroke(PINK_D, 8)
    lift = 1 - hit if hit < 1 else .3 + .3 * math.sin(I.t * 10)
    for side in (-1, 1):
        with g.at(x + side * 90, y - 10, 1, rot=side * (.35 + .5 * lift)):
            g.rrect(-10, -260, 20, 260, 10); g.fill('#B07040')
            g.circle(0, -260, 24); g.fill('#FFE6C2')
    for k in range(3):
        ph = (I.t * 1.2 + k / 3) % 1
        g.ellipse(x, y, 250 + ph * 200, 70 + ph * 80); g.stroke(Y, 8, a=(1 - ph) * hit)
    stomach(g, 820, 650, .42, I.t, 'wow')


def s12(g, u, I):         # every one to two hours until you eat
    g.ctx.move_to(130, 960); g.ctx.line_to(870, 960); g.stroke('#FFFFFF', 6, .6)
    p = ease(prog(u, 0, 2.6))
    for k in range(4):
        x = 170 + k * 220
        if p * 4 > k:
            q = clamp(p * 4 - k)
            amp = 120 * out_back(q)
            g.ctx.move_to(x - 70, 960)
            g.ctx.curve_to(x - 35, 960, x - 30, 960 - amp, x, 960 - amp)
            g.ctx.curve_to(x + 30, 960 - amp, x + 35, 960, x + 70, 960)
            g.stroke(Y, 12)
            clock(g, x, 1080, 46, 1.5 + k * 1.5)
    e = I.at('eat', .4)
    if e > 0:
        with g.at(800, 690, out_back(e)):
            plate(g, 0, 0, .55)
    with g.at(330, 680, out_back(I.at('one', .4))):
        g.pill(0, 0, 330, 84, Y, '1 to 2 hrs', '#0A1A40', 44)


def s13(g, u, I):         # many rumbles aren't from the stomach
    torso(g, CX, 960, 1.0)
    p = I.at('stomach', .5)
    with g.at(0, 0, 1, alpha=lerp(1, .35, p)):
        stomach(g, CX + 20, 820, .55, I.t, 'wow')
    tube(g, intestine_pts(CX, 1000, .75), 18, sq=.3, phase=u * .6, waves=6, glow=Y if p > .5 else None)
    if p > 0:
        with g.at(CX + 260, 760, out_back(p)):
            g.text(0, 0, '?', 120, Y, outline='#03123A', ow=10)


def s14(g, u, I):         # the small intestine rumbles
    pts = [(170, 660), (810, 660), (810, 770), (170, 770), (170, 880), (810, 880), (810, 990), (170, 990), (170, 1100), (700, 1100)]
    P, _ = tube(g, pts, 38, sq=.4, phase=u * .8, waves=7, glow=PINK)
    for k in range(3):
        f = (u * .25 + k / 3) % 1
        x, y = P[int(f * (len(P) - 1))]
        waves_out(g, x, y, I.t + k * .3, r0=40, n=2, spread=.4, a=.8)
    with g.at(490, 570, out_back(I.at('small', .5))):
        g.pill(0, 0, 440, 76, BLUE, 'SMALL INTESTINE', '#06163F', 38)


def s15(g, u, I):         # it's housekeeping: stomach with a broom, sparkles
    hk = I.at('housekeeping', .6)
    stomach(g, CX - 60, 880, 1.15, I.t, 'smile', glow=hk)
    broom(g, CX + 230, 1030, .95, rot=-.35 + .2 * math.sin(I.t * 6))
    for k in range(6):
        ang = k * math.tau / 6 + I.t * .5
        g.sparkle(CX - 60 + math.cos(ang) * 250, 880 + math.sin(ang) * 210, 16, Y, (.6 + .4 * math.sin(I.t * 5 + k)) * max(hk, .3))
    h = I.at('hunger', .3)
    if h > 0 and hk < 1:
        with g.at(CX - 40, 620, out_back(h), alpha=1 - hk):
            g.text(0, 0, 'HUNGER?', 70, '#FFFFFF', outline='#03123A', ow=8)
            g.ctx.move_to(-170, -25); g.ctx.line_to(170, -25); g.stroke('#FF4D6D', 12)


def s16(g, u, I):         # question: when is yours loudest?
    for k, (x, lab) in enumerate(((210, 'MORNING'), (490, 'LUNCH'), (770, 'NIGHT'))):
        p = out_back(prog(u, .1 + k * .15, .5 + k * .15))
        with g.at(x, 760, p):
            g.card(-125, -150, 250, 300, '#0A2A6E', 36, border='#2F6BFF')
            if k == 0:
                g.sun(0, -40, 46, I.t)
            elif k == 1:
                clock(g, 0, -40, 56, 12)
            else:
                g.moon(0, -40, 46)
            g.text(0, 100, lab, 40, '#FFFFFF')
    mascots.draw(g, 'spark', CX, 1100, 170, I.t, 'think')
    g.qmark(CX + 120, 1020, 90, Y, a=.5 + .5 * math.sin(I.t * 4))


SHOTS = {i: f for i, f in enumerate((s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16))}
