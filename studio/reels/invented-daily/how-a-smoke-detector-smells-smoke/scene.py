"""Invented Daily #12: How a smoke detector smells smoke. Visual zone y 520-1180, centre x 490."""
import math
import random

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, shade, mix

OR = '#FF8A1F'
CY = '#3DE8FF'
RED = '#FF4D5A'
GREEN = '#5CFF9D'
GOLD = '#FFC93C'
SIL = '#1E3046'
DARK = '#0B1320'
PAPER = '#F5EEDC'
SMOKE = '#9AA6B2'
WHITE = '#EEF2F6'
AM = '#C6FF5C'          # americium glow (yellow-green)


def sat(g, x=0, y=0, s=1.0, **kw):
    return g.at(x, y, s if abs(s) > .002 else .002, **kw)


def gizmo(g, x, y, size, t, pose='idle', look=(0, 0), a=1.0):
    mascots.draw(g, 'gizmo', x, y, size, t, pose, look, alpha=a)


# ------------------------------------------------------------------ props
def ceiling(g, y=560, a=1.0):
    g.rrect(-40, y - 70, 1160, 70, 0)
    g.paint(g.lgrad(0, y - 70, 0, y, [(0, (.16, .23, .31, 0)), (1, '#3A4D62')]))
    g.ctx.move_to(-40, y); g.ctx.line_to(1120, y); g.stroke('#5A6E84', 4, .8 * a)


def detector(g, x, y, s, t, led=0.0, alarm=0.0, test=0.0, a=1.0):
    """Ceiling smoke detector seen from slightly below; top (ceiling contact) centre at (x, y)."""
    with sat(g, x, y, s, alpha=a):
        g.shadow(0, 8, 200, 14, .4)
        g.rrect(-190, 0, 380, 40, 14)
        g.paint(g.lgrad(0, 0, 0, 40, [(0, '#C9D3DD'), (1, '#AEB9C4')]))
        g.ellipse(0, 70, 230, 80)
        g.paint(g.lgrad(-230, 0, 230, 0, [(0, '#D7DEE6'), (.45, '#FFFFFF'), (1, '#B9C4CF')]), keep=True)
        g.stroke('#8E9AA6', 3, .8)
        g.ellipse(0, 40, 230, 40); g.fill('#E3E9EF')
        # vent slots around the rim
        for k in range(11):
            xx = -180 + k * 36
            g.rrect(xx - 6, 58 + abs(xx) * .05, 12, 34 - abs(xx) * .06, 6); g.fill('#7A8794', .7)
        # centre test button
        g.ellipse(0, 112, 58, 22); g.fill(shade('#E3E9EF', -.06 - .1 * test), keep=True); g.stroke('#8E9AA6', 3, .7)
        if test > 0:
            g.glow(0, 112, 90, OR, .4 * test)
        # LED
        on = led
        if alarm > 0:
            on = max(on, alarm * (.5 + .5 * (math.sin(t * 14) > 0)))
        g.circle(150, 96, 11); g.fill(mix('#7A2A30', RED, clamp(on)))
        if on > 0:
            g.glow(150, 96, 60, RED, .6 * on)
    if alarm > 0:
        alarm_rings(g, x, y + 70 * s, s, t, alarm, r0=250)


def alarm_rings(g, x, y, s, t, a=1.0, r0=60):
    """Sound rings to both sides of a point."""
    for k in range(3):
        ph = (t * 1.5 + k / 3) % 1
        r = (r0 + ph * 150) * s
        for c in (0, math.pi):
            g.ctx.new_path(); g.ctx.arc(x, y, r, c - .5, c + .5); g.stroke(RED, 7 * s, a * (1 - ph))


def trefoil(g, x, y, r, col=GOLD, bg=DARK, a=1.0):
    g.circle(x, y, r); g.fill(col, a)
    for k in range(3):
        an = -math.pi / 2 + k * math.tau / 3
        g.ctx.new_path(); g.ctx.move_to(x, y)
        g.ctx.arc(x, y, r * .82, an - .52, an + .52); g.ctx.close_path(); g.fill(bg, a)
    g.circle(x, y, r * .22); g.fill(col, a)
    g.circle(x, y, r * .14); g.fill(bg, a)
    g.circle(x, y, r * .1); g.fill(bg, a)
    g.circle(x, y, r * .12); g.fill(col, a)


def source(g, x, y, s, t, glow=1.0):
    """Sealed americium source: a small metal cup with a glowing speck, opening to the right."""
    with sat(g, x, y, s):
        g.rrect(-46, -50, 60, 100, 14)
        g.paint(g.lgrad(-46, 0, 14, 0, [(0, '#6B7784'), (.5, '#B9C4CF'), (1, '#8E9AA6')]))
        g.rrect(-6, -36, 24, 72, 8); g.fill('#2A3646')
        pul = .75 + .25 * math.sin(t * 5)
        g.glow(8, 0, 70, AM, .55 * glow * pul)
        g.circle(8, 0, 11); g.fill(AM)
        g.circle(5, -3, 4); g.fill('#FFFFFF', .8)


def molecule(g, x, y, r, col='#8796A6', a=1.0):
    g.circle(x - r * .45, y, r); g.circle(x + r * .45, y, r); g.fill(col, a)


def ion(g, x, y, r, pos=True, a=1.0):
    col = OR if pos else CY
    g.circle(x, y, r); g.fill(col, a)
    g.ctx.move_to(x - r * .55, y); g.ctx.line_to(x + r * .55, y)
    if pos:
        g.ctx.move_to(x, y - r * .55); g.ctx.line_to(x, y + r * .55)
    g.stroke(DARK, max(2, r * .28), a)


def plates(g, x0, x1, ytop, ybot, a=1.0, slide=1.0):
    """Top plate is negative (cyan) and bottom plate positive (orange)."""
    off = (1 - slide) * 140
    for (yy, col, sign, d) in ((ytop - off, CY, '-', -1), (ybot + off, OR, '+', 1)):
        g.rrect(x0, yy - 14, x1 - x0, 28, 10)
        g.paint(g.lgrad(0, yy - 14, 0, yy + 14, [(0, shade(col, .2)), (1, shade(col, -.3))]))
        for k in range(5):
            xx = lerp(x0 + 50, x1 - 50, k / 4)
            g.text(xx, yy + d * 46 + 12, sign, 40, col, a=a * .9)


def ion_field(g, t, x0, x1, ytop, ybot, n=26, seed=3, smoke=0.0, smoke_pts=(), flow=1.0):
    """Ions drifting between plates: + ions rise to the negative (top) plate, - ions sink to the positive one."""
    R = random.Random(seed)
    for i in range(n):
        x = R.uniform(x0 + 30, x1 - 30)
        pos = i % 2 == 0
        sp = R.uniform(.35, .55) * flow
        ph = (t * sp + R.random()) % 1
        y = lerp(ybot - 26, ytop + 26, ph) if pos else lerp(ytop + 26, ybot - 26, ph)
        x += 10 * math.sin(t * 2 + i)
        stuck = False
        if smoke > 0 and smoke_pts:
            # pick the nearest smoke particle; ions near it cling to it
            best = min(smoke_pts, key=lambda p: (p[0] - x) ** 2 + (p[1] - y) ** 2)
            if R.random() < smoke * .9:
                ang = i * 2.4 + t * .6
                x = lerp(x, best[0] + math.cos(ang) * best[2] * .8, smoke)
                y = lerp(y, best[1] + math.sin(ang) * best[2] * .8, smoke)
                stuck = True
        ion(g, x, y, 13 if not stuck else 11, pos, .95 if not stuck else .7)


def smoke_particles(g, t, x0, x1, y0, y1, n=7, p=1.0, seed=8):
    """Fuzzy grey smoke particles drifting in from the left. Returns their positions [(x, y, r)]."""
    R = random.Random(seed)
    pts = []
    for i in range(n):
        tx = R.uniform(x0 + 60, x1 - 60)
        ty = R.uniform(y0 + 50, y1 - 50)
        r = R.uniform(30, 46)
        q = ease_out(clamp(p * 1.3 - i * .05))
        x = lerp(x0 - 200, tx, q) + 14 * math.sin(t * 1.3 + i)
        y = ty + 10 * math.sin(t * 1.7 + i * 2)
        if q > 0:
            for k in range(5):
                an = k * 1.26 + i
                g.circle(x + math.cos(an) * r * .45, y + math.sin(an) * r * .4, r * .7)
            g.fill(SMOKE, .75 * q)
            g.circle(x - r * .2, y - r * .25, r * .3); g.fill('#C9D3DD', .5 * q)
        pts.append((x, y, r))
    return pts


def meter(g, x, y, s, val, label='CURRENT', col=GREEN):
    """Gauge with needle; val 0..1."""
    with sat(g, x, y, s):
        g.rrect(-150, -130, 300, 220, 30); g.fill('#16243A', keep=True); g.stroke('#5A6E84', 5)
        g.ctx.new_path(); g.ctx.arc(0, 30, 110, math.pi * 1.1, math.pi * 1.9); g.stroke('#2E415A', 22)
        g.ctx.new_path(); g.ctx.arc(0, 30, 110, math.pi * 1.1, math.pi * (1.1 + .8 * clamp(val))); g.stroke(col, 22)
        an = math.pi * (1.1 + .8 * clamp(val))
        g.ctx.move_to(0, 30); g.ctx.line_to(math.cos(an) * 100, 30 + math.sin(an) * 100); g.stroke('#FFFFFF', 7)
        g.circle(0, 30, 14); g.fill('#FFFFFF')
        g.text(0, 76, label, 26, '#C9D3DD')


def wire_loop(g, t, x0, ytop, ybot, xm, ym, flow=1.0, col=GREEN):
    """Wire from the plates' right ends round to a meter at (xm, ym); moving dots show current."""
    pts = [(x0, ytop), (xm, ytop), (xm, ym - 120), None, (xm, ym + 100), (xm, ybot), (x0, ybot)]
    segs = [((x0, ytop), (xm, ytop)), ((xm, ytop), (xm, ym - 120)), ((xm, ym + 100), (xm, ybot)), ((xm, ybot), (x0, ybot))]
    for (a, b) in segs:
        g.ctx.move_to(*a); g.ctx.line_to(*b)
    g.stroke('#5A6E84', 8)
    if flow > .02:
        L = [math.dist(a, b) for a, b in segs]
        tot = sum(L)
        for k in range(14):
            d = (k / 14 * tot + t * 160 * flow) % tot
            for (a, b), l in zip(segs, L):
                if d <= l:
                    q = d / l
                    g.circle(lerp(a[0], b[0], q), lerp(a[1], b[1], q), 8); g.fill(col, .9 * min(1, flow * 1.4))
                    break
                d -= l


def chamber_box(g, x0, y0, x1, y1):
    g.rrect(x0, y0, x1 - x0, y1 - y0, 40)
    g.paint(g.lgrad(0, y0, 0, y1, [(0, '#13223A'), (1, '#0C1828')]), keep=True)
    g.stroke('#3A5878', 5)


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


def gas_box(g, x, y, s, t, needle=0.2, glow=0.0):
    """1930s-style sensor box with a dial and two terminals."""
    with sat(g, x, y, s):
        g.shadow(0, 120, 190, 16, .4)
        g.rrect(-170, -120, 340, 240, 22)
        g.paint(g.lgrad(0, -120, 0, 120, [(0, '#6B4A2E'), (1, '#4A321F')]), keep=True)
        g.stroke('#2E1E12', 5)
        g.circle(0, -10, 86); g.fill(PAPER, keep=True); g.stroke('#B9A982', 6)
        for k in range(9):
            an = math.pi * (1.15 + .7 * k / 8)
            g.ctx.move_to(math.cos(an) * 70, 10 + math.sin(an) * 70); g.ctx.line_to(math.cos(an) * 58, 10 + math.sin(an) * 58)
        g.stroke('#5A4A2A', 4)
        an = math.pi * (1.15 + .7 * clamp(needle))
        g.ctx.move_to(0, 10); g.ctx.line_to(math.cos(an) * 66, 10 + math.sin(an) * 66); g.stroke(RED, 6)
        g.circle(0, 10, 9); g.fill('#2E1E12')
        for side in (-1, 1):
            g.circle(side * 120, 80, 14); g.fill(GOLD)
        if glow > 0:
            g.glow(0, -10, 160, GOLD, .4 * glow)


def gas_cloud(g, x, y, s, t, a=1.0):
    R = random.Random(4)
    for k in range(9):
        dx, dy, r = R.uniform(-90, 90), R.uniform(-40, 40), R.uniform(40, 70)
        g.circle(x + (dx + 10 * math.sin(t + k)) * s, y + (dy + 8 * math.cos(t * 1.3 + k)) * s, r * s)
    g.fill('#7CE07A', .35 * a)


def cigarette(g, x, y, s, t, rot=-.25, smoke=1.0):
    """Cigarette, ember end at (x, y)."""
    with sat(g, x, y, s, rot=rot):
        g.rrect(0, -11, 150, 22, 8); g.fill('#F4F4F0')
        g.rrect(100, -11, 50, 22, 8); g.fill('#D9A86A')
        g.rrect(-6, -11, 16, 22, 6); g.fill('#5A5A5A')
        g.circle(-4, 0, 10); g.fill(OR)
        g.glow(-4, 0, 30, OR, .6 + .3 * math.sin(t * 7))
    if smoke > 0:
        g.smoke(x, y - 10, t, s * .8, '#C9D3DD', .5 * smoke, n=7, seed=2)


def house(g, x, y, s, lit=0.0, bad=0.0, a=1.0):
    """Small house icon, base centre at (x, y). lit: detector glows green; bad: crossed out red."""
    with sat(g, x, y, s, alpha=a):
        g.poly([(-60, -70), (0, -120), (60, -70)]); g.fill(mix('#3A5878', OR, .6 * lit))
        g.rrect(-50, -72, 100, 72, 6); g.fill(mix('#2A3B52', '#E8EEF3', .85 * lit))
        g.rrect(-14, -40, 28, 40, 4); g.fill(mix('#16243A', '#B9864A', lit))
        g.circle(0, -90, 9); g.fill(mix('#5A6B7C', GREEN, lit))
        if lit > 0:
            g.glow(0, -90, 40, GREEN, .5 * lit)
        if bad > 0:
            g.circle(0, -90, 9); g.fill(RED, bad)
            g.cross(0, -50, .9 * bad, RED)


def bar_card(g, x, y, p, kind):
    with sat(g, x, y, lerp(.5, 1, p), alpha=clamp(p * 2)):
        g.card(-105, -130, 210, 250, '#1A2C40', 34, border='#3A5878')
        if kind == 'ion':
            trefoil(g, 0, -10, 70, GOLD, '#1A2C40')
            g.text(0, 100, 'ION', 30, GOLD)
        else:
            g.circle(-50, -10, 22); g.fill(CY)
            g.glow(-50, -10, 60, CY, .5)
            g.ctx.move_to(-30, -10); g.ctx.line_to(80, -10); g.stroke(CY, 8, .9)
            g.text(0, 100, 'LIGHT', 30, CY)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: detector, cutaway lens with the speck and the ion gap, smoke rising, alarm
    ceiling(g, 560)
    detector(g, 490, 560, 1.15, I.t, led=1.0, alarm=1.0)
    # magnifier cutaway
    cx_, cy_, r = 440, 930, 190
    g.ctx.move_to(490, 720); g.ctx.line_to(cx_ + 40, cy_ - r + 6); g.stroke(GOLD, 4, .5, dash=[10, 8])
    with g.clip_rect(cx_ - r, cy_ - r, 2 * r, 2 * r, r):
        g.circle(cx_, cy_, r); g.fill('#0E1A2C')
        plates(g, cx_ - 150, cx_ + 170, cy_ - 105, cy_ + 105)
        source(g, cx_ - 150, cy_, .9, I.t)
        R = random.Random(5)
        for k in range(7):
            ph = (I.t * 1.4 + k / 7) % 1
            an = -.35 + .7 * k / 6
            x = cx_ - 130 + ph * 300 * math.cos(an); y = cy_ + ph * 300 * math.sin(an)
            g.ctx.move_to(x - 40 * math.cos(an), y - 40 * math.sin(an)); g.ctx.line_to(x, y); g.stroke(AM, 5, 1 - ph)
        for k in range(8):
            ion(g, cx_ - 60 + (k % 4) * 60 + R.uniform(-10, 10), cy_ - 45 + (k // 4) * 90 + 10 * math.sin(I.t * 2 + k), 12, k % 2 == 0)
    g.circle(cx_, cy_, r); g.stroke('#C9D3DD', 12)
    g.circle(cx_, cy_, r + 8); g.stroke(GOLD, 3, .6)
    trefoil(g, cx_ + 150, cy_ - 150, 34, GOLD, DARK)
    g.smoke(190, 1180, I.t, 1.1, '#B9C4CF', .75, n=8, seed=3)
    gizmo(g, 840, 1110, 140, I.t, 'wow', look=(-1, -.5))


def s1(g, u, I):          # americium, sealed inside a tiny chamber
    p = ease_out(prog(u, 0, .6))
    with sat(g, 440, 860, lerp(.6, 1.6, p)):
        source(g, 0, 0, 1.6, I.t)
    ps = I.at('sealed', .5)
    if ps > 0:
        g.rrect(300, 740, 280, 240, 40); g.stroke(CY, 6, ps)
        g.glow(440, 860, 200, CY, .15 * ps)
    with sat(g, 760, 660, out_back(I.at('americium', .45))):
        trefoil(g, 0, 0, 56, GOLD, DARK)
    with sat(g, 230, 660, out_back(I.at('americium', .5))):
        g.pill(0, 0, 220, 62, AM, 'Am-241', DARK, 32)
    with sat(g, 440, 1110, out_back(ps)):
        g.pill(0, 0, 220, 58, CY, 'SEALED', DARK, 30)


def s2(g, u, I):          # alpha particles knock electrons off air molecules
    source(g, 150, 850, 1.3, I.t)
    pa = I.at('alpha', .3)
    R = random.Random(11)
    mols = [(R.uniform(330, 880), R.uniform(640, 1080)) for _ in range(11)]
    hit = ease(prog(u, .9, 2.2))
    for k, (mx, my) in enumerate(mols):
        q = clamp(hit * 11 - k * .8)
        if q < .5:
            molecule(g, mx, my, 20)
        else:
            ion(g, mx, my, 18, True)
            ang = k * 2.1
            d = (q - .5) * 2 * 70
            g.circle(mx + math.cos(ang) * (26 + d), my + math.sin(ang) * (26 + d), 8); g.fill(CY)
            g.glow(mx + math.cos(ang) * (26 + d), my + math.sin(ang) * (26 + d), 24, CY, .5)
    if pa > 0:
        for k in range(9):
            ph = (I.t * 1.2 + k / 9) % 1
            an = -.55 + 1.1 * (k * 4 % 9) / 8
            x = 190 + ph * 800 * math.cos(an); y = 850 + ph * 800 * math.sin(an)
            g.ctx.move_to(x - 60 * math.cos(an), y - 60 * math.sin(an)); g.ctx.line_to(x, y); g.stroke(AM, 7, pa * (1 - ph))
            g.circle(x, y, 7); g.fill('#FFFFFF', pa * (1 - ph))
    with sat(g, 260, 640, out_back(pa)):
        g.pill(0, 0, 200, 58, AM, 'ALPHA', DARK, 30)
    with sat(g, 700, 1150, out_back(I.at('electrons', .45))):
        g.pill(0, 0, 250, 54, CY, 'ELECTRON', DARK, 28)
        g.circle(-150, 0, 12); g.fill(CY)


def s3(g, u, I):          # two charged plates pull the ions across the gap
    sl = ease_out(prog(u, 0, .7))
    plates(g, 150, 880, 680, 1040, slide=sl)
    source(g, 110, 860, 1.0, I.t)
    ion_field(g, I.t, 150, 880, 680, 1040, n=24, flow=ease(I.at('pull', .6)) * .9 + .1)
    with sat(g, 500, 600, out_back(I.at('charged', .45))):
        g.pill(0, 0, 200, 52, CY, 'MINUS', DARK, 26)
    with sat(g, 500, 1130, out_back(I.at('charged', .5))):
        g.pill(0, 0, 200, 52, OR, 'PLUS', DARK, 26)


def chamber_with_meter(g, I, flow=1.0, val=1.0, smoke=0.0, mcol=GREEN):
    plates(g, 150, 600, 680, 1040)
    source(g, 125, 860, .9, I.t)
    pts = smoke_particles(g, I.t, 150, 600, 690, 1030, n=6, p=smoke) if smoke > 0 else ()
    ion_field(g, I.t, 150, 600, 680, 1040, n=20, smoke=smoke, smoke_pts=pts, flow=flow)
    wire_loop(g, I.t, 600, 680, 1040, 790, 860, flow=flow, col=mcol)
    meter(g, 790, 860, .85, val, col=mcol)


def s4(g, u, I):          # a tiny steady current
    chamber_with_meter(g, I, flow=1.0, val=.78 + .02 * math.sin(I.t * 3))
    with sat(g, 790, 1110, out_back(I.at('steady', .45))):
        g.pill(0, 0, 220, 58, GREEN, 'STEADY', DARK, 30)


def s5(g, u, I):          # smoke drifts in and grabs the ions
    ps = ease(prog(u, .1, 1.6))
    pg = ease(I.at('grab', .9))
    chamber_with_meter(g, I, flow=lerp(1, .55, pg), val=lerp(.78, .55, pg), smoke=max(.02, ps * .35 + .65 * pg * ps))
    with sat(g, 250, 600, out_back(I.at('smoke', .45))):
        g.pill(0, 0, 200, 54, SMOKE, 'SMOKE', DARK, 28)
    with sat(g, 340, 1130, out_back(pg)):
        g.pill(0, 0, 280, 54, OR, 'IONS STUCK', DARK, 26)


def s6(g, u, I):          # the current drops and the alarm sounds
    pd = ease(I.at('drops', .8))
    pa = I.at('alarm', .3)
    if pa < .05:
        chamber_with_meter(g, I, flow=lerp(.55, .08, pd), val=lerp(.55, .1, pd), smoke=1.0, mcol=mix(GREEN, RED, pd))
        with sat(g, 790, 1110, out_back(pd)):
            g.arrow(0, -40, 0, 40, RED, 12, 34)
    else:
        ceiling(g, 600)
        detector(g, 490, 600, 1.2, I.t, alarm=pa)
        g.smoke(490, 1150, I.t, 1.0, '#9AA6B2', .5, n=8, seed=6)
        with sat(g, 490, 1040, out_back(pa)):
            g.pill(0, 0, 260, 72, RED, 'ALARM!', '#FFFFFF', 40, glow=RED)


def photo_chamber(g, I, smoke=0.0, lit=0.0):
    chamber_box(g, 80, 620, 900, 1080)
    # LED on the left
    g.rrect(100, 790, 70, 80, 16); g.fill('#2E415A')
    g.circle(170, 830, 22); g.fill(CY)
    g.glow(170, 830, 70, CY, .55)
    # straight beam to a dark trap on the right
    g.ctx.move_to(190, 830); g.ctx.line_to(860, 830); g.stroke(CY, 12, .85)
    g.glow(860, 830, 50, CY, .25)
    # sensor below, off the beam's path
    sx, sy = 560, 1030
    g.rrect(sx - 60, sy - 18, 120, 44, 12); g.fill(mix('#2E415A', GREEN, lit))
    g.ellipse(sx, sy - 18, 50, 16); g.fill(mix('#4A5A6C', '#FFFFFF', lit))
    if lit > 0:
        g.glow(sx, sy - 10, 130, GREEN, .5 * lit)
    if smoke > 0:
        pts = smoke_particles(g, I.t, 300, 860, 720, 940, n=5, p=smoke, seed=12)
        for k, (x, y, r) in enumerate(pts):
            if 380 < x < 820:
                q = clamp(smoke * 1.5 - .3)
                for j in range(2):
                    ph = (I.t * 1.3 + k / 5 + j / 2) % 1
                    tx, ty = lerp(x, sx + (k - 2) * 15, ph), lerp(830, sy - 20, ph)
                    g.ctx.move_to(lerp(x, tx, .0), 830); g.ctx.line_to(tx, ty); g.stroke(CY, 4, .5 * q * (1 - ph * .5))
                    g.circle(tx, ty, 6); g.fill('#FFFFFF', q * (1 - ph * .3))
    return sx, sy


def s7(g, u, I):          # other detectors use light instead
    pl = out_back(I.at('light', .5))
    with sat(g, 300, 800, 1.35, alpha=1 - .5 * clamp(pl)):
        bar_card(g, 0, 0, out_back(prog(u, 0, .5)), 'ion')
    with sat(g, 680, 800, 1.35):
        bar_card(g, 0, 0, pl, 'light')
        if pl > .5:
            g.rrect(-120, -145, 240, 280, 40); g.stroke(CY, 6, clamp(pl))
    gizmo(g, 490, 1110, 120, I.t, 'think', look=(.6, -.6))


def s8(g, u, I):          # smoke scatters a light beam onto a sensor
    ps = ease(I.at('smoke', 1.2))
    pl = ease(I.at('sensor', .5))
    sx, sy = photo_chamber(g, I, smoke=ps, lit=pl * ps)
    with sat(g, 300, 700, out_back(I.at('light', .45))):
        g.pill(0, 0, 180, 52, CY, 'BEAM', DARK, 26)
    with sat(g, 300, 1130, out_back(pl)):
        g.pill(0, 0, 220, 54, GREEN, 'SENSOR', DARK, 28)
        g.arrow(120, 0, sx - 70 - 300, sy - 1130 - 10, GREEN, 6, 20)
    with sat(g, 720, 1130, out_back(I.at('scatters', .45))):
        g.pill(0, 0, 230, 54, OR, 'SCATTER', DARK, 28)


def lab_bg(g, t, sepia=1.0):
    g.rrect(60, 580, 860, 560, 30)
    g.paint(g.lgrad(0, 580, 0, 1140, [(0, mix('#1A2C40', '#3A2E22', sepia)), (1, mix('#10202F', '#241A12', sepia))]))
    # shelf with flasks
    g.rrect(100, 700, 780, 14, 6); g.fill('#5A4632')
    for k, (x, col) in enumerate(((440, GREEN), (560, CY), (680, OR))):
        g.rrect(x - 14, 600, 28, 40, 6); g.fill('#C9D3DD', .7)
        g.circle(x, 665, 36); g.fill('#C9D3DD', .35, keep=True); g.stroke('#E8EEF3', 3, .6)
        g.circle(x, 672, 26); g.fill(col, .55)
    # bench
    g.rrect(80, 1040, 820, 30, 8); g.fill('#6B4A2E')
    g.rrect(110, 1070, 30, 70, 6); g.fill('#4A321F')
    g.rrect(840, 1070, 30, 70, 6); g.fill('#4A321F')


def s9(g, u, I):          # the idea began in the late 1930s, the story goes
    lab_bg(g, I.t)
    gas_box(g, 600, 920, .75, I.t, needle=.15)
    silhouette(g, 250, 1110, 360, coat=True, arm=.5)
    with sat(g, 640, 770, out_back(I.at('1930s', .5))):
        g.pill(0, 0, 250, 66, OR, 'LATE 1930s', DARK, 32)
    with sat(g, 490, 1120, out_back(I.at('story', .45))):
        g.pill(0, 0, 320, 52, PAPER, 'THE STORY GOES', DARK, 26)


def swiss_flag(g, x, y, s):
    with sat(g, x, y, s):
        g.rrect(-50, -50, 100, 100, 10); g.fill('#E8323C')
        g.rrect(-12, -32, 24, 64, 3); g.fill('#FFFFFF')
        g.rrect(-32, -12, 64, 24, 3); g.fill('#FFFFFF')


def s10(g, u, I):         # a Swiss physicist trying to sense poison gas
    lab_bg(g, I.t)
    pg = ease(I.at('poison', .8))
    gas_box(g, 600, 920, .75, I.t, needle=.15)
    gas_cloud(g, 610, 830, lerp(.4, 1.1, pg), I.t, a=pg)
    silhouette(g, 250, 1110, 360, coat=True, arm=.5)
    with sat(g, 830, 640, out_back(I.at('swiss', .45))):
        swiss_flag(g, 0, 0, .8)
    with sat(g, 640, 1120, out_back(pg)):
        g.pill(0, 0, 280, 62, '#7CE07A', 'POISON GAS?', DARK, 30)


def s11(g, u, I):         # missed the gas, reacted to cigarette smoke
    lab_bg(g, I.t)
    pc = ease(I.at('cigarette', .5))
    pr = ease(I.at('reacted', .6))
    need = .15 + .7 * pc + .04 * math.sin(I.t * 9) * pc
    gas_box(g, 560, 900, 1.0, I.t, needle=need, glow=pc)
    gas_cloud(g, 560, 700, .6, I.t, a=.5 * (1 - pc))
    with sat(g, 760, 640, out_back(I.at('missed', .45))):
        g.circle(0, 0, 40); g.fill(RED)
        g.cross(0, 0, .7, '#FFFFFF')
    if pr > 0 or pc > 0:
        cigarette(g, lerp(1000, 330, ease_out(prog(u, .4, 1.6))), 1110, 1.1, I.t, smoke=max(pr, pc))
    if pc > .3:
        for k in range(6):
            an = k * math.tau / 6 + I.t
            g.sparkle(560 + math.cos(an) * 190, 890 + math.sin(an) * 150, 16, GOLD, .8 * pc)
    with sat(g, 250, 680, out_back(pc)):
        g.pill(0, 0, 220, 62, GOLD, 'SMOKE!', DARK, 32)


def homes(g, I, n_lit, p_lit, year, pop=0.0):
    for k in range(10):
        row, col = divmod(k, 5)
        x = 150 + col * 170
        y = 800 + row * 220
        lit = clamp(p_lit * n_lit - k) if k < n_lit else 0
        with sat(g, x, y, 1.0 + .12 * pop * (lit > .5) * math.sin(clamp(I.t * 3 - k * .2) * math.pi)):
            house(g, 0, 0, 1.2, lit=lit)


def s12(g, u, I):         # 1975: fewer than one in ten homes
    homes(g, I, 1, ease(I.at('one', .6)), 1975)
    with sat(g, 490, 620, out_back(I.at('1975', .45))):
        g.pill(0, 0, 200, 66, OR, '1975', DARK, 36)
    with sat(g, 490, 1130, out_back(I.at('ten', .45))):
        g.pill(0, 0, 300, 56, GREEN, 'UNDER 1 IN 10', DARK, 28)


def s13(g, u, I):         # by 1990, about nine in ten
    homes(g, I, 9, ease(prog(u, .3, 1.8)), 1990, pop=1.0)
    with sat(g, 490, 620, out_back(I.at('1990', .45))):
        g.pill(0, 0, 200, 66, OR, '1990', DARK, 36)
    with sat(g, 490, 1130, out_back(I.at('nine', .45))):
        g.pill(0, 0, 300, 56, GREEN, 'ABOUT 9 IN 10', DARK, 28)


def s14(g, u, I):         # most home fire deaths happen where no alarm works
    for k in range(5):
        x = 130 + k * 180
        bad = ease(prog(u, .5 + k * .2, .9 + k * .2)) if k < 3 else 0
        house(g, x, 900, 1.25, lit=1.0 - bad, bad=bad)
    # a detector with its battery hanging out
    with sat(g, 490, 1000, .55):
        detector(g, 0, 0, 1.0, I.t)
        g.rrect(-40, 150, 80, 120, 10); g.fill('#2E415A', keep=True); g.stroke(GOLD, 4)
        g.ctx.move_to(-20, 120); g.ctx.curve_to(-30, 140, 10, 140, 0, 150); g.stroke(RED, 5)
    with sat(g, 490, 640, out_back(I.at('most', .45))):
        g.pill(0, 0, 360, 62, RED, 'ALMOST 3 IN 5', '#FFFFFF', 30)


def s15(g, u, I):         # when did you last test yours?
    ceiling(g, 580)
    pt = .5 + .5 * math.sin(I.t * 4)
    detector(g, 490, 580, 1.05, I.t, led=pt, test=pt)
    with sat(g, 640, 800, out_back(prog(u, .2, .7))):
        g.pill(0, 0, 160, 54, OR, 'TEST', DARK, 28)
        g.arrow(-90, 0, -170, -30, OR, 6, 20)
    with sat(g, 230, 900, out_back(prog(u, .4, .9))):
        g.card(-90, -90, 180, 180, '#1A2C40', 28, border='#3A5878')
        g.rrect(-60, -60, 120, 30, 8); g.fill(RED)
        for k in range(6):
            g.circle(-50 + (k % 3) * 50, -5 + (k // 3) * 40, 10); g.fill('#5A6E84')
        g.circle(50, 35, 14); g.fill(GREEN)
    g.qmark(760, 920, 150, OR, a=.7 + .3 * math.sin(I.t * 4))
    gizmo(g, 490, 1080, 190, I.t, 'think', look=(0, -.7))


SHOTS = {0: s0, 1: s1, 2: s2, 3: s3, 4: s4, 5: s5, 6: s6, 7: s7, 8: s8, 9: s9, 10: s10, 11: s11, 12: s12, 13: s13, 14: s14, 15: s15}
