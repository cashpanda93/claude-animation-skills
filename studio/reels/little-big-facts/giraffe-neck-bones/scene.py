"""Little Big Facts #9: giraffes have seven neck bones, just like you. Sunny savanna. Visual zone y 520-1180, centre x 490."""
import math
import random

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, mix

CX = 490
NAVY = '#0B2A55'
YELLOW = '#FFD93D'
MINT = '#7FE0C2'
COAT = '#F7C65A'
COAT_D = '#E0A23C'
SPOT = '#C9692C'
HOOF = '#5A3A22'
TONGUE = '#5B3D8F'
BONE = '#FFF8EC'
BONE_L = '#9CC8F0'
KID = '#5F7FD6'
LEAF = '#5DB55A'


def S(v):
    """Keep a scale above zero: cairo cannot draw through a zero-scale matrix."""
    return max(.001, v)


# ------------------------------------------------------------------ settings
def savanna(g, t, top='#8FD3FF', bot='#FFF1CF', ground=1090, trees=True, clouds=True, warm=0.0):
    g.ctx.rectangle(-200, -200, 1480, 2320)
    g.paint(g.vgrad(0, ground, [(0, mix(top, '#FFB27A', warm)), (1, mix(bot, '#FFD9A0', warm))]))
    if clouds:
        for k in range(3):
            g.cloud((120 + k * 340 + t * 12) % 1220 - 110, 600 + (k % 2) * 60, .75, '#FFFFFF', .85)
    # far hills
    g.ctx.move_to(-200, ground - 40)
    for x in range(-200, 1301, 40):
        g.ctx.line_to(x, ground - 60 - 30 * math.sin(x * .006 + 2))
    g.ctx.line_to(1300, 2200); g.ctx.line_to(-200, 2200); g.ctx.close_path()
    g.fill('#E9CF8A')
    if trees:
        acacia(g, 90, ground - 30, .45, '#7FA85A')
        acacia(g, 860, ground - 40, .38, '#7FA85A')
    g.ctx.rectangle(-200, ground, 1480, 1200)
    g.paint(g.vgrad(ground, 1600, [(0, '#E8C46A'), (1, '#C99A45')]))
    R = random.Random(7)
    for i in range(30):
        x, y = R.uniform(0, 960), R.uniform(ground + 15, 1500)
        g.ctx.move_to(x, y); g.ctx.line_to(x - 7, y - 18); g.ctx.move_to(x, y); g.ctx.line_to(x + 6, y - 20)
        g.stroke('#B5893A', 3, .6)


def acacia(g, x, y, s, col='#6BAF55', t=0.0):
    """Flat-topped savanna tree, trunk base at (x, y)."""
    with g.at(x, y, s):
        g.ctx.move_to(-22, 0); g.ctx.curve_to(-16, -140, -10, -260, -6, -360)
        g.ctx.line_to(8, -360); g.ctx.curve_to(12, -260, 18, -140, 24, 0); g.ctx.close_path()
        g.fill('#8A5A36')
        for d in (-1, 1):
            g.ctx.move_to(0, -250); g.ctx.curve_to(50 * d, -300, 120 * d, -340, 170 * d, -370); g.stroke('#8A5A36', 14)
        for dx, dy, rx, ry in ((-160, -390, 130, 50), (0, -420, 200, 66), (160, -395, 130, 50), (-60, -450, 120, 44), (90, -455, 110, 40)):
            g.ellipse(dx, dy, rx, ry)
        g.fill(col)
        for dx, dy, rx, ry in ((-120, -400, 80, 24), (60, -440, 110, 26)):
            g.ellipse(dx, dy, rx, ry)
        g.fill('#FFFFFF', .12)


def label(g, x, y, text, p, w=340, col=YELLOW, size=40):
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p))):
        g.pill(0, 0, w, 80, col, text, NAVY, size)


def badge(g, x, y, r, text, p, col=YELLOW, size=None):
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p))):
        g.circle(0, 0, r); g.fill('#FFFFFF')
        g.circle(0, 0, r - 10); g.fill(col)
        g.text(0, (size or r) * .36, text, size or r, NAVY)


# ------------------------------------------------------------------ bones
def bone(g, x0, y0, x1, y1, w, col=BONE, edge=BONE_L, a=1.0):
    """A chunky cartoon neck bone (vertebra) from (x0, y0) to (x1, y1)."""
    L = math.hypot(x1 - x0, y1 - y0)
    ang = math.atan2(y1 - y0, x1 - x0)
    with g.at(x0, y0, 1, rot=ang, alpha=a):
        if L < w * 1.3:                   # short, wide vertebra (people): a rounded disc
            g.rrect(0, -w / 2, L, w, min(L, w) * .4); g.fill(col, keep=True); g.stroke(edge, max(2, L * .12))
            g.circle(L / 2, 0, min(L, w) * .18); g.fill(edge, .6)
            return
        r = w * .42

        def shape():
            g.rrect(r * .6, -w * .32, max(1, L - r * 1.2), w * .64, w * .25)
            for ex in (r * .7, L - r * .7):
                g.circle(ex, -w * .2, r * .62); g.circle(ex, w * .2, r * .62)
        shape(); g.fill(edge, keep=True); g.stroke(edge, max(3, w * .2))
        shape(); g.fill(col)
        g.rrect(r * .9, -w * .12, max(1, L - r * 1.8), w * .14, w * .07); g.fill('#FFFFFF', .7)


def bone_chain(g, B, T, n, w0, w1, gap=.12, col=BONE, edge=BONE_L, pops=None):
    """n bones from point B to point T. pops: list of 0..1 pop-in values per bone."""
    for k in range(n):
        f0 = k / n + gap / n / 2
        f1 = (k + 1) / n - gap / n / 2
        p = 1 if pops is None else pops[k]
        if p <= 0:
            continue
        xa, ya = lerp(B[0], T[0], f0), lerp(B[1], T[1], f0)
        xb, yb = lerp(B[0], T[0], f1), lerp(B[1], T[1], f1)
        mx, my = (xa + xb) / 2, (ya + yb) / 2
        sc = S(out_back(p))
        with g.at(mx, my, sc):
            bone(g, xa - mx, ya - my, xb - mx, yb - my, lerp(w0, w1, (k + .5) / n), col, edge)


# ------------------------------------------------------------------ the giraffe
def neck_geom(lean, L):
    B = (150, -585)
    d = (math.sin(lean), -math.cos(lean))
    T = (B[0] + d[0] * L, B[1] + d[1] * L)
    n = (math.cos(lean), math.sin(lean))
    return B, T, d, n


def neck_path(g, lean, L, w0=82, w1=40):
    B, T, d, n = neck_geom(lean, L)
    Bb = (B[0] - d[0] * 60, B[1] - d[1] * 60)
    back = [(Bb[0] - n[0] * w0 * 1.15, Bb[1] - n[1] * w0 * 1.15), (B[0] - n[0] * w0, B[1] - n[1] * w0),
            (T[0] - n[0] * w1, T[1] - n[1] * w1)]
    front = [(T[0] + n[0] * w1, T[1] + n[1] * w1), (B[0] + n[0] * w0 * 1.05, B[1] + n[1] * w0 * 1.05),
             (Bb[0] + n[0] * w0 * 1.3 + 10, Bb[1] + n[1] * w0 * 1.3 + 40)]
    g.ctx.move_to(*back[0])
    for p in back[1:] + front:
        g.ctx.line_to(*p)
    g.ctx.close_path()
    return B, T, d, n


def torso_path(g):
    g.smooth([(-245, -530), (-210, -615), (-60, -640), (90, -690), (205, -668), (252, -590),
              (228, -490), (60, -455), (-130, -455), (-230, -470)], close=True)


def spots(g, seed, box, size=62, col=SPOT):
    x0, y0, x1, y1 = box
    R = random.Random(seed)
    y = y0
    row = 0
    while y < y1:
        x = x0 + (size * .5 if row % 2 else 0)
        while x < x1:
            cx, cy = x + R.uniform(-8, 8), y + R.uniform(-8, 8)
            r = size * R.uniform(.34, .42)
            pts = []
            for k in range(6):
                a = k * math.tau / 6 + R.uniform(-.25, .25)
                rr = r * R.uniform(.8, 1.1)
                pts.append((cx + math.cos(a) * rr, cy + math.sin(a) * rr))
            g.smooth(pts, close=True)
            x += size
        y += size * .86
        row += 1
    g.fill(col)


def leg(g, x, top, col, kneed=0.0):
    g.ctx.move_to(x - 26, top); g.ctx.line_to(x + 26, top)
    g.ctx.line_to(x + 16, -40); g.ctx.line_to(x - 16, -40); g.ctx.close_path()
    g.fill(col)
    g.ellipse(x, -235, 22, 26); g.fill(col)
    g.rrect(x - 20, -44, 40, 44, 10); g.fill(HOOF)


def head(g, t, tongue=0.0, eye='open', chew=0.0):
    """Giraffe head in its own frame: skull at (0, 0), muzzle to the right."""
    # ossicones
    for dx in (-26, 4):
        g.ctx.move_to(dx, -42); g.ctx.line_to(dx - 12, -112); g.stroke(COAT_D, 20)
        g.circle(dx - 12, -116, 16); g.fill(HOOF)
    # ear
    with g.at(-62, -36, 1, rot=-.5 + .08 * math.sin(t * 2.3)):
        g.ellipse(-30, 0, 44, 18); g.fill(COAT_D)
        g.ellipse(-30, 0, 30, 9); g.fill('#FFB3B3')
    g.smooth([(-62, -30), (-20, -58), (50, -48), (120, -22), (172, 14), (168, 60), (120, 74), (30, 64), (-48, 40), (-72, 4)], close=True)
    g.paint(g.lgrad(-60, -50, 160, 70, [(0, COAT), (1, COAT_D)]))
    g.ellipse(-20, -6, 20, 14); g.fill(SPOT, .9)
    g.ellipse(140, 32, 40, 34); g.fill('#E8B48A')
    g.ellipse(156, 18, 7, 5); g.fill(HOOF)
    # cheek and smile
    g.ellipse(60, 30, 20, 12); g.fill('#FF8FA0', .55)
    m = 4 * math.sin(chew * 10)
    g.ctx.move_to(118, 58 + m); g.ctx.curve_to(132, 66 + m, 150, 64 + m, 164, 54 + m); g.stroke(HOOF, 5)
    # eye
    if eye == 'happy':
        g.ctx.new_sub_path(); g.ctx.arc(38, -10, 16, math.pi * 1.1, math.pi * 1.9); g.stroke(HOOF, 6)
    else:
        blink = 1 if (t % 3.7) > .14 else .15
        with g.at(38, -10, 1, sy=blink):
            g.ellipse(0, 0, 17, 19); g.fill('#FFFFFF')
            g.circle(4, 2, 11); g.fill('#2A1A10')
            g.circle(8, -3, 4); g.fill('#FFFFFF')
        for k in range(3):
            g.ctx.move_to(24 + k * 10, -26); g.ctx.line_to(18 + k * 12, -38); g.stroke(HOOF, 4)
    if tongue > 0:
        p = tongue
        g.ctx.move_to(160, 58)
        g.ctx.curve_to(lerp(165, 215, p), lerp(62, 80, p), lerp(170, 250, p), lerp(60, 40, p), lerp(168, 236, p), lerp(56, -10, p))
        g.stroke(TONGUE, 20)
        g.ctx.move_to(160, 58)
        g.ctx.curve_to(lerp(165, 215, p), lerp(62, 80, p), lerp(170, 250, p), lerp(60, 40, p), lerp(168, 236, p), lerp(56, -10, p))
        g.stroke('#8B6BC4', 6, .6)


def giraffe(g, x, y, s, t, lean=.32, L=520, xray=0.0, pops=None, tongue=0.0, eye='open', chew=0.0, step=0.0, head_rot=None):
    """Side-on giraffe facing right, feet on (x, y). About 1150 units tall at s=1."""
    with g.at(x, y, s):
        g.shadow(0, 0, 300, 30, .25)
        sw = math.sin(step * math.pi * 2) * 14
        leg(g, -175 - sw, -500, mix(COAT, '#000000', .14))
        leg(g, 120 + sw, -500, mix(COAT, '#000000', .14))
        # tail
        g.ctx.move_to(-232, -560); g.ctx.curve_to(-262, -500, -272, -440, -268, -380 + 6 * math.sin(t * 3)); g.stroke(COAT_D, 12)
        g.ellipse(-268, -366 + 6 * math.sin(t * 3), 14, 26); g.fill(HOOF)
        leg(g, -128 + sw, -500, COAT)
        leg(g, 182 - sw, -500, COAT)
        # neck + body with spots
        g.ctx.save()
        torso_path(g); neck_path(g, lean, L)
        g.ctx.set_fill_rule(0)
        g.ctx.clip()
        g.ctx.rectangle(-400, -1400, 900, 1400)
        g.paint(g.lgrad(-250, -700, 250, -450, [(0, COAT), (1, COAT_D)]))
        spots(g, 3, (-300, -1300, 600, -430), 64)
        g.ctx.restore()
        B, T, d, n = neck_geom(lean, L)
        # mane along the back of the neck
        pts = []
        for k in range(10):
            f = .04 + k * .1
            pts.append((B[0] - n[0] * (lerp(82, 40, f) + 4) + d[0] * L * f, B[1] - n[1] * (lerp(82, 40, f) + 4) + d[1] * L * f))
        g.smooth(pts); g.stroke('#B5612A', 22)
        g.smooth(pts); g.stroke('#D9823A', 8, .8, dash=[14, 12])
        if xray > 0:
            g.ctx.save(); neck_path(g, lean, L); g.ctx.clip()
            P0 = (B[0] + d[0] * 40, B[1] + d[1] * 40)
            g.poly([(P0[0] - n[0] * 200, P0[1] - n[1] * 200), (P0[0] + n[0] * 200, P0[1] + n[1] * 200),
                    (T[0] + n[0] * 200 + d[0] * 300, T[1] + n[1] * 200 + d[1] * 300), (T[0] - n[0] * 200 + d[0] * 300, T[1] - n[1] * 200 + d[1] * 300)])
            g.fill('#17325E', .88 * xray)
            g.ctx.restore()
            Bs = (B[0] + d[0] * 46, B[1] + d[1] * 46)
            Ts = (T[0] - d[0] * 22, T[1] - d[1] * 22)
            bone_chain(g, Bs, Ts, 7, 44, 32, pops=pops if pops is not None else [xray] * 7)
        hr = (lean * .4 - .15) if head_rot is None else head_rot
        with g.at(T[0] - d[0] * 6 + n[0] * 10, T[1] - d[1] * 6 + n[1] * 10, 1, rot=hr):
            head(g, t, tongue, eye, chew)


# ------------------------------------------------------------------ a child, side view, no face
def kid(g, x, y, s, t, xray=0.0, pops=None, hand=0.0, glow=0.0):
    """Faceless side-view child, head and shoulders, facing right; (x, y) = bottom of the shoulders."""
    with g.at(x, y, s):
        bob = 3 * math.sin(t * 2)
        g.ctx.move_to(-190, 0); g.ctx.curve_to(-190, -120, -110, -170, -40, -175)
        g.ctx.line_to(60, -175); g.ctx.curve_to(130, -170, 190, -120, 190, 0); g.ctx.close_path()
        g.paint(g.lgrad(-190, -175, 190, 0, [(0, '#7C9AE8'), (1, KID)]))
        g.rrect(-45, -300 + bob, 90, 150, 30); g.fill('#F2C9A0')
        g.blob(0, -400 + bob, 115, '#F2C9A0')
        g.ellipse(60, -430 + bob, 14, 22); g.fill('#E8B48A')            # ear-ish cheek line
        g.ctx.new_sub_path(); g.ctx.arc(-10, -420 + bob, 120, math.pi * .95, math.pi * 1.95); g.ctx.close_path(); g.fill('#5A3B28')
        g.ellipse(-90, -380 + bob, 42, 70); g.fill('#5A3B28')
        g.ellipse(12, -400 + bob, 14, 20); g.fill('#E3A982')           # ear
        if glow > 0:
            for k in range(4):
                g.sparkle(-52, -270 + bob + k * 34, 12, YELLOW, glow)
        if xray > 0:
            g.rrect(-45, -300 + bob, 90, 150, 30); g.fill('#1B3A6B', .7 * xray)
            bone_chain(g, (0, -165 + bob), (0, -310 + bob), 7, 58, 52, gap=.14, pops=pops if pops is not None else [xray] * 7)
        if hand > 0:
            hx, hy = lerp(-150, -70, hand), lerp(-40, -250, hand)
            g.ctx.move_to(-120, -110); g.ctx.curve_to(-190, -150, lerp(-170, -110, hand), hy + 30, hx, hy)
            g.stroke('#6C8BE0', 46)
            g.circle(hx, hy, 30); g.fill('#F2C9A0')


def ruler(g, x, y, w, h=86):
    g.rrect(x, y, w, h, 14); g.fill('#FFE07A')
    g.rrect(x, y, w, h, 14); g.stroke('#C99A2E', 5)
    for k in range(31):
        xx = x + 20 + (w - 40) * k / 30
        g.ctx.move_to(xx, y); g.ctx.line_to(xx, y + (34 if k % 5 == 0 else 18)); g.stroke(NAVY, 3)
    for k in (0, 10, 20, 30):
        g.text(x + 20 + (w - 40) * k / 30, y + 72, str(k), 26, NAVY)


def leafy_branch(g, x, y, s, t, eaten=0.0):
    with g.at(x, y, s):
        g.ctx.move_to(-260, -20); g.ctx.curve_to(-120, -40, 0, 10, 140, -10); g.stroke('#8A5A36', 14)
        R = random.Random(11)
        for k in range(12):
            px = -230 + k * 32 + R.uniform(-8, 8)
            py = -24 + R.uniform(-30, 30)
            if k / 12 > 1 - eaten:
                continue
            with g.at(px, py, 1, rot=R.uniform(-1, 1) + .1 * math.sin(t * 2 + k)):
                g.ellipse(0, 0, 26, 13); g.fill(LEAF)
                g.ctx.move_to(-20, 0); g.ctx.line_to(20, 0); g.stroke('#9BE08A', 3)


def portrait(g, x, y, r, t, text, p=1.0, xray=0.0, pops=None, hand=0.0, glow=0.0, ring=YELLOW):
    """The child inside a round frame, with a name tag."""
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p))):
        g.circle(0, 0, r + 12); g.fill('#FFFFFF')
        g.circle(0, 0, r); g.fill('#FFE9C2')
        g.ctx.save(); g.circle(0, 0, r); g.ctx.clip()
        kid(g, 0, r * 1.02, r / 330, t, xray, pops, hand, glow)
        g.ctx.restore()
        g.circle(0, 0, r + 6); g.stroke(ring, 12)
        if text:
            g.pill(0, r + 20, max(150, len(text) * 30 + 60), 66, ring, text, NAVY, 34)


def apple(g, x, y, r):
    g.blob(x, y, r, '#F0475E')
    g.ctx.move_to(x, y - r * .8); g.ctx.line_to(x + 4, y - r * 1.25); g.stroke('#7A5230', r * .12)
    g.ellipse(x + r * .35, y - r * 1.05, r * .3, r * .14); g.fill(LEAF)


def kite(g, x, y, r, t):
    g.poly([(x, y - r), (x + r * .7, y), (x, y + r * 1.1), (x - r * .7, y)]); g.fill('#FF8A3D')
    g.poly([(x, y - r), (x + r * .7, y), (x, y)]); g.fill(YELLOW)
    g.poly([(x, y + r * 1.1), (x - r * .7, y), (x, y)]); g.fill(YELLOW)
    pts = [(x + 12 * math.sin(t * 3 + k), y + r * 1.1 + k * 22) for k in range(5)]
    g.smooth(pts); g.stroke(NAVY, 4)


def pop_counts(I, a, b, n=7):
    """Seven 0..1 pop values spread between times a and b."""
    return [ease_out(prog(I.t, lerp(a, b, k / (n - 1)) if n > 1 else a, (lerp(a, b, k / (n - 1)) if n > 1 else a) + .35)) for k in range(n)]


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: giraffe with an x-ray neck, the child portrait, matching 7s, Pip
    savanna(g, I.t)
    p = I.at('secret', .8, line=0) if I.line == 0 else 1
    giraffe(g, 520, 1450, .8, I.t, lean=.3, xray=1, eye='happy')
    portrait(g, 205, 700, 140, I.t, 'YOU', xray=1)
    badge(g, 395, 600, 58, '7', 1, YELLOW, 70)
    badge(g, 860, 1010, 58, '7', 1, YELLOW, 70)
    for k in range(5):
        a = k * math.tau / 5 + I.t
        g.sparkle(700 + math.cos(a) * 120, 800 + math.sin(a) * 200, 14, '#FFFFFF', .5 + .5 * p)
    mascots.draw(g, 'pip', 150, 1065, 190, I.t, 'wow' if I.line == 0 and p > .3 else 'wave')


def s1(g, u, I):          # Pip says hi; a giraffe munches an acacia behind
    savanna(g, I.t, trees=False)
    acacia(g, 790, 1100, .95, '#6BAF55')
    giraffe(g, 640, 1100, .5, I.t, lean=.25, eye='open', chew=I.t)
    mascots.draw(g, 'pip', 300, 950, 420 * S(out_back(prog(u, 0, .6))), I.t, 'wave')
    label(g, 330, 1180, 'NECK BONES', I.at('neck', .5), 330)


def s2(g, u, I):          # touch the back of your neck: a hand reaches back, the bumps sparkle
    savanna(g, I.t, top='#B5E3FF', trees=False)
    h = I.at('touch', .8)
    portrait(g, CX, 840, 280, I.t, None, hand=h, glow=I.at('bumps', .5))
    label(g, CX, 1180, 'FEEL THE BUMPS', I.at('bumps', .5), 400, MINT, 36)


def s3(g, u, I):          # x-ray: seven little bones pop in, a counter ticks to 7
    savanna(g, I.t, top='#B5E3FF', trees=False)
    a, b = I.word('inside'), I.word('seven') + .1
    pops = pop_counts(I, a, b)
    portrait(g, 400, 840, 270, I.t, None, xray=clamp(prog(u, 0, .4)), pops=pops)
    n = sum(1 for q in pops if q > .5)
    with g.at(800, 760, S(out_back(prog(I.t, a, a + .4)))):
        g.circle(0, 0, 100); g.fill('#FFFFFF')
        g.circle(0, 0, 88); g.fill(YELLOW)
        g.text(0, 44, str(max(1, n)), 120, NAVY)
    label(g, 800, 930, 'BONES', I.at('bones', .5), 220, MINT, 36)


def s4(g, u, I):          # how many in that long neck? question marks bob along it
    savanna(g, I.t)
    giraffe(g, 520, 1150, .58, I.t, lean=.22, eye='open')
    q = I.at('many', .6)
    for k, (x, y) in enumerate(((800, 640), (300, 700), (830, 860))):
        with g.at(x, y + 12 * math.sin(I.t * 2.5 + k), S(out_back(clamp(q * 1.5 - k * .25)))):
            g.circle(0, 0, 62); g.fill('#FFFFFF')
            g.qmark(0, 0, 90, NAVY)
    mascots.draw(g, 'pip', 160, 1070, 180, I.t, 'think')


def s5(g, u, I):          # seven! the giraffe x-ray pops seven bones, side by side with you
    savanna(g, I.t)
    pops = pop_counts(I, I.word('seven') - .1, I.word('seven') + .9)
    giraffe(g, 560, 1400, .74, I.t, lean=.26, xray=1, pops=pops, eye='happy')
    portrait(g, 200, 720, 135, I.t, 'YOU', p=I.at('same', .5), xray=1)
    badge(g, 800, 1000, 70, '7', I.at('seven', .5), YELLOW, 84)
    label(g, 230, 1010, 'SAME!', I.at('same', .5), 220, '#FF9AB2', 40)


def s6(g, u, I):          # one giraffe neck bone beside a ruler, and a tiny human one
    savanna(g, I.t, top='#CFEFFF', trees=False, clouds=False)
    with g.at(CX, 860):
        g.card(-430, -250, 860, 480, '#DCEEFF', 40, border='#FFFFFF')
    p = I.at('giraffe', .6)
    x0 = CX - 400 + 20
    x1 = x0 + 760 * 25 / 30
    with g.at((x0 + x1) / 2, 790, S(out_back(p))):
        bone(g, x0 - (x0 + x1) / 2, 0, x1 - (x0 + x1) / 2, 0, 130)
    label(g, CX, 670, 'GIRAFFE NECK BONE', p, 440, YELLOW, 32)
    r = I.at('almost', .6)
    if r > 0:
        with g.at(0, lerp(60, 0, r), alpha=r):
            ruler(g, CX - 400, 880, 800)
        with g.at(x1, 760, S(out_back(r))):
            g.sparkle(0, 0, 22, YELLOW)
    q = I.at('ruler', .5)
    with g.at(x0 + 40, 1035, S(out_back(clamp(q * 1.3 - .3)))):
        g.rrect(-34, -14, 68, 28, 12); g.fill(BONE, keep=True); g.stroke(BONE_L, 4)
    label(g, x0 + 210, 1035, 'YOURS', clamp(q * 1.3 - .3), 180, MINT, 30)


def s7(g, u, I):          # bones stretch and the neck grows super long
    savanna(g, I.t, top='#9FD8FF')
    p = ease(prog(I.t, I.word('big'), I.word('neck') + .3))
    giraffe(g, 470, 1160, .56, I.t, lean=.18, L=lerp(220, 580, p), xray=1, eye='happy')
    with g.at(860, lerp(1100, 640, p)):
        g.arrow(0, 400 * p + 40, 0, 0, YELLOW, 14, 40)
    label(g, 250, 640, 'SUPER LONG!', I.at('long', .5), 320, YELLOW, 36)


def s8(g, u, I):          # reaching leaves high in a tall acacia
    savanna(g, I.t, trees=False)
    acacia(g, 800, 1150, 1.25, '#6BAF55', I.t)
    p = ease(prog(I.t, I.word('reach'), I.word('high') + .3))
    giraffe(g, 420, 1160, .58, I.t, lean=lerp(.2, .42, p), L=lerp(520, 600, p), eye='happy', chew=I.t * p)
    mascots.draw(g, 'pip', 140, 1080, 170, I.t, 'wow')
    label(g, 350, 600, 'UP HIGH!', I.at('high', .5), 260, YELLOW, 36)


def s9(g, u, I):          # close-up: a dark purple tongue curls round the leaves
    savanna(g, I.t, top='#B5E3FF', trees=False)
    tg = ease(prog(I.t, I.word('tongue') - .2, I.word('wraps') + .3))
    e = ease(prog(I.t, I.word('wraps'), I.word('leaves') + .8))
    leafy_branch(g, 770, 880, 1.15, I.t, eaten=e * .5)
    with g.at(350, 890, 1.9, rot=-.08):
        def nk():
            g.ctx.move_to(-70, -10); g.ctx.curve_to(-120, 120, -200, 260, -300, 420)
            g.ctx.line_to(-40, 420); g.ctx.curve_to(-10, 260, 20, 120, 40, 50); g.ctx.close_path()
        nk(); g.fill(COAT)
        g.ctx.save(); nk(); g.ctx.clip()
        spots(g, 5, (-320, -20, 60, 440), 56)
        g.ctx.restore()
        g.ctx.move_to(-70, -10); g.ctx.curve_to(-120, 120, -200, 260, -300, 420); g.stroke('#B5612A', 16)
        head(g, I.t, tongue=tg, eye='happy', chew=I.t * e)
    label(g, 640, 1150, 'DARK PURPLE', I.at('purple', .5), 330, '#C7A8F0', 34)


def s10(g, u, I):         # tallest animals on Earth: a measuring stick and a gold star
    savanna(g, I.t, top='#8FD3FF')
    p = I.at('tallest', .8)
    with g.at(830, 1150):
        g.rrect(-24, -lerp(80, 600, ease(prog(u, 0, 1.0))), 48, lerp(80, 600, ease(prog(u, 0, 1.0))), 16); g.fill('#FFFFFF')
        for k in range(12):
            yy = -40 - k * 46
            if -yy < lerp(80, 600, ease(prog(u, 0, 1.0))):
                g.ctx.move_to(-24, yy); g.ctx.line_to(0, yy); g.stroke(NAVY, 4)
    giraffe(g, 480, 1150, .58, I.t, lean=.1, eye='happy')
    with g.at(700, 560, S(out_back(p))):
        g.star(0, 0, 70, YELLOW)
        g.sparkle(70, -40, 16, '#FFFFFF')
    mascots.draw(g, 'pip', 150, 1090, 150, I.t, 'wow')
    label(g, 300, 640, 'TALLEST!', p, 260, YELLOW, 40)


def s11(g, u, I):         # question: what would you reach first?
    savanna(g, I.t, top='#B5E3FF')
    giraffe(g, 430, 1150, .54, I.t, lean=.32, eye='open')
    mascots.draw(g, 'pip', 160, 1060, 200, I.t, 'think')
    items = ((820, 640, 'apple'), (640, 600, 'kite'), (850, 860, 'star'))
    for k, (x, y, kind) in enumerate(items):
        with g.at(x, y + 10 * math.sin(I.t * 2 + k), S(out_back(prog(u, .3 + k * .35, .8 + k * .35)))):
            g.circle(0, 0, 80); g.fill('#FFFFFF')
            if kind == 'apple':
                apple(g, 0, 8, 44)
            elif kind == 'kite':
                kite(g, 0, -10, 40, I.t)
            else:
                g.star(0, 0, 52, YELLOW)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11])}
