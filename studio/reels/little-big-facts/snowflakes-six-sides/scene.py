"""Little Big Facts #18: snowflakes have six sides (water molecules link in rings of six; arms grow from six corners).
Winter sky over snowy hills. Visual zone y 520-1180, centre x 490."""
import math
import random

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, mix

CX = 490
NAVY = '#0B2A55'
YELLOW = '#FFD93D'
MINT = '#7FE0C2'
PINK = '#FF7FA8'
RED = '#FF6B6B'
WHITE = '#FFFFFF'
ICE = '#BFE8FF'
ICE_E = '#4E9BE0'
OXY = '#FF8C8C'
OXY_E = '#D9535F'
HYD = '#F7FAFF'
PINE = '#2F8F7A'
TAU = math.pi * 2


def S(v):
    """Keep a scale above zero: cairo cannot draw through a zero-scale matrix."""
    return max(.001, v)


def label(g, x, y, text, p, w=340, col=YELLOW, size=40, tcol=NAVY):
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p))):
        g.pill(0, 0, w, 80, col, text, tcol, size)


# ------------------------------------------------------------------ settings
def pine(g, x, y, h, col=PINE):
    """A little snowy pine tree, base at (x, y)."""
    g.rrect(x - h * .05, y - h * .16, h * .1, h * .18, 4); g.fill('#7A5236')
    for k in range(3):
        w = h * (.42 - k * .1)
        yb = y - h * (.12 + k * .26)
        yt = yb - h * .36
        g.poly([(x - w, yb), (x, yt), (x + w, yb)]); g.fill(mix(col, NAVY, .05 * k))
        g.poly([(x - w * .38, yt + h * .14), (x, yt), (x + w * .38, yt + h * .14), (x + w * .12, yt + h * .11),
                (x, yt + h * .16), (x - w * .14, yt + h * .11)])
        g.fill(WHITE, .95)


def mini_flake(g, x, y, r, rot=0.0, col=WHITE, a=1.0):
    """A tiny six-armed snowflake icon."""
    for k in range(6):
        ang = rot + k * TAU / 6
        ex, ey = x + math.cos(ang) * r, y + math.sin(ang) * r
        g.ctx.move_to(x, y); g.ctx.line_to(ex, ey)
        mx, my = x + math.cos(ang) * r * .55, y + math.sin(ang) * r * .55
        for sd in (-1, 1):
            g.ctx.move_to(mx, my)
            g.ctx.line_to(mx + math.cos(ang + sd * 1.0) * r * .3, my + math.sin(ang + sd * 1.0) * r * .3)
    g.stroke(col, max(1.5, r * .16), a)


def snowfall(g, t, n=46, seed=4, a=1.0, big=True):
    R = random.Random(seed)
    for i in range(n):
        x0, sp = R.uniform(-40, 1040), R.uniform(30, 70)
        y = (R.uniform(0, 1500) + t * sp) % 1500 + 60
        x = x0 + 22 * math.sin(t * .8 + i)
        if big and i % 4 == 0:
            mini_flake(g, x, y, R.uniform(10, 16), t * .5 + i, WHITE, .9 * a)
        else:
            g.circle(x, y, R.uniform(3, 6.5)); g.fill(WHITE, .85 * a)


def winter(g, t, top='#7EC8F7', bot='#DFF4FF', ground=1150, snow=True, trees=True, hill='#F4FBFF'):
    """A soft winter sky over snowy hills with little pine trees and falling snow."""
    g.ctx.rectangle(-200, -200, 1480, 2320)
    g.paint(g.vgrad(0, ground, [(0, top), (1, bot)]))
    # far hills
    g.ctx.move_to(-200, ground)
    for x in range(-200, 1301, 40):
        g.ctx.line_to(x, ground - 70 - 50 * math.sin(x * .006 + 1.2))
    g.ctx.line_to(1300, 2300); g.ctx.line_to(-200, 2300); g.ctx.close_path()
    g.fill(mix(hill, '#BFE3F5', .55))
    if trees:
        for (x, dy, h) in ((40, -60, 150), (150, -30, 120), (830, -70, 160), (930, -40, 120), (700, -20, 100)):
            pine(g, x, ground + dy, h)
    # near snow
    g.ctx.move_to(-200, ground + 30)
    for x in range(-200, 1301, 40):
        g.ctx.line_to(x, ground + 10 - 26 * math.sin(x * .009))
    g.ctx.line_to(1300, 2300); g.ctx.line_to(-200, 2300); g.ctx.close_path()
    g.paint(g.vgrad(ground - 40, 1700, [(0, hill), (1, '#D3EBF8')]))
    for k in range(5):
        g.ellipse(80 + k * 220, ground + 110 + (k % 2) * 50, 100, 14); g.fill('#BFE0F3', .6)
    if snow:
        snowfall(g, t)


# ------------------------------------------------------------------ snowflakes
KINDS = {
    # arm width, branch list (pos, length, angle), tip plate size, centre plate size
    'stellar': (.075, [(.34, .26, 1.05), (.56, .30, 1.05), (.76, .18, 1.05)], .0, .24),
    'fern': (.06, [(.26, .16, .95), (.38, .22, .95), (.50, .24, .95), (.62, .22, .95), (.74, .17, .95), (.86, .1, .95)], .0, .2),
    'star': (.12, [], .13, .26),
    'plate': (.10, [(.55, .14, 1.05)], .11, .44),
}


def _hex(g, x, y, r, rot=0.0):
    g.poly([(x + math.cos(rot - math.pi / 2 + k * TAU / 6) * r, y + math.sin(rot - math.pi / 2 + k * TAU / 6) * r) for k in range(6)])


def flake(g, x, y, r, rot=0.0, grow=1.0, kind='stellar', col=WHITE, edge=ICE_E, glass=False, tips=0.0):
    """A six-armed snowflake. Arms point up (and every 60 degrees), growing out from the six corners of
    the centre plate. grow 0..1 grows the arms and side branches. tips: glow at the six arm tips."""
    aw, branches, tip, plate = KINDS[kind]
    cp = r * plate
    L = r * grow
    w = r * aw

    def segs():
        out = []
        if L > cp:
            for k in range(6):
                a = rot - math.pi / 2 + k * TAU / 6
                ca, sa = math.cos(a), math.sin(a)
                out.append(((x + ca * cp * .5, y + sa * cp * .5), (x + ca * L, y + sa * L)))
                for (pos, blen, bang) in branches:
                    if grow <= pos:
                        continue
                    bl = blen * r * clamp((grow - pos) / .22)
                    px, py = x + ca * pos * r, y + sa * pos * r
                    for sd in (-1, 1):
                        out.append(((px, py), (px + math.cos(a + sd * bang) * bl, py + math.sin(a + sd * bang) * bl)))
        return out

    cx = g.ctx
    ss = segs()
    tipr = r * tip * clamp((grow - .8) / .2) if tip else 0
    if glass:
        for (p0, p1) in ss:
            cx.move_to(*p0); cx.line_to(*p1)
        g.stroke(WHITE, w + 8, .9)
        for (p0, p1) in ss:
            cx.move_to(*p0); cx.line_to(*p1)
        g.stroke('#9FD4F5', w - 2, .55)
        _hex(g, x, y, cp, rot); g.fill('#CFEFFF', .35, keep=True); g.stroke(WHITE, 6, .95)
        return
    # outline pass, then fill pass
    for (p0, p1) in ss:
        cx.move_to(*p0); cx.line_to(*p1)
    g.stroke(edge, w + r * .05)
    if tipr > 0:
        for k in range(6):
            a = rot - math.pi / 2 + k * TAU / 6
            _hex(g, x + math.cos(a) * L, y + math.sin(a) * L, tipr + r * .025, rot); g.fill(edge)
    _hex(g, x, y, cp + r * .025, rot); g.fill(edge)
    for (p0, p1) in ss:
        cx.move_to(*p0); cx.line_to(*p1)
    g.stroke(col, w)
    if tipr > 0:
        for k in range(6):
            a = rot - math.pi / 2 + k * TAU / 6
            _hex(g, x + math.cos(a) * L, y + math.sin(a) * L, tipr, rot); g.fill(col)
    _hex(g, x, y, cp, rot)
    g.paint(g.rgrad(x - cp * .3, y - cp * .3, cp * 1.4, [(0, WHITE), (1, ICE)]))
    _hex(g, x, y, cp * .62, rot); g.stroke(edge, max(2, r * .012), .45)
    for k in range(6):
        a = rot - math.pi / 2 + k * TAU / 6
        cx.move_to(x, y); cx.line_to(x + math.cos(a) * cp * .62, y + math.sin(a) * cp * .62)
    g.stroke(edge, max(2, r * .01), .3)
    if tips > 0:
        for k in range(6):
            a = rot - math.pi / 2 + k * TAU / 6
            g.sparkle(x + math.cos(a) * L, y + math.sin(a) * L, r * .09 * tips, YELLOW, tips)


def ice_plate(g, x, y, r, rot=0.0):
    """A small six-sided ice crystal (a hexagonal plate) seen from above."""
    _hex(g, x, y, r + 8, rot); g.fill(ICE_E)
    _hex(g, x, y, r, rot)
    g.paint(g.lgrad(x - r, y - r, x + r, y + r, [(0, WHITE), (.6, ICE), (1, '#9FD4F5')]))
    _hex(g, x, y, r * .7, rot); g.stroke(ICE_E, 4, .35)
    g.ctx.move_to(x - r * .5, y - r * .45); g.ctx.line_to(x - r * .15, y - r * .62); g.stroke(WHITE, 10, .8)


def corner_xy(x, y, r, k, rot=0.0):
    a = rot - math.pi / 2 + k * TAU / 6
    return x + math.cos(a) * r, y + math.sin(a) * r


def badge(g, x, y, r, n, p, pulse=0.0, col=YELLOW):
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p)) * (1 + .3 * pulse)):
        if pulse > 0:
            g.glow(0, 0, r * 2.2, YELLOW, .55 * pulse)
        g.circle(0, 0, r + 6); g.fill(NAVY)
        g.circle(0, 0, r); g.fill(col)
        g.text(0, r * .4, str(n), r * 1.15, NAVY)


# ------------------------------------------------------------------ molecules
def molecule(g, x, y, s, rot=0.0, face=True, tint=0.0, a=1.0):
    """A cute water molecule: a big oxygen ball with two small hydrogen 'ears'."""
    with g.at(x, y, s, rot=rot, alpha=a):
        for sd in (-1, 1):
            hx, hy = math.sin(sd * .91) * 48, -math.cos(sd * .91) * 48
            g.circle(hx, hy, 25); g.fill('#9AB3CC')
            g.circle(hx, hy, 21); g.paint(g.rgrad(hx - 6, hy - 6, 26, [(0, WHITE), (1, mix(HYD, ICE, .6 + .4 * tint))]))
        g.circle(0, 0, 44); g.fill(mix(OXY_E, ICE_E, tint))
        g.circle(0, 0, 40); g.paint(g.rgrad(-12, -14, 54, [(0, mix('#FFB8B8', WHITE, tint * .5)), (1, mix(OXY, '#8FC4F0', tint))]))
        g.ellipse(-14, -18, 10, 6); g.fill(WHITE, .6)
        if face:
            for sd in (-1, 1):
                g.circle(sd * 13, -2, 5.5); g.fill(NAVY)
                g.circle(sd * 13 - 1.5, -4, 2); g.fill(WHITE)
                g.ellipse(sd * 25, 10, 7, 4.5); g.fill(PINK, .7)
            g.ctx.new_sub_path(); g.ctx.arc(0, 8, 9, .25, math.pi - .25); g.stroke(NAVY, 4)


def link(g, x0, y0, x1, y1, p, col=YELLOW, w=9):
    """A 'holding hands' bond, drawn from both ends toward the middle."""
    if p <= 0:
        return
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    g.ctx.move_to(x0, y0); g.ctx.line_to(lerp(x0, mx, p), lerp(y0, my, p))
    g.ctx.move_to(x1, y1); g.ctx.line_to(lerp(x1, mx, p), lerp(y1, my, p))
    g.stroke(col, w)


def honeycomb(R, rings):
    """Cells (pointy-top hexagons of radius R) out to `rings`; returns cells as (cx, cy, ring, vertices)."""
    cells = []
    dirs = [(1, 0), (1, -1), (0, -1), (-1, 0), (-1, 1), (0, 1)]
    for q in range(-rings, rings + 1):
        for r_ in range(-rings, rings + 1):
            ring = max(abs(q), abs(r_), abs(-q - r_))
            if ring > rings:
                continue
            cx = math.sqrt(3) * R * (q + r_ / 2)
            cy = 1.5 * R * r_
            vs = [(cx + math.cos(-math.pi / 2 + k * TAU / 6) * R, cy + math.sin(-math.pi / 2 + k * TAU / 6) * R) for k in range(6)]
            cells.append((cx, cy, ring, vs))
    return cells


def magnifier(g, x, y, r, col=WHITE):
    g.ctx.move_to(x + r * .72, y + r * .72); g.ctx.line_to(x + r * 1.15, y + r * 1.15); g.stroke('#7A5236', 34)
    g.circle(x, y, r + 8); g.stroke(col, 18)


def cloud_big(g, x, y, s, col=WHITE, a=1.0, face=False, t=0.0):
    for dx, dy, r in ((-230, 30, 110), (-110, -40, 150), (40, -70, 170), (190, -20, 140), (290, 40, 100), (0, 50, 160)):
        g.circle(x + dx * s, y + dy * s, r * s)
    g.fill(col, a)
    if face:
        for sd in (-1, 1):
            g.ctx.new_sub_path(); g.ctx.arc(x + sd * 50 * s, y + 10 * s, 14 * s, math.pi + .3, TAU - .3); g.stroke(NAVY, 7 * s, .8)
            g.ellipse(x + sd * 95 * s, y + 40 * s, 22 * s, 13 * s); g.fill(PINK, .5)
        g.ctx.new_sub_path(); g.ctx.arc(x, y + 40 * s, 22 * s, .3, math.pi - .3); g.stroke(NAVY, 7 * s, .8)


def thermometer(g, x, y, s, level=.2):
    with g.at(x, y, s):
        g.rrect(-26, -200, 52, 260, 26); g.fill(NAVY)
        g.rrect(-18, -192, 36, 244, 18); g.fill(WHITE)
        g.circle(0, 70, 46); g.fill(NAVY)
        g.circle(0, 70, 38); g.fill('#5CC8FF')
        h = 230 * level
        g.rrect(-10, 50 - h, 20, h + 20, 10); g.fill('#5CC8FF')
        for k in range(5):
            g.ctx.move_to(18, -160 + k * 40); g.ctx.line_to(34, -160 + k * 40)
        g.stroke(NAVY, 5)
        mini_flake(g, 0, -260, 36, 0, '#5CC8FF')


# ------------------------------------------------------------------ Pip with a scarf
def pip_scarf(g, x, y, size, t, pose='wave', look=(0, 0)):
    mascots.draw(g, 'pip', x, y, size, t, pose, look=look)
    s = size / 300
    dy = abs(math.sin(t * 3)) * -10 * s if pose in ('wave', 'wow') else math.sin(t * 2.2) * 5 * s
    rot = math.sin(t * 1.6) * .05 + (.15 if pose == 'think' else 0)
    with g.at(x, y + dy, 1, rot=rot):
        # hanging end
        with g.at(46 * s, 70 * s, 1, rot=-.18 + .06 * math.sin(t * 2)):
            g.rrect(-15 * s, 0, 30 * s, 86 * s, 10 * s); g.fill('#E2474F')
            for k in range(2):
                g.rrect(-15 * s, (22 + k * 28) * s, 30 * s, 9 * s, 3 * s); g.fill(WHITE, .9)
            for k in range(4):
                g.ctx.move_to((-11 + k * 7.5) * s, 86 * s); g.ctx.line_to((-11 + k * 7.5) * s, 100 * s)
            g.stroke('#E2474F', 4 * s)
        g.ctx.move_to(-78 * s, 46 * s); g.ctx.curve_to(-40 * s, 92 * s, 40 * s, 92 * s, 78 * s, 46 * s)
        g.stroke('#E2474F', 30 * s)
        g.ctx.move_to(-78 * s, 46 * s); g.ctx.curve_to(-40 * s, 92 * s, 40 * s, 92 * s, 78 * s, 46 * s)
        g.stroke(WHITE, 30 * s, .9, cap=0, dash=[9 * s, 24 * s])
        # redraw Pip's paw over the scarf
        if pose == 'wave':
            mascots._arm_wave(g, 70 * s, 80 * s, s, t, '#E5661A', 1)
        elif pose == 'think':
            g.ctx.move_to(-60 * s, 90 * s); g.ctx.curve_to(-50 * s, 60 * s, -10 * s, 70 * s, -5 * s, 45 * s); g.stroke('#E5661A', 16 * s)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: a giant snowflake with numbered arm tips, Pip in a scarf
    winter(g, I.t)
    fx, fy, fr = 440, 850, 250
    g.glow(fx, fy, 420, WHITE, .55)
    rot = .04 * math.sin(I.t * .7)
    flake(g, fx, fy, fr, rot, 1.0, 'stellar')
    ts = I.word('six', line=0) if I.line == 0 else -99
    for k in range(6):
        bx, by = corner_xy(fx, fy, fr + 44, k, rot)
        f = clamp((I.t - ts - k * .12) / .35)
        badge(g, bx, by, 32, k + 1, 1, math.sin(math.pi * f) if 0 < f < 1 else 0)
    pip_scarf(g, 830, 1070, 210, I.t, 'wave', look=(-.6, -.3))


def s1(g, u, I):          # Pip waves in; big flakes drift down
    winter(g, I.t, top='#8CCFF8', bot='#E6F6FF')
    for k, (x0, r, kind) in enumerate(((160, 70, 'star'), (820, 90, 'stellar'), (700, 55, 'plate'))):
        y = 520 + ((I.t * 40 + k * 230) % 520)
        flake(g, x0 + 30 * math.sin(I.t + k), y, r, I.t * .4 + k, 1, kind)
    px = lerp(-120, CX, ease_out(prog(u, 0, 1.0)))
    pip_scarf(g, px, 920 + 14 * math.sin(I.t * 1.5), 400, I.t, 'wave', look=(.3, -.4))
    qp = I.at('why', .5)
    if qp > 0:
        g.qmark(800, 740, 190 * S(out_back(qp)), YELLOW)


def s2(g, u, I):          # water is made of teeny tiny molecules: a magnifier over a snowflake
    winter(g, I.t, top='#A6DBFA', bot='#E9F7FF', trees=False)
    flake(g, 260, 800, 190, .1 * math.sin(I.t * .6), 1, 'fern')
    mp = I.at('teeny', .7)
    lx, ly, lr = lerp(1200, 640, ease_out(prog(u, 0, .9))), 800, 230
    g.ctx.save(); g.circle(lx, ly, lr); g.ctx.clip()
    g.circle(lx, ly, lr); g.paint(g.rgrad(lx, ly, lr, [(0, '#F2FBFF'), (1, '#CDEBFF')]))
    R = random.Random(9)
    for i in range(7):
        ox, oy = R.uniform(-170, 170), R.uniform(-170, 170)
        jx, jy = 14 * math.sin(I.t * 2.4 + i * 1.7), 14 * math.cos(I.t * 2.1 + i)
        molecule(g, lx + ox + jx, ly + oy + jy, .72 * S(out_back(clamp(mp * 1.5 - i * .08))), .6 * math.sin(I.t * 1.3 + i))
    g.ctx.restore()
    magnifier(g, lx, ly, lr)
    label(g, CX, 1170, 'MOLECULES', I.at('molecules', .5), 320, YELLOW, 42)


def s3(g, u, I):          # high in a cold cloud they hold hands and freeze
    winter(g, I.t, top='#5E8FD8', bot='#B9D7F2', snow=False, trees=False, hill='#E3F1FA')
    cloud_big(g, CX - 40, 640, 1.0, '#F4F9FF', .97, face=True)
    thermometer(g, 860, 840, .75, .18)
    hp = I.at('hands', .7)
    fz = I.at('freeze', .8)
    pos = []
    R = random.Random(21)
    for k in range(6):
        wx = R.uniform(160, 720) + 60 * math.sin(I.t * 1.1 + k * 2)
        wy = R.uniform(820, 1080) + 50 * math.cos(I.t * 1.3 + k)
        tx, ty = 150 + k * 112, 950 + (40 if k % 2 else -40)
        e = ease(hp)
        pos.append((lerp(wx, tx, e) + 4 * math.sin(I.t * 9 + k) * (1 - fz), lerp(wy, ty, e)))
    for k in range(5):
        link(g, *pos[k], *pos[k + 1], clamp(hp * 1.4 - .3), YELLOW)
    for k, (px, py) in enumerate(pos):
        molecule(g, px, py, .68, (-.4 if k % 2 else .4) * (1 - fz) + .3 * math.sin(I.t * 2 + k) * (1 - hp), tint=fz)
    if fz > 0:
        g.glow(CX, 950, 520, '#CFEFFF', .35 * fz)
        for k in range(8):
            g.sparkle(140 + k * 95, 860 + 120 * ((k * 37) % 3) / 2, 16 * fz * (.7 + .3 * math.sin(I.t * 4 + k)), WHITE)
    label(g, 330, 1170, 'HOLD HANDS', hp, 300, YELLOW, 40)
    label(g, 700, 1170, 'BRRR!', fz, 200, WHITE, 42)


def s4(g, u, I):          # rings of six, like a honeycomb
    winter(g, I.t, top='#8CCFF8', bot='#E6F6FF', snow=False)
    g.card(70, 560, 850, 560, '#EAF6FF', 44)
    g.ctx.save(); g.rrect(70, 560, 850, 560, 44); g.ctx.clip()
    ox, oy, R = CX, 830, 118
    rp = I.at('link', 1.0)
    hc = I.at('honeycomb', 1.0)
    cells = honeycomb(R, 2)
    # links first, then molecules on top
    seen = set()
    mols = []
    for (cx, cy, ring, vs) in cells:
        if ring == 0:
            p = rp
        else:
            p = clamp(hc * 2.2 - (ring - 1) * .9)
        if p <= 0:
            continue
        if ring == 0 and p > .9:
            _hex(g, ox + cx, oy + cy, R * .9); g.fill(YELLOW, .28 * clamp((p - .9) * 10))
        for k in range(6):
            a, b = vs[k], vs[(k + 1) % 6]
            key = tuple(sorted(((round(a[0]), round(a[1])), (round(b[0]), round(b[1])))))
            if key in seen:
                continue
            seen.add(key)
            link(g, ox + a[0], oy + a[1], ox + b[0], oy + b[1], clamp(p * 1.6 - .5), YELLOW, 8)
        for k, (vx, vy) in enumerate(vs):
            key = (round(vx), round(vy))
            if key in [m[0] for m in mols]:
                continue
            if ring == 0:
                ang = -math.pi / 2 + k * TAU / 6
                fx, fy = vx + math.cos(ang) * 260, vy + math.sin(ang) * 260
                e = ease_out(p)
                mols.append((key, lerp(fx, vx, e), lerp(fy, vy, e), 1, ang + math.pi / 2))
            else:
                mols.append((key, vx, vy, out_back(clamp(p * 1.4)), math.atan2(vy, vx) + math.pi / 2))
    for (key, mx, my, sc, ang) in mols:
        molecule(g, ox + mx, oy + my, .5 * S(sc), ang + .08 * math.sin(I.t * 2 + mx), face=True)
    g.ctx.restore()
    label(g, CX, 1170, 'RINGS OF 6', rp, 300, YELLOW, 42)


def s5(g, u, I):          # a tiny ice crystal starts with six corners
    winter(g, I.t, top='#9ED5F8', bot='#EAF7FF', trees=False)
    cloud_big(g, 160, 600, .55, WHITE, .9)
    cloud_big(g, 860, 660, .45, WHITE, .85)
    sp = I.at('tiny', .6)
    # the real-size speck and a zoom
    g.sparkle(160, 1060, 14 * sp + 4, '#5CC8FF')
    if sp > 0:
        g.ctx.move_to(172, 1050); g.ctx.line_to(330, 960); g.stroke(NAVY, 4, .35 * sp, dash=[10, 10])
    cp = I.at('crystal', .7)
    x, y, r = 520, 820, 220
    with g.at(x, y, S(out_back(cp)), rot=.05 * math.sin(I.t)):
        g.glow(0, 0, r * 1.7, WHITE, .5)
        ice_plate(g, 0, 0, r)
    ts = I.word('starts')
    for k in range(6):
        bx, by = corner_xy(x, y, r + 36, k, .05 * math.sin(I.t))
        badge(g, bx, by, 30, k + 1, ease_out(clamp((I.t - ts - k * .16) / .3)))
    label(g, CX, 1170, '6 CORNERS', I.at('six', .5), 300, YELLOW, 42)


def s6(g, u, I):          # more water sticks on and the corners grow into arms
    winter(g, I.t, top='#8FCBF5', bot='#E2F4FF', trees=False)
    x, y, r = CX, 820, 300
    gp = ease(prog(I.t, I.word('sticks'), I.word('arms') + .4))
    gr = lerp(.22, 1.0, gp)
    # water vapour drifting in toward the corners
    R = random.Random(5)
    for i in range(36):
        k = i % 6
        a = -math.pi / 2 + k * TAU / 6 + R.uniform(-.35, .35)
        f = (I.t * .45 + R.random()) % 1
        d = lerp(r * 1.25, r * gr * .95, ease(f))
        g.circle(x + math.cos(a) * d, y + math.sin(a) * d, 7); g.fill('#5CC8FF', .7 * math.sin(math.pi * f))
    ap = I.at('arms', .8)
    g.glow(x, y, 380, WHITE, .4 + .3 * ap)
    flake(g, x, y, r, .03 * math.sin(I.t * .8), gr, 'stellar', tips=math.sin(math.pi * clamp(ap)) if ap < 1 else 0)
    label(g, CX, 1170, 'SIX ARMS!', ap, 260, YELLOW, 42)


def s7(g, u, I):          # all six arms grow in the same cold air, so they look alike
    winter(g, I.t, top='#7FB8F0', bot='#D9EEFF', trees=False)
    x, y, r = CX, 850, 270
    # soft air streams sweeping across the whole flake
    sp = I.at('same', .8)
    for k in range(4):
        yy = 640 + k * 140
        g.ctx.new_sub_path()
        for i in range(0, 1101, 20):
            xx = i - 50
            g.ctx.line_to(xx, yy + 24 * math.sin(xx / 90 - I.t * 3 + k))
        g.stroke((MINT, '#C9B8FF', MINT, '#C9B8FF')[k], 14, .45 * clamp(.3 + sp))
    lk = I.at('look', .9)
    flake(g, x, y, r, I.t * .15, 1.0, 'stellar', tips=math.sin(math.pi * clamp(lk)) if lk < 1 else 0)
    if lk > 0:
        for k in range(6):
            bx, by = corner_xy(x, y, r + 50, k, I.t * .15)
            g.check(bx, by, .8 * S(out_back(clamp(lk * 1.3))), '#2FBF71')
    label(g, CX, 560, 'SAME COLD AIR', sp, 360, WHITE, 38)
    label(g, CX, 1170, 'LOOK ALIKE', lk, 300, YELLOW, 42)


def s8(g, u, I):          # each flake drifts its own way, so most look a bit different
    winter(g, I.t, top='#8CCFF8', bot='#E6F6FF')
    cloud_big(g, CX, 590, .75, WHITE, .97, face=True)
    dp = I.at('drifts', 1.2)
    spots = ((210, 960, 'fern', 0), (CX, 1010, 'star', 1), (770, 960, 'plate', 2))
    for (fx, fy, kind, k) in spots:
        # dotted wiggly path from the cloud
        n = 30
        g.ctx.new_sub_path()
        for i in range(int(n * clamp(dp * 1.3 - k * .15)) + 1):
            f = i / n
            px = lerp(CX + (k - 1) * 90, fx, f) + 50 * math.sin(f * 7 + k * 2) * (1 - f)
            py = lerp(680, fy - 130, f)
            g.ctx.line_to(px, py)
        g.stroke(NAVY, 5, .35, dash=[2, 14])
        fp = clamp(dp * 1.6 - .5 - k * .25)
        if fp > 0:
            with g.at(fx, fy, S(out_back(fp))):
                g.circle(0, 0, 128); g.fill(NAVY)
                g.circle(0, 0, 118); g.fill('#DCF1FF')
                flake(g, 0, 0, 100, .2 * math.sin(I.t * .7 + k), 1.0, kind)
    label(g, CX, 1170, 'ONE OF A KIND', I.at('most', .5), 340, YELLOW, 40)


def s9(g, u, I):          # snowflakes are clear like glass; lots together look white
    winter(g, I.t, top='#3B4FA8', bot='#9C8CE0', snow=False, hill='#EAF2FF')
    snowfall(g, I.t, 24, 8, .6, False)
    gp = I.at('glass', .6)
    fx, fy = 280, 800
    g.circle(fx, fy, 210); g.fill('#1E2F6E', .35)
    flake(g, fx, fy, 180, .05 * math.sin(I.t), 1.0, 'stellar', glass=True)
    if gp > 0:
        f = clamp((I.t - I.word('glass')) / 1.2)
        g.sparkle(lerp(fx - 120, fx + 120, f), lerp(fy - 120, fy + 120, f), 28 * math.sin(math.pi * f), WHITE)
        g.sparkle(fx + 60, fy - 90, 18 * gp, WHITE)
    label(g, fx, 1060, 'CLEAR', I.at('clear', .5), 200, WHITE, 42)
    # a pile of snow with light bouncing around inside
    wp = I.at('lots', .7)
    with g.at(730, 1010, S(out_back(wp))):
        g.ellipse(0, 0, 210, 120); g.fill('#C9D8F2')
        g.ellipse(-20, -10, 196, 112); g.paint(g.rgrad(-60, -60, 240, [(0, WHITE), (1, '#E4EEFC')]))
        for k in range(5):
            mini_flake(g, -120 + k * 60, -40 + 30 * math.sin(k * 2), 12, k, '#BFD3F0')
    wt = I.at('together', .6)
    if wp > 0:
        pts = [(600, 600), (680, 950), (630, 1030), (750, 970), (720, 1060), (840, 990), (920, 700)]
        n = int(len(pts) * clamp(wp * 1.2)) + 1
        g.poly(pts[:max(2, n)], close=False); g.stroke(YELLOW, 7, .85)
        g.sun(600, 600, 34, I.t)
    label(g, 730, 1170, 'WHITE!', wt, 220, WHITE, 42)


def s10(g, u, I):         # question: what would your snowflake look like?
    winter(g, I.t)
    pip_scarf(g, 250, 1010, 300, I.t, 'think', look=(.5, -.6))
    for cx, cy, r in ((360, 830, 14), (395, 780, 20)):
        g.circle(cx, cy, r); g.fill(WHITE)
    th = I.at('caught', 1.4)
    for k, (cx, cy, kind) in enumerate(((380, 650, 'star'), (610, 600, 'fern'), (820, 690, 'plate'))):
        p = clamp(th * 1.8 - k * .35) if th > 0 else 0
        if p <= 0:
            continue
        with g.at(cx, cy, S(out_back(p))):
            g.circle(0, 0, 100); g.fill(WHITE)
            g.circle(0, 0, 100); g.stroke(NAVY, 6, .15)
            flake(g, 0, 0, 78, .2 * math.sin(I.t * .8 + k), 1.0, kind)
    g.qmark(650, 980, 130 * S(out_back(I.at('yours', .5))), YELLOW)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10])}
