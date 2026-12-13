"""Strange But True #11: The Bloop, the ocean's mystery sound (1997). Visual zone y 520-1180, centre x 490.
No people; the 'creature' ideas are soft stylised shadows, never gore."""
import math
import random

import mascots
from core.gfx import ease, out_back, prog, lerp, clamp, shade, mix

CX = 490
GREEN = '#39FF88'
LILAC = '#B48CFF'
PLATE = '#2A1352'
DEEP, DEEP_D = '#1A2A5A', '#070A22'
ICE, ICE_D = '#E6F4FF', '#9CC4E8'
AMBER = '#FFC85A'
RED = '#FF5C7A'
LAND = '#5A4A8A'


def S(v):
    """Keep a scale above zero: cairo cannot draw through a zero-scale matrix."""
    return max(.001, v)


def clip_panel(g, x=90, y=560, w=800, h=620, r=36):
    g.ctx.save(); g.rrect(x, y, w, h, r); g.ctx.clip()


# ------------------------------------------------------------------ helpers
def deep(g, x=90, y=560, w=800, h=620, surface=None, t=0.0):
    """Dark ocean panel; surface = y of the sea surface (night sky above) or None for all water."""
    clip_panel(g, x, y, w, h)
    if surface:
        g.rrect(x, y, w, surface - y, 0); g.paint(g.vgrad(y, surface, [(0, '#0E0828'), (1, '#2A1A4A')]))
        R = random.Random(8)
        for k in range(14):
            g.circle(x + R.uniform(20, w - 20), y + R.uniform(10, surface - y - 15), R.uniform(1.3, 2.6)); g.fill('#FFFFFF', R.uniform(.3, .8))
        top = surface
    else:
        top = y
    g.rrect(x, top, w, y + h - top, 0); g.paint(g.vgrad(top, y + h, [(0, DEEP), (1, DEEP_D)]))
    for k in range(3):
        x0 = x + 120 + k * 260 + 20 * math.sin(t * .4 + k)
        g.ctx.move_to(x0, top); g.ctx.line_to(x0 + 70, top); g.ctx.line_to(x0 - 30, y + h); g.ctx.line_to(x0 - 110, y + h)
        g.ctx.close_path(); g.fill('#B4C8FF', .04)
    if surface:
        g.ctx.move_to(x, surface)
        for k in range(17):
            xx = x + k * w / 16
            g.ctx.line_to(xx, surface + 5 * math.sin(t * 1.5 + k * .9))
        g.stroke('#8AB4FF', 3, .6)
    R = random.Random(3)
    for k in range(10):
        f = (t * R.uniform(.05, .12) + R.random()) % 1
        g.circle(x + R.uniform(20, w - 20), lerp(y + h, top + 20, f), R.uniform(1.5, 3)); g.fill('#B4C8FF', .35 * (1 - f))
    g.ctx.restore()


def hydrophone(g, x, y, s=1.0, glow=0.0, line_top=None):
    """A moored underwater microphone: a cable from line_top to a capsule at (x, y)."""
    if line_top is not None:
        g.ctx.move_to(x, line_top); g.ctx.line_to(x, y - 40 * s); g.stroke('#8A94C0', 4 * s, .8)
    if glow > 0:
        g.glow(x, y, 90 * s, GREEN, .5 * glow)
    with g.at(x, y, S(s)):
        g.rrect(-22, -44, 44, 88, 22); g.paint(g.lgrad(-22, 0, 22, 0, [(0, '#C8D0E8'), (1, '#7A84A8')]))
        for k in range(4):
            g.rrect(-22, -26 + k * 14, 44, 5, 2); g.fill('#3A3A5A', .7)
        g.circle(0, 34, 9); g.fill(GREEN if glow > .3 else '#4A5A7A')


def rings(g, x, y, t, col=GREEN, n=3, rmax=260, speed=.5, w=5, a=.8):
    for k in range(n):
        f = (t * speed + k / n) % 1
        g.circle(x, y, 20 + f * rmax); g.stroke(col, w, a * (1 - f))


def wave(g, x0, x1, y, amp, freq, phase, col=GREEN, w=6, a=1.0, env=False):
    """A sine trace from x0 to x1; env tapers the ends."""
    n = 90
    for i in range(n + 1):
        f = i / n
        xx = lerp(x0, x1, f)
        e = math.sin(math.pi * f) if env else 1
        yy = y + amp * e * math.sin(f * freq * math.tau + phase)
        (g.ctx.move_to if i == 0 else g.ctx.line_to)(xx, yy)
    g.stroke(col, w, a)


def stamp(g, x, y, text, p, col=RED, w=300, size=40, rot=-.08):
    if p <= 0:
        return
    with g.at(x, y, S(1.4 - .4 * ease(p)), rot=rot, alpha=clamp(p * 2)):
        g.rrect(-w / 2, -46, w, 92, 14); g.fill('#FFFFFF', .92)
        g.rrect(-w / 2, -46, w, 92, 14); g.stroke(col, 7)
        g.text(0, 14, text, size, col)


def label(g, x, y, text, p, w=300, col=GREEN, tcol=PLATE, size=34):
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p))):
        g.pill(0, 0, w, 70, col, text, tcol, size)


def iceberg(g, x, y, s=1.0, a=1.0, crack=0.0):
    """A jagged iceberg whose waterline is at y; crack 0..1 draws a split."""
    with g.at(x, y, S(s), alpha=a):
        g.poly([(-150, 0), (-120, -90), (-60, -150), (10, -120), (60, -180), (130, -90), (160, 0)])
        g.paint(g.vgrad(-180, 0, [(0, ICE), (1, ICE_D)]))
        g.poly([(-170, 0), (180, 0), (120, 140), (-100, 160)]); g.fill(ICE_D, .35)
        g.poly([(60, -180), (130, -90), (90, -60)]); g.fill('#FFFFFF', .5)
        if crack > 0:
            pts = [(40, -165), (25, -120), (45, -80), (20, -40), (35, 0)]
            n = max(2, int(len(pts) * crack + .99))
            g.ctx.move_to(*pts[0])
            for p in pts[1:n]:
                g.ctx.line_to(*p)
            g.stroke('#2A3A6A', 6)


def creature_shadow(g, x, y, s=1.0, a=.5, t=0.0):
    """A vague giant shape in the deep: a soft blob with fins. No face, nothing scary."""
    with g.at(x, y, S(s), alpha=a):
        g.smooth([(-220, 0), (-120, -60), (60, -70), (200, -20), (240, 10), (160, 50), (0, 70), (-160, 40)], close=True)
        g.fill('#04061A')
        g.smooth([(-220, 0), (-120, -60), (60, -70), (200, -20), (240, 10), (160, 50), (0, 70), (-160, 40)], close=True)
        g.stroke(LILAC, 3, .35)
        with g.at(-210, 0, 1, rot=math.sin(t * 1.2) * .15):
            g.poly([(0, 0), (-80, -60), (-60, 0), (-80, 60)]); g.fill('#04061A')


def squid(g, x, y, s=1.0, t=0.0, a=1.0):
    """A friendly stylised giant squid silhouette in lilac."""
    with g.at(x, y, S(s), alpha=a):
        for k in range(8):
            ox = -42 + k * 12
            g.ctx.move_to(ox, 60)
            g.ctx.curve_to(ox + 20 * math.sin(t * 2 + k), 140, ox - 20 * math.sin(t * 2 + k + 1), 200,
                           ox + 10 * math.sin(t * 1.5 + k), 260 + (k % 3) * 20)
            g.stroke(shade(LILAC, -.35), 10)
        g.smooth([(0, -150), (50, -60), (52, 60), (-52, 60), (-50, -60)], close=True)
        g.paint(g.lgrad(-52, 0, 52, 0, [(0, LILAC), (1, shade(LILAC, -.3))]))
        g.poly([(0, -170), (60, -110), (-60, -110)]); g.fill(shade(LILAC, -.2))


def chile_map(g, t, pin=1.0):
    """Simplified South America on a dark sea; pin far out in the South Pacific."""
    g.rrect(90, 560, 800, 620, 36); g.paint(g.vgrad(560, 1180, [(0, '#1A2A5A'), (1, '#0E1438')]))
    clip_panel(g)
    for k in range(6):
        g.ctx.move_to(90, 600 + k * 100); g.ctx.line_to(890, 600 + k * 100); g.stroke('#FFFFFF', 1.5, .06)
        g.ctx.move_to(130 + k * 150, 560); g.ctx.line_to(130 + k * 150, 1180); g.stroke('#FFFFFF', 1.5, .06)
    g.smooth([(640, 560), (900, 560), (900, 700), (840, 780), (780, 880), (740, 980), (720, 1080), (700, 1180),
              (660, 1180), (650, 1060), (640, 940), (630, 820), (610, 700)], close=True)
    g.fill(LAND)
    g.text(790, 650, 'SOUTH AMERICA', 22, '#D8CCFF', which='body')
    g.ctx.restore()
    g.text(620, 980, 'CHILE', 26, '#D8CCFF', align='r')
    px, py = 270, 1000
    if pin > 0:
        rings(g, px, py, t, GREEN, 3, 160, .6, 4, .7 * pin)
        with g.at(px, py, S(out_back(pin))):
            g.circle(0, -40, 26); g.fill(GREEN)
            g.poly([(-20, -26), (20, -26), (0, 0)]); g.fill(GREEN)
            g.circle(0, -40, 10); g.fill(PLATE)
    return px, py


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: night sea, hydrophone glowing, a huge BLOOP wave, a vague shape and an iceberg in the dark
    deep(g, surface=720, t=I.t)
    clip_panel(g)
    iceberg(g, 810, 722, .7, .9)
    creature_shadow(g, 600, 1060, 1.05, .55, I.t)
    hydrophone(g, 260, 930, 1.1, 1, line_top=720)
    rings(g, 260, 930, I.t, GREEN, 3, 420, .35, 6, .55)
    wave(g, 120, 860, 860, 40, 3, -I.t * 2, GREEN, 7, .9, env=True)
    g.ctx.restore()
    with g.at(470, 650, 1, rot=-.05):
        g.text(0, 0, 'BLOOP', 76, GREEN, shadow=6)
    g.rrect(120, 735, 90, 18, 9); g.fill(AMBER)
    mascots.draw(g, 'hoot', 165, 680, 120, I.t, 'wow', look=(1, .3))


def s1(g, u, I):          # a name for it: a label slaps onto a sound trace
    g.card(110, 590, 760, 560, PLATE, 36, border=LILAC)
    g.rrect(150, 660, 680, 300, 20); g.fill('#0E0828')
    for k in range(7):
        g.ctx.move_to(150 + k * 113, 660); g.ctx.line_to(150 + k * 113, 960); g.stroke(GREEN, 1.5, .12)
    p = ease(prog(I.t, I.word('scientists'), I.word('bloop')))
    wave(g, 170, lerp(170, 810, p), 810, 70, 2.2, I.t * 1.5, GREEN, 7, .95, env=True)
    with g.at(CX, 810, S(out_back(prog(u, 0, .12)) * (1 - ease(prog(I.t, I.word('scientists') - .2, I.word('scientists') + .2))))):
        g.text(0, 40, '1997', 120, LILAC, shadow=5)
    with g.at(CX, 1060, S(out_back(I.at('bloop', .5))), rot=-.04):
        g.rrect(-200, -50, 400, 100, 18); g.fill(AMBER)
        g.circle(-160, 0, 12); g.fill(PLATE)
        g.text(20, 18, 'THE BLOOP', 50, PLATE)


def s2(g, u, I):          # NOAA's underwater microphones picked it up
    deep(g, surface=650, t=I.t)
    clip_panel(g)
    g.rrect(470, 640, 40, 14, 7); g.fill(AMBER)
    hydrophone(g, CX, 900, 1.5, I.at('picked', .5), line_top=650)
    if I.t > I.word('picked'):
        rings(g, CX, 900, I.t, GREEN, 3, 380, .5, 6, .7)
    wave(g, 100, 340, 1080, 18, 2, -I.t * 3, GREEN, 4, .5 * I.at('picked', .5))
    g.ctx.restore()
    label(g, 700, 760, 'HYDROPHONE', I.at('microphones', .5), 290, LILAC, PLATE, 32)
    label(g, 700, 850, 'NOAA', I.at('noaa', .4) if I.word('noaa') > I.start else prog(u, 0, .3), 150, '#FFFFFF', PLATE, 32)


def s3(g, u, I):          # very low, and incredibly loud
    g.card(110, 590, 760, 560, '#0E0828', 36, border=LILAC)
    p_low = I.at('low', .6)
    wave(g, 150, 830, 760, 60 * p_low, 1.2, I.t * 1.2, GREEN, 8, .95)
    g.text(150, 660, 'PITCH', 26, '#D8CCFF', align='l')
    label(g, 740, 660, 'VERY LOW', p_low, 220, GREEN, PLATE, 30)
    # loudness meter
    g.text(150, 940, 'VOLUME', 26, '#D8CCFF', align='l')
    lv = ease(prog(I.t, I.word('incredibly') - .2, I.word('loud') + .4))
    for k in range(12):
        on = k < 12 * lv
        col = GREEN if k < 7 else (AMBER if k < 10 else RED)
        g.rrect(150 + k * 56, 980, 46, 110, 8); g.fill(col if on else '#2A2A4A', 1 if on else .8)
    label(g, 740, 940, 'MAX', I.at('loud', .4), 140, RED, '#FFFFFF', 30)


def s4(g, u, I):          # microphones more than 2,000 miles apart all heard it
    g.rrect(90, 560, 800, 620, 36); g.paint(g.vgrad(560, 1180, [(0, '#1A2A5A'), (1, '#0E1438')]))
    src = (260, 1060)
    sensors = [(420, 700), (700, 640), (780, 980)]
    clip_panel(g)
    hear = ease(prog(I.t, I.word('heard') - .6, I.word('heard') + .5))
    g.circle(*src, 40 + 720 * hear); g.stroke(GREEN, 6, .6 * (1 - .5 * hear))
    g.circle(*src, 20 + 520 * hear); g.stroke(GREEN, 4, .35)
    g.ctx.restore()
    pa = ease(prog(I.t, I.word('more'), I.word('apart') + .2))
    (x0, y0), (x1, y1) = sensors[0], sensors[2]
    g.ctx.move_to(x0, y0); g.ctx.line_to(lerp(x0, x1, pa), lerp(y0, y1, pa)); g.stroke(AMBER, 4, .9, dash=[14, 10])
    for k, (x, y) in enumerate(sensors):
        on = math.hypot(x - src[0], y - src[1]) < 40 + 720 * hear
        with g.at(x, y, S(out_back(prog(u, .02 + k * .08, .25 + k * .08)))):
            g.circle(0, 0, 26); g.fill(GREEN if on else '#4A5A8A')
            g.circle(0, 0, 10); g.fill(PLATE)
    g.circle(*src, 16); g.fill('#FFFFFF')
    label(g, (x0 + x1) / 2 + 150, (y0 + y1) / 2 - 20, '2,000+ MILES', I.at('apart', .5), 270, AMBER, PLATE, 32)


def s5(g, u, I):          # sped up 16 times, it rises into a bloop
    g.card(110, 590, 760, 560, '#0E0828', 36, border=LILAC)
    sp = ease(prog(I.t, I.word('sped'), I.word('sixteen') + .5))
    with g.at(270, 760, 1):
        g.circle(0, 0, 110); g.fill(PLATE)
        g.circle(0, 0, 110); g.stroke(LILAC, 6)
        for k in range(9):
            a = math.pi * .8 + k * math.pi * 1.4 / 8
            g.ctx.move_to(math.cos(a) * 80, math.sin(a) * 80); g.ctx.line_to(math.cos(a) * 98, math.sin(a) * 98)
            g.stroke('#D8CCFF', 4)
        a = math.pi * .8 + sp * math.pi * 1.4
        g.ctx.move_to(0, 0); g.ctx.line_to(math.cos(a) * 85, math.sin(a) * 85); g.stroke(AMBER, 8)
        g.circle(0, 0, 12); g.fill(AMBER)
        g.text(0, 70, '%dx' % max(1, round(1 + 15 * sp)), 40, AMBER)
    # spectrogram-style rising curve
    g.rrect(430, 650, 400, 250, 16); g.fill('#16103A')
    rise = ease(prog(I.t, I.word('sixteen'), I.word('bloop') + .4))
    n = 40
    for i in range(int(n * rise) + 1):
        f = i / n
        g.circle(450 + f * 360, 880 - 200 * f ** 1.8, 10); g.fill(GREEN, .25 + .7 * f)
    with g.at(CX, 1060, S(out_back(I.at('bloop', .5))), rot=-.04):
        g.text(0, 20, 'bloooop', 70, GREEN, shadow=5)


def s6(g, u, I):          # from the remote South Pacific, far off Chile
    chile_map(g, I.t, I.at('pacific', .6))
    label(g, 300, 650, 'SOUTH PACIFIC', I.at('south', .5), 300, GREEN, PLATE, 30)
    pa = ease(prog(I.t, I.word('far'), I.word('chile') + .3))
    g.ctx.move_to(300, 1000); g.ctx.line_to(lerp(300, 620, pa), 1000); g.stroke(AMBER, 5, .9, dash=[14, 10])
    label(g, 450, 1100, 'FAR OFFSHORE', I.at('far', .5), 270, AMBER, PLATE, 30)


def s7(g, u, I):          # so what made it? sonar sweep and a question mark
    deep(g, t=I.t)
    clip_panel(g)
    a = I.t * 1.6
    g.ctx.move_to(CX, 870); g.ctx.arc(CX, 870, 330, a, a + .5); g.ctx.close_path(); g.fill(GREEN, .12)
    for r in (110, 220, 330):
        g.circle(CX, 870, r); g.stroke(GREEN, 2, .25)
    g.ctx.restore()
    with g.at(CX, 870, S(out_back(prog(u, .1, .6)))):
        g.qmark(0, 0, 240, LILAC)


def s8(g, u, I):          # a giant squid? an unknown giant creature?
    deep(g, t=I.t)
    clip_panel(g)
    squid(g, 300, 760, .9, I.t, prog(u, 0, .25))
    creature_shadow(g, 640, 980, .9, .9 * I.at('creature', .6), I.t)
    g.ctx.restore()
    label(g, 300, 640, 'GIANT SQUID?', prog(u, .1, .3), 260, LILAC, PLATE, 30)
    label(g, 650, 1110, 'UNKNOWN GIANT?', I.at('unknown', .5), 300, '#FFFFFF', PLATE, 30)


def s9(g, u, I):          # too loud for any known animal: bars off the chart
    g.card(110, 590, 760, 560, PLATE, 36, border=LILAC)
    p1 = prog(u, 0, .3)
    rows = (('LOUDEST KNOWN ANIMALS', .45 * ease(p1), LILAC),
            ('THE BLOOP', ease(prog(I.t, I.word('too') - .2, I.word('animal') + .3)), GREEN))
    for k, (name, v, col) in enumerate(rows):
        y = 720 + k * 190
        g.text(160, y - 20, name, 30, '#FFFFFF', align='l')
        g.rrect(160, y, 660, 70, 16); g.fill('#16103A')
        g.rrect(160, y, max(8, 680 * v), 70, 16); g.fill(col)
    clip_panel(g, 110, 590, 760, 560)
    g.ctx.restore()
    stamp(g, 650, 1080, 'TOO LOUD?', I.at('loud', .5), RED, 280, 40)


def s10(g, u, I):         # horror fans noticed something eerie
    deep(g, t=I.t)
    clip_panel(g)
    g.glow(CX, 900, 300, GREEN, .25 + .1 * math.sin(I.t * 3))
    g.ctx.restore()
    op = ease(prog(I.t, I.start, I.word('eerie')))
    with g.at(CX, 900, 1):
        g.shadow(0, 150, 220, 20, .35)
        g.rrect(-240, -130, 480, 260, 14); g.fill('#3A2A6A')
        for side in (-1, 1):
            lift = op
            g.poly([(side * 12, -110), (side * 215, -132 * lift - 100 * (1 - lift)), (side * 215, 100 - 22 * lift), (side * 12, 110)])
            g.fill('#F4EEDC', .95)
            for k in range(5):
                yy = -70 + k * 34
                g.ctx.move_to(side * 40, yy); g.ctx.line_to(side * 180, yy - 18 * lift); g.stroke('#B8AE9A', 5)
    mascots.draw(g, 'hoot', 760, 680, 110, I.t, 'think', look=(-1, .3))
    label(g, 260, 650, 'HORROR FANS', I.at('fans', .5), 260, LILAC, PLATE, 30)


def s11(g, u, I):         # a classic horror story put a made-up monster city in those waters
    deep(g, t=I.t)
    clip_panel(g)
    city = ease(prog(I.t, I.start, I.word('city') + .4))
    base = 1180
    R = random.Random(11)
    for k in range(9):
        x = 180 + k * 75
        h = R.uniform(120, 300) * city
        g.poly([(x - 28, base), (x - 18, base - h), (x, base - h - 50 * city), (x + 18, base - h), (x + 28, base)])
        g.fill('#2A3A4A', .9)
        g.circle(x, base - h * .6, 6); g.fill(GREEN, .6 * city)
    g.ctx.restore()
    label(g, 300, 650, 'A STORY', I.at('story', .5), 200, LILAC, PLATE, 30)
    stamp(g, 640, 680, 'MADE-UP', I.at('made', .5), RED, 260, 40)


def s12(g, u, I):         # the answer came years later, from Antarctica
    g.rrect(90, 560, 800, 620, 36); g.paint(g.vgrad(560, 1180, [(0, '#2A3A7A'), (1, '#9CC4E8')]))
    clip_panel(g)
    shelf = ease(prog(I.t, I.word('years'), I.word('antarctica') + .3))
    g.poly([(90, 1180), (90, 900 - 200 * shelf), (300, 860 - 220 * shelf), (520, 920 - 170 * shelf), (760, 880 - 200 * shelf),
            (890, 930 - 170 * shelf), (890, 1180)])
    g.paint(g.vgrad(650, 1180, [(0, '#FFFFFF'), (1, ICE_D)]))
    g.rrect(90, 1080, 800, 100, 0); g.fill(DEEP, .85)
    g.ctx.restore()
    label(g, CX, 640, 'ANTARCTICA', I.at('antarctica', .5), 320, '#FFFFFF', PLATE, 38)
    with g.at(780, 650, S(out_back(I.at('later', .5)))):
        g.pill(0, 0, 150, 60, AMBER, '2005', PLATE, 30)


def s13(g, u, I):         # microphones near the ice heard sound after sound
    g.rrect(90, 560, 800, 620, 36); g.paint(g.vgrad(560, 1180, [(0, '#16103A'), (1, '#070A22')]))
    clip_panel(g)
    g.poly([(90, 560), (890, 560), (890, 640), (700, 660), (500, 630), (300, 670), (90, 640)]); g.fill(ICE, .9)
    hydrophone(g, 200, 800, .9, 1, line_top=650)
    g.ctx.restore()
    # a log of traces stacking one after another
    n = int(clamp(prog(I.t, I.word('heard') - .3, I.word('like') + .3)) * 7)
    for k in range(n + 1):
        y = 720 + k * 62
        a = 1 if k == n else .6
        wave(g, 300, 830, y, 18, 2 + (k % 3) * .4, k * 1.3 + I.t, GREEN, 4, a, env=True)
    label(g, 200, 1110, 'NEAR THE ICE', I.at('ice', .5), 260, '#FFFFFF', PLATE, 28)


def s14(g, u, I):         # an icequake: an iceberg cracking and breaking off a glacier
    deep(g, surface=820, t=I.t)
    clip_panel(g)
    g.poly([(90, 822), (90, 660), (330, 640), (470, 680), (470, 1000), (90, 1050)]); g.paint(g.vgrad(640, 1050, [(0, '#FFFFFF'), (1, ICE_D)]))
    cr = ease(prog(I.t, I.word('cracking') - .2, I.word('cracking') + .3))
    br = ease(prog(I.t, I.word('cracking') + .3, I.word('glacier') + .5))
    with g.at(470 + 130 * br, 822 + 40 * br, 1, rot=.25 * br):
        g.poly([(0, -170), (150, -150), (190, 0), (130, 160), (0, 180)]); g.paint(g.vgrad(-170, 180, [(0, '#FFFFFF'), (1, ICE_D)]))
    if cr > 0:
        pts = [(470, 650), (455, 720), (480, 790), (460, 860), (470, 1000)]
        nn = max(2, int(len(pts) * cr + .99))
        g.ctx.move_to(*pts[0])
        for p in pts[1:nn]:
            g.ctx.line_to(*p)
        g.stroke('#2A3A6A', 7)
    if I.t > I.word('cracking'):
        rings(g, 520, 960, I.t, GREEN, 3, 360, .6, 5, .6)
    g.ctx.restore()
    label(g, 700, 650, 'ICEQUAKE', I.at('icequake', .5), 260, GREEN, PLATE, 36)
    label(g, 260, 1110, 'GLACIER', I.at('glacier', .5), 200, '#FFFFFF', PLATE, 30)


def s15(g, u, I):         # tens of thousands of these sounds a year
    g.card(110, 590, 760, 560, PLATE, 36, border=LILAC)
    p = ease(prog(I.t, I.start, I.word('year') + .2))
    R = random.Random(15)
    n = int(120 * p)
    for k in range(n):
        x = 150 + (k % 15) * 46; y = 650 + (k // 15) * 46
        g.circle(x + 14, y + 14, 12); g.fill(GREEN, .35 + .5 * R.random())
    with g.at(CX, 1080, S(out_back(I.at('tens', .5)))):
        g.pill(0, 0, 420, 84, AMBER, '10,000s A YEAR', PLATE, 40)


def s16(g, u, I):         # question: monster or ice?
    deep(g, t=I.t)
    clip_panel(g)
    g.rrect(490, 560, 4, 620, 0); g.fill('#FFFFFF', .25)
    creature_shadow(g, 300, 900, .75, .9, I.t)
    g.text(300, 830, '?', 90, LILAC)
    iceberg(g, 690, 900, .85, 1, 1)
    g.ctx.restore()
    label(g, 290, 1110, 'MONSTER', prog(u, .1, .4), 220, LILAC, PLATE, 32)
    label(g, 690, 1110, 'ICE', prog(u, .3, .6), 150, '#FFFFFF', PLATE, 32)
    mascots.draw(g, 'hoot', CX, 680, 110, I.t, 'think', look=(0, .3))


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16])}
