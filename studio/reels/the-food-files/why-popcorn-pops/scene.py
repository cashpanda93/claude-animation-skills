"""The Food Files #4: why popcorn pops. Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, mix

CX = 490
INK = '#3A1608'
RED = '#E6392B'
CORN, CORN2, HULL = '#FFC23A', '#E08A12', '#C8640A'
STARCH, WATER, STEAM = '#FFF7E6', '#5CC8FF', '#FFFFFF'
PUFF, PUFF2 = '#FFFDF5', '#F3E2B8'


def hexcol(a, b, x):
    r = mix(a, b, clamp(x))
    return '#%02X%02X%02X' % tuple(int(v * 255) for v in r[:3])


# ------------------------------------------------------------------ props
def kernel_path(g, s=1.0):
    cx = g.ctx
    cx.move_to(0, -150 * s)
    cx.curve_to(95 * s, -150 * s, 130 * s, -60 * s, 110 * s, 20 * s)
    cx.curve_to(90 * s, 100 * s, 40 * s, 150 * s, 0, 160 * s)
    cx.curve_to(-40 * s, 150 * s, -90 * s, 100 * s, -110 * s, 20 * s)
    cx.curve_to(-130 * s, -60 * s, -95 * s, -150 * s, 0, -150 * s)
    cx.close_path()


def kernel(g, x, y, s, t, shake=0.0, face=None, cut=False, steam=0.0, hull_glow=0.0, crack=0.0, rot=0.0):
    """A popcorn kernel, centre (x, y). cut=True shows the inside: starch and a water drop (or steam)."""
    jx = math.sin(t * 47) * 6 * shake
    jy = math.cos(t * 53) * 5 * shake
    with g.at(x + jx, y + jy, s, rot=rot + math.sin(t * 31) * .05 * shake):
        g.shadow(0, 175, 110, 16, .25)
        kernel_path(g)
        g.paint(g.rgrad(-40, -60, 200, [(0, '#FFE27A'), (.5, CORN), (1, CORN2)]))
        if cut:
            kernel_path(g, .8)
            g.paint(g.rgrad(-20, -30, 130, [(0, '#FFFFFF'), (1, STARCH)]))
            for k in range(14):
                g.circle(math.sin(k * 2.3) * 60, math.cos(k * 1.7) * 75, 8 + k % 3 * 3); g.fill('#F2E3C0', .9)
            if steam < 1:
                g.droplet(0, 0, 32 * (1 - steam * .7), WATER, a=1 - steam)
            if steam > 0:
                for k in range(5):
                    ang = k * 1.26 + t * 3
                    g.glow(math.cos(ang) * 40 * steam, math.sin(ang) * 50 * steam, 40 + 20 * steam, '#FFFFFF', .7 * steam)
        else:
            g.ellipse(-35, -70, 22, 45); g.fill('#FFFFFF', .4)
        g.poly([(-40, 130), (0, 168), (40, 130), (0, 110)]); g.fill('#FFF3D6')   # tip cap
        kernel_path(g); g.stroke(HULL, 10 + 10 * hull_glow)
        if hull_glow:
            kernel_path(g); g.stroke('#FFE066', 6, a=hull_glow * (.6 + .4 * math.sin(t * 6)))
        if crack:
            g.poly([(60, -110), (30, -70), (55, -40), (20, 0), (45, 30)], close=False); g.stroke(INK, 7, a=crack)
        if face:
            fy = 40 if cut else 0
            for k in (-1, 1):
                g.circle(k * 38, fy, 13); g.fill('#FFFFFF'); g.circle(k * 38 + 2, fy + 2, 7); g.fill(INK)
            if face == 'sad':
                g.ctx.arc(0, fy + 55, 20, 1.15 * math.pi, 1.85 * math.pi)
            elif face == 'strain':
                g.ctx.move_to(-22, fy + 40); g.ctx.line_to(22, fy + 40)
            else:
                g.ctx.arc(0, fy + 25, 20, .15 * math.pi, .85 * math.pi)
            g.stroke(INK, 6)


def puff(g, x, y, s, t, p=1.0, face=None, seed=0):
    """A popped kernel: a cloud of white foam with a little hull fleck. p grows it from 0."""
    if p <= 0:
        return
    with g.at(x, y, s * (.3 + .7 * p), rot=math.sin(t + seed) * .05):
        lobes = [(-70, -20, 70), (0, -70, 80), (70, -10, 72), (-20, 50, 75), (50, 60, 60), (-80, 50, 55)]
        for (dx, dy, r) in lobes:
            g.circle(dx * p, dy * p, r)
            g.paint(g.rgrad(dx * p - r * .3, dy * p - r * .4, r * 1.5, [(0, '#FFFFFF'), (.7, PUFF), (1, PUFF2)]))
        g.poly([(10, 20), (60, 0), (55, 40)]); g.fill(CORN2, .9)
        g.circle(-10, 10, 22); g.fill('#FFE9A8', .7)
        if face:
            for k in (-1, 1):
                g.circle(k * 32, -30, 13); g.fill(INK)
                g.circle(k * 32 + 4, -34, 4); g.fill('#FFFFFF')
            g.ctx.arc(0, -10, 24, .15 * math.pi, .85 * math.pi); g.stroke(INK, 6)


def pan(g, x, y, w, t, heat=1.0):
    g.rrect(x - w / 2, y, w, 50, 25); g.paint(g.lgrad(0, y, 0, y + 50, [(0, '#5B6573'), (1, '#2E3440')]))
    g.rrect(x + w / 2 - 10, y + 10, 220, 30, 15); g.fill('#2E3440')
    for k in range(3):
        g.flame(x - w / 3 + k * w / 3, y + 130, .6, t + k, a=heat)


def gauge(g, x, y, r, v, t, label=None):
    g.circle(x, y, r); g.fill('#FFFFFF')
    g.circle(x, y, r); g.stroke(INK, 10)
    for k in range(9):
        ang = math.pi * (.75 + k * .1875)
        col = hexcol('#2FA84F', RED, k / 8)
        g.ctx.move_to(x + math.cos(ang) * r * .72, y + math.sin(ang) * r * .72)
        g.ctx.line_to(x + math.cos(ang) * r * .9, y + math.sin(ang) * r * .9)
        g.stroke(col, 10)
    ang = math.pi * (.75 + 1.5 * clamp(v)) + math.sin(t * 30) * .03 * v
    g.ctx.move_to(x, y); g.ctx.line_to(x + math.cos(ang) * r * .8, y + math.sin(ang) * r * .8); g.stroke(RED, 10)
    g.circle(x, y, r * .12); g.fill(INK)
    if label:
        g.text(x, y + r * .55, label, r * .22, INK)


def bucket(g, x, y, s, t, fill=1.0):
    with g.at(x, y, s):
        g.shadow(0, 10, 200, 24, .3)
        cx = g.ctx
        cx.move_to(-190, -380); cx.line_to(190, -380); cx.line_to(140, 0); cx.line_to(-140, 0); cx.close_path()
        g.fill('#FFFFFF', keep=True)
        cx.save(); cx.clip()
        for k in range(-3, 4):
            cx.move_to(k * 110 - 30, -380); cx.line_to(k * 110 + 30, -380); cx.line_to(k * 85 + 22, 0); cx.line_to(k * 85 - 22, 0); cx.close_path()
            g.fill(RED)
        cx.restore()
        g.rrect(-200, -400, 400, 36, 16); g.fill('#F7F2E8')
        if fill:
            for k in range(11):
                puff(g, -170 + (k % 6) * 68 + (k // 6) * 30, -430 - (k // 6) * 70 + (k % 2) * 16, .45, t, fill, seed=k)


def bowl(g, x, y, s):
    with g.at(x, y, s):
        g.shadow(0, 10, 230, 22, .3)
        g.ctx.move_to(-240, -120); g.ctx.curve_to(-230, 40, 230, 40, 240, -120); g.ctx.close_path()
        g.paint(g.lgrad(0, -120, 0, 20, [(0, '#5CC8FF'), (1, '#2F7FC0')]))
        g.ellipse(0, -120, 240, 30); g.fill('#7FD8FF')


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: bucket, giant kernel with gauge, chef
    bucket(g, 760, 1150, .78, I.t)
    kernel(g, 450, 900, 1.15, I.t, shake=.3, face='strain')
    gauge(g, 245, 640, 80, .8, I.t)
    mascots.draw(g, 'chef', 200, 1050, 240, I.t, 'wow')


def s1(g, u, I):          # cutaway: water drop in soft starch
    kernel(g, CX, 830, 1.8, I.t, cut=True)
    with g.at(780, 700, out_back(I.at('water', .5))):
        g.pill(0, 0, 200, 64, WATER, 'WATER', INK, 32)
    g.arrow(700, 720, 560, 810, WATER, 8, 26, a=I.at('water', .5))
    with g.at(220, 1080, out_back(I.at('starch', .5))):
        g.pill(0, 0, 220, 64, '#F2E3C0', 'STARCH', INK, 32)
    g.arrow(250, 1040, 380, 960, '#C9A86A', 8, 26, a=I.at('starch', .5))


def s2(g, u, I):          # the hull glows: a tough shell
    hg = I.at('tough', .6)
    kernel(g, CX, 830, 1.8, I.t, hull_glow=hg)
    with g.at(CX + 260, 620, out_back(I.at('hull', .5))):
        g.pill(0, 0, 220, 70, HULL, 'HULL', '#FFFFFF', 38)
    with g.at(200, 700, out_back(hg) * .9):
        g.rrect(-50, -10, 100, 80, 14); g.fill('#9AA3AD')
        g.ctx.arc(0, -10, 34, math.pi, 0); g.stroke('#9AA3AD', 14)
        g.circle(0, 28, 10); g.fill(INK)


def s3(g, u, I):          # on a hot pan, water turns to steam inside
    pan(g, CX, 1050, 560, I.t)
    st = ease(prog(I.t, I.word('steam') - .6, I.word('steam') + .4))
    kernel(g, CX, 840, 1.3, I.t, cut=True, steam=st, shake=.2 * st)
    with g.at(CX + 250, 640, out_back(I.at('steam', .5))):
        g.pill(0, 0, 220, 70, '#9AA3AD', 'STEAM', '#FFFFFF', 38)


def s4(g, u, I):          # pressure builds: gauge climbs, kernel strains
    v = ease(prog(u, .1, 2.2))
    kernel(g, 360, 860, 1.4, I.t, shake=v, face='strain', cut=True, steam=1)
    gauge(g, 760, 760, 130, v, I.t, 'PRESSURE')
    for k in range(4):
        ang = k * math.pi / 2 + .4
        g.ctx.move_to(360 + math.cos(ang) * 200, 860 + math.sin(ang) * 230)
        g.ctx.line_to(360 + math.cos(ang) * 240, 860 + math.sin(ang) * 270)
    g.stroke(RED, 8, a=v)


def s5(g, u, I):          # 180 C, then the hull bursts
    p = ease(prog(u, 0, 1.6))
    g.counter(330, 760, 20, 180, p, '{:.0f}°C', 140, RED)
    x0 = 760
    g.rrect(x0 - 30, 570, 60, 420, 30); g.fill('#FFFFFF'); g.rrect(x0 - 30, 570, 60, 420, 30); g.stroke(INK, 6)
    g.rrect(x0 - 16, 990 - 400 * p, 32, 400 * p, 16); g.fill(RED)
    g.circle(x0, 1010, 56); g.fill(RED); g.circle(x0, 1010, 56); g.stroke(INK, 6)
    b = I.since('bursts')
    if b < 0:
        kernel(g, 330, 1010, .9, I.t, shake=p)
    else:
        q = ease_out(clamp(b / .4))
        g.star(330, 1000, 160 * q + 20, '#FFE066', 1 - clamp((b - .3) / .6), n=10, inner=.5)
        puff(g, 330, 1000, .9, I.t, q)


def s6(g, u, I):          # inside out: kernel becomes foam
    p = ease(prog(u, .3, 1.6))
    if p < .97:
        kernel(g, CX, 850, 1.3 * (1 - p), I.t)
    puff(g, CX, 850, 2.0, I.t, p, face='happy' if p > .8 else None)
    for k in range(6):
        ang = k * math.tau / 6 + I.t * .5
        g.sparkle(CX + math.cos(ang) * 300 * p, 850 + math.sin(ang) * 280 * p, 20, '#FFE066', p)
    with g.at(CX, 1170, out_back(I.at('inside', .5))):
        g.pill(0, 0, 340, 74, RED, 'INSIDE OUT', '#FFFFFF', 38)


def s7(g, u, I):          # 40-50x bigger
    kernel(g, 230, 1040, .35, I.t)
    g.arrow(300, 1030, 400, 960, INK, 8, 26, a=prog(u, .2, .6))
    puff(g, 650, 880, 2.1, I.t, ease_out(prog(u, .3, 1.2)), face='happy')
    with g.at(230, 680, out_back(prog(u, .8, 1.3))):
        g.counter(0, 0, 1, 50, prog(u, .8, 2.0), '{:.0f}x', 110, RED)


def s8(g, u, I):          # the pop sound is steam escaping
    p = I.at('pop', .4)
    puff(g, CX, 900, 1.6, I.t, 1.0)
    for k in range(3):
        r = 220 + k * 70 + 60 * ((u * 1.5) % 1)
        g.ctx.arc(CX, 900, r, -2.6, -.5); g.stroke(INK, 8, a=p * (1 - k * .3))
    for k in range(4):
        g.smoke(CX - 120 + k * 80, 760, I.t + k * .5, .9, '#FFFFFF', a=.8 * I.at('steam', .6), seed=k + 2)
    with g.at(CX + 230, 620, out_back(p), rot=-.15):
        g.star(0, 0, 110, '#FFE066', n=12, inner=.65)
        g.text(0, 22, 'POP!', 64, RED)


def s9(g, u, I):          # the starch leg kicks off the pan
    pan(g, CX, 1080, 600, I.t, heat=.6)
    f = clamp((u - .6) / 1.4)
    x = lerp(300, 720, f)
    y = 1000 - math.sin(f * math.pi) * 420
    for k in range(10):
        ff = f - k * .04
        if ff > 0:
            g.circle(lerp(300, 720, ff), 1000 - math.sin(ff * math.pi) * 420, 8); g.fill('#E0A85A', .5 - k * .05)
    with g.at(x, y, 1, rot=f * 4):
        puff(g, 0, 0, .9, I.t, 1.0)
        if f < .2:
            g.rrect(-20, 50, 40, 70 * (1 - f * 5), 18); g.fill(PUFF2)
    with g.at(780, 700, out_back(prog(u, .8, 1.3))):
        g.pill(0, 0, 220, 70, RED, 'BOING!', '#FFFFFF', 38)


def s10(g, u, I):         # the duds at the bottom of the bowl
    for k in range(7):
        puff(g, 250 + k * 80, 830 - (k % 2) * 40, .55, I.t, 1.0, seed=k)
    bowl(g, CX, 1040, 1.3)
    for k in range(3):
        kernel(g, 330 + k * 160, 1150, .42, I.t, face='sad')
    g.qmark(CX, 680, 120, RED, a=prog(u, .3, .7))


def s11(g, u, I):         # cracked hull: steam leaks out
    kernel(g, CX, 860, 1.6, I.t, crack=prog(u, .1, .5), face='sad')
    for k in range(3):
        g.smoke(CX + 80 + k * 20, 700, I.t + k * .7, .6, '#FFFFFF', a=.9, seed=k + 7)
    gauge(g, 820, 1040, 90, .15 + .05 * math.sin(I.t * 3), I.t)
    with g.at(220, 640, out_back(I.at('cracked', .5))):
        g.pill(0, 0, 230, 70, INK, 'CRACKED', '#FFFFFF', 36)


def s12(g, u, I):         # too dry: moisture meter to 14%
    kernel(g, 320, 860, 1.2, I.t, face='sad' if u < 1.8 else 'happy')
    x0, y0, w, h = 620, 600, 200, 500
    p = ease(prog(I.t, I.word('popcorn'), I.word('popcorn') + 1.2))
    g.rrect(x0, y0, w, h, 36); g.fill('#FFFFFF'); g.rrect(x0, y0, w, h, 36); g.stroke(INK, 5)
    fh = h * .14 * 3 * p
    g.rrect(x0, y0 + h - fh, w, fh, 36); g.fill(WATER)
    g.counter(x0 + w / 2, y0 + h * .45, 0, 14, p, '{:.0f}%', 80, '#3B82F6')
    g.text(x0 + w / 2, y0 + h + 60, 'WATER', 36, '#3B82F6')


def s13(g, u, I):         # echo: a pressure cooker beside a kernel, chef
    with g.at(380, 1060, 1):
        g.shadow(0, 10, 200, 20, .3)
        g.rrect(-190, -260, 380, 260, 60); g.paint(g.lgrad(-190, 0, 190, 0, [(0, '#E9EEF2'), (1, '#9AA3AD')]))
        g.rrect(-210, -290, 420, 50, 25); g.fill('#5B6573')
        g.rrect(-30, -340, 60, 60, 14); g.fill('#2E3440')
        g.rrect(190, -230, 120, 30, 15); g.fill('#2E3440')
        g.smoke(0, -340, I.t, .7, '#FFFFFF', a=.7)
        kernel(g, 0, -130, .55, I.t, face='happy')
    mascots.draw(g, 'chef', 790, 950, 260, I.t, 'idle')
    with g.at(CX, 620, out_back(prog(u, .3, .8))):
        g.pill(0, 0, 380, 84, RED, 'CASE CLOSED', '#FFFFFF', 40)


def s14(g, u, I):         # question: salt, butter, or something weird?
    for k in range(9):
        puff(g, 260 + (k % 5) * 110, 900 - (k // 5) * 60, .55, I.t, 1.0, seed=k)
    bowl(g, CX, 1080, 1.3)
    items = [(220, 650, 'salt'), (CX, 610, 'butter'), (760, 650, 'weird')]
    for i, (x, y, kind) in enumerate(items):
        p = out_back(prog(u, .2 + i * .3, .6 + i * .3))
        with g.at(x, y, 1.4 * p):
            if kind == 'salt':
                g.rrect(-40, -50, 80, 110, 20); g.fill('#FFFFFF'); g.rrect(-40, -50, 80, 110, 20); g.stroke('#9AA3AD', 5)
                g.rrect(-40, -80, 80, 40, 14); g.fill('#9AA3AD')
                for k in range(3):
                    g.circle(-18 + k * 18, -60, 5); g.fill(INK)
            elif kind == 'butter':
                g.rrect(-70, -20, 140, 60, 10); g.fill('#9AD0F5')
                g.rrect(-55, -45, 110, 40, 10); g.fill('#FFE27A')
            else:
                g.circle(0, 0, 55); g.fill('#B98AE0')
                g.qmark(0, 0, 80, '#FFFFFF')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14])}
