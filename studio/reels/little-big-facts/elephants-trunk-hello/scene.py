"""Little Big Facts #12: elephants say hello with trunks. Sunny grassland. Visual zone y 520-1180, centre x 490."""
import math
import random

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, mix

CX = 490
NAVY = '#0B2A55'
YELLOW = '#FFD93D'
MINT = '#7FE0C2'
PINK = '#FF7FA8'
SKIN = '#A9B5C8'
SKIN_L = '#C4CEDD'
SKIN_D = '#8592A9'
EDGE = '#5D6A86'
EAR_IN = '#F5BACB'
NAIL = '#F4EDE0'


def S(v):
    """Keep a scale above zero: cairo cannot draw through a zero-scale matrix."""
    return max(.001, v)


def label(g, x, y, text, p, w=340, col=YELLOW, size=40, tcol=NAVY):
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p))):
        g.pill(0, 0, w, 80, col, text, tcol, size)


# ------------------------------------------------------------------ setting
def acacia(g, x, y, s, col='#6BAF55'):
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


def grassland(g, t, top='#86CEFA', bot='#E9F7FF', ground=1100, trees=True, pond=False, warm=0.0, sun=True):
    g.ctx.rectangle(-200, -200, 1480, 2320)
    g.paint(g.vgrad(0, ground, [(0, mix(top, '#FFB98A', warm)), (1, mix(bot, '#FFE2B8', warm))]))
    if sun:
        g.sun(880, 610, 52, t, '#FFE070')
    for k in range(3):
        g.cloud((80 + k * 360 + t * 10) % 1240 - 120, 590 + (k % 2) * 70, .7, '#FFFFFF', .85)
    # far hills
    g.ctx.move_to(-200, ground - 30)
    for x in range(-200, 1301, 40):
        g.ctx.line_to(x, ground - 70 - 35 * math.sin(x * .005 + 1.4))
    g.ctx.line_to(1300, 2200); g.ctx.line_to(-200, 2200); g.ctx.close_path()
    g.fill('#B5DE86')
    if trees:
        acacia(g, 70, ground - 40, .42, '#78B35A')
        acacia(g, 900, ground - 50, .34, '#78B35A')
    g.ctx.rectangle(-200, ground, 1480, 1200)
    g.paint(g.vgrad(ground, 1700, [(0, '#9CD46E'), (1, '#5FA848')]))
    if pond:
        g.ellipse(760, ground + 70, 260, 42); g.fill('#5CB8F0')
        g.ellipse(730, ground + 60, 150, 14); g.fill('#FFFFFF', .35)
    R = random.Random(5)
    for i in range(34):
        x, y = R.uniform(-60, 1000), R.uniform(ground + 15, 1500)
        g.ctx.move_to(x, y); g.ctx.line_to(x - 8, y - 20); g.ctx.move_to(x, y); g.ctx.line_to(x + 7, y - 22)
        g.stroke('#4E9A3E', 4, .55)


# ------------------------------------------------------------------ shapes
def heart(g, x, y, r, col=PINK, a=1.0, outline=None):
    c = g.ctx
    c.move_to(x, y + r * .9)
    c.curve_to(x - r * 1.5, y - r * .1, x - r * .9, y - r * 1.25, x, y - r * .45)
    c.curve_to(x + r * .9, y - r * 1.25, x + r * 1.5, y - r * .1, x, y + r * .9)
    c.close_path()
    if outline:
        g.fill(col, a, keep=True); g.stroke(outline, r * .12, a)
    else:
        g.fill(col, a)
    g.ellipse(x - r * .45, y - r * .45, r * .2, r * .13); g.fill('#FFFFFF', .55 * a)


def pop_heart(g, x, y, r, p, col=PINK, t=0.0):
    if p <= 0:
        return
    with g.at(x, y - 30 * ease_out(p) + 5 * math.sin(t * 3), S(out_back(p))):
        heart(g, 0, 0, r, col, outline='#FFFFFF')


def bubble(g, x, y, w, h, text, p, size=46, tail=(-1, 1)):
    """A white speech bubble with a small tail toward tail direction."""
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p))):
        g.ctx.move_to(tail[0] * w * .18, h * .3); g.ctx.line_to(tail[0] * w * .42, h * .5 + 40 * tail[1]); g.ctx.line_to(tail[0] * w * .02, h * .38)
        g.ctx.close_path(); g.fill('#FFFFFF')
        g.rrect(-w / 2, -h / 2, w, h, h * .45); g.fill('#FFFFFF')
        g.text(0, size * .36, text, size, NAVY)


def bez(p0, p1, p2, p3, n=40):
    out = []
    for i in range(n + 1):
        u = i / n
        a, b, c, d = (1 - u) ** 3, 3 * u * (1 - u) ** 2, 3 * u * u * (1 - u), u ** 3
        out.append((a * p0[0] + b * p1[0] + c * p2[0] + d * p3[0], a * p0[1] + b * p1[1] + c * p2[1] + d * p3[1]))
    return out


def tube(g, pts, w0, w1, col=SKIN, edge=EDGE, rings=True, nostrils=True, a=1.0, upto=1.0):
    """A tapered elephant trunk along a point list (only the first `upto` of it)."""
    n = max(2, int(len(pts) * clamp(upto)))
    pts = pts[:n]
    L, R = [], []
    for i, (x, y) in enumerate(pts):
        xa, ya = pts[max(0, i - 1)]
        xb, yb = pts[min(len(pts) - 1, i + 1)]
        dx, dy = xb - xa, yb - ya
        d = math.hypot(dx, dy) or 1
        nx, ny = -dy / d, dx / d
        w = lerp(w0, w1, i / max(1, len(pts) - 1)) / 2
        L.append((x + nx * w, y + ny * w)); R.append((x - nx * w, y - ny * w))
    g.poly(L + R[::-1]); g.fill(col, a)
    for side in (L, R):                      # outline the sides only, so the base melts into the face
        g.poly(side, close=False); g.stroke(edge, max(2, w0 * .09), a)
    # tip cap
    tx, ty = pts[-1]
    g.circle(tx, ty, w1 / 2); g.fill(col, a, keep=True); g.stroke(edge, max(2, w0 * .09), a)
    if rings:
        for f in (.22, .32, .42, .52, .62, .72, .82):
            i = int(f * (len(pts) - 1))
            if i < 1 or i >= len(pts) - 1:
                continue
            (x, y), (xb, yb) = pts[i], pts[i + 1]
            dx, dy = xb - x, yb - y
            d = math.hypot(dx, dy) or 1
            nx, ny = -dy / d, dx / d
            w = lerp(w0, w1, i / (len(pts) - 1)) / 2 * .62
            g.ctx.move_to(x + nx * w, y + ny * w); g.ctx.line_to(x - nx * w, y - ny * w)
            g.stroke(EDGE, max(1.5, w0 * .05), .35 * a)
    if nostrils:
        (xa, ya), (xb, yb) = pts[-2], pts[-1]
        dx, dy = xb - xa, yb - ya
        d = math.hypot(dx, dy) or 1
        nx, ny = -dy / d, dx / d
        for sgn in (-1, 1):
            g.circle(tx + nx * w1 * .16 * sgn, ty + ny * w1 * .16 * sgn, w1 * .09); g.fill('#3A3550', .8 * a)


# ------------------------------------------------------------------ the elephant
# Local coordinates: facing right, feet on y = 0, about 520 px tall at scale 1.
BASE = (300, -368)          # where the trunk leaves the face
POSES = {
    'down': [(360, -330), (350, -190), (392, -120)],
    'curl': [(370, -320), (400, -200), (440, -260)],
    'out':  [(380, -340), (470, -330), (560, -360)],
    'up':   [(380, -420), (420, -540), (360, -610)],
    'upl':  [(360, -460), (300, -580), (220, -620)],
    'upr':  [(400, -430), (500, -520), (530, -620)],
    'none': None,
}


def trunk_ctrl(a, b=None, k=0.0):
    pa = POSES[a]
    if b is None or k <= 0:
        return pa
    pb = POSES[b]
    return [(lerp(pa[i][0], pb[i][0], k), lerp(pa[i][1], pb[i][1], k)) for i in range(3)]


def to_world(x, y, s, face, p):
    return (x + p[0] * s * face, y + p[1] * s)


def base_world(x, y, s, face):
    return to_world(x, y, s, face, BASE)


def to_local(x, y, s, face, p):
    return ((p[0] - x) / (s * face), (p[1] - y) / s)


def elephant(g, x, y, s, t, face=1, trunk='down', trunk2=None, tk=0.0, ctrl=None, ear=0.0, mouth='smile',
             eye='open', calf=False, seed=0.0, walk=0.0, alpha=1.0):
    """A friendly cartoon elephant. face=1 looks right, -1 left. ear 0..1 flaps the ear.
    ctrl: three local control points for the trunk (overrides trunk pose)."""
    bob = 4 * math.sin(t * 2.2 + seed)
    with g.at(x, y, s, alpha=alpha):
        g.shadow(20, 0, 300, 26, .22)
        with g.at(0, bob, 1, sx=face, sy=1):
            sw = math.sin(walk * math.pi * 2) * 14
            # far legs
            for lx, ph in ((-95, 1), (175, -1)):
                g.rrect(lx - 44 + sw * ph * .5, -235, 88, 235 - bob, 32); g.fill(SKIN_D)
            # tail
            wag = math.sin(t * 3 + seed) * .25
            with g.at(-232, -330, 1, rot=wag):
                g.ctx.move_to(0, 0); g.ctx.curve_to(-30, 40, -34, 80, -26, 120); g.stroke(EDGE, 10)
                g.ellipse(-26, 132, 12, 20); g.fill('#4B4A60')
            # body
            g.ellipse(0, -330, 245, 178)
            g.paint(g.rgrad(-60, -420, 330, [(0, SKIN_L), (.6, SKIN), (1, SKIN_D)]), keep=True)
            g.stroke(EDGE, 7)
            # near legs with toenails
            for lx, ph in ((-150, -1), (110, 1)):
                ox = sw * ph
                g.rrect(lx - 48 + ox, -235, 96, 235 - bob, 34)
                g.paint(g.lgrad(lx - 48, 0, lx + 48, 0, [(0, SKIN_D), (.4, SKIN), (1, SKIN_D)]), keep=True)
                g.stroke(EDGE, 6)
                for j in (-1, 0, 1):
                    g.ellipse(lx + ox + j * 26, -14 - bob, 12, 10); g.fill(NAIL)
            # head
            g.circle(205, -420, 128)
            g.paint(g.rgrad(170, -480, 190, [(0, SKIN_L), (.65, SKIN), (1, SKIN_D)]), keep=True)
            g.stroke(EDGE, 7)
            # trunk
            if ctrl is not None or trunk != 'none':
                c = ctrl if ctrl is not None else trunk_ctrl(trunk, trunk2, tk)
                tube(g, bez(BASE, *c), 70, 34)
            # mouth
            if mouth == 'open':
                g.ellipse(262, -320, 26, 22); g.fill('#7A3348', keep=True); g.stroke(EDGE, 5)
                g.ellipse(262, -310, 15, 8); g.fill('#FF8FA8')
            else:
                g.ctx.new_path(); g.ctx.arc(250, -350, 26, .15 * math.pi, .75 * math.pi); g.stroke('#3A3550', 6)
            # ear (flaps out from its front edge)
            k = 1 + .32 * ear * math.sin(t * 11)
            with g.at(205, -420, 1, sx=S(k), sy=1):
                g.ctx.move_to(0, -120)
                g.ctx.curve_to(-150, -150, -200, -40, -170, 60)
                g.ctx.curve_to(-150, 140, -60, 160, -10, 110)
                g.ctx.curve_to(10, 40, 12, -60, 0, -120); g.ctx.close_path()
                g.paint(g.lgrad(-180, 0, 0, 0, [(0, SKIN_D), (1, SKIN)]), keep=True)
                g.stroke(EDGE, 7)
                g.ctx.move_to(-14, -92)
                g.ctx.curve_to(-120, -110, -160, -30, -138, 48)
                g.ctx.curve_to(-120, 106, -60, 120, -26, 86)
                g.ctx.curve_to(-14, 30, -8, -40, -14, -92); g.ctx.close_path()
                g.fill(EAR_IN, .85)
            # eye and cheek
            blink = (t + seed) % 3.9 < .13
            ex, ey = 250, -452
            if eye == 'happy' or blink:
                g.ctx.new_path(); g.ctx.arc(ex, ey + 4, 17, 1.1 * math.pi, 1.9 * math.pi); g.stroke('#2C2A40', 7)
            else:
                r = 22 if calf else 18
                g.ellipse(ex, ey, r * .8, r); g.fill('#2C2A40')
                g.circle(ex - 5, ey - 7, r * .32); g.fill('#FFFFFF')
                g.ctx.move_to(ex - 12, ey - 28); g.ctx.line_to(ex - 20, ey - 40); g.stroke('#2C2A40', 4)
                g.ctx.move_to(ex, ey - 32); g.ctx.line_to(ex - 2, ey - 46); g.stroke('#2C2A40', 4)
            g.ellipse(272, -408, 20, 12); g.fill(PINK, .45)
            # forehead shine
            g.ellipse(200, -505, 50, 16); g.fill('#FFFFFF', .22)


def draw_trunk_world(g, x, y, s, face, pts_world, upto=1.0):
    """Draw a trunk from this elephant's face along world-space points (base point added)."""
    b = base_world(x, y, s, face)
    tube(g, [b] + pts_world, 70 * s, 34 * s, upto=upto)


def person_silhouette(g, x, y, s, col=NAVY, a=1.0):
    """A faceless child silhouette (bust), cupping one ear."""
    with g.at(x, y, s, alpha=a):
        g.ctx.move_to(-120, 0); g.ctx.curve_to(-120, -110, -70, -150, 0, -150)
        g.ctx.curve_to(70, -150, 120, -110, 120, 0); g.ctx.close_path(); g.fill(col)
        g.rrect(-24, -190, 48, 60, 18); g.fill(col)
        g.circle(0, -250, 82); g.fill(col)
        g.ellipse(-80, -250, 18, 28); g.fill(col)
        # hand cupped at the ear (facing left, toward the elephant)
        g.ctx.move_to(-60, -130); g.ctx.curve_to(-120, -150, -130, -200, -112, -240); g.stroke(col, 34)
        g.ellipse(-112, -252, 24, 34); g.fill(col)


def rumble_rings(g, x, y, t, a=1.0, n=4, span=260, col='#FFFFFF', face=1):
    """Soft arcs travelling away from (x, y)."""
    if a <= 0:
        return
    for k in range(n):
        d = (t * .7 + k / n) % 1
        r = 40 + d * span
        g.ctx.new_path()
        if face > 0:
            g.ctx.arc(x, y, r, -.6, .6)
        else:
            g.ctx.arc(x, y, r, math.pi - .6, math.pi + .6)
        g.stroke(col, 10, a * (1 - d) * .9)


# ------------------------------------------------------------------ shots
LX, RX, EY, ES = 175, 805, 1150, .6     # two-elephant layout


def heart_ctrls(lo):
    """World control points for the left trunk curling up to the heart cleft; right one mirrors it."""
    bx, by = base_world(LX, EY, ES, 1)
    pts = bez((bx, by), (bx + 10, by - 170 - lo), (CX - 150, by - 330 - lo), (CX, by - 200 - lo), 40)
    return pts


def s0(g, u, I):          # poster: two elephants, trunks curling into a big heart
    grassland(g, I.t)
    k = I.at('hello', .8, line=0) if I.line == 0 else 1
    glow = math.sin(math.pi * k)
    # the big heart sits between the trunks
    g.glow(CX, 760, 260, '#FFC2D6', .5 + .3 * glow)
    heart(g, CX, 770, 150 * (1 + .06 * glow), PINK, outline='#FFFFFF')
    elephant(g, LX, EY, ES, I.t, 1, 'none', seed=.6)
    elephant(g, RX, EY, ES, I.t, -1, 'none', seed=1.3)
    pts = heart_ctrls(0)
    tube(g, pts, 70 * ES, 34 * ES)
    tube(g, [(2 * CX - x, y) for x, y in pts], 70 * ES, 34 * ES)
    for i, (hx, hy, r) in enumerate(((250, 600, 34), (740, 590, 30), (620, 540, 22))):
        with g.at(hx, hy + 8 * math.sin(I.t * 2 + i), 1):
            heart(g, 0, 0, r, '#FF9EC0', outline='#FFFFFF')
    bubble(g, 300, 520, 250, 96, 'HELLO!', 1, 50, tail=(1, 1))
    mascots.draw(g, 'pip', CX, 1125, 180, I.t, 'wave')


def s1(g, u, I):          # Pip says hi; an elephant waves its trunk behind
    grassland(g, I.t, pond=True)
    sw = .5 + .5 * math.sin(I.t * 4)
    elephant(g, 690, 1120, .72, I.t, -1, 'upl', 'upr', sw, seed=.4)
    mascots.draw(g, 'pip', 260, 1000, 380 * S(out_back(prog(u, 0, .5))), I.t, 'wave')
    bubble(g, 640, 560, 220, 90, 'HI PIP!', I.at('meet', .5), 44, tail=(1, 1))


def s2(g, u, I):          # a trunk is a nose and top lip joined together
    grassland(g, I.t, trees=False, sun=False, top='#7FC4F2')
    elephant(g, 60, 1480, 1.55, I.t, 1, 'curl', seed=.2)
    # labels: nose at the tip, lip at the base
    tip = to_world(60, 1480, 1.55, 1, POSES['curl'][2])
    lip = to_world(60, 1480, 1.55, 1, (262, -335))
    n = I.at('nose', .5)
    label(g, 860, 880, 'NOSE', n, 200, YELLOW, 44)
    if n > 0:
        g.arrow(840, 930, tip[0] + 40, tip[1] - 30, '#FFFFFF', 10, 32, n)
    lp = I.at('lip', .5)
    label(g, 230, 1090, 'TOP LIP', lp, 240, MINT, 44)
    if lp > 0:
        g.arrow(300, 1045, lip[0] - 20, lip[1] + 40, '#FFFFFF', 10, 32, lp)
    j = I.at('joined', .6)
    label(g, 740, 610, '= TRUNK!', j, 260, PINK, 44, '#FFFFFF')
    if j > 0:
        for k in range(3):
            g.sparkle(tip[0] - 80 + k * 60, tip[1] - 150 - (k % 2) * 40, 18 * j, '#FFFFFF')


def s3(g, u, I):          # when friends meet, one may hold out its trunk
    grassland(g, I.t)
    w = ease_out(prog(u, 0, .45))
    rx = lerp(1150, RX, w)
    elephant(g, LX, EY, ES, I.t, 1, 'down', 'out', I.at('hold', .9), seed=0)
    elephant(g, rx, EY, ES, I.t, -1, 'down', walk=(1 - w) * 2 if w < 1 else 0, seed=1.3)
    bubble(g, 250, 560, 190, 86, 'HI!', I.at('meet', .4), 46, tail=(1, 1))
    p = I.at('out', .5)
    if p > 0:
        tip = to_world(LX, EY, ES, 1, POSES['out'][2])
        g.arrow(tip[0] - 40, tip[1] - 70, tip[0] + 70, tip[1] - 70, YELLOW, 10, 30, p)
        for k in range(3):
            g.sparkle(tip[0] + 30 + k * 40, tip[1] + 40 - k * 30, 14 * p, '#FFFFFF')


def twist_pts(side, amp, t):
    """World points for one trunk reaching to the middle and winding round the other."""
    bx, by = base_world(LX, EY, ES, 1)
    x0 = bx if side > 0 else 2 * CX - bx
    x1 = CX + 110 * side
    pts = []
    for i in range(1, 41):
        f = i / 40
        x = lerp(x0, x1, f)
        lift = -math.sin(f * math.pi * .9) * 70 - f * 30
        wav = math.sin((x - CX) * .035 + t * 1.5) * amp * clamp((f - .25) * 2.5) * side
        pts.append((x, by - 20 + lift + wav))
    return pts


def s4(g, u, I):          # they gently twist their trunks together, like a hug
    grassland(g, I.t, warm=.15)
    elephant(g, LX, EY, ES, I.t, 1, 'none', eye='happy', seed=0)
    elephant(g, RX, EY, ES, I.t, -1, 'none', eye='happy', seed=1.3)
    amp = 34 * I.at('twist', 1.0)
    reach = ease(prog(u, 0, .35))
    bL = base_world(LX, EY, ES, 1)
    tube(g, [bL] + twist_pts(1, amp, I.t), 70 * ES, 34 * ES, upto=.15 + .85 * reach)
    tube(g, [(2 * CX - bL[0], bL[1])] + twist_pts(-1, amp, I.t), 70 * ES, 34 * ES, upto=.15 + .85 * reach)
    h = I.at('hug', .6)
    pop_heart(g, CX, 760, 70, h, PINK, I.t)
    pop_heart(g, CX - 160, 720, 34, h, '#FF9EC0', I.t)
    pop_heart(g, CX + 160, 710, 30, h, '#FF9EC0', I.t)
    label(g, CX, 560, 'A TRUNK HUG!', h, 360, YELLOW, 42)


def s5(g, u, I):          # some even pop a trunk tip into a friend's mouth
    grassland(g, I.t, trees=False)
    lx, rx, y, s = 20, 1010, 1320, .95
    elephant(g, lx, y, s, I.t, 1, 'up', mouth='open', seed=.3)
    elephant(g, rx, y, s, I.t, -1, 'none', seed=1.0)
    mouth = to_world(lx, y, s, 1, (262, -322))
    b = base_world(rx, y, s, -1)
    p = I.at('pop', 1.0)
    pts = bez(b, (b[0] - 60, b[1] + 140), (mouth[0] + 160, mouth[1] + 120), (mouth[0] + 24, mouth[1] + 6), 40)
    tube(g, pts, 70 * s, 34 * s, upto=.2 + .8 * ease(p))
    m = I.at('mouth', .5)
    g.qmark(CX + 60, 640, 120 * S(out_back(m)), YELLOW)
    g.text(CX + 150, 650, '!', 120 * S(out_back(m)), YELLOW, outline=NAVY, ow=8) if m > 0 else None
    for k in range(3):
        g.sparkle(mouth[0] + 40 + k * 50, mouth[1] - 120 + (k % 2) * 30, 14 * m, '#FFFFFF')


def grass_tuft(g, x, y, s):
    with g.at(x, y, s):
        for k in range(7):
            ang = -math.pi / 2 + (k - 3) * .22
            g.ctx.move_to(0, 0); g.ctx.curve_to(math.cos(ang) * 40, math.sin(ang) * 60, math.cos(ang) * 70, math.sin(ang) * 90, math.cos(ang) * 90, math.sin(ang) * 120)
            g.stroke('#4FA83E' if k % 2 else '#6CC24F', 14)


def fruit(g, x, y, s):
    with g.at(x, y, s):
        g.blob(0, 0, 48, '#FF6B5A')
        g.ctx.move_to(0, -44); g.ctx.curve_to(4, -64, 10, -70, 14, -74); g.stroke('#7A4A2A', 7)
        g.ellipse(22, -60, 22, 10); g.fill('#5DB55A')


def leaf_twig(g, x, y, s):
    with g.at(x, y, s, rot=-.4):
        g.ctx.move_to(-80, 0); g.ctx.line_to(80, 0); g.stroke('#8A5A36', 8)
        for k in range(4):
            for sg in (-1, 1):
                lx = -55 + k * 40
                g.ellipse(lx + 10, sg * 22, 24, 12); g.fill('#5DB55A')


def s6(g, u, I):          # scientists think it may tell them what a friend ate
    grassland(g, I.t)
    elephant(g, 200, 1150, .68, I.t, 1, 'curl', seed=.5)
    tip = to_world(200, 1150, .68, 1, POSES['curl'][2])
    # sniff wiggles at the trunk tip
    for k in range(3):
        d = (I.t * .9 + k / 3) % 1
        g.ctx.new_path()
        x0, y0 = tip[0] + 20 + d * 60, tip[1] - 20 - d * 120
        g.ctx.move_to(x0, y0)
        g.ctx.curve_to(x0 + 18, y0 - 20, x0 - 18, y0 - 40, x0, y0 - 60)
        g.stroke('#FFFFFF', 7, (1 - d) * .9)
    # thought cloud with foods
    p = I.at('think', .6)
    if p > 0:
        with g.at(700, 700, S(out_back(p))):
            for dx, dy, r in ((-140, 10, 90), (-50, -60, 110), (70, -50, 110), (150, 20, 90), (40, 70, 110), (-90, 80, 95)):
                g.circle(dx, dy, r)
            g.fill('#FFFFFF')
        g.circle(470, 860, 22 * p); g.fill('#FFFFFF')
        g.circle(530, 815, 32 * p); g.fill('#FFFFFF')
    a = I.at('ate', .5)
    if a > 0:
        grass_tuft(g, 610, 790, S(out_back(a)))
        fruit(g, 720, 720, S(out_back(clamp(a * 1.3 - .15))))
        leaf_twig(g, 800, 640, S(out_back(clamp(a * 1.5 - .4))))
    g.qmark(870, 860, 100 * S(out_back(I.at('friend', .5))), YELLOW)
    label(g, 640, 1040, 'YUMMY CLUES', I.at('tell', .5), 340, MINT, 40)


def s7(g, u, I):          # elephants flap their ears and rumble hello
    grassland(g, I.t, pond=True)
    f = I.at('flap', .4) * (1 - I.at('rumble', 1.4) * .4)
    elephant(g, 360, 1140, .9, I.t, 1, 'down', ear=f, mouth='open' if I.at('rumble', .3) > 0 else 'smile', seed=.1)
    r = I.at('rumble', .6)
    mouth = to_world(360, 1140, .9, 1, (262, -322))
    rumble_rings(g, mouth[0] + 60, mouth[1], I.t, r, 4, 320, '#FFFFFF')
    label(g, 220, 580, 'FLAP FLAP!', I.at('flap', .5), 300, YELLOW, 40)
    label(g, 770, 1000, 'RUMBLE!', r, 260, MINT, 44)


def s8(g, u, I):          # some rumbles are so low people can barely hear them
    grassland(g, I.t, top='#8AD0F7')
    elephant(g, 150, 1130, .55, I.t, 1, 'down', mouth='open', seed=.7)
    m = to_world(150, 1130, .55, 1, (262, -322))
    p = I.at('low', 1.0)
    # long, slow wave rolling to the right
    for k in range(3):
        g.ctx.new_path()
        for i in range(0, 61):
            f = i / 60
            x = lerp(m[0] + 30, 900, f)
            yy = m[1] + 40 + k * 70 + math.sin(f * 7 - I.t * 3 + k) * 34 * (1 - f * .5)
            (g.ctx.move_to if i == 0 else g.ctx.line_to)(x, yy)
        g.stroke('#FFFFFF', 14, .95 * p * (1 - k * .25))
    person_silhouette(g, 830, 1150, .9)
    h = I.at('barely', .6)
    g.qmark(740, 760, 90 * S(out_back(h)), YELLOW)
    label(g, 470, 600, 'SO LOW!', p, 240, YELLOW, 44)


def s9(g, u, I):          # when a friend is watching, they may swing their trunks, like a wave
    grassland(g, I.t, warm=.2)
    sw = I.at('swing', .6)
    k = .5 + .5 * math.sin(I.t * 5) if sw > 0 else 0
    elephant(g, 230, 1140, .66, I.t, 1, 'up', None, 0, ctrl=trunk_ctrl('upl', 'upr', k) if sw > 0 else None, seed=.2)
    elephant(g, 830, 1150, .45, I.t, -1, 'down', calf=True, seed=2.1)
    # dotted "looking" line from the calf's eye
    w = I.at('watching', .8)
    if w > 0:
        e = to_world(830, 1150, .45, -1, (250, -452))
        tgt = (lerp(e[0], 470, w), lerp(e[1], 760, w))
        g.ctx.move_to(e[0] - 20, e[1]); g.ctx.line_to(*tgt)
        g.stroke('#FFFFFF', 8, .9, dash=[3, 20])
    if sw > 0:
        top = to_world(230, 1140, .66, 1, (380, -640))
        for d in (-1, 1):
            g.ctx.new_path(); g.ctx.arc(top[0], top[1] + 60, 150, -math.pi / 2 + d * .55 - .2, -math.pi / 2 + d * .55 + .2)
            g.stroke('#FFFFFF', 9, .8 * sw)
    label(g, 640, 580, 'A TRUNK WAVE!', I.at('wave', .5), 380, YELLOW, 42)


def s10(g, u, I):         # question: how do you say hello to your best friend?
    grassland(g, I.t, top='#8ED2FF')
    mascots.draw(g, 'pip', 230, 1040, 300, I.t, 'think')
    items = [('WAVE', YELLOW), ('HUG', PINK), ('HIGH FIVE', MINT)]
    for k, (txt, col) in enumerate(items):
        p = prog(u, .1 + k * .12, .35 + k * .12)
        label(g, 640, 640 + k * 120 + 6 * math.sin(I.t * 2 + k), txt, p, 300, col, 42, NAVY if col != PINK else '#FFFFFF')
    sw = .5 + .5 * math.sin(I.t * 4)
    elephant(g, 830, 1170, .32, I.t, -1, 'upl', 'upr', sw, seed=.9)
    g.qmark(420, 700, 110 * S(out_back(I.at('friend', .5))), '#FFFFFF')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10])}
