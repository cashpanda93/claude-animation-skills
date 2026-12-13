"""Little Big Facts #13: sea stars have no brain. Sunny reef scenes. Visual zone y 520-1180, centre x 490."""
import math
import random

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, mix

CX = 490
NAVY = '#0B2A55'
YELLOW = '#FFD93D'
MINT = '#7FE0C2'
PINK = '#FF7FA8'
STAR, STAR_L, STAR_D, STAR_E = '#FF9A3C', '#FFC07A', '#E86F22', '#B8501A'
BUMP = '#FFE0A8'
EYE = '#E8303A'
WATER = '#3FA8F5'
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


# ------------------------------------------------------------------ setting
def coral(g, x, y, t, col, s=1.0):
    def branch(x0, y0, ang, ln, d):
        x1, y1 = x0 + math.cos(ang) * ln, y0 + math.sin(ang) * ln
        g.ctx.move_to(x0, y0); g.ctx.line_to(x1, y1); g.stroke(col, 16 * s * (d / 3 + .3))
        if d > 0:
            sw = math.sin(t * 1.2 + d) * .05
            branch(x1, y1, ang - .45 + sw, ln * .72, d - 1)
            branch(x1, y1, ang + .45 + sw, ln * .72, d - 1)
        else:
            g.circle(x1, y1, 10 * s); g.fill(col)
    branch(x, y, -math.pi / 2, 90 * s, 3)


def seagrass(g, x, y, t, n=4):
    for k in range(n):
        g.ctx.move_to(x + k * 14, y)
        for j in range(1, 7):
            g.ctx.line_to(x + k * 14 + math.sin(t * 1.5 + j * .7 + k) * 12, y - j * 28)
        g.stroke('#2FB37A', 10, .9)


def reef(g, t, top='#5FD8EE', bot='#2A86C8', floor_y=1170, deco=True):
    g.ctx.rectangle(-200, -200, 1480, 2320)
    g.paint(g.vgrad(0, 1500, [(0, top), (1, bot)]))
    for k in range(5):
        x0 = -80 + k * 240 + 30 * math.sin(t * .25 + k)
        g.poly([(x0, -100), (x0 + 100, -100), (x0 + 300, 1300), (x0 + 150, 1300)]); g.fill('#FFFFFF', .06)
    R = random.Random(13)
    for i in range(16):
        bx = R.uniform(20, 940); sp = R.uniform(40, 80)
        by = 1200 - ((t * sp + R.uniform(0, 800)) % 800)
        g.circle(bx + 8 * math.sin(t * 2 + i), by, R.uniform(4, 10)); g.stroke('#FFFFFF', 2.5, .5)
    g.ctx.move_to(-200, floor_y)
    for x in range(-200, 1300, 50):
        g.ctx.line_to(x, floor_y - 10 + 14 * math.sin(x * .012))
    g.ctx.line_to(1300, 2320); g.ctx.line_to(-200, 2320); g.ctx.close_path()
    g.paint(g.vgrad(floor_y - 20, 1600, [(0, '#F6DDA8'), (1, '#D8B070')]))
    R2 = random.Random(3)
    for i in range(26):
        g.circle(R2.uniform(-100, 1100), R2.uniform(floor_y + 20, 1500), R2.uniform(3, 7)); g.fill('#C99A58', .5)
    if deco:
        coral(g, 70, floor_y, t, '#FF8FB1')
        coral(g, 900, floor_y + 5, t + 1, '#B48CFF', .8)
        seagrass(g, 200, floor_y, t)
        seagrass(g, 760, floor_y, t + 2)


def snorkel_pip(g, x, y, size, t, pose='wave'):
    mascots.draw(g, 'pip', x, y, size, t, pose)
    s = size / 300
    g.rrect(x - 75 * s, y - 70 * s, 150 * s, 62 * s, 26 * s); g.fill('#BFEFFF', .55)
    g.rrect(x - 75 * s, y - 70 * s, 150 * s, 62 * s, 26 * s); g.stroke('#2F6FE0', 7 * s)
    g.ctx.move_to(x + 75 * s, y - 40 * s); g.ctx.line_to(x + 118 * s, y - 40 * s); g.ctx.line_to(x + 118 * s, y - 160 * s)
    g.stroke('#FFD93D', 14 * s)


# ------------------------------------------------------------------ the sea star
def arm_angles(n, rot, t, wig, lens):
    """Angle of each arm's centre line (with a gentle wiggle)."""
    return [rot + j * TAU / n + wig * .12 * math.sin(t * 2.2 + j * 1.3) for j in range(n)]


def star_outline(x, y, R, r_in, n=5, rot=-math.pi / 2, lens=None, t=0.0, wig=0.0, p=1.5, samples=300):
    pts = []
    for i in range(samples):
        a = TAU * i / samples
        rel = (a - rot) % TAU
        sec = TAU / n
        j = int(round(rel / sec)) % n
        d = rel - j * sec
        if d > math.pi:
            d -= TAU
        if d < -sec / 2:
            d += sec
        L = R * (lens[j] if lens else 1)
        f = max(0.0, math.cos(d * n / 2)) ** p
        rr = r_in + (L - r_in) * f
        aa = a + wig * .12 * math.sin(t * 2.2 + j * 1.3) * f
        pts.append((x + rr * math.cos(aa), y + rr * math.sin(aa)))
    return pts


def tip_pos(x, y, R, n, j, rot, lens, t, wig, k=.9):
    a = arm_angles(n, rot, t, wig, lens)[j]
    L = R * (lens[j] if lens else 1)
    return x + L * k * math.cos(a), y + L * k * math.sin(a)


def sea_star(g, x, y, R, t, n=5, rot=-math.pi / 2, lens=None, wig=0.0, col=STAR, col_l=STAR_L, col_d=STAR_D, edge=STAR_E,
             r_in=None, face=True, eyes=0.0, eye_glow=None, bumps=True, alpha=1.0, mood='smile', underside=False, feet_t=None):
    """A friendly cartoon sea star seen from above (or from below with underside=True).
    eyes 0..1 shows the red eye spots at the arm tips; eye_glow: list of 0..1 per arm."""
    r_in = r_in if r_in is not None else R * (.4 if n <= 6 else .5)
    pts = star_outline(x, y, R, r_in, n, rot, lens, t, wig)
    angs = arm_angles(n, rot, t, wig, lens)
    with g.at(0, 0, 1, alpha=alpha):
        g.poly([(px + 8, py + 14) for px, py in pts]); g.fill('#0B2A55', .18)
        g.poly(pts)
        g.paint(g.rgrad(x - R * .15, y - R * .2, R * 1.1, [(0, col_l), (.55, col), (1, col_d)]), keep=True)
        g.stroke(edge, max(3, R * .03))
        if underside:
            for j, a in enumerate(angs):
                L = R * (lens[j] if lens else 1)
                ca, sa = math.cos(a), math.sin(a)
                nx, ny = -sa, ca
                g.ctx.move_to(x + ca * r_in * .3, y + sa * r_in * .3); g.ctx.line_to(x + ca * L * .9, y + sa * L * .9)
                g.stroke(col_d, max(4, R * .09))
                m = int(L / (R * .055))
                for i in range(2, m):
                    f = i / m
                    rr = L * .92 * f
                    w = (1 - f * .6) * R * .07
                    for side in (-1, 1):
                        ph = (feet_t if feet_t is not None else t) * 4 - f * 9 + side * .6 + j
                        fr = R * (.022 + .012 * (.5 + .5 * math.sin(ph))) * (1 - f * .4)
                        px = x + ca * rr + nx * w * side
                        py = y + sa * rr + ny * w * side
                        g.circle(px, py, fr); g.fill('#FFF1E2')
            g.circle(x, y, r_in * .26); g.fill('#8A3A1A')
            g.circle(x, y, r_in * .14); g.fill('#5A2410')
        else:
            if bumps:
                for j, a in enumerate(angs):
                    L = R * (lens[j] if lens else 1)
                    ca, sa = math.cos(a), math.sin(a)
                    k = 0
                    rr = r_in * .55
                    while rr < L * .8:
                        w = R * .05 * (1 - rr / L * .5)
                        g.circle(x + ca * rr, y + sa * rr, w); g.fill(BUMP, .8)
                        rr += w * 2.6 + R * .02
                        k += 1
                for k in range(n):
                    a = rot + (k + .5) * TAU / n
                    g.circle(x + math.cos(a) * r_in * .55, y + math.sin(a) * r_in * .55, R * .035); g.fill(BUMP, .7)
            g.ellipse(x - R * .18, y - R * .26, R * .2, R * .07); g.fill('#FFFFFF', .25)
            if face:
                fs = R / 300
                ex = 38 * fs
                blink = (t * .9 + x * .001) % 3.7 < .12
                for sgn in (-1, 1):
                    if mood == 'happy' or blink:
                        g.ctx.new_path(); g.ctx.arc(x + sgn * ex, y - 12 * fs, 15 * fs, 1.1 * math.pi, 1.9 * math.pi); g.stroke('#3A2418', 7 * fs)
                    else:
                        g.ellipse(x + sgn * ex, y - 14 * fs, 13 * fs, 17 * fs); g.fill('#3A2418')
                        g.circle(x + sgn * ex - 4 * fs, y - 20 * fs, 5 * fs); g.fill('#FFFFFF')
                    g.ellipse(x + sgn * ex * 1.75, y + 14 * fs, 15 * fs, 9 * fs); g.fill(PINK, .5)
                if mood == 'oh':
                    g.ellipse(x, y + 26 * fs, 12 * fs, 14 * fs); g.fill('#7A3348')
                else:
                    g.ctx.new_path(); g.ctx.arc(x, y + 8 * fs, 22 * fs, .18 * math.pi, .82 * math.pi); g.stroke('#3A2418', 7 * fs)
            if eyes > 0:
                for j, a in enumerate(angs):
                    L = R * (lens[j] if lens else 1)
                    if lens and lens[j] < .8:
                        continue
                    ex, ey = x + math.cos(a) * L * .9, y + math.sin(a) * L * .9
                    gl = eye_glow[j] if eye_glow else 0
                    if gl > 0:
                        g.glow(ex, ey, R * .16, '#FFE070', .7 * gl)
                    g.circle(ex, ey, R * .035 * S(out_back(eyes))); g.fill(EYE)
                    g.circle(ex - R * .01, ey - R * .01, R * .012 * eyes); g.fill('#FFFFFF', .8)
    return pts


# ------------------------------------------------------------------ props
def brain_icon(g, x, y, s, a=1.0, no=1.0):
    """A soft pink cartoon brain inside a 'no' circle (no = 0..1 draws the slash)."""
    with g.at(x, y, s, alpha=a):
        g.circle(0, 0, 118); g.fill('#FFFFFF')
        for dx, dy, r in ((-42, -18, 44), (-10, -40, 46), (34, -28, 44), (50, 10, 40), (12, 26, 46), (-36, 24, 42)):
            g.circle(dx, dy, r)
        g.fill('#FFA8C4')
        for pts in (((-60, -10), (-40, -30), (-20, -6)), ((-8, -50), (6, -24), (-4, 0)), ((20, -10), (44, -26), (60, 0)), ((-30, 30), (-6, 14), (20, 34))):
            g.ctx.move_to(*pts[0]); g.ctx.curve_to(*pts[0], *pts[1], *pts[2]); g.stroke('#E0628C', 7)
        g.ctx.new_path(); g.ctx.arc(0, 0, 112, 0, TAU); g.stroke('#E8303A', 20)
        if no > 0:
            d = 80
            g.ctx.move_to(-d, -d); g.ctx.line_to(-d + 2 * d * no, -d + 2 * d * no); g.stroke('#E8303A', 20)


def shell(g, x, y, s, open_=0.0):
    """A blue mussel shell lying on the sand."""
    with g.at(x, y, s):
        g.ellipse(0, 10, 150, 26); g.fill('#0B2A55', .2)
        g.ctx.move_to(-150, 0); g.ctx.curve_to(-120, -110, 90, -120, 150, -20); g.ctx.curve_to(90, 10, -80, 20, -150, 0); g.ctx.close_path()
        g.paint(g.lgrad(-150, -100, 150, 0, [(0, '#4B5FA8'), (1, '#2A356E')]), keep=True); g.stroke('#1B2350', 6)
        for k in range(4):
            g.ctx.move_to(-130 + k * 10, -10); g.ctx.curve_to(-90 + k * 20, -70 + k * 12, 40 + k * 14, -80 + k * 14, 120 - k * 6, -18)
            g.stroke('#7E90D6', 4, .5)


def sun_rays(g, x, y, t, a=1.0, n=10, r0=70, r1=700):
    for k in range(n):
        ang = math.pi * .1 + k * math.pi * .8 / (n - 1) + .03 * math.sin(t + k)
        g.poly([(x, y), (x + math.cos(ang - .04) * r1, y + math.sin(ang - .04) * r1), (x + math.cos(ang + .04) * r1, y + math.sin(ang + .04) * r1)])
        g.fill('#FFF3B0', .28 * a)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: smiling sea star, no-brain sign, eye spots, Pip snorkelling
    reef(g, I.t)
    k = I.at('brain', .8, line=0) if I.line == 0 else 1
    glow = math.sin(math.pi * k)
    sea_star(g, 500, 1000, 280, I.t, wig=.6, eyes=1, eye_glow=[.6 + .4 * glow] * 5)
    g.glow(770, 610, 160, '#FFFFFF', .35 + .3 * glow)
    brain_icon(g, 770, 610, .88 * (1 + .05 * glow), no=1)
    for k2, (sx, sy) in enumerate(((620, 520), (900, 720), (650, 720))):
        g.sparkle(sx, sy + 6 * math.sin(I.t * 2 + k2), 18 + 6 * glow, '#FFFFFF')
    snorkel_pip(g, 190, 660, 230, I.t)


def s1(g, u, I):          # Pip dives in; the sea star waves an arm
    reef(g, I.t, '#7FE3F2', '#2C85C6')
    y = lerp(560, 820, ease(prog(u, 0, 1.4)))
    for k in range(8):
        ph = (I.t * .8 + k / 8) % 1
        g.circle(250 + 20 * math.sin(k), y - 150 - ph * 300, 8 + k % 3 * 4); g.stroke('#FFFFFF', 3, (1 - ph) * .8)
    lens = [1.0] * 5
    sea_star(g, 660, 1060, 210, I.t, rot=-math.pi / 2 + .5 * math.sin(I.t * 4) * .3, wig=1.4)
    snorkel_pip(g, 240, y, 330, I.t)
    bubble(g, 690, 760, 240, 90, 'HI PIP!', I.at('meet', .5), 44, tail=(1, 1))


def s2(g, u, I):          # all its parts work together like a team
    reef(g, I.t, '#6BDCF0', '#2A7FC0')
    x, y, R = CX, 840, 260
    wig = 1.2
    sea_star(g, x, y, R, I.t, wig=wig, mood='happy')
    angs = arm_angles(5, -math.pi / 2, I.t, wig, None)
    # glowing team signals: round the middle, then out along each arm
    p = I.at('instead', .6)
    if p > 0:
        rr = R * .22
        for k in range(6):
            a = I.t * 2 + k * TAU / 6
            g.circle(x + math.cos(a) * rr, y + math.sin(a) * rr, 9); g.fill(YELLOW, .9 * p)
        for j, a in enumerate(angs):
            for k in range(3):
                f = (I.t * .8 + k / 3 + j * .13) % 1
                r = lerp(rr, R * .85, f)
                g.circle(x + math.cos(a) * r, y + math.sin(a) * r, 11 * (1 - f * .5)); g.fill(YELLOW, .9 * p * (1 - f * .3))
    q = I.at('parts', .5)
    for j, a in enumerate(angs):
        hp = clamp(q * 1.6 - j * .15)
        if hp > 0:
            hx, hy = x + math.cos(a) * R * 1.12, y + math.sin(a) * R * 1.12
            with g.at(hx, hy, S(out_back(hp)) * .9):
                g.circle(0, 0, 34); g.fill('#FFFFFF')
                g.check(0, 0, .8, '#2FB37A')
    label(g, CX, 1190, 'TEAMWORK!', I.at('team', .5), 320, MINT, 44)


def s3(g, u, I):          # each arm has a tiny eye spot at the tip
    reef(g, I.t, '#5FD3EC', '#2480C2', deco=False)
    x, y, R = 450, 980, 340
    e = I.at('eye', .5)
    tips = [clamp((I.t - I.word('tip')) * 2 - j * .25) for j in range(5)]
    sea_star(g, x, y, R, I.t, wig=.4, eyes=max(e, .001), eye_glow=[ease_out(v) for v in tips])
    # magnifier on the top arm tip
    tx, ty = tip_pos(x, y, R, 5, 0, -math.pi / 2, None, I.t, .4)
    m = I.at('tiny', .5)
    if m > 0:
        mx, my, mr = 770, 640, 150
        with g.at(0, 0, 1, alpha=m):
            g.ctx.move_to(tx + 30, ty - 10); g.ctx.line_to(mx - mr * .9, my + 30); g.stroke('#FFFFFF', 5, .8, dash=[2, 14])
            g.circle(mx, my, mr); g.fill('#BFEFFF')
            g.ctx.save(); g.circle(mx, my, mr - 4); g.ctx.clip()
            with g.at(mx - tx * 3, my - ty * 3, 3):
                sea_star(g, x, y, R, I.t, wig=.4, eyes=1, eye_glow=[0] * 5, face=False)
            g.ctx.restore()
            g.ctx.new_path(); g.ctx.arc(mx, my, mr, 0, TAU); g.stroke(NAVY, 16)
            g.ctx.move_to(mx + mr * .7, my + mr * .7); g.ctx.line_to(mx + mr * 1.05, my + mr * 1.05); g.stroke(NAVY, 26)
    label(g, 760, 860, 'EYE SPOT', I.at('spot', .5), 260, YELLOW, 42)


def s4(g, u, I):          # the spots can tell light from dark
    reef(g, I.t, '#6FDCF2', '#2C86C6', deco=False)
    # dark half
    d = I.at('dark', .6)
    g.ctx.rectangle(CX + 10, -200, 1300, 2600); g.fill('#0B2A55', .55 * d)
    for k, (sx, sy) in enumerate(((700, 620), (850, 720), (760, 900), (900, 560))):
        g.sparkle(sx, sy, 14 * d * (.7 + .3 * math.sin(I.t * 3 + k)), '#FFFFFF')
    if d > 0:
        g.moon(820, 600, 50 * S(out_back(d)), '#F4F1DE')
    # light half
    l = I.at('light', .6)
    sun_rays(g, 40, 480, I.t, l)
    g.sun(100, 560, 70 * S(out_back(l)), I.t, '#FFE070') if l > 0 else None
    drift = -60 * ease(prog(u, .8, 3))
    sea_star(g, CX + drift, 960, 250, I.t, wig=.5, eyes=1, eye_glow=[l, l * .7, 0, 0, l * .9], rot=-math.pi / 2)
    label(g, 230, 800, 'LIGHT', l, 220, YELLOW, 44)
    label(g, 780, 820, 'DARK', d, 220, '#FFFFFF', 44, NAVY)


def s5(g, u, I):          # underneath: tube feet help it creep along
    reef(g, I.t, '#8EE6F4', '#3A92CE', deco=False)
    # aquarium-glass view from below
    x = lerp(330, 390, ease(prog(u, 0, 3.5)))
    sea_star(g, x, 920, 260, I.t, wig=.3, underside=True, rot=-math.pi / 2 + .2)
    for k in range(3):
        g.ctx.move_to(60 + k * 30, 520 + k * 60); g.ctx.line_to(180 + k * 30, 420 + k * 60); g.stroke('#FFFFFF', 8, .25)
    # inset: tube feet stepping, side view
    p = I.at('tube', .5)
    if p > 0:
        mx, my, mr = 780, 680, 145
        with g.at(mx, my, S(out_back(p))):
            g.circle(0, 0, mr); g.fill('#BFEFFF')
            g.ctx.save(); g.circle(0, 0, mr - 4); g.ctx.clip()
            g.ctx.rectangle(-mr, 60, 2 * mr, 200); g.fill('#E9C98A')
            g.ctx.rectangle(-mr, -mr, 2 * mr, mr * .75); g.paint(g.lgrad(0, -mr, 0, -40, [(0, STAR_D), (1, STAR)]))
            for k in range(7):
                fx = -126 + k * 42
                ph = I.t * 5 - k * .9
                sw = math.sin(ph) * 14
                lift = max(0, math.sin(ph + 1.6)) * 18
                g.ctx.move_to(fx, -40); g.ctx.curve_to(fx + sw * .3, 0, fx + sw, 30, fx + sw, 60 - lift); g.stroke('#FFE6CC', 16)
                g.ellipse(fx + sw, 60 - lift, 13, 6); g.fill('#FFF6EC')
            g.ctx.restore()
            g.ctx.new_path(); g.ctx.arc(0, 0, mr, 0, TAU); g.stroke(NAVY, 14)
    label(g, 780, 880, 'TUBE FEET', p, 270, MINT, 42)
    c = I.at('creep', .5)
    if c > 0:
        g.arrow(330, 1210, 330 + 240 * c, 1210, '#FFFFFF', 12, 34, c)


def s6(g, u, I):          # seawater instead of blood
    reef(g, I.t, '#5ED0EC', '#2179BE', deco=False)
    x, y, R = 520, 940, 290
    sea_star(g, x, y, R, I.t, wig=.3, alpha=.8, bumps=False, face=False, col='#FFC49A', col_l='#FFE6CF', col_d='#F5A06A', edge='#E07A3A')
    angs = arm_angles(5, -math.pi / 2, I.t, .3, None)
    w = I.at('seawater', .8)
    rr = R * .28
    g.ctx.new_path(); g.ctx.arc(x, y, rr, 0, TAU); g.stroke(WATER, 16, w)
    for j, a in enumerate(angs):
        ca, sa = math.cos(a), math.sin(a)
        g.ctx.move_to(x + ca * rr, y + sa * rr); g.ctx.line_to(x + ca * R * .86, y + sa * R * .86); g.stroke(WATER, 12, w)
        for k in range(3):
            f = (I.t * .6 + k / 3) % 1
            r = lerp(rr, R * .86, f)
            g.circle(x + ca * r, y + sa * r, 9); g.fill('#FFFFFF', .9 * w)
    for k in range(8):
        a = -I.t * 1.5 + k * TAU / 8
        g.circle(x + math.cos(a) * rr, y + math.sin(a) * rr, 7); g.fill('#FFFFFF', .9 * w)
    # a drop of seawater flows in
    d = I.at('sea', .6)
    if d > 0:
        dy = lerp(560, 600, .5 + .5 * math.sin(I.t * 2))
        g.droplet(190, dy, 46 * S(out_back(d)), WATER)
        g.arrow(240, 640, x - rr - 10, y - rr * .6, '#FFFFFF', 10, 30, d)
    label(g, 760, 600, 'SEAWATER!', I.at('instead', .5), 300, MINT, 42)


def s7(g, u, I):          # pushes its stomach outside its body to eat
    reef(g, I.t, '#6BDCF0', '#2A84C6')
    x, y = 480, 960
    shell(g, x, y + 70, 1.2)
    s = I.at('stomach', 1.2)
    if s > 0:
        r = 170 + 70 * s + 6 * math.sin(I.t * 3)
        pts = []
        for i in range(60):
            a = TAU * i / 60
            rr = r * (1 + .06 * math.sin(a * 5 + I.t * 2))
            pts.append((x + math.cos(a) * rr, y + 40 + math.sin(a) * rr * .55))
        g.smooth(pts, close=True); g.fill('#FFB3C7', .9, keep=True); g.stroke('#E0628C', 5, .9)
    sea_star(g, x, y, 260, I.t, wig=.2, mood='oh' if s > 0 else 'smile', rot=-math.pi / 2 + .05)
    label(g, 250, 620, 'TUMMY OUT!', I.at('stomach', .5), 320, PINK, 44, '#FFFFFF')
    yum = I.at('outside', .5)
    bubble(g, 780, 620, 200, 90, 'YUM!', yum, 46, tail=(-1, 1))


def s8(g, u, I):          # if it loses an arm, it can slowly grow a new one
    reef(g, I.t, '#74DFF2', '#2F8ACB')
    x, y, R = CX, 920, 290
    grow = ease(prog(I.t, I.word('slowly'), I.word('slowly') + 2.4))
    lens = [1, 1, .42 + .58 * grow, 1, 1]
    full = star_outline(x, y, R, R * .4, 5, -math.pi / 2, None, I.t, .2)
    g.poly(full); g.stroke('#FFFFFF', 6, .7 * (1 - grow), dash=[4, 18])
    sea_star(g, x, y, R, I.t, lens=lens, wig=.2, mood='happy' if grow > .9 else 'smile')
    tx, ty = tip_pos(x, y, R, 5, 2, -math.pi / 2, lens, I.t, .2, 1.0)
    if 0 < grow < 1 or I.at('new', .6) > 0:
        for k in range(3):
            a = I.t * 3 + k * TAU / 3
            g.sparkle(tx + math.cos(a) * 50, ty + math.sin(a) * 50, 16, '#FFFFFF')
    label(g, 230, 600, 'SLOWLY...', I.at('slowly', .5), 260, YELLOW, 42)
    label(g, 740, 600, 'A NEW ARM!', I.at('new', .5), 320, MINT, 44)


def s9(g, u, I):          # most have five arms, some twenty or even forty
    reef(g, I.t, '#66D8EF', '#2A80C2', deco=False)
    a5 = I.at('five', .5)
    a20 = I.at('twenty', .6)
    a40 = I.at('forty', .7)
    sea_star(g, 180, 820, 150 * S(out_back(max(a5, .001))), I.t, wig=.4)
    if a20 > 0:
        sea_star(g, 500, 950, 150 * S(out_back(a20)), I.t, n=20, wig=.3, col='#B07BE8', col_l='#D4B2FF', col_d='#8A55C8', edge='#6A3FA0',
                 r_in=150 * S(out_back(a20)) * .42, bumps=False)
    if a40 > 0:
        sea_star(g, 790, 790, 150 * S(out_back(a40)), I.t, n=40, wig=.2, col='#FF7FA8', col_l='#FFC2D6', col_d='#E0628C', edge='#B8456E',
                 r_in=150 * S(out_back(a40)) * .5, bumps=False)
    label(g, 180, 1020, '5', a5, 110, YELLOW, 54)
    label(g, 500, 1150, '20', a20, 130, MINT, 54)
    label(g, 790, 990, '40!', a40, 150, PINK, 54, '#FFFFFF')
    if a40 > 0:
        for k in range(4):
            a = I.t * 1.5 + k * TAU / 4
            g.sparkle(790 + math.cos(a) * 200, 790 + math.sin(a) * 200, 16 * a40, '#FFFFFF')


def s10(g, u, I):         # question: how many arms would you want?
    reef(g, I.t, '#7FE3F2', '#2C85C6')
    snorkel_pip(g, 220, 1010, 280, I.t, 'think')
    opts = [(5, STAR, STAR_L, STAR_D, STAR_E), (8, '#7FE0C2', '#BFF5E4', '#3FB896', '#2A8A70'), (12, '#FFD93D', '#FFF0A0', '#E8B020', '#B88810')]
    for k, (n, c, cl, cd, ce) in enumerate(opts):
        p = prog(u, .1 + k * .15, .45 + k * .15)
        if p <= 0:
            continue
        sx, sy = 690 + (k % 2) * 110 - 60, 600 + k * 220 + 8 * math.sin(I.t * 2 + k)
        R = 95 * S(out_back(p))
        sea_star(g, sx - 80, sy, R, I.t, n=n, wig=.6, col=c, col_l=cl, col_d=cd, edge=ce, r_in=R * (.4 if n <= 6 else .5), bumps=n <= 6,
                 face=True)
        label(g, sx + 90, sy, str(n) + '?', p, 120, '#FFFFFF', 46)
    g.qmark(430, 650, 110 * S(out_back(I.at('how', .5))), '#FFFFFF')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10])}
