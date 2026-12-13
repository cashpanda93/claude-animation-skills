"""Invented Daily #6: The Post-it Note started as a failed glue. Visual zone y 520-1180, centre x 490."""
import math
import random

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, shade, mix

CX = 490
OR = '#FF8A1F'
CY = '#3DE8FF'
YEL = '#FFE45C'
YEL_D = '#E9C832'
PAPER = '#F4EFE2'
RED = '#FF4D5A'
GREEN = '#5CFF9D'
GOLD = '#FFC93C'
SIL = '#1E3046'
DARK = '#0B1320'
GLASS = '#BFE3F5'


def sat(g, x=0, y=0, s=1.0, **kw):
    return g.at(x, y, s if abs(s) > .002 else .002, **kw)


def gizmo(g, x, y, size, t, pose='idle', look=(0, 0), a=1.0):
    mascots.draw(g, 'gizmo', x, y, size, t, pose, look, alpha=a)


def note(g, x, y, w, curl=0.0, col=YEL, a=1.0, lines=True, rot=0.0):
    """Square sticky note centred at (x, y); curl 0..1 lifts the bottom-right corner."""
    with g.at(x, y, 1, rot=rot, alpha=a):
        h = w
        g.shadow(0, h / 2 + 8, w * .45, 14, .25)
        c = curl * w * .45
        pts = [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2 - c), (w / 2 - c, h / 2), (-w / 2, h / 2)]
        g.poly(pts)
        g.paint(g.lgrad(0, -h / 2, 0, h / 2, [(0, shade(col, -.08)), (.18, col), (1, shade(col, .06))]))
        # glue band at the top
        g.rrect(-w / 2, -h / 2, w, h * .2, 0); g.fill(shade(col, -.1), .5)
        if lines:
            for k in range(3):
                yy = -h * .12 + k * h * .18
                g.ctx.move_to(-w * .34, yy); g.ctx.line_to(w * (.3 - .1 * (k == 2)), yy)
            g.stroke('#B89A2A', max(3, w * .02), .55)
        if c > 1:
            # the curled-up underside of the corner
            g.poly([(w / 2, h / 2 - c), (w / 2 - c, h / 2), (w / 2 - c * 1.15, h / 2 - c * 1.15)])
            g.paint(g.lgrad(w / 2 - c, h / 2 - c, w / 2, h / 2, [(0, shade(col, -.25)), (1, shade(col, .1))]))


def sphere(g, x, y, r, a=1.0, col='#FFF2A8'):
    g.circle(x, y, r)
    g.paint(g.rgrad(x - r * .35, y - r * .35, r * 1.2, [(0, '#FFFFFF'), (.35, col), (1, shade(col, -.35))]))
    if a < 1:
        pass


def silhouette(g, x, y, h, col=SIL, rim=CY, a=1.0, arm=0.0, coat=False):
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
        cx.line_to(-110, -215 + (60 if coat else 0)); cx.line_to(110, -215 + (60 if coat else 0)); cx.line_to(118, -380)
        cx.curve_to(118, -420, 110, -450, 70, -455)
        cx.close_path()
        body = '#DDE6EE' if coat else col
        g.paint(g.lgrad(-120, 0, 120, 0, [(0, shade(body, .12)), (1, shade(body, -.1))]), keep=True)
        g.stroke(rim, 4, .55)
        g.rrect(-18, -490, 36, 44, 10); g.fill(col)
        g.circle(0, -540, 64); g.fill(col, keep=True); g.stroke(rim, 4, .55)


def book(g, x, y, s, open_=1.0, col='#7A2E3A'):
    """Open hymn book seen from the front, spine centre at (x, y)."""
    with sat(g, x, y, s):
        g.shadow(0, 150, 300, 20, .35)
        g.rrect(-300, -170, 600, 330, 18); g.fill(col)
        for side in (-1, 1):
            g.ctx.new_path()
            g.ctx.move_to(0, -150); g.ctx.curve_to(side * 90, -175, side * 200, -165, side * 280, -150)
            g.ctx.line_to(side * 280, 145); g.ctx.curve_to(side * 200, 130, side * 90, 135, 0, 150)
            g.ctx.close_path()
            g.paint(g.lgrad(0, 0, side * 280, 0, [(0, '#D9D1BC'), (.15, PAPER), (1, '#FBF8F0')]))
            for k in range(6):
                yy = -90 + k * 38
                g.ctx.move_to(side * 40, yy); g.ctx.line_to(side * 240, yy)
            g.stroke('#9C927C', 3, .6)
            for k in range(5):
                g.circle(side * (70 + k * 36), -90 + (k % 3) * 38 + 2, 6); g.fill('#3B3326', .7)


def lens(g, x, y, r, inner):
    g.circle(x, y, r + 14); g.fill('#2E3A46')
    with g.clip_rect(x - r, y - r, 2 * r, 2 * r, r):
        g.rrect(x - r, y - r, 2 * r, 2 * r, 0); g.fill('#101C2A')
        inner()
    g.circle(x, y, r); g.stroke(CY, 6, .8)
    g.ctx.new_path(); g.ctx.arc(x, y, r * .82, 3.6, 4.4); g.stroke('#FFFFFF', 6, .35)


def sphere_bed(g, x0, x1, ybase, r, t, lift=0.0, seed=3):
    R = random.Random(seed)
    x = x0
    out = []
    while x < x1:
        rr = r * R.uniform(.7, 1.15)
        out.append((x + rr, ybase - rr, rr))
        x += rr * 2.05
    return out


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: a big note peeling up, lens on its sticky spheres
    g.glow(420, 860, 380, YEL, .12)
    curl = .35 + .1 * math.sin(I.t * 2)
    note(g, 410, 860, 500, curl=curl, rot=-.05)
    def inner():
        for k, (sx, sy, rr) in enumerate(sphere_bed(g, 560, 840, 1050, 26, I.t)):
            sphere(g, sx, sy, rr)
        g.rrect(560, 1050, 300, 60, 0); g.fill(YEL_D)
    lens(g, 700, 1030, 120, inner)
    gizmo(g, 840, 720, 170, I.t, 'wow', look=(-1, .2))
    p = I.at('failed', .5)
    if p > 0:
        for k, (sx, sy) in enumerate(((190, 620), (640, 600), (170, 1120))):
            g.sparkle(sx, sy, 18 * out_back(p), '#FFFFFF', p * (.6 + .4 * math.sin(I.t * 5 + k)))


def s1(g, u, I):          # 1968 lab: a faceless chemist wanting stronger glue
    g.rrect(140, 980, 720, 40, 10); g.fill('#3A5878')
    g.rrect(160, 1020, 30, 150, 6); g.fill('#2A3E55'); g.rrect(810, 1020, 30, 150, 6); g.fill('#2A3E55')
    silhouette(g, 300, 1170, 470, coat=True, arm=.5)
    # flasks
    for k, (fx, col) in enumerate(((560, GREEN), (660, CY), (760, OR))):
        g.poly([(fx - 18, 900), (fx + 18, 900), (fx + 50, 978), (fx - 50, 978)]); g.fill(GLASS, .55)
        g.poly([(fx - 33, 940), (fx + 33, 940), (fx + 50, 978), (fx - 50, 978)]); g.fill(col, .8)
        for b in range(3):
            ph = (I.t * .7 + b / 3 + k * .2) % 1
            g.circle(fx + 6 * math.sin(ph * 9), 930 - ph * 80, 6); g.fill(col, .7 * (1 - ph))
    with sat(g, 680, 640, out_back(I.at('1968', .45))):
        g.pill(0, 0, 200, 64, OR, '1968', DARK, 38)
    with sat(g, 660, 790, out_back(I.at('stronger', .45))):
        g.pill(0, 0, 330, 62, CY, 'GOAL: STRONGER', DARK, 30)


def s2(g, u, I):          # it barely stuck: a pull test with a weak meter
    p = ease(prog(u, .3, 1.8))
    g.rrect(180, 900, 380, 70, 10); g.fill('#C9D3DD')
    with g.at(0, -170 * p):
        g.rrect(180, 830, 380, 70, 10); g.fill(YEL)
        g.rrect(330, 740, 80, 92, 12); g.fill('#8E9AA6')
        g.arrow(370, 740, 370, 640, CY, 8, 26, a=.9)
    # threads of glue barely there
    for k in range(5):
        x = 210 + k * 80
        g.ctx.move_to(x, 900); g.ctx.line_to(x + 5, 900 - 170 * p)
    g.stroke('#FFF2A8', 2, .4 * (1 - p))
    # stick meter
    cxm, cym = 740, 980
    g.ctx.new_path(); g.ctx.arc(cxm, cym, 120, math.pi, 2 * math.pi); g.stroke('#2E3A46', 26)
    g.ctx.new_path(); g.ctx.arc(cxm, cym, 120, math.pi, math.pi + .5); g.stroke(RED, 26)
    ang = math.pi + lerp(.2, .35, math.sin(I.t * 3) * .5 + .5)
    g.ctx.move_to(cxm, cym); g.ctx.line_to(cxm + math.cos(ang) * 100, cym + math.sin(ang) * 100); g.stroke('#FFFFFF', 8)
    g.circle(cxm, cym, 14); g.fill('#FFFFFF')
    g.text(cxm, cym + 70, 'STICK', 34, '#FFFFFF')
    with sat(g, 740, 1110, out_back(I.at('barely', .45))):
        g.pill(0, 0, 200, 56, RED, 'WEAK', '#FFFFFF', 32)


def s3(g, u, I):          # for years nobody knew what it was for
    g.rrect(160, 1000, 680, 26, 8); g.fill(shade('#8A5A32', -.1))
    # jar on shelf with dust motes
    g.rrect(220, 840, 150, 160, 24); g.fill(GLASS, .5, keep=True); g.stroke('#FFFFFF', 3, .5)
    g.rrect(220, 900, 150, 100, 20); g.fill(YEL, .85)
    g.rrect(210, 820, 170, 34, 10); g.fill('#8E9AA6')
    for k in range(10):
        ph = (I.t * .15 + k / 10) % 1
        g.circle(200 + k * 20 + 20 * math.sin(ph * 6 + k), 780 + ph * 220, 4); g.fill('#FFFFFF', .4 * math.sin(ph * math.pi))
    # calendar flipping
    yr = 1968 + int(clamp(prog(u, .2, 2.0)) * 5.99)
    g.card(560, 640, 260, 300, '#F4EFE2', 24)
    g.rrect(560, 640, 260, 80, 24); g.fill(RED)
    g.rrect(560, 690, 260, 30, 0); g.fill(RED)
    g.text(690, 700, 'YEAR', 30, '#FFFFFF')
    g.text(690, 860, str(yr), 74, DARK)
    for k in range(2):
        g.circle(620 + k * 140, 640, 14); g.fill('#2E3A46')
    q = ease(prog(u, .8, 1.5))
    g.qmark(300, 720, 140 * max(q, .01), OR, a=q)


def s4(g, u, I):          # Art Fry had a choir problem
    g.rrect(150, 1000, 700, 40, 10); g.fill('#3A2A22')
    for k in range(3):
        x = 260 + k * 240
        silhouette(g, x, 1170, 360 if k != 1 else 420, col='#24405E' if k != 1 else '#2A4A6E', rim=CY if k == 1 else '#3A5878', a=1 if k == 1 else .75)
    # robes stripe for the middle one, holding a red book
    g.rrect(445, 880, 90, 64, 8); g.fill('#7A2E3A')
    for k in range(5):
        ph = (I.t * .4 + k / 5) % 1
        x = 300 + k * 110 + 30 * math.sin(ph * 6 + k)
        y = 760 - ph * 160
        a = math.sin(ph * math.pi)
        g.circle(x, y, 14); g.fill(GOLD, a)
        g.ctx.move_to(x + 13, y); g.ctx.line_to(x + 13, y - 50); g.stroke(GOLD, 5, a)
    with sat(g, 490, 600, out_back(I.at('art', .45))):
        g.pill(0, 0, 220, 60, CY, 'ART FRY', DARK, 32)
    pq = I.at('problem', .5)
    with sat(g, 600, 700, out_back(pq)):
        g.circle(0, 0, 44); g.fill(OR)
        g.text(0, 22, '!', 64, DARK)


def s5(g, u, I):          # bookmarks kept falling out of the hymn book
    tilt = .12 * math.sin(I.t * 2.2)
    with g.at(490, 820, 1, rot=tilt):
        book(g, 0, 0, .95)
    R = random.Random(5)
    for k in range(4):
        st = .2 + k * .5
        ph = clamp((u - st) / 1.6)
        if ph <= 0:
            with g.at(380 + k * 70, 680, 1, rot=.1 * k):
                g.rrect(-18, -70, 36, 140, 4); g.fill(PAPER, keep=True); g.stroke('#9C927C', 2)
            continue
        x = 380 + k * 70 + 60 * math.sin(ph * 5 + k)
        y = 680 + ph * 460
        with g.at(x, y, 1, rot=ph * 4 * (1 if k % 2 else -1)):
            g.rrect(-18, -70, 36, 140, 4); g.fill(PAPER, 1 - ph * .6, keep=True); g.stroke('#9C927C', 2, 1 - ph * .6)


def s6(g, u, I):          # 1974: glue-coated bookmarks stay put
    shake = .12 * math.sin(I.t * 9) * ease(prog(u, .6, 1.2)) * (1 - ease(prog(u, 2.6, 3.2)))
    with g.at(490, 860, 1, rot=shake):
        book(g, 0, 0, .95)
        for k in range(3):
            with g.at(-140 + k * 120, -200, 1, rot=.04 * (k - 1)):
                g.rrect(-24, -70, 48, 150, 4); g.fill(YEL, keep=True); g.stroke(YEL_D, 3)
                g.rrect(-24, 30, 48, 50, 0); g.fill(YEL_D, .6)
    with sat(g, 230, 640, out_back(I.at('1974', .45))):
        g.pill(0, 0, 190, 62, OR, '1974', DARK, 36)
    ps = I.at('stayed', .5)
    with sat(g, 790, 640, out_back(ps)):
        g.circle(0, 0, 52); g.fill(GREEN)
        g.check(0, 4, 1.1, DARK)


def s7(g, u, I):          # so why does it peel off? Look closer.
    note(g, 470, 860, 440, curl=.3 + .15 * ease(prog(u, 0, 1.5)), rot=.04)
    z = ease(prog(u, .8, 2.0))
    lx, ly = lerp(820, 600, z), lerp(620, 960, z)
    g.circle(lx, ly, 110 + 20 * z); g.fill(CY, .08, keep=True); g.stroke(CY, 8, .9)
    with g.at(lx, ly, 1, rot=.8):
        g.rrect(110 + 20 * z, -16, 150, 32, 14); g.fill('#2E3A46')
    gizmo(g, 190, 1080, 140, I.t, 'think', look=(1, -.4))


def s8(g, u, I):          # macro: tiny sticky spheres (highlight)
    z = out_back(prog(u, 0, .8))
    def inner():
        g.rrect(150, 560, 680, 620, 0); g.paint(g.lgrad(0, 560, 0, 1180, [(0, '#2A2410'), (1, '#4A3E12')]))
        R = random.Random(8)
        for row in range(5):
            for col in range(7):
                x = 210 + col * 96 + (48 if row % 2 else 0) + R.uniform(-10, 10)
                y = 640 + row * 115 + R.uniform(-10, 10)
                r = R.uniform(30, 46) * z
                bob = 3 * math.sin(I.t * 2 + row + col)
                sphere(g, x, y + bob, max(r, 1))
        for k in range(6):
            sx = 220 + (k * 113) % 600; sy = 640 + (k * 157) % 460
            g.sparkle(sx, sy, 18, '#FFFFFF', .5 + .5 * math.sin(I.t * 5 + k))
    lens(g, 490, 870, 300, inner)
    with sat(g, 490, 1180, out_back(I.at('spheres', .45))):
        g.pill(0, 0, 300, 58, YEL, 'MICROSPHERES', DARK, 30)


def side_view(g, t, lift=0.0, contact=1.0):
    """Side view: note paper on top with spheres hanging under it, page surface below."""
    base = 960
    # page
    g.rrect(140, base, 720, 140, 10); g.paint(g.lgrad(0, base, 0, base + 140, [(0, PAPER), (1, '#D9D1BC')]))
    for k in range(9):
        g.ctx.move_to(150 + k * 80, base + 2); g.ctx.line_to(190 + k * 80, base + 2)
    g.stroke('#C2B79C', 3, .6)
    up = 120 * lift
    # note paper
    g.rrect(140, 760 - up, 720, 70, 8); g.fill(YEL)
    g.rrect(140, 822 - up, 720, 16, 0); g.fill(YEL_D)
    spheres = sphere_bed(g, 150, 850, base, 34, t)
    for (sx, sy, rr) in spheres:
        top = 838 - up
        # stalk of binder connecting the sphere to the note
        sy2 = base - rr - up * (1 if lift > .5 else lift * 1.6)
        sy2 = min(sy2, base - rr)
        g.rrect(sx - rr * .35, top, rr * .7, max(sy2 - top, 0), rr * .3); g.fill(YEL_D, .9)
        sphere(g, sx, sy2, rr)
        if contact > 0 and lift < .3:
            g.glow(sx, base, 22, '#FFFFFF', .7 * contact)
            g.circle(sx, base, 5); g.fill(OR, contact)
    return spheres


def s9(g, u, I):          # only their tops touch the page
    c = ease(prog(u, .8, 1.6))
    side_view(g, I.t, lift=0, contact=c)
    with sat(g, 490, 650, out_back(I.at('tops', .45))):
        g.pill(0, 0, 330, 60, OR, 'TINY CONTACT POINTS', DARK, 28)
    pg = ease(prog(u, 1.8, 2.4))
    if pg > 0:
        g.text(490, 1160, 'GENTLE GRIP', 40, GREEN, a=pg)


def s10(g, u, I):         # pull, and they let go without tearing
    p = ease(prog(u, .2, 1.6))
    side_view(g, I.t, lift=p, contact=1 - p)
    g.arrow(490, 740 - 120 * p, 490, 600 - 120 * p, CY, 10, 30, a=.9)
    pc = ease(prog(u, 1.6, 2.2))
    with sat(g, 790, 1140, out_back(pc)):
        g.circle(0, 0, 46); g.fill(GREEN)
        g.check(0, 4, 1.0, DARK)
    if pc > 0:
        g.text(560, 1160, 'NO TEAR', 38, GREEN, a=pc)


def city(g, x, y, name, mood, p):
    with sat(g, x, y, lerp(.5, 1, p), alpha=clamp(p * 2)):
        g.card(-150, -95, 300, 190, '#1A2C40', 26, border='#3A5878')
        for k in range(4):
            h = 40 + (k * 37) % 60
            g.rrect(-110 + k * 50, 50 - h, 36, h, 4); g.fill('#3A5878')
        g.circle(80, -30, 34); g.fill(GOLD)
        # lukewarm face-free meter: three dots, mostly grey
        for k in range(3):
            g.circle(-100 + k * 30, -50, 10); g.fill(OR if k < mood else '#3A5878')
        g.text(0, 80, name, 22, '#FFFFFF')


def s11(g, u, I):         # 1977: Press n Peel test, lukewarm
    with sat(g, 490, 650, out_back(ease(prog(u, .1, .6)))):
        g.pill(0, 0, 200, 62, OR, '1977', DARK, 36)
    for k in range(4):
        x = 300 + (k % 2) * 380
        y = 820 + (k // 2) * 220
        city(g, x, y, 'TEST CITY %d' % (k + 1), 1 + (k == 2), out_back(prog(u, .3 + k * .2, .8 + k * .2)))
    pl = ease(prog(u, 1.8, 2.4))
    with sat(g, 490, 930, out_back(pl)):
        g.pill(0, 0, 300, 62, '#9AA7B4', "PRESS 'N PEEL", DARK, 30)
    g.text(490, 1170, 'LUKEWARM', 38, '#9AA7B4', a=pl)


def s12(g, u, I):         # renamed Post-it Notes, US stores in 1980
    g.rrect(150, 640, 700, 470, 26); g.fill('#152536', keep=True); g.stroke('#3A5878', 5)
    for row in range(2):
        g.rrect(170, 860 + row * 210, 660, 18, 6); g.fill('#8A5A32')
        for k in range(5):
            p = out_back(prog(u, .3 + row * .3 + k * .1, .8 + row * .3 + k * .1))
            with sat(g, 230 + k * 135, 820 + row * 210, lerp(.4, 1, p), alpha=clamp(p * 2)):
                for d in range(3):
                    g.rrect(-50 + d * 3, -50 - d * 8, 100, 100, 6); g.fill(shade(YEL, -.05 * d))
                g.rrect(-50, -66, 100, 20, 4); g.fill(YEL_D)
    pr = I.at('stores', .5)
    with sat(g, 490, 640, out_back(pr)):
        g.pill(0, 0, 340, 66, YEL, 'POST-IT NOTES', DARK, 32)
    with sat(g, 760, 1150, out_back(I.at('1980', .45))):
        g.pill(0, 0, 190, 62, OR, '1980', DARK, 36)


def s13(g, u, I):         # why yellow? the lab next door had yellow scrap paper
    # door with a scrap stack
    g.rrect(170, 640, 260, 480, 16); g.fill('#3A5878', keep=True); g.stroke('#5D7A98', 5)
    g.circle(400, 890, 12); g.fill(GOLD)
    g.rrect(200, 680, 200, 70, 8); g.fill('#152536')
    g.text(300, 728, 'LAB', 40, CY)
    for k in range(6):
        with g.at(620 + 6 * math.sin(k), 1100 - k * 26, 1, rot=.05 * math.sin(k * 2)):
            g.rrect(-130, -12, 260, 24, 3); g.fill(shade(YEL, -.04 * (k % 2)))
    # colour swatches, yellow wins
    p = ease(prog(u, .8, 2.0))
    for k, col in enumerate(('#FF7AA8', '#7FD6F5', YEL, '#9CF07A')):
        x = 520 + k * 90
        a = 1 if col == YEL else 1 - .7 * p
        g.rrect(x - 36, 680, 72, 72, 10); g.fill(col, a)
        if col == YEL and p > 0:
            g.ctx.new_path(); g.rrect(x - 44, 672, 88, 88, 14); g.stroke('#FFFFFF', 5, p)
    pq = I.at('yellow', .45)
    with sat(g, 680, 860, out_back(pq)):
        g.pill(0, 0, 280, 60, YEL, 'SCRAP PAPER', DARK, 30)


def s14(g, u, I):         # what would you stick a Post-it on right now?
    gizmo(g, 490, 1080, 260, I.t, 'wave', look=(0, -.3))
    spots = ((250, 700, -.15), (730, 690, .12), (280, 960, .1), (720, 960, -.1))
    for k, (x, y, r) in enumerate(spots):
        p = out_back(prog(u, .1 + k * .25, .5 + k * .25))
        with sat(g, x, y, lerp(.3, 1, p), alpha=clamp(p * 2)):
            note(g, 0, 0, 150, curl=.2, rot=r, lines=False)
            if k == 3:
                g.qmark(0, 0, 100, OR)


SHOTS = {0: s0, 1: s1, 2: s2, 3: s3, 4: s4, 5: s5, 6: s6, 7: s7, 8: s8, 9: s9, 10: s10, 11: s11, 12: s12,
         13: s13, 14: s14}
