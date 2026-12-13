"""Mindblown Minute #14: Your body glows. Visual zone y 560-1180 (panel x 90-890), centre x 490."""
import math
import random

import cairo

import mascots
from core.gfx import ease, out_back, prog, lerp, clamp, shade, mix, rgb

CX = 490
Y = '#FFD700'
BLUE = '#5CE1FF'
GREEN = '#5CFF9D'
RED = '#FF4D6D'
NAVY = '#0A1A40'
DARK0, DARK1 = '#03071A', '#0B1640'
BODY, BODY_L = '#16224E', '#24356E'
GOLD_GLOW = '#FFE27A'


def sat(g, x=0, y=0, s=1.0, **kw):
    """g.at with the scale kept off zero (a zero scale makes cairo's matrix singular)."""
    return g.at(x, y, s if abs(s) > .002 else .002, **kw)


def label(g, x, y, text, p, w=320, col=Y, tcol=NAVY, size=36):
    if p <= 0:
        return
    with sat(g, x, y, out_back(p)):
        g.pill(0, 0, w, 72, col, text, tcol, size)


def card(g, col='#0F2560'):
    g.card(90, 580, 800, 580, col, 36, border='#4A6AD0')


def dark_card(g, x=90, y=580, w=800, h=580, r=36):
    g.card(x, y, w, h, '#060C2A', r, border='#2E4590')


def clip_in(g, x=92, y=582, w=796, h=576, r=34):
    g.ctx.save(); g.rrect(x, y, w, h, r); g.ctx.clip()


def stamp(g, x, y, text, p, col=RED, w=300, rot=-.18, size=60):
    if p <= 0:
        return
    sc = lerp(1.8, 1.0, ease(p))
    with sat(g, x, y, sc, rot=rot, alpha=clamp(p * 2)):
        g.rrect(-w / 2, -50, w, 100, 18); g.fill('#FFFFFF', .94)
        g.rrect(-w / 2, -50, w, 100, 18); g.stroke(col, 10)
        g.text(0, size * .36, text, size, col)


# ------------------------------------------------------------------ props
def bust_path(g):
    """Head-and-shoulders outline in local units: head r 100 at (0, 0), shoulders to y 300."""
    cx = g.ctx
    cx.new_path()
    cx.arc(0, 0, 100, 0, math.tau)
    cx.new_sub_path()
    cx.move_to(-46, 80); cx.line_to(46, 80); cx.line_to(52, 160); cx.line_to(-52, 160); cx.close_path()
    cx.new_sub_path()
    cx.move_to(-230, 300); cx.curve_to(-230, 190, -160, 150, -60, 145)
    cx.line_to(60, 145); cx.curve_to(160, 150, 230, 190, 230, 300); cx.close_path()


GLOW_SPOTS = (  # (x, y, r, weight): cheeks brightest, then upper neck, then forehead
    (-46, 22, 52, 1.0), (46, 22, 52, 1.0), (0, 40, 40, .8),
    (0, 118, 46, .75), (0, -52, 50, .6), (0, 210, 120, .3),
)


def bust(g, x, y, s=1.0, lvl=1.0, t=0.0, mode='glow', seed=3, spots=GLOW_SPOTS, a=1.0):
    """A faceless person (head and shoulders). mode 'glow' = photon glow map, 'heat' = infrared colours."""
    if s <= 0:
        return
    with sat(g, x, y, s, alpha=a):
        if mode == 'glow' and lvl > 0:
            g.glow(0, 60, 300, BLUE, .18 * lvl)
        bust_path(g)
        if mode == 'heat':
            g.fill('#2D3CB8')
            g.ctx.save(); bust_path(g); g.ctx.clip()
            for (hx, hy, hr, col, al) in ((0, 210, 210, '#7A3CFF', .9), (0, 170, 150, '#FF3A2A', .95),
                                          (0, 130, 70, '#FFB02A', .95), (0, 10, 120, '#FF6A2A', .8),
                                          (0, 20, 55, '#FFD84A', .7)):
                g.circle(hx, hy, hr); g.paint(g.rgrad(hx, hy, hr, [(0, rgb(col, al)), (1, rgb(col, 0))]))
            g.ctx.restore()
            return
        g.paint(g.lgrad(-230, 0, 230, 0, [(0, BODY_L), (1, BODY)]))
        if lvl <= 0:
            return
        g.ctx.save(); bust_path(g); g.ctx.clip()
        for (hx, hy, hr, w) in spots:
            al = .85 * w * lvl * (.85 + .15 * math.sin(t * 2.2 + hx))
            g.circle(hx, hy, hr * 1.4)
            g.paint(g.rgrad(hx, hy, hr * 1.4, [(0, rgb(GOLD_GLOW, al)), (.5, rgb('#FFB347', al * .5)), (1, rgb('#FF9A3C', 0))]))
        R = random.Random(seed)
        for k in range(110):
            px, py = R.uniform(-110, 110), R.uniform(-105, 300)
            near = max(w * clamp(1 - math.hypot(px - hx, py - hy) / (hr * 1.6)) for (hx, hy, hr, w) in spots)
            tw = .5 + .5 * math.sin(t * R.uniform(2, 5) + k)
            if near * lvl * tw > .08:
                g.circle(px, py, 2.6); g.fill('#FFF6C8', near * lvl * tw)
        g.ctx.restore()


def silhouette(g, x, y, h, col='#2A3C7A', a=1.0, glow=0.0, t=0.0):
    """A faceless rounded person silhouette; (x, y) = feet centre. glow adds a faint face/neck glow."""
    s = h / 600
    with sat(g, x, y, s, alpha=a):
        if glow > 0:
            g.glow(0, -380, 330, BLUE, .16 * glow)
        g.shadow(0, 0, 110, 18, .25)
        for side in (-1, 1):
            g.rrect(side * 38 - 26, -270, 52, 272, 26); g.fill(shade(col, -.2))
        g.rrect(-95, -470, 190, 240, 70); g.paint(g.lgrad(-95, 0, 95, 0, [(0, col), (1, shade(col, -.15))]))
        for side in (-1, 1):
            with sat(g, side * 92, -440, 1, rot=side * .18):
                g.rrect(-22, 0, 44, 210, 22); g.fill(shade(col, -.08))
        g.rrect(-22, -500, 44, 50, 10); g.fill(shade(col, -.1))
        g.circle(0, -560, 72); g.fill(col)
        if glow > 0:
            for (gx, gy, gr, w) in ((-28, -548, 34, 1), (28, -548, 34, 1), (0, -490, 30, .7)):
                pul = .85 + .15 * math.sin(t * 2 + gx)
                g.circle(gx, gy, gr * 1.5)
                g.paint(g.rgrad(gx, gy, gr * 1.5, [(0, rgb(GOLD_GLOW, .8 * w * glow * pul)), (1, rgb(GOLD_GLOW, 0))]))


def camera(g, x, y, s=1.0, t=0.0, rec=True):
    """A boxy science camera with its lens facing right; (x, y) = body centre."""
    with sat(g, x, y, s):
        g.shadow(0, 150, 150, 18, .35)
        # tripod
        for dx in (-70, 0, 70):
            g.ctx.move_to(0, 70); g.ctx.line_to(dx * 1.5, 160); g.stroke('#3A4A7A', 12)
        g.rrect(-150, -90, 260, 180, 28); g.paint(g.vgrad(-90, 90, [(0, '#3B4F8F'), (1, '#1E2C5C')]))
        g.rrect(-150, -90, 260, 180, 28); g.stroke('#6E86D0', 4, .6)
        # cooling fins on top
        for k in range(5):
            g.rrect(-130 + k * 40, -118, 22, 30, 6); g.fill('#8AB4FF')
        # lens barrel
        g.rrect(100, -62, 80, 124, 18); g.paint(g.vgrad(-62, 62, [(0, '#2A3666'), (1, '#121A3A')]))
        g.ellipse(184, 0, 22, 62); g.fill('#0A0F26')
        g.ellipse(184, 0, 16, 48); g.paint(g.rgrad(176, -14, 50, [(0, '#7FD8FF'), (1, '#10245A')]))
        g.ellipse(178, -16, 4, 10); g.fill('#FFFFFF', .7)
        if rec:
            g.circle(-112, -56, 10); g.fill(RED, .5 + .5 * (math.sin(t * 6) > 0))


def snowflake(g, x, y, r, col='#BFEFFF'):
    for k in range(6):
        a = k * math.pi / 3
        ex, ey = x + math.cos(a) * r, y + math.sin(a) * r
        g.ctx.move_to(x, y); g.ctx.line_to(ex, ey); g.stroke(col, 5)
        for sgn in (-1, 1):
            mx, my = x + math.cos(a) * r * .6, y + math.sin(a) * r * .6
            g.ctx.move_to(mx, my); g.ctx.line_to(mx + math.cos(a + sgn * .8) * r * .3, my + math.sin(a + sgn * .8) * r * .3)
            g.stroke(col, 4)


def photon(g, x, y, r=9, a=1.0, col=GOLD_GLOW):
    g.glow(x, y, r * 4, col, .5 * a)
    g.circle(x, y, r); g.fill('#FFFBE6', a)


def eye(g, x, y, s=1.0, slash=0.0, closed=False):
    with sat(g, x, y, s):
        g.ctx.move_to(-90, 0); g.ctx.curve_to(-40, -60, 40, -60, 90, 0); g.ctx.curve_to(40, 60, -40, 60, -90, 0)
        g.fill('#FFFFFF')
        if not closed:
            g.circle(0, 0, 34); g.fill('#2A7BD8')
            g.circle(0, 0, 16); g.fill('#06163F')
            g.circle(-10, -10, 7); g.fill('#FFFFFF', .9)
        g.ctx.move_to(-90, 0); g.ctx.curve_to(-40, -60, 40, -60, 90, 0); g.ctx.curve_to(40, 60, -40, 60, -90, 0)
        g.stroke('#06163F', 6)
        if slash > 0:
            e = ease(slash)
            g.ctx.move_to(-80, -70); g.ctx.line_to(lerp(-80, 80, e), lerp(-70, 70, e)); g.stroke(RED, 16)


def mito(g, x, y, s=1.0, t=0.0, pulse=0.0):
    """A cartoon mitochondrion (the cell's power plant)."""
    with sat(g, x, y, s):
        g.glow(0, 0, 260, '#FF9A3C', .25 * pulse)
        g.ellipse(0, 0, 200, 110); g.paint(g.rgrad(-60, -40, 240, [(0, '#FF9FB0'), (1, '#E0456A')]))
        g.ellipse(0, 0, 200, 110); g.stroke('#FFFFFF', 6, .6)
        g.ellipse(0, 0, 168, 82); g.fill('#FFC2CE')
        g.ctx.move_to(-150, 0)
        for k in range(150 * 2 // 6 + 1):
            xx = -150 + k * 6
            g.ctx.line_to(xx, 52 * math.sin(xx / 20) * math.sqrt(max(0, 1 - (xx / 168) ** 2)))
        g.stroke('#E0456A', 7)


def radical(g, x, y, r=30, t=0.0, k=0, a=1.0):
    """A reactive molecule: a glowing ball with one lonely electron circling it."""
    g.glow(x, y, r * 2.4, '#FF7AD9', .35 * a)
    g.circle(x, y, r); g.paint(g.rgrad(x - r * .3, y - r * .3, r * 1.4, [(0, rgb('#FFE1F4', a)), (1, rgb('#D63AA8', a))]))
    ang = t * 5 + k
    g.ellipse(x, y, r * 1.7, r * 1.7); g.stroke('#FFFFFF', 2, .35 * a)
    ex, ey = x + math.cos(ang) * r * 1.7, y + math.sin(ang) * r * 1.7
    g.circle(ex, ey, 8); g.fill(BLUE, a)


def apple(g, x, y, s=1.0):
    with sat(g, x, y, s):
        g.circle(-22, 0, 46); g.fill('#FF4D5E')
        g.circle(22, 0, 46); g.fill('#E83A4C')
        g.ellipse(-24, -18, 14, 20); g.fill('#FFFFFF', .35)
        g.rrect(-4, -70, 8, 30, 4); g.fill('#6B3A1E')
        g.ellipse(22, -60, 22, 10); g.fill('#4CBF5A')


def mouse(g, x, y, s=1.0, glow=1.0, t=0.0, asleep=False):
    """A round cartoon mouse facing right; (x, y) = body centre."""
    with sat(g, x, y, s):
        if glow > 0:
            g.glow(0, 0, 210, GOLD_GLOW, .45 * glow)
        tail = g.ctx
        tail.move_to(-120, 30); tail.curve_to(-200, 40, -190, -40, -240, -20 + 8 * math.sin(t * 2))
        g.stroke('#E9A6B8', 8)
        g.ellipse(0, 0, 130, 85); g.paint(g.rgrad(-30, -30, 160, [(0, '#D9DEEE'), (1, '#9AA3C2')]))
        g.circle(40, -78, 38); g.fill('#9AA3C2')
        g.circle(40, -78, 24); g.fill('#F2B6C6')
        g.circle(110, -10, 62); g.paint(g.rgrad(95, -25, 80, [(0, '#E2E6F4'), (1, '#A9B1CF')]))
        g.circle(170, 0, 11); g.fill('#F28AA6')
        if asleep:
            g.ctx.move_to(118, -22); g.ctx.curve_to(124, -14, 136, -14, 142, -22); g.stroke('#06163F', 5)
        else:
            g.circle(130, -20, 9); g.fill('#06163F')
            g.circle(127, -23, 3); g.fill('#FFFFFF')
        for dy in (-6, 8):
            g.ctx.move_to(175, dy); g.ctx.line_to(220, dy + dy * .8); g.stroke('#FFFFFF', 3, .7)
        if glow > 0:
            R = random.Random(8)
            for k in range(40):
                px, py = R.uniform(-120, 160), R.uniform(-80, 70)
                tw = .5 + .5 * math.sin(t * R.uniform(2, 5) + k)
                g.circle(px, py, 2.4); g.fill('#FFF2B0', glow * tw * .8)


def thermometer(g, x, y, s=1.0, lvl=.7, col=RED):
    with sat(g, x, y, s):
        g.rrect(-18, -120, 36, 150, 18); g.fill('#FFFFFF')
        g.circle(0, 50, 34); g.fill('#FFFFFF')
        g.circle(0, 50, 24); g.fill(col)
        h = 120 * lvl
        g.rrect(-9, 30 - h, 18, h + 10, 9); g.fill(col)


def magnifier(g, x, y, r, a=1.0):
    g.circle(x, y, r); g.fill('#BFEFFF', .15 * a)
    g.circle(x, y, r); g.stroke('#E0E6F5', 14, a)
    ang = .8
    g.ctx.move_to(x + math.cos(ang) * r, y + math.sin(ang) * r)
    g.ctx.line_to(x + math.cos(ang) * (r + 100), y + math.sin(ang) * (r + 100))
    g.stroke('#B07040', 26, a)


def clock(g, x, y, r, hour, col='#FFFFFF'):
    g.circle(x, y, r); g.fill(col)
    g.circle(x, y, r); g.stroke('#06163F', 6)
    for k in range(12):
        a = k * math.pi / 6
        g.ctx.move_to(x + math.cos(a) * r * .78, y + math.sin(a) * r * .78)
        g.ctx.line_to(x + math.cos(a) * r * .9, y + math.sin(a) * r * .9); g.stroke('#06163F', 4)
    ha = (hour % 12) / 12 * math.tau - math.pi / 2
    ma = (hour % 1) * math.tau - math.pi / 2
    g.ctx.move_to(x, y); g.ctx.line_to(x + math.cos(ha) * r * .5, y + math.sin(ha) * r * .5); g.stroke('#06163F', 8)
    g.ctx.move_to(x, y); g.ctx.line_to(x + math.cos(ma) * r * .75, y + math.sin(ma) * r * .75); g.stroke(RED, 5)
    g.circle(x, y, 7); g.fill('#06163F')


# daily chart: hours 10..22, the glow (relative to 10 AM) rises to about 2x at 4 PM, then eases off
CH_X0, CH_X1, CH_Y0, CH_Y1 = 190, 830, 1060, 720


def chart_xy(h, v):
    return lerp(CH_X0, CH_X1, (h - 10) / 12), lerp(CH_Y0, CH_Y1, (v - .7) / 1.4)


def glow_level(h):
    if h <= 16:
        return 1 + (h - 10) / 6 * (1 - .25 * math.sin((h - 10) / 6 * math.pi))  # 1 at 10 AM, 2 at 4 PM
    return 2 - .07 * (h - 16)


def chart(g, upto, t, dim_pt=0.0, peak_pt=0.0):
    card(g)
    g.ctx.move_to(CH_X0, CH_Y0 + 10); g.ctx.line_to(CH_X1 + 10, CH_Y0 + 10); g.stroke('#FFFFFF', 4, .5)
    for h, txt in ((10, '10AM'), (13, '1PM'), (16, '4PM'), (19, '7PM'), (22, '10PM')):
        x, _ = chart_xy(h, 1)
        g.text(x, CH_Y0 + 56, txt, 28, Y if h == 16 and peak_pt > 0 else '#FFFFFF', a=.9)
    g.text(150, 690, 'GLOW', 28, BLUE, align='l')
    # solid curve up to 4 PM, faint dashed tail afterwards
    if upto > 10:
        hs = [10 + k * .1 for k in range(int((min(upto, 16) - 10) * 10) + 1)]
        g.ctx.move_to(*chart_xy(10, glow_level(10)))
        for h in hs:
            g.ctx.line_to(*chart_xy(h, glow_level(h)))
        g.stroke(Y, 10)
        if upto > 16:
            g.ctx.move_to(*chart_xy(16, glow_level(16)))
            for k in range(int((min(upto, 22) - 16) * 10) + 1):
                h = 16 + k * .1
                g.ctx.line_to(*chart_xy(h, glow_level(h)))
            g.stroke(Y, 6, .45, dash=[14, 12])
        hx, hy = chart_xy(min(upto, 16), glow_level(min(upto, 16)))
        photon(g, hx, hy, 11)
    x10, y10 = chart_xy(10, 1)
    if dim_pt > 0:
        with sat(g, x10, y10, out_back(dim_pt)):
            g.circle(0, 0, 18); g.fill('#9AB0E8')
    if peak_pt > 0:
        px, py = chart_xy(16, 2)
        with sat(g, px, py, out_back(peak_pt)):
            g.circle(0, 0, 22); g.fill(Y)
            g.circle(0, 0, 22); g.stroke('#FFFFFF', 5)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: a glowing person in the dark
    dark_card(g)
    clip_in(g)
    g.rrect(92, 582, 796, 576, 0); g.paint(g.vgrad(582, 1158, [(0, DARK0), (1, DARK1)]))
    bust(g, 560, 840, 1.12, 1.3, I.t)
    g.ctx.restore()
    with sat(g, 715, 650, 1, rot=.05):
        g.pill(0, 0, 270, 82, Y, 'YOU GLOW!', NAVY, 42, glow=Y)
    mascots.draw(g, 'spark', 205, 700, 110, I.t, 'wow')
    eye(g, 225, 950, .7, slash=1)
    g.pill(225, 1040, 220, 56, '#FFFFFF', 'TOO FAINT', NAVY, 28)


def s1(g, u, I):          # 2009: five men filmed in total darkness
    dk = I.at('darkness', .7)
    g.card(90, 580, 800, 580, mix('#2A4A9A', '#03071A', dk), 36, border='#4A6AD0')
    clip_in(g)
    # ceiling lamp switching off
    g.ctx.move_to(CX, 582); g.ctx.line_to(CX, 640); g.stroke('#8A9AC8', 4)
    g.circle(CX, 662, 24); g.fill(mix(Y, '#3A4A7A', dk))
    if dk < 1:
        g.glow(CX, 662, 260, Y, .35 * (1 - dk))
    for k in range(5):
        x = 170 + k * 160
        q = out_back(clamp(I.u * 3 - k * .15))
        silhouette(g, x, 1120, 300 * q + .001, mix('#5A6EB0', '#22305E', dk), glow=dk * .6, t=I.t)
    g.ctx.restore()
    label(g, 250, 660, '2009', clamp(I.u * 4), 170, Y, NAVY, 38)
    label(g, 735, 660, 'JAPAN', I.at('scientists', .5), 190, '#FFFFFF', NAVY, 34)
    if dk > 0:
        g.text(CX, 790, 'LIGHTS OFF', 40, '#FFFFFF', a=dk * .9)


def s2(g, u, I):          # a camera that catches single photons
    dark_card(g)
    clip_in(g)
    g.rrect(92, 582, 796, 576, 0); g.paint(g.vgrad(582, 1158, [(0, DARK0), (1, DARK1)]))
    silhouette(g, 800, 1150, 430, '#1A2650', glow=.8, t=I.t)
    g.ctx.restore()
    camera(g, 340, 850, 1.15, I.t)
    # photons drift one at a time from the person into the lens
    p0 = I.word('single') - .3
    n_in = 0
    for k in range(7):
        st = p0 + k * .38
        q = prog(I.t, st, st + .7)
        if q <= 0:
            continue
        if q >= 1:
            n_in += 1
            continue
        sx, sy = 760, 760 + (k * 37) % 90
        ex, ey = 555, 850
        photon(g, lerp(sx, ex, ease(q)), lerp(sy, ey, ease(q)), 9)
    # little screen on the camera body
    g.rrect(215, 800, 170, 90, 14); g.fill('#071030')
    g.text(300, 860, str(n_in), 52, Y)
    with sat(g, 230, 1090, out_back(clamp(I.u * 3 - .2))):
        snowflake(g, -95, 0, 26)
        g.pill(40, 0, 210, 60, '#BFEFFF', '-120°C', NAVY, 32)
    label(g, CX, 660, 'SINGLE PHOTONS', I.at('particles', .5), 380, Y, NAVY, 36)


def s3(g, u, I):          # the long exposure shows skin faintly glowing
    dark_card(g)
    g.rrect(170, 630, 640, 470, 24); g.fill('#000000')
    g.rrect(170, 630, 640, 470, 24); g.stroke('#6E86D0', 6, .8)
    g.ctx.save(); g.rrect(170, 630, 640, 470, 24); g.ctx.clip()
    lvl = ease(prog(I.t, I.start, I.word('glowing') + .4))
    bust(g, 490, 790, .95, lvl, I.t, seed=5)
    g.ctx.restore()
    g.pill(320, 670, 220, 50, '#FFFFFF', '20 MIN SHOT', NAVY, 24)
    g.circle(760, 668, 10); g.fill(RED, .5 + .5 * (math.sin(I.t * 6) > 0))
    label(g, CX, 1110, 'REAL GLOW', I.at('glow', .5), 260, Y, NAVY, 36)


def s4(g, u, I):          # 1,000x too faint for our eyes
    card(g)
    top, bot = 700, 1080
    # meter column
    g.rrect(560, top - 20, 120, bot - top + 40, 40); g.fill('#0A1844')
    g.rrect(560, top - 20, 120, bot - top + 40, 40); g.stroke('#4A6AD0', 5)
    g.ctx.move_to(520, top); g.ctx.line_to(720, top); g.stroke('#FFFFFF', 6, .9, dash=[16, 10])
    eye(g, 800, top, .55)
    g.text(800, top + 76, 'EYES', 28, '#FFFFFF')
    fill = ease(prog(I.t, I.start + .2, I.start + 1))
    g.rrect(572, bot - 8 * fill, 96, 8 * fill + .1, 4); g.fill(Y)
    g.glow(620, bot - 4, 60 * fill, Y, .6)
    g.text(800, bot + 6, 'BODY', 28, Y)
    g.text(800, bot + 40, 'GLOW', 28, Y)
    # arrow and badge
    ap = ease(prog(I.t, I.word('thousand') - .4, I.word('thousand') + .2))
    if ap > 0:
        g.arrow(470, bot - 20, 470, lerp(bot - 20, top + 10, ap), '#FFFFFF', 10, 34)
    bp = I.at('thousand', .5)
    if bp > 0:
        with sat(g, 300, 880, out_back(bp), rot=-.08):
            g.circle(0, 0, 118); g.fill(Y)
            g.circle(0, 0, 118); g.stroke('#FFFFFF', 7)
            g.text(0, 4, '1,000×', 56, NAVY)
            g.text(0, 52, 'TOO FAINT', 26, NAVY)


def s5(g, u, I):          # not body heat
    g.card(90, 580, 395, 580, '#0F2560', 30, border='#4A6AD0')
    dark_card(g, 495, 580, 395, 580, 30)
    g.text(287, 650, 'HEAT CAMERA', 32, '#FFFFFF')
    g.text(692, 650, 'GLOW CAMERA', 32, Y)
    g.ctx.save(); g.rrect(92, 582, 391, 576, 28); g.ctx.clip()
    bust(g, 287, 880, .78, 1, I.t, mode='heat')
    g.ctx.restore()
    g.ctx.save(); g.rrect(497, 582, 391, 576, 28); g.ctx.clip()
    bust(g, 692, 880, .78, 1, I.t, seed=9)
    g.ctx.restore()
    wp = I.at('warmest', .5)
    if wp > 0:
        for (x, txt, col) in ((287, 'HOT', RED), (692, 'DIM', '#9AB0E8')):
            g.circle(x, 880 + 140 * .78, 50 * out_back(wp)); g.stroke(col, 8)
            label(g, x, 1100, txt, wp, 140, col, NAVY if col != RED else '#FFFFFF', 32)
    stamp(g, CX, 780, 'NOT HEAT', I.at('heat', .5), RED, 330, -.12, 56)


def s6(g, u, I):          # likely source: food to energy makes free radicals
    card(g)
    ap = ease(prog(I.t, I.word('food') - .2, I.word('energy') + .2))
    apple(g, lerp(210, 330, ap), lerp(880, 900, ap), lerp(1, .2, ap) + .001)
    pulse = clamp(prog(I.t, I.word('energy'), I.word('energy') + .4))
    mito(g, 470, 900, .95, I.t, pulse)
    rp = prog(I.t, I.word('radicals') - .6, I.word('radicals') + .9)
    for k in range(4):
        q = clamp(rp * 1.6 - k * .2)
        if q > 0:
            ang = -.9 + k * .6
            d = lerp(60, 300, ease(q))
            radical(g, 560 + math.cos(ang) * d, 900 + math.sin(ang) * d * .9, 30, I.t, k)
    label(g, 290, 660, 'LIKELY', I.at('likely', .5), 190, '#FFFFFF', NAVY, 32)
    label(g, CX, 1110, 'FREE RADICALS', I.at('radicals', .5), 360, '#FF7AD9', NAVY, 36)


def s7(g, u, I):          # their reactions release a tiny bit of energy as light
    card(g, '#0A1A48')
    # a fat molecule chain
    hit = prog(I.t, I.word('reactions'), I.word('release') + .2)
    excite = clamp(prog(I.t, I.word('release'), I.word('energy')))
    pts = [(200 + k * 70, 950 + (28 if k % 2 else -28)) for k in range(9)]
    for k in range(len(pts) - 1):
        g.ctx.move_to(*pts[k]); g.ctx.line_to(*pts[k + 1]); g.stroke('#9AB8FF', 10)
    for k, (px, py) in enumerate(pts):
        c = mix('#5C7CD8', GOLD_GLOW, excite * clamp(1 - abs(k - 4) / 4))
        g.circle(px, py, 22); g.fill(c)
    if excite > 0:
        g.glow(480, 950, 200, GOLD_GLOW, .45 * excite)
    rx = lerp(200, 440, ease(hit)); ry = lerp(720, 880, ease(hit))
    radical(g, rx, ry, 30, I.t, 0, 1 - .6 * excite)
    lp = ease(prog(I.t, I.word('light') - .5, I.word('light') + .6))
    if lp > 0:
        x0 = 520
        x1 = lerp(x0, 820, lp)
        g.ctx.move_to(x0, 900)
        steps = int((x1 - x0) / 4)
        for k in range(steps + 1):
            x = x0 + k * 4
            g.ctx.line_to(x, 900 - (x - x0) * .45 + 22 * math.sin((x - x0) / 14 - I.t * 8))
        g.stroke(GOLD_GLOW, 7)
        g.sparkle(x1, 900 - (x1 - x0) * .45, 34, '#FFFFFF')
    label(g, CX, 1110, 'A TINY FLASH', I.at('light', .5), 320, Y, NAVY, 36)


def s8(g, u, I):          # faces glowed most, especially the cheeks
    dark_card(g)
    clip_in(g)
    g.rrect(92, 582, 796, 576, 0); g.paint(g.vgrad(582, 1158, [(0, DARK0), (1, DARK1)]))
    bust(g, 470, 820, 1.15, 1, I.t, seed=11)
    g.ctx.restore()
    cp = I.at('cheeks', .5)
    fp = I.at('faces', .5)
    if fp > 0:
        label(g, 760, 700, 'FACE #1', fp, 210, '#FFFFFF', NAVY, 32)
    if cp > 0:
        g.arrow(735, 900, 545, 850, Y, 10, 34, cp)
        label(g, 760, 960, 'CHEEKS', cp, 200, Y, NAVY, 34)
        for sx in (-46, 46):
            g.sparkle(470 + sx * 1.15, 820 + 22 * 1.15, 26 * out_back(cp), '#FFFFFF')


def s9(g, u, I):          # dimmest in the morning
    up = lerp(10, 12.2, ease(prog(I.t, I.word('dimmest') - .2, I.word('morning') + .6)))
    chart(g, up, I.t, dim_pt=I.at('dimmest', .5))
    g.sun(255, 790, 44 * out_back(clamp(I.u * 3)), I.t)
    x10, y10 = chart_xy(10, 1)
    label(g, x10 + 90, y10 + 70, 'DIMMEST', I.at('dimmest', .5), 190, '#9AB0E8', NAVY, 30)


def s10(g, u, I):         # brightest around four in the afternoon
    up = lerp(12.2, 22, ease(prog(I.t, I.start, I.word('afternoon') + .5)))
    pk = I.at('four', .5)
    chart(g, up, I.t, dim_pt=1, peak_pt=pk)
    px, py = chart_xy(16, 2)
    label(g, px, py - 70, 'PEAK ~4 PM', pk, 240, Y, NAVY, 32)
    with sat(g, 760, 960, out_back(clamp(I.u * 3))):
        clock(g, 0, 0, 60, 16)
    with sat(g, 530, 990, out_back(I.at('afternoon', .5)), rot=-.06):
        g.pill(0, 0, 220, 64, '#FFFFFF', '~2× MORNING', NAVY, 28)


def s11(g, u, I):         # only five men were tested
    card(g)
    for k in range(5):
        x = 190 + k * 150
        silhouette(g, x, 1100, 260 * out_back(clamp(I.u * 4 - k * .12)) + .001, '#5A6EB0')
    mx = lerp(260, 640, .5 + .5 * math.sin(I.t * 1.2))
    magnifier(g, mx, 900, 95, .9)
    label(g, 280, 660, 'ONLY 5 MEN', I.at('five', .5), 260, Y, NAVY, 34)
    lp = I.at('learn', .5)
    for k, (qx, qy) in enumerate(((640, 650), (730, 700), (820, 640))):
        q = clamp(lp * 2 - k * .3)
        if q > 0:
            with sat(g, qx, qy + 6 * math.sin(I.t * 2 + k), out_back(q)):
                g.qmark(0, 0, 66, Y)


def s12(g, u, I):         # 2025: living mice glowed, dimmed after death
    dark_card(g, 90, 580, 395, 580, 30)
    dark_card(g, 495, 580, 395, 580, 30)
    g.text(287, 650, 'ALIVE', 36, Y)
    g.text(692, 650, 'AFTER', 36, '#9AB0E8')
    mp = clamp(I.u * 2.5)
    if mp > 0:
        g.ctx.save(); g.rrect(92, 582, 391, 576, 28); g.ctx.clip()
        mouse(g, 270, 900, .95 * out_back(mp), 1, I.t)
        g.ctx.restore()
    dp = prog(I.t, I.word('dimmed') - .1, I.word('death') + .5)
    if dp > 0:
        g.ctx.save(); g.rrect(497, 582, 391, 576, 28); g.ctx.clip()
        mouse(g, 675, 900, .95, lerp(1, .12, ease(dp)), I.t, asleep=True)
        g.ctx.restore()
        thermometer(g, 830, 760, .55, .75)
        label(g, 692, 1100, 'KEPT WARM', clamp(dp * 3), 220, '#FFFFFF', NAVY, 28)
    label(g, 287, 1100, '2025 STUDY', clamp(I.u * 4), 230, Y, NAVY, 30)


def s13(g, u, I):         # question: where would you look first?
    dark_card(g)
    clip_in(g)
    g.rrect(92, 582, 796, 576, 0); g.paint(g.vgrad(582, 1158, [(0, DARK0), (1, DARK1)]))
    bust(g, 680, 880, .9, 1, I.t, seed=13)
    g.ctx.restore()
    mascots.draw(g, 'spark', 260, 900, 140, I.t, 'think')
    for k, (qx, qy) in enumerate(((560, 700), (820, 720))):
        with sat(g, qx, qy + 8 * math.sin(I.t * 2 + k), out_back(clamp(I.u * 3 - k * .3))):
            g.qmark(0, 0, 70, Y)
    with sat(g, CX, 1100, out_back(prog(u, .3, .8))):
        g.pill(0, 0, 320, 76, Y, 'WHERE FIRST?', NAVY, 36)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13])}
