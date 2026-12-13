"""Invented Daily #8: How GPS knows where you are. Visual zone y 520-1180, centre x 490."""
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
PANEL = '#2B5FD9'
OCEAN = '#1F6FB8'
LAND = '#3FA46A'


def sat(g, x=0, y=0, s=1.0, **kw):
    return g.at(x, y, s if abs(s) > .002 else .002, **kw)


def gizmo(g, x, y, size, t, pose='idle', look=(0, 0), a=1.0):
    mascots.draw(g, 'gizmo', x, y, size, t, pose, look, alpha=a)


# ------------------------------------------------------------------ props
LANDS = [(-.35, -.30, .38, .22), (.25, -.05, .30, .34), (-.10, .40, .26, .16), (.55, .45, .2, .14), (-.62, .18, .18, .26)]


def earth(g, x, y, r, t, a=1.0, spin=.04):
    g.glow(x, y, r * 1.35, CY, .22 * a)
    with g.clip_rect(x - r, y - r, 2 * r, 2 * r, r):
        g.circle(x, y, r)
        g.paint(g.rgrad(x - r * .35, y - r * .4, r * 1.3, [(0, shade(OCEAN, .35)), (.6, OCEAN), (1, shade(OCEAN, -.55))]))
        off = (t * spin) % 2.6
        for k in (-2.6, 0):
            for n, (lx, ly, rx, ry) in enumerate(LANDS):
                for m in range(7):
                    ang = m * 2.4 + n
                    dx, dy = math.cos(ang) * rx * .6 * ((m * 37 % 10) / 10), math.sin(ang) * ry * .6 * ((m * 53 % 10) / 10)
                    rr = (rx + ry) * .5 * (.32 + .1 * (m % 3))
                    g.circle(x + (lx + off + k + dx) * r, y + (ly + dy) * r, rr * r); g.fill(LAND, .9 * a)
        # night-side shade
        g.circle(x, y, r)
        g.paint(g.lgrad(x - r, y - r, x + r, y + r, [(0, (1, 1, 1, 0)), (.55, (0, 0, 0, 0)), (1, (0, 0, 0, .6))]))
    g.circle(x, y, r); g.stroke('#9FE8FF', 4, .5 * a)


def satellite(g, x, y, s, t=0.0, rot=0.0, glow=0.0, a=1.0):
    with sat(g, x, y, s, rot=rot, alpha=a):
        if glow > 0:
            g.glow(0, 0, 150, GOLD, .45 * glow)
        for side in (-1, 1):
            g.rrect(side * 60 - 4, -6, 8, 12, 2); g.fill('#9AA6B2')
            px = 64 if side > 0 else -174
            g.rrect(px, -40, 110, 80, 6)
            g.paint(g.lgrad(px, -40, px + 110, 40, [(0, shade(PANEL, .25)), (1, shade(PANEL, -.25))]), keep=True)
            g.stroke('#9FC4FF', 3, .7)
            for k in range(1, 4):
                g.ctx.move_to(px + k * 27.5, -40); g.ctx.line_to(px + k * 27.5, 40)
            g.ctx.move_to(px, 0); g.ctx.line_to(px + 110, 0)
            g.stroke('#0F2A66', 2, .8)
        g.rrect(-58, -50, 116, 100, 12)
        g.paint(g.lgrad(-58, -50, 58, 50, [(0, '#FFE08A'), (.5, '#D9A63A'), (1, '#8A6418')]), keep=True)
        g.stroke('#FFF1C2', 3, .6)
        for k in range(3):
            g.ctx.move_to(-48, -26 + k * 26); g.ctx.line_to(48, -20 + k * 26); g.stroke('#8A6418', 2, .5)
        g.ctx.move_to(0, 50); g.ctx.line_to(0, 72); g.stroke('#C9D3DD', 5)
        g.ellipse(0, 80, 30, 12); g.fill('#E8EEF3')
        blink = .5 + .5 * math.sin(t * 5)
        g.circle(36, -34, 6); g.fill(RED, .4 + .6 * blink)


def map_pin(g, x, y, s, col=OR, a=1.0):
    """Teardrop pin with its tip at (x, y)."""
    with sat(g, x, y, s, alpha=a):
        g.shadow(0, 4, 22, 7, .35)
        cx = g.ctx
        cx.new_path(); cx.move_to(0, 0)
        cx.curve_to(-14, -26, -42, -48, -42, -80)
        cx.curve_to(-42, -104, -23, -124, 0, -124)
        cx.curve_to(23, -124, 42, -104, 42, -80)
        cx.curve_to(42, -48, 14, -26, 0, 0); cx.close_path()
        g.paint(g.lgrad(-42, 0, 42, 0, [(0, shade(col, .25)), (1, shade(col, -.2))]), keep=True)
        g.stroke('#FFFFFF', 3, .5)
        g.circle(0, -82, 16); g.fill('#FFFFFF')


def street_map(g, w, h, t, drift=(0, 0)):
    dx, dy = drift
    g.rrect(-w / 2, -h / 2, w, h, 0); g.fill('#E9EEF2')
    g.ellipse(-w * .22 + dx, h * .22 + dy, 90, 60); g.fill('#B9E3C4')
    cx = g.ctx
    cx.move_to(-w / 2, -h * .05 + dy); cx.curve_to(-w * .1, -h * .2 + dy, w * .1, h * .15 + dy, w / 2, h * .02 + dy)
    g.stroke('#8CCBF0', 26)
    for k in range(-3, 4):
        cx.move_to(-w / 2, k * 95 + dy + 20); cx.line_to(w / 2, k * 95 + dy - 10)
        cx.move_to(k * 90 + dx, -h / 2); cx.line_to(k * 90 + dx + 18, h / 2)
    g.stroke('#FFFFFF', 12)
    cx.move_to(-w / 2, h * .3 + dy); cx.line_to(w / 2, -h * .35 + dy); g.stroke('#FFD27A', 14)


def phone(g, x, y, s, t, pin=1.0, drift=(0, 0), pin_off=(0, 0), screen=None, a=1.0):
    PW, PH = 250, 470
    with sat(g, x, y, s, alpha=a):
        g.shadow(0, PH / 2 + 8, PW * .5, 16, .4)
        g.rrect(-PW / 2 - 14, -PH / 2 - 14, PW + 28, PH + 28, 44)
        g.paint(g.lgrad(-PW / 2, 0, PW / 2, 0, [(0, '#3A4654'), (.5, '#6B7885'), (1, '#2E3A46')]))
        with g.clip_rect(-PW / 2, -PH / 2, PW, PH, 32):
            if screen:
                screen(g)
            else:
                street_map(g, PW, PH, t, drift)
        g.rrect(-34, -PH / 2 - 4, 68, 14, 7); g.fill('#05090F')
        if pin > 0 and not screen:
            px, py = pin_off
            g.ctx.new_path(); g.ctx.arc(px, py, 18 + 22 * ((t * 1.3) % 1), 0, math.tau)
            g.stroke(OR, 4, .7 * (1 - (t * 1.3) % 1) * pin)
            map_pin(g, px, py, out_back(pin) * .8)


def pulse(g, x0, y0, x1, y1, p, col=GOLD, trail=.22, r=13, a=1.0):
    """A signal pulse travelling from (x0, y0) to (x1, y1); p in 0..1."""
    if p <= 0 or p >= 1.02:
        return
    p = min(p, 1)
    for k in range(8):
        q = p - trail * k / 8
        if q < 0:
            break
        xx, yy = lerp(x0, x1, q), lerp(y0, y1, q)
        g.circle(xx, yy, r * (1 - k / 10)); g.fill(col, a * (1 - k / 8) * .9)
    g.glow(lerp(x0, x1, p), lerp(y0, y1, p), 46, col, .5 * a)


def rings(g, x, y, t, col=GOLD, a=1.0, r0=30, spread=140, n=3, down=True):
    for k in range(n):
        ph = (t * .9 + k / n) % 1
        rr = r0 + ph * spread
        g.ctx.new_path()
        if down:
            g.ctx.arc(x, y, rr, math.pi * .2, math.pi * .8)
        else:
            g.ctx.arc(x, y, rr, 0, math.tau)
        g.stroke(col, 5, a * (1 - ph))


def clock_face(g, x, y, r, t, speed=1.0, col='#E8EEF3', hand=OR, atom=0.0, a=1.0):
    with sat(g, x, y, 1, alpha=a):
        if atom > 0:
            for k in range(3):
                with g.at(0, 0, 1, rot=k * math.pi / 3 + t * .4):
                    g.ellipse(0, 0, r * 1.45, r * .5); g.stroke(CY, 3, .6 * atom)
                    ang = t * 3 + k * 2
                    g.circle(math.cos(ang) * r * 1.45, math.sin(ang) * r * .5, 7); g.fill(CY, atom)
        g.circle(0, 0, r)
        g.paint(g.rgrad(-r * .3, -r * .3, r * 1.2, [(0, '#FFFFFF'), (1, col)]), keep=True)
        g.stroke('#5A6B7C', r * .08)
        for k in range(12):
            an = k * math.tau / 12
            g.ctx.move_to(math.cos(an) * r * .78, math.sin(an) * r * .78)
            g.ctx.line_to(math.cos(an) * r * .9, math.sin(an) * r * .9)
        g.stroke(DARK, 3)
        an = t * speed * 2 - math.pi / 2
        g.ctx.move_to(0, 0); g.ctx.line_to(math.cos(an / 12) * r * .5, math.sin(an / 12) * r * .5); g.stroke(DARK, r * .07)
        g.ctx.move_to(0, 0); g.ctx.line_to(math.cos(an) * r * .75, math.sin(an) * r * .75); g.stroke(hand, r * .05)
        g.circle(0, 0, r * .07); g.fill(DARK)


def sphere_ring(g, x, y, r, col, a=1.0):
    """See-through sphere: soft fill, rim, two meridians. Safe to overlap."""
    g.circle(x, y, r); g.fill(col, .10 * a)
    g.circle(x, y, r); g.stroke(col, 5, .9 * a)
    g.ellipse(x, y, r, r * .28); g.stroke(col, 2, .35 * a)
    g.ellipse(x, y, r * .3, r); g.stroke(col, 2, .25 * a)


def stopwatch(g, x, y, r, t, label=None, col=CY, run=True, a=1.0):
    with sat(g, x, y, 1, alpha=a):
        g.rrect(-r * .18, -r * 1.32, r * .36, r * .24, 6); g.fill('#9AA6B2')
        g.circle(0, 0, r)
        g.paint(g.rgrad(-r * .3, -r * .3, r * 1.2, [(0, '#22374E'), (1, '#0E1A2A')]), keep=True)
        g.stroke(col, r * .09)
        an = (t * 2.5 if run else 0) - math.pi / 2
        g.ctx.move_to(0, 0); g.ctx.line_to(math.cos(an) * r * .7, math.sin(an) * r * .7); g.stroke(col, 6)
        g.circle(0, 0, 8); g.fill(col)
        if label:
            g.text(0, r * .55, label, r * .3, '#FFFFFF', which='body')


def scholar(g, x, y, h, col=SIL, rim=CY, a=1.0):
    """Faceless head-and-shoulders silhouette with wild hair (no face drawn). Base at (x, y)."""
    s = h / 400
    with sat(g, x, y, s, alpha=a):
        cx = g.ctx
        cx.new_path(); cx.move_to(-170, 0); cx.curve_to(-160, -120, -90, -150, 0, -150)
        cx.curve_to(90, -150, 160, -120, 170, 0); cx.close_path()
        g.paint(g.lgrad(-170, 0, 170, 0, [(0, shade(col, .12)), (1, shade(col, -.1))]), keep=True)
        g.stroke(rim, 4, .55)
        g.rrect(-34, -190, 68, 60, 16); g.fill(col)
        for k in range(15):
            an = math.pi + k * math.pi / 14
            g.circle(math.cos(an) * 96, -280 + math.sin(an) * 96 * .9, 34 + (k % 3) * 6); g.fill(shade(col, .2))
        for side in (-1, 1):
            g.circle(side * 98, -260, 40); g.fill(shade(col, .2))
        g.circle(0, -270, 84); g.fill(col, keep=True); g.stroke(rim, 4, .55)


def card(g, x, y, kind, t, p):
    with sat(g, x, y, lerp(.5, 1, p), alpha=clamp(p * 2)):
        g.card(-105, -130, 210, 250, '#1A2C40', 34, border='#3A5878')
        if kind == 'map':
            g.poly([(-70, -70), (-25, -50), (25, -70), (70, -50), (70, 60), (25, 40), (-25, 60), (-70, 40)])
            g.fill('#F5EEDC')
            for xx in (-25, 25):
                g.ctx.move_to(xx, -56); g.ctx.line_to(xx, 50)
            g.stroke('#C9B48A', 3)
            g.ctx.move_to(-55, 20); g.ctx.curve_to(-20, -40, 10, 30, 50, -30); g.stroke(RED, 5, dash=[10, 8])
        elif kind == 'compass':
            g.circle(0, -5, 66); g.fill('#E8EEF3', keep=True); g.stroke('#9AA6B2', 6)
            with g.at(0, -5, 1, rot=math.sin(t * 2) * .3):
                g.poly([(0, -52), (14, 0), (-14, 0)]); g.fill(RED)
                g.poly([(0, 52), (14, 0), (-14, 0)]); g.fill('#5A6B7C')
            g.circle(0, -5, 8); g.fill(DARK)
        else:
            g.qmark(0, 0, 150, OR, a=.7 + .3 * math.sin(t * 4))


# ------------------------------------------------------------------ shots
SATS3 = [(220, 620), (490, 560), (760, 630)]


def s0(g, u, I):          # poster: Earth curve, three satellites beaming pulses to a phone with a pin
    earth(g, 490, 1640, 640, I.t)
    px, py = 470, 930
    for k, (sx, sy) in enumerate(SATS3):
        g.ctx.move_to(sx, sy + 60); g.ctx.line_to(px, py - 120); g.stroke(GOLD, 3, .35, dash=[12, 10])
        pulse(g, sx, sy + 60, px, py - 120, ((I.t * .6 + k * .33) % 1.2))
        satellite(g, sx, sy, .62, I.t, rot=(k - 1) * .25, glow=.6)
    g.glow(px, py, 220, OR, .25)
    phone(g, px, py, .62, I.t, pin=1.0)
    gizmo(g, 815, 1060, 150, I.t, 'wow', look=(-1, -.3))


def s1(g, u, I):          # your phone does the math, just by listening
    satellite(g, 300, 620, .7, I.t, rot=.15, glow=.4)
    rings(g, 300, 680, I.t, GOLD, spread=220)
    phone(g, 560, 930, .75, I.t, pin=0)
    # one-way: an up-arrow from the phone, crossed out
    pu = ease(prog(u, .4, 1.0))
    if pu > 0:
        g.arrow(700, 800, 760, 640, '#8E9AA6', 8, 26, a=pu)
        g.cross(735, 715, 1.0, RED)
    # math symbols bubbling out of the phone
    pm = I.at('math', .5)
    for k, sym in enumerate(('+', '÷', '×', '√', '=')):
        ph = (I.t * .5 + k / 5) % 1
        g.text(430 + k * 52 + 20 * math.sin(I.t * 2 + k), 760 - ph * 120, sym, 52, CY, a=pm * math.sin(ph * math.pi))
    with sat(g, 300, 1130, out_back(I.at('listening', .45))):
        g.pill(0, 0, 280, 58, CY, 'LISTEN ONLY', DARK, 28)


def s2(g, u, I):          # two dozen or more satellites circle Earth
    cx_, cy_ = 490, 860
    earth(g, cx_, cy_, 150, I.t, spin=.08)
    orbits = [(.0, 310, 110), (1.05, 310, 110), (2.1, 310, 110)]
    for (rot, rx, ry) in orbits:
        with g.at(cx_, cy_, 1, rot=rot):
            g.ellipse(0, 0, rx, ry); g.stroke(CY, 2, .35)
    n = int(lerp(3, 24, ease(prog(u, .2, 2.6))))
    for k in range(n):
        rot, rx, ry = orbits[k % 3]
        an = I.t * .35 + k * math.tau / 8 + (k % 3) * .4
        ex, ey = math.cos(an) * rx, math.sin(an) * ry
        x = cx_ + ex * math.cos(rot) - ey * math.sin(rot)
        y = cy_ + ex * math.sin(rot) + ey * math.cos(rot)
        behind = math.sin(an) < 0 and math.hypot(x - cx_, y - cy_) < 150
        if not behind:
            satellite(g, x, y, .2, I.t + k)
    with sat(g, 490, 1150, out_back(prog(u, .3, .8))):
        g.counter(0, 30, 0, 24, prog(u, .2, 2.6), '{:.0f}+', size=96, col=GOLD)


def s3(g, u, I):          # each carries an atomic clock, broadcasting the time
    satellite(g, 330, 700, 1.0, I.t, rot=.1, glow=.5)
    pa = I.at('atomic', .6)
    with sat(g, 700, 700, out_back(pa)):
        clock_face(g, 0, 0, 95, I.t, speed=3, atom=1.0)
    g.ctx.move_to(420, 720); g.ctx.line_to(600, 700); g.stroke(CY, 3, .5 * pa, dash=[8, 8])
    pb = I.at('broadcasting', .4)
    if pb > 0:
        rings(g, 330, 790, I.t, GOLD, spread=260, a=pb)
        ms = int((I.t * 1000) % 1000)
        with sat(g, 330, 1060, out_back(pb)):
            g.rrect(-220, -50, 440, 100, 24); g.fill(DARK, .85, keep=True); g.stroke(GOLD, 4, .8)
            g.text(0, 18, f'12:00:0{int(I.t) % 10}.{ms:03d}', 52, GOLD, which='body')
    with sat(g, 700, 900, out_back(pa)):
        g.pill(0, 0, 300, 58, CY, 'ATOMIC CLOCK', DARK, 28)


def s4(g, u, I):          # the signal races at the speed of light
    satellite(g, 220, 600, .7, I.t, rot=.3, glow=.4)
    phone(g, 740, 1000, .55, I.t, pin=0)
    p = (prog(u, .3, 1.3)) % 1.0 if u < 1.3 else ((u - 1.3) / .8) % 1
    for k in range(5):
        g.ctx.move_to(260 + k * 6, 660 + k * 20); g.ctx.line_to(700 + k * 6, 880 + k * 20)
    g.stroke(GOLD, 2, .15)
    pulse(g, 280, 660, 720, 900, p, GOLD, trail=.35, r=16)
    pl = I.at('light', .5)
    with sat(g, 300, 1090, out_back(pl)):
        g.pill(0, 0, 360, 62, GOLD, '300,000 KM/S', DARK, 32)


def s5(g, u, I):          # your phone checks how late each signal arrives
    px, py = 330, 1000
    phone(g, px, py, .5, I.t, pin=0)
    times = ['0.067 s', '0.072 s', '0.079 s']
    cols = [CY, GOLD, OR]
    sats = [(150, 640), (380, 580), (610, 640)]
    for k, (sx, sy) in enumerate(sats):
        satellite(g, sx, sy, .45, I.t, rot=(k - 1) * .25)
        g.circle(sx, sy - 52, 9); g.fill(cols[k])
        p = prog(u, .2, .9 + k * .35)
        pulse(g, sx, sy + 45, px, py - 130, p, cols[k])
        if p >= 1:
            pa = clamp((u - (.9 + k * .35)) * 3)
            yy = 790 + k * 140
            stopwatch(g, 740, yy, 44, I.t, run=False, col=cols[k], a=pa)
            g.text(800, yy + 12, times[k], 34, '#FFFFFF', which='body', align='l', a=pa)
    with sat(g, 330, 1180, out_back(I.at('late', .45))):
        g.pill(0, 0, 270, 56, OR, 'HOW LATE?', DARK, 28)


def s6(g, u, I):          # later means farther: time becomes distance
    pm = ease(prog(u, .3, 1.4))
    stopwatch(g, 250, 760, 100, I.t, col=CY, a=1 - .5 * pm)
    g.arrow(380, 760, 560, 760, OR, 10, 30, a=pm)
    # ruler
    with sat(g, 740, 760, out_back(pm)):
        g.rrect(-150, -40, 300, 80, 10); g.fill(GOLD, keep=True); g.stroke('#8A6418', 3)
        for k in range(13):
            g.ctx.move_to(-140 + k * 23.3, -40); g.ctx.line_to(-140 + k * 23.3, -40 + (30 if k % 2 == 0 else 18))
        g.stroke(DARK, 3)
        g.text(0, 30, 'KM', 30, DARK)
    pd = I.at('distance', .6)
    with sat(g, 490, 1020, out_back(pd)):
        g.rrect(-380, -70, 760, 140, 30); g.fill(DARK, .85, keep=True); g.stroke(CY, 4, .8)
        g.text(0, 18, 'TIME × LIGHT SPEED = *DISTANCE*', 40, '#FFFFFF', accent=OR)


def s7(g, u, I):          # one satellite: you're somewhere on a giant sphere
    sx, sy = 400, 830
    p = ease(prog(u, .2, 1.6))
    r = lerp(40, 300, p)
    sphere_ring(g, sx, sy, r, CY)
    satellite(g, sx, sy, .45, I.t, glow=.3)
    if p > .95:
        for k in range(6):
            an = k * math.tau / 6 + I.t * .3
            g.qmark(sx + math.cos(an) * 300, sy + math.sin(an) * 300 + 25, 56, OR, a=.85)
    with sat(g, 790, 600, out_back(I.at('sphere', .45))):
        g.pill(0, 0, 240, 58, CY, 'SOMEWHERE', DARK, 28)


def s8(g, u, I):          # two: a circle; three: two points
    A, B, C = (350, 760), (630, 760), (490, 1010)
    R = 210
    sphere_ring(g, *A, R, CY)
    satellite(g, *A, .35, I.t)
    pb = ease(prog(u, .1, .8))
    sphere_ring(g, *B, R, GOLD, a=pb)
    satellite(g, *B, .35 * pb + .001, I.t)
    pc = I.at('circle', .5)
    # the two spheres meet on a ring, seen edge-on as an ellipse at x 490
    half = math.sqrt(R * R - 140 * 140)
    g.ellipse(490, 760, 34, half); g.stroke(OR, 7, pc)
    g.glow(490, 760, half, OR, .2 * pc)
    p3 = I.at('three', .6)
    sphere_ring(g, *C, 210, GREEN, a=p3)
    satellite(g, *C, .35 * p3 + .001, I.t)
    pt = I.at('points', .45)
    pts = [(490 - 28, 760 + half * .55), (490 + 28, 760 + half * .55)]
    for (xx, yy) in pts:
        g.glow(xx, yy, 50, OR, .6 * pt)
        g.circle(xx, yy, 12 * out_back(pt)); g.fill('#FFFFFF')
    with sat(g, 830, 1060, out_back(pt)):
        g.pill(0, 0, 210, 56, OR, '2 POINTS', DARK, 28)


def s9(g, u, I):          # a fourth corrects the phone's cheap clock: found
    for k, (sx, sy) in enumerate([(180, 640), (400, 580), (620, 600), (830, 680)]):
        four = k == 3
        pa = 1.0 if not four else out_back(prog(u, .1, .6))
        satellite(g, sx, sy, .42 * pa + .001, I.t, rot=(k - 1.5) * .2, glow=.6 if four else 0)
        g.ctx.move_to(sx, sy + 40); g.ctx.line_to(490, 900); g.stroke(GOLD if not four else OR, 3, .45 * pa, dash=[10, 8])
    pc = ease(prog(u, .8, 1.8))
    wob = (1 - pc) * math.sin(I.t * 9) * 2.5
    with sat(g, 200, 1000, 1):
        clock_face(g, 0, 0, 70, I.t * (1 - pc) + wob, speed=4)
        g.text(0, 120, 'PHONE CLOCK', 26, '#FFFFFF')
    if pc > .9:
        g.check(250, 950, .8, GREEN)
    pf = I.at('found', .5)
    phone(g, 560, 1000, .5, I.t, pin=pf)
    with sat(g, 790, 1000, out_back(pf)):
        g.pill(0, 0, 200, 62, GREEN, 'FOUND!', DARK, 32)


def s10(g, u, I):         # timing must be near perfect: billionths of a second
    p = ease(prog(u, .2, 1.4))
    stopwatch(g, 490, 760, lerp(150, 110, p), I.t * 4, col=GOLD)
    pb = I.at('billionths', .6)
    with sat(g, 490, 1000, out_back(pb)):
        g.rrect(-400, -70, 800, 130, 30); g.fill(DARK, .85, keep=True); g.stroke(GOLD, 4, .8)
        g.text(0, 22, '0.00000000*1* s', 64, '#FFFFFF', which='body', accent=OR)
    with sat(g, 490, 1140, out_back(ease(prog(u, 2.0, 2.5)))):
        g.pill(0, 0, 300, 54, CY, 'NANOSECONDS', DARK, 26)


def s11(g, u, I):         # Einstein: orbiting clocks tick slightly fast
    scholar(g, 220, 1150, 330)
    ex, ey = 690, 1020
    pc = ease(prog(u, .4, 1.2))
    an = I.t * .6
    g.ellipse(ex, ey, 230, 70); g.stroke(CY, 2, .4 * pc)
    if math.sin(an) < 0:
        satellite(g, ex + math.cos(an) * 230, ey + math.sin(an) * 70, .26 * pc + .001, I.t)
    earth(g, ex, ey, 110, I.t)
    if math.sin(an) >= 0:
        satellite(g, ex + math.cos(an) * 230, ey + math.sin(an) * 70, .26 * pc + .001, I.t)
    po = I.at('orbiting', .45)
    with sat(g, 560, 660, out_back(po)):
        clock_face(g, 0, 0, 62, I.t * 1.25, speed=6, hand=OR)
    g.text(560, 755, 'ORBIT', 26, OR, a=po)
    with sat(g, 820, 660, out_back(po)):
        clock_face(g, 0, 0, 62, I.t, speed=4.8, hand=CY)
    g.text(820, 755, 'GROUND', 26, CY, a=po)
    pf = I.at('fast', .5)
    with sat(g, 690, 1180, out_back(pf)):
        g.pill(0, 0, 380, 56, OR, '+38 MICROSEC / DAY', DARK, 26)


def s12(g, u, I):         # uncorrected: the map drifts about 10 km a day
    p = ease(prog(u, .4, 2.6))
    phone(g, 330, 880, .8, I.t, pin=1.0, pin_off=(lerp(0, -70, p), lerp(0, 120, p)))
    # true spot stays put
    g.circle(330, 880, 12); g.fill(GREEN)
    g.glow(330, 880, 40, GREEN, .5)
    with sat(g, 760, 760, 1):
        g.text(0, 40, f'{lerp(0, 10, p):.0f} KM', 110, OR)
        g.text(0, 110, 'OFF PER DAY', 34, '#FFFFFF')
    with sat(g, 760, 980, out_back(I.at('uncorrected', .45))):
        g.pill(0, 0, 300, 58, RED, 'UNCORRECTED', '#FFFFFF', 28)


def s13(g, u, I):         # could you find your way without GPS?
    for k, (x, kind) in enumerate(((215, 'map'), (490, 'compass'), (765, 'what'))):
        card(g, x, 760, kind, I.t, out_back(prog(u, .1 + k * .2, .55 + k * .2)))
    gizmo(g, 490, 1050, 200, I.t, 'think', look=(0, -.6))


SHOTS = {0: s0, 1: s1, 2: s2, 3: s3, 4: s4, 5: s5, 6: s6, 7: s7, 8: s8, 9: s9, 10: s10, 11: s11, 12: s12, 13: s13}
