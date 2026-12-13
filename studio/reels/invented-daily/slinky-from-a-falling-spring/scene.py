"""Invented Daily #9: How a falling spring became the Slinky. Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, shade, mix

OR = '#FF8A1F'
CY = '#3DE8FF'
RED = '#FF4D5A'
GREEN = '#5CFF9D'
GOLD = '#FFC93C'
SIL = '#1E3046'
DARK = '#0B1320'
WOOD = '#8A5A34'
STEEL = '#C9D3DD'
PAPER = '#F5EEDC'


def sat(g, x=0, y=0, s=1.0, **kw):
    return g.at(x, y, s if abs(s) > .002 else .002, **kw)


def gizmo(g, x, y, size, t, pose='idle', look=(0, 0), a=1.0):
    mascots.draw(g, 'gizmo', x, y, size, t, pose, look, alpha=a)


# ------------------------------------------------------------------ the spring
def ring(g, x, y, r, ang, a=1.0, hot=0.0):
    """One coil seen as a thin ellipse; ang = direction of the spring's axis."""
    with g.at(x, y, 1, rot=ang):
        g.ellipse(0, 0, r * .28, r); g.stroke('#5E6C7A', 6, a)
        g.ctx.new_path()
        g.ctx.save(); g.ctx.scale(r * .28, r); g.ctx.arc(0, 0, 1, -math.pi / 2, math.pi / 2); g.ctx.restore()
        col = mix(STEEL, OR, hot) if hot > 0 else '#F2F6FA'
        g.stroke(col, 4, a)
        if hot > .05:
            g.glow(0, 0, r * .9, OR, .35 * hot * a)


def coil(g, pts, r, a=1.0, hot=None):
    """pts: list of (x, y, axis_angle). hot: function(index) -> 0..1 highlight."""
    for k, (x, y, an) in enumerate(pts):
        ring(g, x, y, r, an, a, hot(k) if hot else 0.0)


def stack_pts(x, y, n, gap=9):
    """Compressed stack standing on (x, y) (bottom), going up."""
    return [(x, y - 6 - k * gap, math.pi / 2) for k in range(n)]


def bez(p0, p1, p2, t):
    return ((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0],
            (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1])


def walk_pts(A, B, w, n=26, gap=9, height=200):
    """A slinky walking from a stack on A to a stack on B; w 0..1."""
    nA = int(round(n * .42 * (1 - w)))
    nB = int(round(n * .42 * w))
    nArc = n - nA - nB
    pts = stack_pts(A[0], A[1], nA, gap)
    topA = (A[0], A[1] - 6 - nA * gap)
    topB = (B[0], B[1] - 6 - nB * gap)
    ctrl = ((topA[0] + topB[0]) / 2, min(topA[1], topB[1]) - height * (.4 + .6 * math.sin(math.pi * clamp(w * 1.1))))
    arc = []
    for k in range(nArc):
        tt = (k + .5) / nArc
        x, y = bez(topA, ctrl, topB, tt)
        x2, y2 = bez(topA, ctrl, topB, min(1, tt + .01))
        x1, y1 = bez(topA, ctrl, topB, max(0, tt - .01))
        arc.append((x, y, math.atan2(y2 - y1, x2 - x1)))
    pts += arc
    pts += list(reversed(stack_pts(B[0], B[1], nB, gap)))
    return pts


def hang_pts(x, ytop, L, n=30, front=0.0):
    """Hanging slinky from ytop, length L; coils above the collapse front bunch onto it."""
    pts = []
    fy = ytop + L * (2 * front - front * front)
    for k in range(n):
        s = k / (n - 1)
        y = ytop + L * (2 * s - s * s)
        if s < front:
            y = fy - (front - s) * 60
        pts.append((x, y, math.pi / 2))
    return pts


def stairs(g, x0, y0, n, w, h, glow=1.0):
    """Steps going down to the right; step k top-left at (x0 + k * w, y0 + k * h)."""
    for k in range(n):
        x, y = x0 + k * w, y0 + k * h
        g.rrect(x, y, w + 4 if k < n - 1 else 1200, 520, 0)
        g.paint(g.lgrad(0, y, 0, y + 420, [(0, (.165, .247, .341, 1)), (.5, (.075, .133, .208, .8)), (1, (.075, .133, .208, 0))]))
        g.ctx.move_to(x, y); g.ctx.line_to(x + w + (0 if k < n - 1 else 600), y); g.stroke(OR, 5, .8 * glow)
        g.glow(x + w / 2, y, w * .6, OR, .12 * glow)


def shelf(g, x, y, w, items=True):
    g.rrect(x, y, w, 26, 6); g.fill(WOOD, keep=True); g.stroke(shade(WOOD, -.3), 3)
    for side in (x + 30, x + w - 30):
        g.poly([(side - 10, y + 26), (side + 10, y + 26), (side, y + 80)]); g.fill(shade(WOOD, -.2))
    if items:
        g.rrect(x + 20, y - 90, 70, 90, 6); g.fill('#3A5878')
        g.rrect(x + 96, y - 70, 50, 70, 6); g.fill('#5A6B7C')


def silhouette(g, x, y, h, col=SIL, rim=CY, a=1.0, arm=0.0):
    """Faceless figure, feet at (x, y)."""
    s = h / 600
    cx = g.ctx
    with sat(g, x, y, s, alpha=a):
        g.shadow(0, 0, 110, 16, .3)
        for side in (-1, 1):
            g.rrect(side * 34 - 24, -230, 48, 230, 20); g.fill(shade(col, -.25))
        for side in (-1, 1):
            rot = .12 if side < 0 else -.12 - arm
            with g.at(side * 96, -420, 1, rot=rot):
                g.rrect(-24, 0, 48, 210, 24); g.fill(shade(col, .08))
                g.circle(0, 214, 24); g.fill(shade(col, .15))
        cx.new_path()
        cx.move_to(-70, -455)
        cx.curve_to(-110, -450, -118, -420, -118, -380)
        cx.line_to(-110, -215); cx.line_to(110, -215); cx.line_to(118, -380)
        cx.curve_to(118, -420, 110, -450, 70, -455)
        cx.close_path()
        g.paint(g.lgrad(-120, 0, 120, 0, [(0, shade(col, .12)), (1, shade(col, -.1))]), keep=True)
        g.stroke(rim, 4, .55)
        g.rrect(-18, -490, 36, 44, 10); g.fill(col)
        g.circle(0, -540, 64); g.fill(col, keep=True); g.stroke(rim, 4, .55)


def hand(g, x, y, s, open_=0.0, col='#2A4160', rim=CY, a=1.0):
    """Faceless hand from above, fingertips pinching at (x, y)."""
    with sat(g, x, y, s, alpha=a):
        g.rrect(-40, -260, 80, 200, 36); g.fill(col, keep=True); g.stroke(rim, 3, .5)
        for side in (-1, 1):
            with g.at(side * 22, -80, 1, rot=side * (.15 + .6 * open_)):
                g.rrect(-14, 0, 28, 80, 14); g.fill(shade(col, .1), keep=True); g.stroke(rim, 3, .4)


def ship(g, x, y, s, t):
    roll = math.sin(t * 1.4) * .12
    with sat(g, x, y + math.sin(t * 1.4 + 1) * 8, s, rot=roll):
        g.poly([(-260, -20), (260, -20), (200, 90), (-210, 90)])
        g.paint(g.lgrad(0, -20, 0, 90, [(0, '#C94A3A'), (1, '#7A2A20')]))
        g.rrect(-120, -120, 200, 100, 10); g.fill('#E8EEF3')
        for k in range(4):
            g.circle(-90 + k * 45, -70, 12); g.fill('#3A5878')
        g.rrect(-40, -200, 40, 80, 6); g.fill('#5A6B7C')
        # instrument on deck: a gimballed compass, kept level
        with g.at(160, -60, 1, rot=-roll):
            g.circle(0, 0, 40); g.fill('#E8EEF3', keep=True); g.stroke(GOLD, 6)
            g.poly([(0, -30), (8, 0), (-8, 0)]); g.fill(RED)
    for k in range(3):
        g.ctx.new_path()
        y0 = y + 90 * s + k * 26
        g.ctx.move_to(x - 420, y0)
        for i in range(17):
            xx = x - 420 + i * 52
            g.ctx.line_to(xx, y0 + math.sin(t * 2 + i * .7 + k) * 12)
        g.stroke(CY, 5, .6 - k * .15)


def book(g, x, y, s, t, word=None, a=1.0):
    with sat(g, x, y, s, alpha=a):
        g.shadow(0, 170, 300, 20, .35)
        g.poly([(-310, -150), (0, -120), (0, 170), (-310, 140)]); g.fill(PAPER)
        g.poly([(310, -150), (0, -120), (0, 170), (310, 140)]); g.fill(shade(PAPER, -.05))
        g.ctx.move_to(0, -120); g.ctx.line_to(0, 170); g.stroke('#C9B48A', 4)
        for k in range(7):
            yy = -90 + k * 34
            g.rrect(-280, yy, 230 - (k % 3) * 40, 9, 4); g.fill('#B9A982', .7)
            if not word or k not in (2, 3):
                g.rrect(40, yy, 230 - (k % 2) * 50, 9, 4); g.fill('#B9A982', .7)
        if word:
            g.text(150, -10, word, 46, '#2A2210')
            g.text(150, 30, 'sleek and graceful', 26, '#5A4A2A', which='body')


def storefront(g, x, y, t):
    g.rrect(x - 400, y - 330, 800, 470, 14); g.fill('#3A4A5E', keep=True); g.stroke('#5A6B7C', 4)
    g.rrect(x - 360, y - 300, 720, 70, 10); g.fill(OR)
    g.text(x, y - 250, 'DEPARTMENT STORE', 40, DARK)
    for k in range(10):
        g.circle(x - 340 + k * 75, y - 315, 7); g.fill(GOLD, .5 + .5 * math.sin(t * 6 + k))
    g.rrect(x - 360, y - 210, 720, 330, 8); g.fill('#1A2C40')


# ------------------------------------------------------------------ shots
def walk_phase(t, period=1.6):
    return ease((t / period) % 1)


def s0(g, u, I):          # poster: a Slinky walking down glowing stairs; a shelf above
    stairs(g, 40, 780, 3, 300, 150)
    shelf(g, 40, 620, 250)
    w = walk_phase(I.t, 1.8)
    step = int(I.t / 1.8) % 2
    A = (190 + step * 300, 780 + step * 150)
    B = (A[0] + 300, A[1] + 150)
    coil(g, walk_pts(A, B, w, n=30, gap=11, height=260), 66)
    # a ghosted spring tipping off the shelf
    for k in range(3):
        with g.at(260 + k * 28, 575 + k * 40, 1, rot=.4 + k * .3, alpha=.2 + .15 * k):
            coil(g, stack_pts(0, 0, 8, 7), 26)
    for k in range(3):
        g.ctx.new_path(); g.ctx.arc((A[0] + B[0]) / 2, A[1] - 40, 190 + k * 28, math.pi * 1.15, math.pi * 1.85)
        g.stroke(CY, 4, .35 - k * .1)
    gizmo(g, 830, 1070, 150, I.t, 'wow', look=(-1, -.4))


def s1(g, u, I):          # 1943: springs for ships
    ship(g, 470, 900, .95, I.t)
    with sat(g, 760, 660, out_back(prog(u, .5, 1.0))):
        g.circle(0, 0, 90); g.fill(DARK, .85, keep=True); g.stroke(CY, 4, .8)
        coil(g, hang_pts(0, -55, 100, n=12), 30)
    with sat(g, 230, 640, out_back(I.at('1943', .45))):
        g.pill(0, 0, 180, 62, OR, '1943', DARK, 36)
    with sat(g, 760, 790, out_back(I.at('ships', .45))):
        g.pill(0, 0, 240, 54, CY, 'SHIP SPRINGS', DARK, 26)


def s2(g, u, I):          # the story goes: knocked off a shelf
    shelf(g, 280, 760, 420)
    silhouette(g, 180, 1180, 560, arm=.9 * ease(prog(u, .5, 1.1)))
    p = ease(prog(u, 1.2, 2.2))
    x = lerp(600, 760, p)
    y = lerp(740, 760, p) + 380 * p * p
    with g.at(x, y, 1, rot=p * 2.4):
        coil(g, stack_pts(0, 0, 12, 8), 40)
    if p > 0:
        g.arrow(640, 690, 760, 760, OR, 8, 24, a=1 - p)
    with sat(g, 760, 600, out_back(prog(u, .1, .6))):
        g.pill(0, 0, 260, 56, GOLD, 'THE STORY GOES', DARK, 26)


def s3(g, u, I):          # it stepped down in arcs, then stood upright
    stairs(g, 130, 700, 3, 230, 170)
    seg = u / 1.3
    k = min(int(seg), 1)
    w = ease(clamp(seg - k)) if seg < 2 else 1.0
    A = (245 + k * 230, 700 + k * 170)
    B = (A[0] + 230, A[1] + 170)
    coil(g, walk_pts(A, B, w, n=26, height=210), 48)
    if seg >= 2:
        g.glow(B[0], B[1] - 110, 160, GREEN, .25)
        with sat(g, B[0] + 170, B[1] - 160, out_back(clamp((seg - 2) * 2))):
            g.circle(0, 0, 46); g.fill(GREEN)
            g.check(0, 4, .9, DARK)
    with sat(g, 760, 600, out_back(I.at('stepped', .45))):
        g.pill(0, 0, 240, 58, OR, 'STEPPED!', DARK, 30)


def s4(g, u, I):          # Betty found the name in a dictionary
    silhouette(g, 190, 1180, 520, arm=.3)
    p = ease(prog(u, .3, 1.2))
    book(g, 600, 880, lerp(.6, .75, p), I.t, a=p)
    with sat(g, 600, 640, out_back(I.at('dictionary', .45))):
        g.pill(0, 0, 260, 58, CY, 'DICTIONARY', DARK, 28)
    with sat(g, 190, 560, out_back(I.at('betty', .45))):
        g.pill(0, 0, 180, 54, OR, 'BETTY', DARK, 28)


def s5(g, u, I):          # Slinky: sleek and graceful
    book(g, 490, 760, .95, I.t, word='slinky')
    ps = I.at('slinky', .5)
    g.glow(632, 740, 160, GOLD, .4 * ps)
    w = walk_phase(I.t, 1.4)
    coil(g, walk_pts((330, 1130), (650, 1130), w, n=24, height=120), 40)


def s6(g, u, I):          # 1945: a Philadelphia store, a live demo
    storefront(g, 490, 930, I.t)
    # sloped demo board inside the window
    g.ctx.move_to(170, 860); g.ctx.line_to(810, 1040); g.stroke(WOOD, 16)
    tt = (I.t / 1.4) % 1
    seg = int(I.t / 1.4) % 3
    A = (230 + seg * 180, 860 + seg * 51 - 8)
    B = (A[0] + 180, A[1] + 51)
    coil(g, walk_pts(A, B, ease(tt), n=18, height=110), 30)
    for k, x in enumerate((120, 860)):
        silhouette(g, x, 1190, 330, a=.95, arm=.2 * k)
    with sat(g, 250, 560, out_back(I.at('1945', .45))):
        g.pill(0, 0, 180, 62, OR, '1945', DARK, 36)
    with sat(g, 720, 560, out_back(I.at('philadelphia', .45))):
        g.pill(0, 0, 290, 56, CY, 'PHILADELPHIA', DARK, 26)


def s7(g, u, I):          # 400 sold in about 90 minutes
    p = prog(u, .2, 1.8)
    g.counter(320, 820, 0, 400, p, size=170, col=GOLD)
    g.text(320, 890, 'SOLD', 40, '#FFFFFF')
    # clock sweeping 90 minutes
    cx_, cy_ = 740, 760
    g.circle(cx_, cy_, 110); g.fill('#E8EEF3', keep=True); g.stroke('#5A6B7C', 8)
    g.ctx.move_to(cx_, cy_); g.ctx.arc(cx_, cy_, 100, -math.pi / 2, -math.pi / 2 + math.tau * min(1, 1.5 * ease_out(p)) - .001); g.ctx.close_path()
    g.fill(OR, .55)
    an = -math.pi / 2 + math.tau * 1.5 * ease_out(p)
    g.ctx.move_to(cx_, cy_); g.ctx.line_to(cx_ + math.cos(an) * 80, cy_ + math.sin(an) * 80); g.stroke(DARK, 8)
    g.text(cx_, cy_ + 170, '90 MIN', 44, '#FFFFFF')
    # boxes stacking
    nb = int(lerp(0, 9, ease_out(p)))
    for k in range(nb):
        bx, by = 180 + (k % 3) * 120, 1150 - (k // 3) * 80
        g.rrect(bx, by - 70, 110, 70, 8); g.fill(OR if k % 2 else GOLD, keep=True); g.stroke(DARK, 3, .5)
        g.text(bx + 55, by - 25, 'SLINKY', 20, DARK)


def s8(g, u, I):          # each step sends a wave through the coils
    stairs(g, 100, 760, 3, 260, 150)
    tt = (I.t / 1.8) % 1
    A, B = (230, 760), (490, 910)
    pts = walk_pts(A, B, ease(tt), n=30, height=230)
    front = (I.t * 1.6) % 1
    n = len(pts)
    coil(g, pts, 50, hot=lambda k: clamp(1 - abs(k / n - front) * 6) * ease(prog(u, .8, 1.4)))
    with sat(g, 760, 620, out_back(I.at('wave', .45))):
        g.pill(0, 0, 200, 58, OR, 'WAVE', DARK, 30)


def s9(g, u, I):          # coils pass the energy along, end over end
    tt = (I.t / 1.5) % 1
    A, B = (250, 1000), (700, 1000)
    pts = walk_pts(A, B, ease(tt), n=30, height=260)
    n = len(pts)
    front = (I.t * 1.2) % 1
    g.ctx.move_to(120, 1000); g.ctx.line_to(860, 1000); g.stroke(OR, 5, .7)
    coil(g, pts, 56, hot=lambda k: clamp(1 - abs(k / n - front) * 5))
    pe = I.at('end', .5)
    with sat(g, 475, 620, out_back(pe)):
        g.ctx.new_path(); g.ctx.arc(0, 0, 70, math.pi * .2, math.pi * 1.6); g.stroke(CY, 8)
        g.poly([(70 * math.cos(math.pi * 1.6) - 20, 70 * math.sin(math.pi * 1.6)), (70 * math.cos(math.pi * 1.6) + 20, 70 * math.sin(math.pi * 1.6) - 10), (70 * math.cos(math.pi * 1.6) + 10, 70 * math.sin(math.pi * 1.6) + 22)]); g.fill(CY)
    with sat(g, 760, 1100, out_back(I.at('energy', .45))):
        g.pill(0, 0, 220, 56, GOLD, 'ENERGY', DARK, 28)


def s10(g, u, I):         # now drop one from the top
    sway = math.sin(I.t * 1.5) * 6
    coil(g, hang_pts(490 + sway, 610, 470, n=30), 50)
    hand(g, 490 + sway, 600, .9)
    with sat(g, 780, 1000, out_back(I.at('drop', .45))):
        g.pill(0, 0, 180, 60, OR, 'DROP', DARK, 32)
    with sat(g, 200, 1000, out_back(ease(prog(u, 1.6, 2.2)))):
        g.qmark(0, 0, 120, CY)


def collapse_view(g, u, I, start, dur=1.0):
    """Shared falling-slinky view: the collapse front runs down at a steady pace; the bottom waits, then all falls."""
    f = clamp((u - start) / dur)
    after = max(0.0, u - start - dur)
    fall = min(700.0, 900 * after * after)
    front = 1 - math.sqrt(max(0.0, 1 - f))
    pts = hang_pts(490, 610, 470, n=30, front=front)
    pts = [(x, y + fall, a) for (x, y, a) in pts]
    hand(g, 490, 600 - 40 * clamp((u - start) * 3), .9, open_=clamp((u - start + .2) * 3), a=1 - clamp((u - start) * 1.5))
    g.ctx.move_to(330, 1080); g.ctx.line_to(650, 1080); g.stroke(GREEN, 4, .8, dash=[14, 10])
    coil(g, pts, 50, a=clamp(1 - fall / 600), hot=lambda k: clamp(1 - abs(k / 29 - front) * 8) if f < 1 else 0)
    return f


def s11(g, u, I):         # the bottom hangs in midair about a third of a second
    f = collapse_view(g, u, I, .3, 2.6)
    g.text(800, 760, f'{.3 * f:.1f} s', 90, GOLD)
    with sat(g, 800, 860, out_back(I.at('hangs', .45))):
        g.pill(0, 0, 250, 56, GREEN, 'BOTTOM WAITS', DARK, 26)
    g.text(200, 760, 'SLOW-MO', 30, CY, a=.8)


def s12(g, u, I):         # it waits for the collapsing coils to reach it
    uu = u % 2.4
    f = collapse_view(g, uu, I, .2, 1.5)
    fy = 610 + 470 * f
    if f < 1:
        g.arrow(240, fy - 60, 240, fy + 20, OR, 8, 24)
        g.text(240, fy - 80, 'WAVE', 30, OR)
    with sat(g, 780, 1120, out_back(I.at('reach', .45))):
        g.pill(0, 0, 200, 56, OR, 'THEN IT FALLS', DARK, 24)


def card(g, x, y, kind, t, p):
    with sat(g, x, y, lerp(.5, 1, p), alpha=clamp(p * 2)):
        g.card(-105, -130, 210, 250, '#1A2C40', 34, border='#3A5878')
        if kind == 'stairs':
            for k in range(3):
                g.rrect(-70 + k * 40, -40 + k * 40, 140 - k * 40, 30, 4); g.fill(OR, .7)
        elif kind == 'slinky':
            coil(g, stack_pts(0, 70, 14, 9), 50)
        else:
            g.qmark(0, 0, 150, OR, a=.7 + .3 * math.sin(t * 4))


def s13(g, u, I):         # did your Slinky make it down the stairs?
    for k, (x, kind) in enumerate(((215, 'stairs'), (490, 'slinky'), (765, 'what'))):
        card(g, x, 760, kind, I.t, out_back(prog(u, .1 + k * .2, .55 + k * .2)))
    gizmo(g, 490, 1050, 200, I.t, 'think', look=(0, -.6))


SHOTS = {0: s0, 1: s1, 2: s2, 3: s3, 4: s4, 5: s5, 6: s6, 7: s7, 8: s8, 9: s9, 10: s10, 11: s11, 12: s12, 13: s13}
