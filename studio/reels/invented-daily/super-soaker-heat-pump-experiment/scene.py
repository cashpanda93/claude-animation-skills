"""Invented Daily #13: The Super Soaker began as a heat pump experiment. Visual zone y 520-1180, centre x 490."""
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
WATER = '#5CC8FF'
COPPER = '#D98A4E'
PIPE = '#E8EEF3'
TILE = '#203247'


def sat(g, x=0, y=0, s=1.0, **kw):
    return g.at(x, y, s if abs(s) > .002 else .002, **kw)


def gizmo(g, x, y, size, t, pose='idle', look=(0, 0), a=1.0):
    mascots.draw(g, 'gizmo', x, y, size, t, pose, look, alpha=a)


# ------------------------------------------------------------------ props
def jet(g, x, y, t, length=600, ang=-.25, s=1.0, a=1.0, drop=.0009, grow=1.0):
    """Arcing water stream from (x, y) heading right; grow 0..1 reveals it."""
    if a <= 0 or grow <= 0:
        return (x, y)
    n = 34
    L = length * grow
    pts = []
    for i in range(n + 1):
        d = L * i / n
        px = x + d * math.cos(ang)
        py = y + d * math.sin(ang) + drop * d * d
        pts.append((px, py))
    for w, col, al in ((30 * s, WATER, .22), (16 * s, WATER, .85), (6 * s, '#FFFFFF', .8)):
        g.ctx.move_to(*pts[0])
        for p in pts[1:]:
            g.ctx.line_to(*p)
        g.stroke(col, w, a * al)
    # droplets breaking off the front and shimmer along the stream
    R = random.Random(7)
    ex, ey = pts[-1]
    for k in range(9):
        ph = (t * 1.8 + k / 9) % 1
        dx = R.uniform(10, 70) * ph * s
        dy = R.uniform(-30, 40) * ph * s
        g.droplet(ex + dx, ey + dy, (9 - 5 * ph) * s, WATER, a * (1 - ph))
    for k in range(5):
        q = ((t * 1.2 + k / 5) % 1)
        px, py = pts[int(q * n)]
        g.circle(px, py, 5 * s); g.fill('#FFFFFF', .7 * a)
    return (ex, ey)


def blaster(g, x, y, s, t, pump=0.0, trig=0.0, water=.7, a=1.0):
    """Chunky water blaster seen from the side, facing right. Returns nozzle tip in world coords."""
    with sat(g, x, y, s, alpha=a):
        g.shadow(0, 200, 300, 18, .35)
        # grip
        g.poly([(-210, 20), (-262, 180), (-188, 186), (-140, 20)])
        g.paint(g.lgrad(-260, 0, -140, 0, [(0, shade(OR, -.25)), (1, shade(OR, -.05))]))
        # trigger guard + trigger
        g.ctx.move_to(-140, 40); g.ctx.curve_to(-120, 120, -60, 120, -50, 40); g.stroke(shade(OR, -.3), 12)
        with g.at(-112, 38, 1, rot=.35 * trig):
            g.rrect(-8, 0, 18, 56, 8); g.fill('#2A3646')
        # barrel
        g.rrect(-220, -46, 460, 86, 40)
        g.paint(g.lgrad(0, -46, 0, 40, [(0, shade(OR, .25)), (.5, OR), (1, shade(OR, -.25))]), keep=True)
        g.stroke(shade(OR, -.35), 4, .7)
        g.rrect(-180, -24, 360, 10, 5); g.fill('#FFFFFF', .35)
        # nozzle
        g.rrect(228, -26, 56, 44, 12); g.fill('#2A3646')
        g.rrect(276, -16, 22, 24, 6); g.fill('#5A6E84')
        # pump handle slides under the front
        dx = -80 * pump
        g.rrect(20, 26, 200, 18, 8); g.fill('#5A6E84')
        g.rrect(70 + dx, 34, 170, 58, 26)
        g.paint(g.lgrad(0, 34, 0, 92, [(0, shade(GOLD, .2)), (1, shade(GOLD, -.2))]), keep=True)
        g.stroke(shade(GOLD, -.4), 3, .7)
        for k in range(4):
            g.rrect(100 + dx + k * 34, 46, 10, 34, 5); g.fill(shade(GOLD, -.3))
        # reservoir tank on top
        g.rrect(-180, -168, 330, 128, 56)
        g.fill(CY, .18, keep=True); g.stroke(CY, 6, .9)
        lvl = lerp(-50, -150, clamp(water))
        with g.clip_rect(-176, -164, 322, 120, 52):
            g.ctx.move_to(-190, lvl)
            for i in range(0, 361, 20):
                g.ctx.line_to(-190 + i, lvl + 6 * math.sin(t * 4 + i * .05))
            g.ctx.line_to(170, -30); g.ctx.line_to(-190, -30); g.ctx.close_path()
            g.paint(g.lgrad(0, lvl, 0, -40, [(0, (.36, .78, 1, .9)), (1, (.2, .5, .85, .95))]))
        g.rrect(-140, -150, 40, 90, 20); g.fill('#FFFFFF', .25)
        g.rrect(-214, -150, 40, 40, 10); g.fill(shade(OR, -.2))
    return (x + 298 * s, y - 4 * s)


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


def heat_pump(g, x, y, s, t, run=1.0, a=1.0, ghost=False):
    """Homemade heat pump rig: a box with copper coils, a pump, pipes and a gauge. Centre at (x, y)."""
    line = CY if ghost else None
    with sat(g, x, y, s, alpha=a):
        if ghost:
            g.rrect(-200, -110, 400, 220, 24); g.stroke(CY, 4, .5)
            for k in range(6):
                g.ctx.move_to(-160 + k * 50, -70); g.ctx.curve_to(-135 + k * 50, -110, -135 + k * 50, 110, -110 + k * 50, 70)
            g.stroke(CY, 4, .45)
            g.circle(150, -40, 40); g.stroke(CY, 4, .5)
            g.ctx.move_to(200, 0); g.ctx.line_to(300, 0); g.ctx.line_to(300, 160); g.stroke(CY, 4, .45, dash=[12, 8])
            return
        g.shadow(0, 120, 230, 16, .4)
        g.rrect(-200, -110, 400, 220, 24)
        g.paint(g.lgrad(0, -110, 0, 110, [(0, '#4A5E74'), (1, '#2A3B52')]), keep=True)
        g.stroke('#6B8099', 4)
        # copper coil window
        g.rrect(-180, -90, 240, 180, 16); g.fill('#16243A')
        for k in range(7):
            xx = -160 + k * 34
            g.ctx.move_to(xx, -70); g.ctx.curve_to(xx + 17, -100, xx + 17, 100, xx + 34, 70)
        g.stroke(COPPER, 8)
        glowa = .25 + .15 * math.sin(t * 3)
        g.glow(-60, 0, 120, OR, glowa * run)
        # gauge
        g.circle(130, -40, 46); g.fill(PAPER, keep=True); g.stroke('#8E9AA6', 5)
        an = math.pi * (1.15 + .55 * run + .05 * math.sin(t * 6) * run)
        g.ctx.move_to(130, -40); g.ctx.line_to(130 + math.cos(an) * 36, -40 + math.sin(an) * 36); g.stroke(RED, 5)
        g.circle(130, -40, 6); g.fill(DARK)
        # pump motor
        g.rrect(90, 20, 90, 70, 14); g.fill('#5A6E84')
        for k in range(3):
            g.rrect(100, 32 + k * 18, 70, 8, 4); g.fill('#3A4D62')
        # pipes out the side
        g.ctx.move_to(200, -10); g.ctx.line_to(260, -10); g.ctx.line_to(260, 100); g.stroke(PIPE, 16)
        g.ctx.move_to(200, -10); g.ctx.line_to(260, -10); g.ctx.line_to(260, 100); g.stroke('#B9C4CF', 6)


def window_night(g, x, y, w, h):
    g.rrect(x, y, w, h, 14); g.fill('#0A1730', keep=True); g.stroke('#3A5878', 6)
    R = random.Random(3)
    for _ in range(9):
        g.circle(x + R.uniform(14, w - 14), y + R.uniform(14, h - 14), R.uniform(2, 4)); g.fill('#FFFFFF', .7)
    g.ctx.move_to(x + w / 2, y); g.ctx.line_to(x + w / 2, y + h)
    g.ctx.move_to(x, y + h / 2); g.ctx.line_to(x + w, y + h / 2)
    g.stroke('#3A5878', 5)


def rocket_badge(g, x, y, s):
    with sat(g, x, y, s):
        g.circle(0, 0, 54); g.fill('#16243A', keep=True); g.stroke(CY, 5)
        with g.at(0, 0, 1, rot=.6):
            g.ctx.move_to(0, -38); g.ctx.curve_to(16, -22, 16, 10, 12, 24); g.ctx.line_to(-12, 24)
            g.ctx.curve_to(-16, 10, -16, -22, 0, -38); g.fill('#E8EEF3')
            g.circle(0, -8, 6); g.fill(CY)
            g.poly([(-12, 12), (-24, 28), (-10, 24)]); g.fill(OR)
            g.poly([(12, 12), (24, 28), (10, 24)]); g.fill(OR)
            g.poly([(-7, 26), (0, 42), (7, 26)]); g.fill(GOLD)


def bathroom(g, t, sink_x=300):
    # tiled wall
    g.rrect(40, 560, 900, 600, 30)
    g.paint(g.lgrad(0, 560, 0, 1160, [(0, '#203247'), (1, '#16243A')]))
    with g.clip_rect(40, 560, 900, 600, 30):
        for yy in range(560, 1160, 70):
            g.ctx.move_to(40, yy); g.ctx.line_to(940, yy)
        for xx in range(40, 940, 70):
            g.ctx.move_to(xx, 560); g.ctx.line_to(xx, 1160)
        g.stroke('#2C425A', 3, .8)
    # mirror
    g.rrect(sink_x - 110, 600, 220, 170, 20); g.fill('#9FB8CC', .25, keep=True); g.stroke('#B9C4CF', 6)
    g.ctx.move_to(sink_x - 70, 640); g.ctx.line_to(sink_x - 20, 610); g.stroke('#FFFFFF', 6, .35)
    # counter + basin
    g.rrect(sink_x - 190, 900, 380, 40, 12); g.fill('#D7DEE6')
    g.ctx.move_to(sink_x - 130, 940); g.ctx.curve_to(sink_x - 120, 1040, sink_x + 120, 1040, sink_x + 130, 940)
    g.paint(g.lgrad(0, 940, 0, 1030, [(0, '#E8EEF3'), (1, '#AEB9C4')]))
    g.rrect(sink_x - 20, 1010, 40, 150, 10); g.fill('#AEB9C4')
    # faucet
    g.rrect(sink_x - 14, 840, 28, 60, 8); g.fill('#C9D3DD')
    g.ctx.move_to(sink_x, 846); g.ctx.curve_to(sink_x, 810, sink_x + 60, 810, sink_x + 60, 850); g.stroke('#C9D3DD', 18)
    return (sink_x + 60, 856)


def nozzle_rig(g, fx, fy, t, glow=0.0):
    """Hose from the faucet tip to a brass nozzle on the counter pointing right; returns nozzle tip."""
    nx, ny = fx + 150, 880
    g.ctx.move_to(fx, fy); g.ctx.curve_to(fx + 10, fy + 60, nx - 80, ny + 20, nx - 40, ny); g.stroke('#5A6E84', 14)
    g.rrect(nx - 46, ny - 16, 60, 32, 10); g.fill(GOLD)
    g.poly([(nx + 14, ny - 12), (nx + 50, ny - 5), (nx + 50, ny + 5), (nx + 14, ny + 12)]); g.fill(shade(GOLD, -.2))
    if glow > 0:
        g.glow(nx + 20, ny, 90, GOLD, .5 * glow)
    return (nx + 50, ny)


def freon_can(g, x, y, s):
    with sat(g, x, y, s):
        g.shadow(0, 120, 80, 12, .4)
        g.rrect(-70, -90, 140, 200, 30)
        g.paint(g.lgrad(-70, 0, 70, 0, [(0, '#5A7FA8'), (.5, '#9DC1E6'), (1, '#4A6B90')]))
        g.rrect(-24, -130, 48, 44, 10); g.fill('#5A6E84')
        g.rrect(-56, -30, 112, 70, 10); g.fill('#E8EEF3')
        # snowflake
        for k in range(3):
            an = k * math.pi / 3
            g.ctx.move_to(-26 * math.cos(an), 5 - 26 * math.sin(an)); g.ctx.line_to(26 * math.cos(an), 5 + 26 * math.sin(an))
        g.stroke('#4A6B90', 5)


def paper_stack(g, x, y, s, n_stamp, p, t):
    """Letters landing with red NO stamps."""
    for k in range(5):
        q = clamp(p * 5 - k)
        if q <= 0:
            continue
        rot = (-.18, .1, -.06, .16, -.02)[k]
        dy = lerp(-200, 0, ease_out(q))
        with sat(g, x + (k - 2) * 60 * s, y + dy - k * 14, s, rot=rot, alpha=clamp(q * 3)):
            g.card(-130, -160, 260, 320, PAPER, 14)
            for j in range(6):
                g.rrect(-100, -120 + j * 34, 200 - (j % 3) * 30, 10, 5); g.fill('#B9A982')
            if k < n_stamp:
                sq = out_back(clamp(q * 2 - .8))
                with sat(g, 10, 60, lerp(1.6, 1, clamp(sq)) if sq > 0 else .002, rot=-.25, alpha=clamp(sq)):
                    g.rrect(-90, -42, 180, 84, 12); g.stroke(RED, 9)
                    g.text(0, 22, 'NO', 62, RED)


def toy_box(g, x, y, s, label, col, sub_t=0.0, t=0.0):
    with sat(g, x, y, s):
        g.shadow(0, 160, 120, 12, .35)
        g.rrect(-120, -150, 240, 310, 18)
        g.paint(g.lgrad(0, -150, 0, 160, [(0, shade(col, .2)), (1, shade(col, -.25))]), keep=True)
        g.stroke('#FFFFFF', 5, .5)
        g.rrect(-100, -20, 200, 150, 14); g.fill('#0E1A2C', .85)
        blaster(g, -10, 70, .3, t, water=.7)
        words = label.split()
        for i, w in enumerate(words):
            g.text(0, -100 + i * 46, w, 40 if len(w) < 8 else 34, '#FFFFFF')


def water_balloon(g, x, y, r, col, t, k=0):
    wob = 1 + .05 * math.sin(t * 5 + k)
    with sat(g, x, y, 1, sx=wob, sy=2 - wob):
        g.ctx.move_to(0, -r * 1.1)
        g.ctx.curve_to(r * 1.1, -r * 1.1, r * 1.1, r * .8, 0, r)
        g.ctx.curve_to(-r * 1.1, r * .8, -r * 1.1, -r * 1.1, 0, -r * 1.1)
        g.paint(g.rgrad(-r * .3, -r * .4, r * 1.6, [(0, (1, 1, 1, .9)), (.25, col), (1, shade(col, -.35))]))
        g.poly([(-8, r), (8, r), (0, r + 16)]); g.fill(shade(col, -.3))


# ------------------------------------------------------------------ explainer cutaway
CH = (400, 640, 860, 1000)        # pressure chamber box x0, y0, x1, y1
WATER_TOP = 850


def cutaway(g, I, pump=0.0, air=0.3, spring=0.0, valve=0.0, flow=0.0, water=1.0, gauge=None):
    """Side cutaway: pump cylinder on the left feeds air into a chamber over the water; valve + nozzle at the bottom right."""
    t = I.t
    x0, y0, x1, y1 = CH
    # pump cylinder
    g.rrect(90, 700, 190, 250, 24)
    g.paint(g.lgrad(90, 0, 280, 0, [(0, '#2A3B52'), (.5, '#4A5E74'), (1, '#2A3B52')]), keep=True)
    g.stroke('#6B8099', 4)
    px = lerp(110, 220, pump)
    g.rrect(px - 14, 720, 28, 210, 8); g.fill(GOLD)
    g.rrect(px - 100 if px > 160 else 30, 805, max(10, px - 14 - (px - 100 if px > 160 else 30)), 40, 12); g.fill('#8E9AA6')
    g.rrect(10, 780, 50, 90, 18)
    g.paint(g.lgrad(0, 780, 0, 870, [(0, shade(GOLD, .2)), (1, shade(GOLD, -.2))]))
    # pipe pump -> chamber with air dots
    g.rrect(280, 735, 120, 34, 10); g.fill('#5A6E84')
    if pump > 0:
        for k in range(4):
            ph = (t * 1.6 + k / 4) % 1
            g.circle(lerp(285, 400, ph), 752, 9); g.fill('#E8EEF3', .9 * pump)
    # chamber
    g.rrect(x0, y0, x1 - x0, y1 - y0, 40)
    g.paint(g.lgrad(0, y0, 0, y1, [(0, '#13223A'), (1, '#0C1828')]), keep=True)
    g.stroke('#6B8099', 6)
    wt = lerp(y1 - 30, WATER_TOP, clamp(water))
    with g.clip_rect(x0 + 6, y0 + 6, x1 - x0 - 12, y1 - y0 - 12, 34):
        g.ctx.move_to(x0, wt)
        for i in range(0, 470, 20):
            g.ctx.line_to(x0 + i, wt + 5 * math.sin(t * 3 + i * .04))
        g.ctx.line_to(x1, y1); g.ctx.line_to(x0, y1); g.ctx.close_path()
        g.paint(g.lgrad(0, wt, 0, y1, [(0, (.36, .78, 1, .95)), (1, (.15, .42, .78, 1))]))
        # air molecules: more, faster with pressure
        R = random.Random(9)
        n = int(6 + 26 * clamp(air))
        top, bot = y0 + 30, wt - 20
        for k in range(n):
            bx = R.uniform(x0 + 30, x1 - 30)
            by = R.uniform(top, max(top + 10, bot))
            sp = 1 + 3 * air
            xx = bx + 14 * math.sin(t * sp * 2 + k * 1.7)
            yy = by + 12 * math.cos(t * sp * 2.3 + k)
            g.circle(xx, min(yy, bot), 10); g.fill('#E8EEF3', .9)
        if spring > 0:
            sx = (x0 + x1) / 2
            ytop, ybot = y0 + 40, wt - 6
            comp = lerp(1, .9, .5 + .5 * math.sin(t * 6))
            hgt = (ybot - ytop) * comp
            g.ctx.move_to(sx - 70, ytop)
            for j in range(13):
                yy = ytop + hgt * (j + .5) / 13
                g.ctx.line_to(sx + (70 if j % 2 == 0 else -70), yy)
            g.ctx.line_to(sx - 70, ytop + hgt)
            g.stroke(GOLD, 9, spring)
            for xx in (x0 + 70, x1 - 70):
                g.arrow(xx, wt - 70, xx, wt + 30, OR, 10, 30, a=spring)
    # outlet pipe to nozzle at the right, valve on it
    g.rrect(x1 - 40, y1 - 70, 110, 44, 10); g.fill('#5A6E84')
    vx, vy = x1 + 30, y1 - 48
    with g.at(vx, vy, 1, rot=valve * math.pi / 2):
        g.rrect(-8, -30, 16, 60, 6); g.fill(GREEN if valve > .5 else RED)
    g.circle(vx, vy, 30); g.stroke('#B9C4CF', 6)
    g.rrect(x1 + 60, y1 - 64, 40, 32, 8); g.fill('#2A3646')
    if flow > 0:
        jet(g, x1 + 100, y1 - 48, t, length=230, ang=-.35, s=.8, a=flow, grow=flow, drop=.003)
    if gauge is not None:
        gx, gy = x1 - 60, y0 - 10
        g.circle(gx, gy, 46); g.fill(PAPER, keep=True); g.stroke('#8E9AA6', 5)
        an = math.pi * (1.15 + .7 * clamp(gauge)) + .04 * math.sin(t * 8) * gauge
        g.ctx.move_to(gx, gy); g.ctx.line_to(gx + math.cos(an) * 36, gy + math.sin(an) * 36); g.stroke(RED, 5)
        g.circle(gx, gy, 6); g.fill(DARK)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: blaster firing across the frame over a heat pump blueprint, Gizmo splashed
    heat_pump(g, 640, 700, 1.0, I.t, ghost=True)
    rocket_badge(g, 140, 620, 1.0)
    tip = blaster(g, 300, 930, .95, I.t, pump=.5 + .5 * math.sin(I.t * 3), trig=1.0)
    jet(g, tip[0], tip[1], I.t, length=340, ang=-.5, s=1.1, drop=.0018)
    for k in range(6):
        an = k * 1.1 + I.t
        g.sparkle(700 + 160 * math.cos(an), 820 + 90 * math.sin(an * 1.3), 12, '#FFFFFF', .6)
    gizmo(g, 830, 1100, 140, I.t, 'wow', look=(-1, -.4))


def s1(g, u, I):          # 1982, building a heat pump at home
    window_night(g, 680, 590, 200, 170)
    g.rrect(60, 1010, 860, 30, 8); g.fill('#6B4A2E')
    g.rrect(90, 1040, 30, 120, 6); g.fill('#4A321F')
    g.rrect(860, 1040, 30, 120, 6); g.fill('#4A321F')
    heat_pump(g, 560, 890, .9, I.t, run=ease(prog(u, .5, 2.0)))
    silhouette(g, 200, 1160, 380, arm=.6)
    with sat(g, 270, 620, out_back(prog(u, 0, .45))):
        g.pill(0, 0, 290, 60, CY, 'NASA ENGINEER', DARK, 28)
        rocket_badge(g, -190, 0, .5)
    with sat(g, 520, 680, out_back(I.at('1982', .45))):
        g.pill(0, 0, 170, 62, OR, '1982', DARK, 34)
    with sat(g, 600, 1110, out_back(I.at('heat', .45))):
        g.pill(0, 0, 250, 56, GOLD, 'HEAT PUMP', DARK, 28)


def s2(g, u, I):          # water instead of Freon
    pf = out_back(prog(u, 0, .5))
    pw = out_back(I.at('water', .5))
    px = ease(I.at('freon', .4))
    with sat(g, 270, 840, pf * 1.1):
        g.card(-150, -200, 300, 400, '#1A2C40', 34, border='#3A5878')
        freon_can(g, 0, -10, .9)
        g.text(0, 170, 'FREON', 34, '#9DC1E6')
    if px > 0:
        g.cross(270, 830, 2.2 * px, RED)
    with sat(g, 710, 840, pw * 1.1):
        g.card(-150, -200, 300, 400, '#1A2C40', 34, border=WATER)
        g.glow(0, -10, 130, WATER, .3)
        g.droplet(0, 0, 70, WATER)
        g.text(0, 170, 'WATER', 34, WATER)
    if pw > .6:
        g.check(800, 700, 1.4, GREEN)
    with sat(g, 490, 1120, out_back(prog(u, .4, .9))):
        g.pill(0, 0, 300, 54, OR, 'MOVES HEAT', DARK, 28)


def s3(g, u, I):          # the story goes: a nozzle on the bathroom sink
    fx, fy = bathroom(g, I.t)
    pn = ease(I.at('nozzle', .6))
    tip = nozzle_rig(g, fx, fy, I.t, glow=pn) if pn > 0 else None
    if tip is None:
        g.droplet(fx, fy + 30 + (I.t * 200 % 60), 10, WATER)
    with sat(g, 680, 650, out_back(prog(u, 0, .45))):
        g.pill(0, 0, 320, 56, PAPER, 'THE STORY GOES', DARK, 28)
    with sat(g, 640, 980, out_back(pn)):
        g.pill(0, 0, 200, 56, GOLD, 'NOZZLE', DARK, 30)
        g.arrow(-40, -40, -90, -80, GOLD, 6, 22)


def s4(g, u, I):          # a powerful jet shot across the room
    fx, fy = bathroom(g, I.t)
    tip = nozzle_rig(g, fx, fy, I.t)
    ps = ease(I.at('shot', .5))
    end = jet(g, tip[0], tip[1], I.t, length=330, ang=-.55, s=1.1, grow=ps, drop=.0016)
    if ps > .9:
        for k in range(7):
            an = -math.pi / 2 + (k - 3) * .35
            r = 40 + 30 * ((I.t * 2 + k * .3) % 1)
            g.droplet(end[0] + math.cos(an) * r - 20, end[1] + math.sin(an) * r, 8, WATER, .8)
    with sat(g, 600, 1110, out_back(I.at('across', .45))):
        g.pill(0, 0, 340, 58, WATER, 'ACROSS THE ROOM', DARK, 28)
    gizmo(g, 840, 1080, 110, I.t, 'wow' if ps > .5 else 'idle', look=(-1, -.3))


def s5(g, u, I):          # he thought: this would make an amazing squirt gun
    silhouette(g, 230, 1160, 460)
    pb = out_back(prog(u, .1, .7))
    with sat(g, 610, 800, pb):
        g.ctx.new_path()
        for dx, dy, r in ((-150, 0, 110), (-40, -60, 130), (100, -20, 120), (150, 70, 100), (0, 80, 120), (-130, 80, 90)):
            g.circle(dx, dy, r)
        g.fill('#E8EEF3', .95)
        tip = blaster(g, -10, 50, .4, I.t, trig=1.0, pump=.5 + .5 * math.sin(I.t * 3))
        jet(g, tip[0], tip[1], I.t, length=90, ang=-.4, s=.55, drop=.003)
    for k, (bx, by, r) in enumerate(((330, 690, 16), (380, 640, 24))):
        g.circle(bx, by, r * pb); g.fill('#E8EEF3', .95)
    pa = I.at('amazing', .4)
    if pa > 0:
        for k in range(6):
            an = k * math.tau / 6 + I.t
            g.sparkle(610 + 260 * math.cos(an), 800 + 180 * math.sin(an), 14, GOLD, .8 * pa)
    with sat(g, 640, 1110, out_back(I.at('squirt', .45))):
        g.pill(0, 0, 280, 60, OR, 'SQUIRT GUN!', DARK, 30)


def pipe_piece(g, x, y, w, rot, a=1.0):
    with sat(g, x, y, 1, rot=rot, alpha=a):
        g.rrect(-w / 2, -22, w, 44, 14)
        g.paint(g.lgrad(0, -22, 0, 22, [(0, '#FFFFFF'), (.5, '#DDE6EE'), (1, '#AEB9C4')]))
        g.ellipse(w / 2, 0, 8, 22); g.fill('#8E9AA6')


def soda_bottle(g, x, y, s, rot=0, a=1.0):
    with sat(g, x, y, s, rot=rot, alpha=a):
        g.ctx.move_to(-16, -150); g.ctx.line_to(16, -150); g.ctx.curve_to(18, -100, 50, -90, 50, -40)
        g.ctx.line_to(50, 120); g.ctx.curve_to(50, 150, -50, 150, -50, 120); g.ctx.line_to(-50, -40)
        g.ctx.curve_to(-50, -90, -18, -100, -16, -150); g.ctx.close_path()
        g.fill('#9FE6C8', .35, keep=True); g.stroke('#CFF7E6', 4, .9)
        g.rrect(-20, -175, 40, 28, 8); g.fill(RED)
        g.rrect(-50, 0, 100, 50, 6); g.fill(GREEN, .7)
        g.rrect(-34, -70, 14, 160, 7); g.fill('#FFFFFF', .3)


def s6(g, u, I):          # built from pipe, Plexiglas and a soda bottle
    g.rrect(60, 1060, 860, 26, 8); g.fill('#6B4A2E')
    pa = ease(prog(u, .1, 2.2))
    pp = out_back(I.at('pipe', .5))
    pg = out_back(I.at('plexiglas', .5))
    pb = out_back(I.at('bottle', .5))
    # pipes slide into a T-shape frame
    pipe_piece(g, lerp(160, 470, pa), lerp(700, 930, pa), 360, lerp(.6, 0, pa), a=clamp(pp * 2))
    pipe_piece(g, lerp(250, 360, pa), lerp(1000, 1000, pa), 140, lerp(-.8, math.pi / 2, pa), a=clamp(pp * 2))
    # plexiglas sheet
    with sat(g, lerp(820, 690, pa), lerp(660, 930, pa), clamp(pg) * 1, rot=lerp(.4, 0, pa)):
        g.rrect(-70, -60, 140, 120, 10); g.fill('#BFE9FF', .25, keep=True); g.stroke('#E8F7FF', 4, .9)
        g.ctx.move_to(-40, -40); g.ctx.line_to(20, 30); g.stroke('#FFFFFF', 4, .5)
    soda_bottle(g, lerp(820, 450, pa), lerp(860, 858, pa), .9 * clamp(pb), rot=lerp(.5, math.pi / 2, pa))
    with sat(g, 230, 640, out_back(I.at('pipe', .45))):
        g.pill(0, 0, 160, 54, PIPE, 'PIPE', DARK, 28)
    with sat(g, 500, 600, out_back(I.at('plexiglas', .45))):
        g.pill(0, 0, 250, 54, CY, 'PLEXIGLAS', DARK, 26)
    with sat(g, 780, 640, out_back(I.at('bottle', .45))):
        g.pill(0, 0, 250, 54, GREEN, 'SODA BOTTLE', DARK, 26)
    if pa > .95:
        with sat(g, 490, 1130, out_back(prog(u, 2.2, 2.6))):
            g.pill(0, 0, 280, 54, OR, 'PROTOTYPE', DARK, 28)


def s7(g, u, I):          # pumping squeezes air into a chamber
    pump = .5 + .5 * math.sin(I.t * 5)
    pa = ease(prog(u, .2, 2.2))
    cutaway(g, I, pump=pump, air=lerp(.15, .6, pa), gauge=lerp(.1, .5, pa))
    with sat(g, 180, 640, out_back(I.at('pumping', .45))):
        g.pill(0, 0, 180, 54, GOLD, 'PUMP', DARK, 28)
    with sat(g, 630, 1120, out_back(I.at('air', .45))):
        g.pill(0, 0, 220, 56, '#E8EEF3', 'AIR IN', DARK, 28)
    with sat(g, 630, 790, out_back(I.at('chamber', .45)) * .9):
        g.rrect(-235, -155, 470, 230, 44); g.stroke(CY, 5, .8)


def s8(g, u, I):          # squeezed air pushes on the water like a spring
    sp = ease(I.at('spring', .5))
    cutaway(g, I, pump=0, air=.9, spring=sp, gauge=.85)
    with sat(g, 250, 640, out_back(I.at('squeezed', .45))):
        g.pill(0, 0, 270, 56, OR, 'PRESSURE', DARK, 28)
    with sat(g, 630, 1120, out_back(I.at('pushes', .45))):
        g.pill(0, 0, 280, 56, WATER, 'PUSHES WATER', DARK, 26)


def s9(g, u, I):          # pull the trigger, a valve opens, water blasts out
    pv = ease(I.at('valve', .4))
    pb = ease(I.at('blasts', .4))
    if pb < .02:
        cutaway(g, I, air=.9, valve=pv, flow=pv * .7, water=1 - .2 * pv, gauge=.85 - .2 * pv)
        with sat(g, 230, 640, out_back(I.at('trigger', .45))):
            g.pill(0, 0, 220, 56, GOLD, 'TRIGGER', DARK, 28)
        with sat(g, 890, 1120, out_back(pv)):
            g.pill(0, 0, 170, 54, GREEN, 'OPEN', DARK, 26)
    else:
        tip = blaster(g, 320, 900, 1.0, I.t, trig=1.0, water=lerp(.7, .4, pb))
        jet(g, tip[0], tip[1], I.t, length=280, ang=-.45, s=1.0, grow=pb, drop=.0018)
        with sat(g, 360, 1130, out_back(pb)):
            g.pill(0, 0, 220, 64, WATER, 'SPLOOSH!', DARK, 32, glow=WATER)


def s10(g, u, I):         # toy companies said no for years
    paper_stack(g, 490, 880, 1.0, 5, ease(prog(u, 0, 1.8)), I.t)
    with sat(g, 490, 620, out_back(I.at('years', .45))):
        g.pill(0, 0, 230, 62, OR, 'YEARS', DARK, 32)
    gizmo(g, 840, 1100, 110, I.t, 'think', look=(-1, -.5))


def store_shelf(g):
    g.rrect(40, 580, 900, 580, 30)
    g.paint(g.lgrad(0, 580, 0, 1160, [(0, '#1A2C40'), (1, '#10202F')]))
    for yy in (920, 1150):
        g.rrect(60, yy - 14, 860, 22, 6); g.fill('#8E9AA6')


def s11(g, u, I):         # 1990, in stores as the Power Drencher
    store_shelf(g)
    for k in range(3):
        q = out_back(clamp(prog(u, .2 + k * .25, .7 + k * .25)))
        with sat(g, 200 + k * 290, 750, q):
            toy_box(g, 0, 0, .9, 'POWER DRENCHER', '#2C8C5A', t=I.t)
    with sat(g, 490, 1050, out_back(I.at('1990', .45))):
        g.pill(0, 0, 200, 66, OR, '1990', DARK, 36)


def s12(g, u, I):         # renamed Super Soaker, a worldwide bestseller
    pr = ease(prog(u, .1, .9))
    store_shelf(g)
    for k in range(3):
        with sat(g, 200 + k * 290, 750, 1, sx=abs(math.cos(pr * math.pi)) + .002, sy=1):
            if pr < .5:
                toy_box(g, 0, 0, .9, 'POWER DRENCHER', '#2C8C5A', t=I.t)
            else:
                toy_box(g, 0, 0, .9, 'SUPER SOAKER', OR, t=I.t)
    pb = ease(I.at('bestseller', .9))
    for k in range(5):
        h = 20 + 110 * (k + 1) / 5 * pb
        g.rrect(270 + k * 90, 1090 - h, 60, h, 10); g.fill(mix(CY, GREEN, k / 4), .9)
    if pb > .5:
        g.arrow(250, 1070, 730, 960, GOLD, 9, 30, a=pb)
        for k in range(5):
            an = k * math.tau / 5 + I.t
            g.sparkle(490 + 380 * math.cos(an), 760 + 200 * math.sin(an), 14, GOLD, .8 * pb)
    with sat(g, 490, 1135, out_back(I.at('worldwide', .45))):
        g.pill(0, 0, 330, 58, GOLD, 'WORLD BESTSELLER', DARK, 26)


def s13(g, u, I):         # 2015: Toy Hall of Fame
    g.ctx.move_to(350, 560); g.ctx.line_to(630, 560); g.ctx.line_to(800, 1100); g.ctx.line_to(180, 1100); g.ctx.close_path()
    g.paint(g.lgrad(0, 560, 0, 1100, [(0, (1, .85, .45, .22)), (1, (1, .85, .45, 0))]))
    g.rrect(260, 980, 460, 70, 14); g.fill('#3A4D62')
    g.rrect(300, 1050, 380, 90, 14)
    g.paint(g.lgrad(0, 1050, 0, 1140, [(0, '#4A5E74'), (1, '#2A3B52')]))
    pin = ease(prog(u, 0, .8))
    blaster(g, 450, lerp(700, 860, pin), .75, I.t, water=.7)
    pf = out_back(I.at('hall', .5))
    with sat(g, 490, 640, pf):
        g.star(0, 0, 60, GOLD, rot=I.t * .5)
        g.glow(0, 0, 110, GOLD, .4)
    with sat(g, 490, 1095, out_back(I.at('toy', .45))):
        g.pill(0, 0, 360, 56, GOLD, 'TOY HALL OF FAME', DARK, 26)
    with sat(g, 780, 700, out_back(I.at('2015', .45))):
        g.pill(0, 0, 190, 64, OR, '2015', DARK, 34)


def s14(g, u, I):         # Super Soaker or water balloons: which wins?
    pl = out_back(prog(u, 0, .5))
    pr = out_back(I.at('balloons', .5))
    with sat(g, 270, 800, pl):
        g.card(-170, -190, 340, 380, '#1A2C40', 34, border=OR)
        tip = blaster(g, -40, 0, .42, I.t, pump=.5 + .5 * math.sin(I.t * 4), trig=1)
        jet(g, tip[0], tip[1], I.t, length=90, ang=-.5, s=.5, drop=.004)
    with sat(g, 710, 800, pr):
        g.card(-170, -190, 340, 380, '#1A2C40', 34, border=CY)
        for k, (bx, by, col) in enumerate(((-60, -30, RED), (60, -50, CY), (0, 70, GOLD))):
            water_balloon(g, bx, by, 52, col, I.t, k)
    with sat(g, 490, 800, out_back(prog(u, .4, .8))):
        g.circle(0, 0, 54); g.fill(DARK, keep=True); g.stroke('#FFFFFF', 5)
        g.text(0, 14, 'VS', 40, '#FFFFFF')
    g.qmark(490, 1110, 110, OR, a=.7 + .3 * math.sin(I.t * 4))
    gizmo(g, 800, 1100, 120, I.t, 'think', look=(-.6, -.6))


SHOTS = {0: s0, 1: s1, 2: s2, 3: s3, 4: s4, 5: s5, 6: s6, 7: s7, 8: s8, 9: s9, 10: s10, 11: s11, 12: s12, 13: s13, 14: s14}
